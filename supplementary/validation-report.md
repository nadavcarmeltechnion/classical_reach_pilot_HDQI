# Publication validation (stage: full)

APP process record (`validate-publication --stage full`, protocol 1.1.0), 2026-11-29 (revalidation after Appendix A on the family $F(A)$ and its Fig. 5 were added, and the authors' updates of `main.tex`). Effective root: this repository. Not part of the paper's science.

## Passed

**Structure (PROTOCOL.md, repository layout)**
- Required root files present: `AGENTS.md`, `CLAUDE.md` (`@AGENTS.md`), `README.md`, `LICENSE`, `.gitignore`.
- `paper/` holds the canonical paper: `main.tex` (REVTeX 4.2), `appendix_FA_short.tex` (Appendix A, read by `\input`), `bibliography.bib`, `figs/` (5 PDFs), compiled `main.pdf`. `paper_format: "latex"` matches.
- `code/figure-reproduction/README.md` lists every figure and table of the paper (Figs. 1–5, Table I) with script, inputs, generated output, status and notes. Statuses are final: Figs. 1 and 5 `reproduced`; Figs. 2–4 and Table I `manual-only` (schematic or typeset; no data or computation).
- `data/README.md` describes `data/fig01_frontier.npz` array by array and the measured data of `data/family_FA/` file by file; `code/figure-reproduction/family_FA/README.md` states how each measured file was produced; no external data.
- `environment/README.md` gives the tested platform, the dependency file `environment/requirements.txt`, setup commands, the runner prefix `.venv/bin/python`, and the LaTeX requirements.
- No files outside their canonical folders; one copy of each artifact.
- `.gitignore` covers `.venv/`, `__pycache__/`, `code/figure-reproduction/generated/` and LaTeX build files (tested with `git status --ignored`). No hidden generated directories are staged.

**Commands (run from the repository root)**

| Command | Result |
|---|---|
| `python3 -m venv .venv && .venv/bin/pip install -r environment/requirements.txt` | passed (Python 3.13; NumPy 2.5.3, SciPy 1.18.1, Matplotlib 3.11.2) |
| `.venv/bin/python code/figure-reproduction/fig01_frontier.py` | passed, about 10–15 s; output pixel-identical to `paper/figs/frontier_wide_corr_optF.pdf` at 600 dpi |
| `.venv/bin/python code/figure-reproduction/fig01_frontier.py --notex` | passed (fonts differ, as documented) |
| `.venv/bin/python code/figure-reproduction/fig01_check_data.py` | passed, 17/17 `[ok]`, 2 min 52 s |
| `.venv/bin/python code/figure-reproduction/fig05_family_FA.py` | passed, about 2 s; output pixel-identical to `paper/figs/fig_FA_short.pdf` at 600 dpi |
| `.venv/bin/python code/figure-reproduction/fig05_check_claims.py` | passed, 8/8 `[ok]`, about 50 s |
| `cd paper && latexmk -pdf main.tex` | passed, 15 pages, no undefined references (TeX Live 2023) |
| shell code blocks of `README.md` and `environment/README.md` | parse (`bash -n`) |

**Paper source**
- `paper/main.tex` and `paper/appendix_FA_short.tex` are the authors' manuscript of 2026-11-29 with every LaTeX comment removed (only line-end `%` characters after four `\caption{\label{...}` lines remain, with no text). `paper/bibliography.bib` holds the 45 cited entries. The compiled PDF is pixel-identical, page by page (15/15), to the PDF compiled from the authors' own files, and the bibliography output (`.bbl`) is identical.
- The paper contains no URL of this repository; this is neutral under the validation criteria.

**Factual consistency (`AGENTS.md`, `README.md`, the folder READMEs against `paper/main.tex`)**
- Title, authors and affiliation match the paper. The citation block is identical in `AGENTS.md` and `README.md`.
- Each Key Result and the Paper Summary of `AGENTS.md` paraphrases the abstract, Secs. III–VI or Sec. VII; conditions on $d$ match Eqs. (res-Z)–(res-moments), (res-corr-code), Sec. V B, Sec. IV B, and Eq. (res-reach).
- The quick claim checks in `code/figure-reproduction/README.md` give expected values that the checkers print (observed again in `supplementary/paper-agent-test.md`, questions 3 and 4).
- The Fig. 5 code is the authors' figure code with the parts that are not in the paper removed (an unused sampler variant, an unused option of the bar model, and data rows the figure does not plot); the figure it draws is pixel-identical to the paper's.
- Licensing language in `AGENTS.md` and `README.md` matches `LICENSE`.

**Privacy and confidentiality**
- No e-mail addresses, credentials, tokens, private paths, internal URLs or IP addresses in any file (pattern scan of all text files). Names in the repository are the two authors, the authors cited in the bibliography, and the AI tools named in the paper's acknowledgments.
- No draft text, editorial notes or review correspondence: all LaTeX comments and the uncited bibliography entries of the working files were left out; docstrings of the Fig. 5 code that referred to internal working files were rewritten in the paper's terms.

**Reader-agent usability**
- `supplementary/paper-agent-test.md`: a fresh agent session, started in a snapshot of this repository, answered six reader questions from repository files only. It identified the ground truth, traced the $d>2\ell+\kappa$ condition and the $d=\infty$ case through Secs. IV B and V A, ran both claim checkers (17/17 and 8/8), and regenerated Figs. 1 and 5 pixel-identically.

**Paper update after the agent test (2026-11-29).** The authors corrected `paper/appendix_FA_short.tex`: the arch length ($L=4j+7$), $H_{\rm bar}$, "qubits in total", "The frame change $U$", "To summarize, we construct", $e^{-\beta H/2}$ for the MPO run, and "within its time cap" in the caption of Fig. 5(b). The staged paper was recompiled (15 pages, pixel-identical page by page to the authors' build); no code, data or documentation depends on these sentences.

## Issues needing changes

None open in the repository. Fixed after the agent test: the `n` field note in `data/README.md`, "its figures" in `AGENTS.md` and `README.md`, Fig. 5 in the README quick start, and the evidence-level line of the quick claim checks. Remarks on the paper's text were passed to the authors; the corrections they made are listed above, and the paper is staged as written.

## Manual verification needed

- The authors should read `AGENTS.md` and `README.md` and confirm that the summary and key results, including Key Result 6 on Appendix A, state the paper as they intend.
- Wall times in Fig. 5(d) and the QMC runs of Fig. 5(b) are measurements on one machine; the staged data are checked, the long runs were not repeated.
- Compilation and the figures were tested with TeX Live 2023 and Matplotlib 3.11.2 on Linux.

## Public-release blockers

- Author approval by both authors (Nadav Carmel, Netanel H. Lindner) of this candidate, recorded at release time.
- The public release itself (tag, GitHub Release, `APP_PUBLICATION.json` manifest) is not yet made; the repository is private.

## Sandbox-only deferrals

None.

## Summary

No APP compliance issues remain for this candidate. Checked structure, paths, commands, the reproduction of Figs. 1 and 5, data, environment, privacy, factual consistency of `AGENTS.md` and `README.md` with the paper including Appendix A, and reader-agent usability. Release requires the authors' approval and the public tagged release with its manifest.
