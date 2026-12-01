# Environment

Source of truth for recreating the computational environment of this repository.

## Summary

- Tested platform: Linux x86-64, Python 3.13, 2026-11-28.
- Primary toolchain: Python (NumPy, SciPy, Matplotlib); TeX for the paper and for the figure's text.
- Environment required: yes, for `code/figure-reproduction/`. The measurement scripts in `code/figure-reproduction/family_FA/` (`*.sh`) also need `bash`, `timeout` and `taskset` (Linux).
- External requirements: a LaTeX installation, optional for the figure (see below) and required to compile the paper. No GPU or licensed software. Network access is needed only for `pip install` (or a local package cache); the scripts themselves run offline.

## Dependency files

- `environment/requirements.txt` — Python packages, pinned to the tested versions (`numpy==2.5.3`, `scipy==1.18.1`, `matplotlib==3.11.2`).

## Setup from the repository root

```sh
python3 -m venv .venv
.venv/bin/pip install -r environment/requirements.txt
```

Run Python with the runner prefix:

```sh
.venv/bin/python code/figure-reproduction/fig01_frontier.py
```

## LaTeX

- Figure text: `code/figure-reproduction/fig01_frontier.py` sets Matplotlib's text with LaTeX when a `latex` executable is found. This needs `latex`, `dvipng`, the `cm-super` fonts and `amsmath`/`amssymb` (on Debian/Ubuntu: `apt-get install texlive-latex-extra cm-super dvipng`). Without LaTeX, or with `--notex`, the script uses Matplotlib's own math text: the data and layout are the same, the fonts differ.
- Paper: `paper/main.tex` uses the REVTeX 4.2 class and the `soul` package (Debian/Ubuntu: `texlive-publishers`, `texlive-plain-generic`, `texlive-latex-extra`). Compile with `cd paper && latexmk -pdf main.tex`.

## Gitignored local artifacts

`.venv/`, `__pycache__/`, `code/figure-reproduction/generated/`, and LaTeX build files in `paper/` (`*.aux`, `*.log`, `*.bbl`, `*.blg`, `*.out`, `*.fls`, `*.fdb_latexmk`, `mainNotes.bib`).

## Validation evidence

| Command | Working directory | Result | Notes |
|---|---|---|---|
| `python3 -m venv .venv && .venv/bin/pip install -r environment/requirements.txt` | repository root | passed | Python 3.13 |
| `.venv/bin/python code/figure-reproduction/fig01_frontier.py` | repository root | passed | about 10 s; pixel-identical to `paper/figs/frontier_wide_corr_optF.pdf` at 600 dpi with `matplotlib==3.10.0` (the version that drew the paper figure; TeX Live 2023); with the pinned 3.11.2, text placement differs by a few pixels |
| `.venv/bin/python code/figure-reproduction/fig01_frontier.py --notex` | repository root | passed | fonts differ |
| `.venv/bin/python code/figure-reproduction/fig01_check_data.py` | repository root | passed | 17/17, about 2–3 minutes |
| `.venv/bin/python code/figure-reproduction/fig05_family_FA.py` | repository root | passed | about 2 s; pixel-identical to `paper/figs/fig_FA_short.pdf` at 600 dpi |
| `.venv/bin/python code/figure-reproduction/fig05_check_claims.py` | repository root | passed | 8/8, about 1 minute |
| `cd paper && latexmk -pdf main.tex` | `paper/` | passed | 17 pages, TeX Live 2023 |
