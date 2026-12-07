# Final report source

LaTeX source for the CSCI 566 final report (ICML 2026 two-column format,
`preprint` option, numeric citations). Due Dec 7, 23:59 PT, on Gradescope.

## Build

Upload this folder to Overleaf (compiler: pdfLaTeX), or locally:

```
pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex
```

Overleaf needs `main.tex`, `contribution.tex`, `references.bib`, the `.sty` and
`.bst` files and `figures/`. `tools/` and `numbers.json` are not needed there.

## Before submitting

- `contribution.tex` is drafted from the commit history; Yusong Liu, Zhuyu Lu
  and Guangyu Hou must correct their own lines, and every member must
  approve it.

## Regenerating numbers and figures

From the repo root, reading the committed run logs in `results/runs/`:

```
.venv/bin/python docs/final/tools/collect.py   # -> docs/final/numbers.json
.venv/bin/python docs/final/tools/figures.py   # -> docs/final/figures/*.png
```

The numbers in `main.tex` were copied from `numbers.json`,
`docs/LIVE_EXPERIMENT.md` and `README.md`. `icml2026.sty` is the midterm's
patched copy (see `docs/midterm/README.md`).
