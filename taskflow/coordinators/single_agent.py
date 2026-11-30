"""Single-agent baseline: one LLM request per turn returns the whole itinerary.

No tracker, no component agents, no coordinator. The model reads the whole
conversation, the current itinerary and the trip's full, unfiltered database
and replies with a complete 13-slot plan or a clarification question. The
plan is scored by the same verifier as every other system; an unusable reply
leaves the plan unchanged (counted as a "single_agent" fallback).

It writes ``env.plan`` itself because its one request replaces the whole
coordinator/agent loop; the action it returns only ends the turn.
"""

from __future__ import annotations

from taskflow.env.state import ACTION_COST, ALL_SLOTS, SLOT_GROUP, Constraints
from taskflow.env.tools import acc_cost, transport_options
from taskflow.llm.client import LLMFatalError, note_fallback
from taskflow.llm.prompts import single_agent_prompt


def database(q, people: int) -> dict:
    """Everything bookable for this trip, unfiltered, cheapest first."""
    anyc = Constraints(budget=0.0, people=people)
    legs = {leg: sorted(({"key": o.key, "mode": o.mode, "cost": round(o.cost(people), 2)}
                         for o in transport_options(q, anyc, leg)), key=lambda x: x["cost"])
            for leg in ("out", "back")}
    return {
        "origin": q.org, "destination": q.dest, "dates": q.dates, "travelers": people,
        "transport_out": legs["out"], "transport_back": legs["back"],
        "accommodations": sorted(({"name": a.name, "total_cost": round(acc_cost(a, people), 2),
                                   "room_type": a.room_type, "house_rules": a.house_rules or "none",
                                   "rating": a.rating, "min_nights": a.min_nights,
                                   "max_occupancy": a.max_occupancy} for a in q.db.accommodations),
                                 key=lambda x: x["total_cost"]),
        "restaurants": sorted(({"name": r.name, "cost_per_person": r.cost, "cuisines": r.cuisines,
                                "rating": r.rating} for r in q.db.restaurants),
                              key=lambda x: x["cost_per_person"]),
        "attractions": [a.name for a in q.db.attractions],
    }


class SingleAgent:
    name = "single_agent"
    uses_tracker = False  # it reads the raw conversation itself

    def __init__(self, client):
        self.client = client

    def act(self, env) -> str:
        if env.history:
            return "STOP"
        client = env.llm or self.client
        system, user = single_agent_prompt(database(env.q, env.c.people), env.dialogue, env.plan)
        try:
            out = client.complete_json(system, user, max_tokens=2000)
        except LLMFatalError:
            raise
        except Exception as e:
            out, reason = {}, f"{type(e).__name__}: {e}"
        else:
            reason = "reply has neither 'plan' nor 'ask'"
        if out.get("ask"):
            return "ASK_CLARIFICATION"  # costed by env.step like any clarification
        env.llm_calls += 1  # simulated cost: one full-itinerary request
        env.tokens += ACTION_COST["REPLAN_GLOBAL"][2]
        plan = out.get("plan")
        if not isinstance(plan, dict):
            note_fallback(client, "single_agent", reason)
            return "STOP"
        new = {s: str(plan.get(s, env.plan.get(s, "-"))) for s in ALL_SLOTS}
        env.changed.update(SLOT_GROUP[s] for s in ALL_SLOTS if new[s] != env.plan.get(s))
        env.plan = new
        return "STOP"
