"""Single entry point for every LLM call.

Configuration comes from environment variables (or a local ``.env`` file,
see ``.env.example``):

    TASKFLOW_LLM_PROVIDER   offline (default) | openai | anthropic | fake
    TASKFLOW_LLM_MODEL      model id from your provider (required for openai/anthropic)
    TASKFLOW_LLM_BASE_URL   optional; any OpenAI-compatible endpoint works
                            (OpenAI, OpenRouter, Together, vLLM, Ollama, ...)
    OPENAI_API_KEY / ANTHROPIC_API_KEY   (anthropic also accepts an `ant auth login` profile)
    TASKFLOW_LLM_TEMPERATURE  default 0 (openai only; current Claude models reject it)
    TASKFLOW_LLM_EFFORT       reasoning depth. anthropic: low (default) | medium | high | xhigh | max;
                              openai-compatible: sent as reasoning_effort only when set
    TASKFLOW_LLM_TIMEOUT      seconds per request (default 120; high reasoning effort needs several minutes)
    TASKFLOW_LLM_FALLBACKS    anthropic only: "default" (server-side refusal fallback,
                              default) or empty to disable. A served-by-fallback reply is
                              counted as a "model" fallback, so the run is marked DEGRADED.

Swapping models is configuration only: a new provider needs one branch in
``LLMClient._call`` returning (text, input_tokens, output_tokens).

Every call is cached on disk (``cache/llm``) by a hash of the request, so
re-running an experiment costs nothing. Usage (calls, tokens, cache hits) is
counted on the client so the environment can record measured cost.

``offline`` means no client at all: callers fall back to the deterministic
components. ``fake`` is a local stand-in used by the tests and by
``--llm fake`` in the demo to exercise every LLM code path without a key.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import threading
import time
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CACHE_DIR = ROOT / "cache" / "llm"


def load_dotenv(path: Path = ROOT / ".env") -> None:
    if not path.exists():
        return
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


@dataclass
class Usage:
    """``requests``/``tokens`` count every logical call (cached or not), so
    measured cost does not drop to zero on a re-run; ``calls`` and
    ``cache_hits`` split them into billed and free."""

    requests: int = 0          # logical requests (cached or not)
    calls: int = 0             # successful network calls (billed)
    cache_hits: int = 0
    input_tokens: int = 0      # logical tokens, cached replays included
    output_tokens: int = 0
    billed_input_tokens: int = 0
    billed_output_tokens: int = 0
    prompt_cache_read_tokens: int = 0   # part of billed_input_tokens served from the provider's prompt cache
    errors: int = 0            # failed attempts (after retries)
    seconds: float = 0.0
    fallbacks: dict = field(default_factory=dict)   # component -> count
    fallback_reasons: dict = field(default_factory=dict)  # "component: reason" -> count

    @property
    def degraded(self) -> bool:
        """True if any request failed or any component fell back to rules."""
        return self.errors > 0 or sum(self.fallbacks.values()) > 0

    def as_dict(self) -> dict:
        d = {k: v for k, v in vars(self).items()}
        d["tokens"] = self.tokens
        d["degraded"] = self.degraded
        return d

    @property
    def tokens(self) -> int:
        return self.input_tokens + self.output_tokens

    def snapshot(self) -> tuple[int, int]:
        return self.requests, self.tokens

    def add(self, other: "Usage") -> None:
        """Merge another client's usage (parallel evaluation gives each episode its own client)."""
        for k, v in vars(other).items():
            if isinstance(v, dict):
                mine = getattr(self, k)
                for kk, vv in v.items():
                    mine[kk] = mine.get(kk, 0) + vv
            else:
                setattr(self, k, getattr(self, k) + v)


class LLMError(RuntimeError):
    """Recoverable failure (rate limit after retries, timeout, malformed reply)."""


class LLMFatalError(LLMError):
    """Configuration/authentication failure. Never hidden by fallbacks."""


def note_fallback(client, component: str, reason: str) -> None:
    """Record that ``component`` used its deterministic fallback."""
    usage = getattr(client, "usage", None)
    if usage is None or not hasattr(usage, "fallbacks"):
        return
    usage.fallbacks[component] = usage.fallbacks.get(component, 0) + 1
    key = f"{component}: {reason[:80]}"
    usage.fallback_reasons[key] = usage.fallback_reasons.get(key, 0) + 1


DEFAULT_ENDPOINT = {"openai": "https://api.openai.com/v1", "anthropic": "https://api.anthropic.com",
                    "fake": "local://fake"}


@dataclass
class LLMClient:
    provider: str
    model: str
    api_key: str = ""
    base_url: str = ""
    temperature: float = 0.0
    use_cache: bool = True
    timeout: float = 120.0
    effort: str = "low"
    fallbacks: str = "default"
    usage: Usage = field(default_factory=Usage)

    @property
    def label(self) -> str:
        return f"{self.provider}:{self.model}"

    @property
    def endpoint(self) -> str:
        """Normalized effective endpoint (part of the cache identity, never the key)."""
        return (self.base_url or DEFAULT_ENDPOINT.get(self.provider, "")).rstrip("/").lower()

    def identity(self) -> dict:
        knobs = ({"effort": self.effort, "fallbacks": self.fallbacks} if self.provider == "anthropic"
                 else {"temperature": self.temperature, **({"effort": self.effort} if self.effort else {})})
        return {"provider": self.provider, "model": self.model, "endpoint": self.endpoint, **knobs}

    # ------------------------------------------------------------------
    def complete(self, system: str, user: str, max_tokens: int = 600) -> str:
        key = hashlib.sha256(json.dumps(
            [self.identity(), system, user, max_tokens]).encode()).hexdigest()
        path = CACHE_DIR / key[:2] / f"{key}.json"
        self.usage.requests += 1
        if self.use_cache and path.exists():
            rec = json.loads(path.read_text())
            self.usage.cache_hits += 1
            self.usage.input_tokens += rec.get("input_tokens", 0)
            self.usage.output_tokens += rec.get("output_tokens", 0)
            return rec["text"]
        t0 = time.time()
        try:
            text, tin, tout = self._call(system, user, max_tokens)
        except Exception:
            self.usage.errors += 1
            raise
        self.usage.seconds += time.time() - t0
        self.usage.calls += 1
        self.usage.input_tokens += tin
        self.usage.output_tokens += tout
        self.usage.billed_input_tokens += tin
        self.usage.billed_output_tokens += tout
        if self.use_cache:
            path.parent.mkdir(parents=True, exist_ok=True)
            # Write-then-rename: parallel runs may answer the same request at once, and two
            # plain writes to one file can interleave into invalid JSON.
            tmp = path.with_name(f"{path.name}.{os.getpid()}.{threading.get_ident()}.tmp")
            tmp.write_text(json.dumps({"text": text, "input_tokens": tin, "output_tokens": tout,
                                       "model": self.label, "endpoint": self.endpoint}))
            os.replace(tmp, path)
        return text

    def complete_json(self, system: str, user: str, max_tokens: int = 600) -> dict:
        return extract_json(self.complete(system, user, max_tokens))

    # ------------------------------------------------------------------
    def _call(self, system: str, user: str, max_tokens: int) -> tuple[str, int, int]:
        if self.provider == "fake":
            from taskflow.llm.fake import respond

            text = respond(system, user)
            return text, len((system + user).split()), len(text.split())
        if self.provider == "openai":
            url = (self.base_url or DEFAULT_ENDPOINT["openai"]).rstrip("/") + "/chat/completions"
            # Headroom for reasoning models, which spend completion tokens thinking before the
            # JSON answer (only generated tokens are billed).
            body = {"model": self.model, "temperature": self.temperature, "max_tokens": max(max_tokens, 32768),
                    "messages": [{"role": "system", "content": system},
                                 {"role": "user", "content": user}]}
            if self.effort:  # opt-in: servers without reasoning models may reject the field
                body["reasoning_effort"] = self.effort
            data = _post(url, body, {"Authorization": f"Bearer {self.api_key}"}, self.timeout)
            u = data.get("usage", {})
            choice = data["choices"][0]
            if choice.get("finish_reason") == "length":
                raise LLMError("finish_reason=length (reply cut off)")
            # Some servers inline the reasoning as <think>...</think>; others return it separately.
            text = re.sub(r"<think>.*?</think>", "", choice["message"].get("content") or "", flags=re.S)
            return text, u.get("prompt_tokens", 0), u.get("completion_tokens", 0)
        if self.provider == "anthropic":
            return _anthropic_call(self, system, user, max_tokens)
        raise LLMFatalError(f"unknown provider {self.provider!r}")


_SDK: dict = {}  # (base_url, api_key) -> anthropic.Anthropic; thread-safe, shared by client copies


def _anthropic_call(cl: LLMClient, system: str, user: str, max_tokens: int) -> tuple[str, int, int]:
    """Claude Messages API through the official SDK.

    Adaptive thinking is on by default on current models, so ``effort`` sets the
    reasoning depth and ``max_tokens`` gets headroom for it (only generated
    tokens are billed). The system prompt carries a cache breakpoint: prompts
    that repeat a long system prompt (the single agent's trip database) are
    billed at the prompt-cache rate; short ones are simply not cached.
    """
    import anthropic

    sdk = _SDK.get((cl.base_url, cl.api_key))
    if sdk is None:
        sdk = _SDK[(cl.base_url, cl.api_key)] = anthropic.Anthropic(
            api_key=cl.api_key or None, base_url=cl.base_url or None, timeout=cl.timeout, max_retries=5)
    extra = {"betas": ["server-side-fallback-2026-07-01"], "fallbacks": cl.fallbacks} if cl.fallbacks else {}
    try:
        r = sdk.beta.messages.create(
            model=cl.model, max_tokens=max(max_tokens, 16000),
            system=[{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}],
            messages=[{"role": "user", "content": user}],
            output_config={"effort": cl.effort}, **extra)
    except anthropic.APIStatusError as e:
        if e.status_code in (400, 401, 402, 403, 404):
            # Bad key, model id, parameter or spend limit: retrying or falling back would hide it.
            raise LLMFatalError(f"{type(e).__name__} {e.status_code}: {e.message}") from None
        raise LLMError(f"{type(e).__name__} {e.status_code}: {e.message}") from None
    except anthropic.APIConnectionError as e:  # includes timeouts; the SDK already retried
        raise LLMError(f"{type(e).__name__}: {e}") from None
    except anthropic.AnthropicError as e:      # e.g. no credentials found
        raise LLMFatalError(f"{type(e).__name__}: {e}") from None
    if any(getattr(it, "type", None) == "fallback_message" for it in (r.usage.iterations or [])):
        note_fallback(cl, "model", f"served by {r.model}")
    if r.stop_reason in ("refusal", "max_tokens"):
        raise LLMError(f"stop_reason={r.stop_reason}")
    u = r.usage
    cached = u.cache_read_input_tokens or 0
    cl.usage.prompt_cache_read_tokens += cached
    text = "".join(b.text for b in r.content if b.type == "text")
    return text, u.input_tokens + cached + (u.cache_creation_input_tokens or 0), u.output_tokens


def _post(url: str, body: dict, headers: dict, timeout: float, retries: int = 3) -> dict:
    req_headers = {"Content-Type": "application/json", **headers}
    last: Exception | None = None
    for attempt in range(retries):
        req = urllib.request.Request(url, data=json.dumps(body).encode(), headers=req_headers)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")[:500]
            if e.code in (400, 401, 403, 404):
                # Bad key, bad model id, bad endpoint: retrying or falling back would hide it.
                raise LLMFatalError(f"HTTP {e.code} from {url}: {msg}") from None
            last = LLMError(f"HTTP {e.code} from {url}: {msg}")
            if e.code not in (429, 500, 502, 503, 529):
                break
        except (urllib.error.URLError, TimeoutError) as e:
            last = LLMError(f"request to {url} failed: {e}")
        time.sleep(2 ** attempt)
    raise last  # type: ignore[misc]


def extract_json(text: str) -> dict:
    """Parse the answer: the last top-level JSON object in a model reply. Tolerates code
    fences and prose, including prose that quotes JSON before the answer (models that think
    aloud). A reply that is a single JSON object parses exactly as before."""
    dec, found, i = json.JSONDecoder(), [], text.find("{")
    while i != -1:
        try:
            obj, end = dec.raw_decode(text, i)
        except ValueError:
            i = text.find("{", i + 1)
            continue
        if isinstance(obj, dict):
            found.append(obj)
        i = text.find("{", end)
    if not found:
        raise LLMError(f"no JSON object in reply: {text[:200]!r}")
    return found[-1]


def get_client(provider: str | None = None) -> LLMClient | None:
    """Build the configured client, or None for offline mode."""
    load_dotenv()
    provider = (provider or os.environ.get("TASKFLOW_LLM_PROVIDER") or "offline").lower()
    if provider in ("", "offline", "none"):
        return None
    temp = float(os.environ.get("TASKFLOW_LLM_TEMPERATURE", "0"))
    if provider == "fake":
        return LLMClient("fake", "fake", temperature=temp)
    model = os.environ.get("TASKFLOW_LLM_MODEL", "")
    if not model:
        raise LLMFatalError("set TASKFLOW_LLM_MODEL to a model id from your provider")
    key_var = {"openai": "OPENAI_API_KEY", "anthropic": "ANTHROPIC_API_KEY"}.get(provider)
    if key_var is None:
        raise LLMFatalError(f"unknown TASKFLOW_LLM_PROVIDER={provider!r}")
    key = os.environ.get(key_var, "")
    if not key and not os.environ.get("TASKFLOW_LLM_BASE_URL") and provider != "anthropic":
        raise LLMFatalError(f"set {key_var} (or TASKFLOW_LLM_BASE_URL for a local server)")
    return LLMClient(provider, model, api_key=key, base_url=os.environ.get("TASKFLOW_LLM_BASE_URL", ""),
                     temperature=temp, timeout=float(os.environ.get("TASKFLOW_LLM_TIMEOUT", "120")),
                     effort=os.environ.get("TASKFLOW_LLM_EFFORT", "low" if provider == "anthropic" else ""),
                     fallbacks=os.environ.get("TASKFLOW_LLM_FALLBACKS", "default"))
