# Publication validation (stage: full)

APP process record (`validate-publication --stage full`, protocol 1.1.0), 2026-12-01 (revalidation of the authors' final text: Appendices B and C added, the MPO comparison removed from Appendix A and Fig. 5(d), and a Data availability statement citing this repository and the APP paper). Effective root: this repository. Not part of the paper's science.

## Passed

**Structure (PROTOCOL.md, repository layout)**
- Required root files present: `AGENTS.md`, `CLAUDE.md` (`@AGENTS.md`), `README.md`, `LICENSE`, `.gitignore`.
- `paper/` holds the canonical paper: `main.tex` (REVTeX 4.2), `appendix_FA_short.tex`, `appendix_list_decoder.tex`, `appendix_split.tex` (Appendices A–C, read by `\input`), `bibliography.bib`, `figs/` (5 PDFs), compiled `main.pdf`. `paper_format: "latex"` matches.
- `code/figure-reproduction/README.md` lists every figure and table of the paper (Figs. 1–5, Table I) with script, inputs, generated output, status and notes. Statuses are final: Figs. 1 and 5 `reproduced`; Figs. 2–4 and Table I `manual-only` (schematic or typeset; no data or computation).
- `data/README.md` describes `data/fig01_frontier.npz` array by array and the measured data of `data/family_FA/` file by file; `code/figure-reproduction/family_FA/README.md` states how each measured file was produced; no external data.
- `environment/README.md` gives the tested platform, the dependency file `environment/requirements.txt`, setup commands, the runner prefix `.venv/bin/python`, and the LaTeX requirements.
- No files outside their canonical folders; one copy of each artifact.
- `.gitignore` covers `.venv/`, `__pycache__/`, `code/figure-reproduction/generated/` and LaTeX build files (tested with `git status --ignored`). No hidden generated directories are staged.

**Commands (run from the repository root)**

| Command | Result |
|---|---|
| `python3 -m venv .venv && .venv/bin/pip install -r environment/requirements.txt` | passed (Python 3.13; NumPy 2.5.3, SciPy 1.18.1, Matplotlib 3.11.2) |
| `.venv/bin/python code/figure-reproduction/fig01_frontier.py` | passed, about 10–15 s; with Matplotlib 3.10.0 (which drew the paper figure) output pixel-identical to `paper/figs/frontier_wide_corr_optF.pdf` at 600 dpi; with the pinned 3.11.2 identical curves, text placement differs by a few pixels |
| `.venv/bin/python code/figure-reproduction/fig01_frontier.py --notex` | passed (fonts differ, as documented) |
| `.venv/bin/python code/figure-reproduction/fig01_check_data.py` | passed, 17/17 `[ok]`, 2 min 52 s |
| `.venv/bin/python code/figure-reproduction/fig05_family_FA.py` | passed, about 2 s; output pixel-identical to `paper/figs/fig_FA_short.pdf` at 600 dpi |
| `.venv/bin/python code/figure-reproduction/fig05_check_claims.py` | passed, 8/8 `[ok]`, about 50 s |
| `cd paper && latexmk -pdf main.tex` | passed, 17 pages, no undefined references (TeX Live 2023) |
| shell code blocks of `README.md` and `environment/README.md` | parse (`bash -n`) |

**Paper source**
- `paper/main.tex` and the three appendix files are the authors' manuscript of 2026-12-01 with every LaTeX comment removed (only line-end `%` characters after four `\caption{\label{...}` lines remain, with no text). `paper/bibliography.bib` holds the 54 cited entries. The compiled PDF is pixel-identical, page by page (17/17), to the PDF compiled from the authors' own files, and the bibliography output (`.bbl`) is identical.
- The Data availability statement cites this repository at its release URL, `https://github.com/nadavcarmeltechnion/classical_reach_pilot_HDQI/releases/tag/v1.0.0` (`carmel2026repo`), and the protocol paper (`lu2026agentic`). The URL resolves only after the public release of `v1.0.0`.

**Factual consistency (`AGENTS.md`, `README.md`, the folder READMEs against `paper/main.tex`)**
- Title, authors and affiliation match the paper. The citation block is identical in `AGENTS.md` and `README.md`.
- Each Key Result and the Paper Summary of `AGENTS.md` paraphrases the abstract, Secs. III–VI or Sec. VII; conditions on $d$ match Eqs. (res-Z)–(res-moments), (res-corr-code), Sec. V B, Sec. IV B, and Eq. (res-reach).
- The quick claim checks in `code/figure-reproduction/README.md` give expected values that the checkers print (observed again in `supplementary/paper-agent-test.md`, questions 3 and 4).
- The Fig. 5 code is the authors' figure code with the parts that are not in the paper removed (an unused sampler variant, an unused option of the bar model, the MPO sampler and its data, and data rows the figure does not plot).
- Licensing language in `AGENTS.md` and `README.md` matches `LICENSE`.

**Privacy and confidentiality**
- No e-mail addresses, credentials, tokens, private paths, internal URLs or IP addresses in any file (pattern scan of all text files). Names in the repository are the two authors, the authors cited in the bibliography, and the AI tools named in the paper's acknowledgments.
- No draft text, editorial notes or review correspondence: all LaTeX comments and the uncited bibliography entries of the working files were left out; docstrings of the Fig. 5 code that referred to internal working files were rewritten in the paper's terms.

**Reader-agent usability**
- `supplementary/paper-agent-test.md` (2026-12-01): a fresh agent session, started in a snapshot of this repository, answered seven reader questions from repository files only, including one on Appendices B and C. It identified the ground truth, traced the $d>2\ell+\kappa$ condition and the $d=\infty$ case through Secs. IV B and V A, ran both claim checkers (17/17 and 8/8), regenerated Fig. 1 pixel-identically, found the Fig. 5(d) label offset fixed after the test, and rebuilt the paper (17 pages, text identical to `paper/main.pdf`).

**Final text of 2026-12-02.** The authors' editorial revision of the abstract, introduction and Secs. III–V and Appendix B, with typographical fixes; staged paper 17 pages, pixel-identical 17/17 to the authors' build, 54 cited entries; no claim in `AGENTS.md` changed apart from "prepares a purification of". Approved for release `v1.0.0` by both authors on 2026-12-02.

**Revision of 2026-12-01, evening.** New title, abstract and introduction, editorial changes elsewhere, and Fig. 1(c) without the words "exact access" (redrawn by the authors with Matplotlib 3.10.0). `fig01_frontier.py` changed accordingly; claims in `AGENTS.md` unchanged apart from the title. Staged paper: 17 pages, pixel-identical 17/17, 54 cited entries.

**Revision of 2026-12-01.** Appendices B (`app:list-decoder`) and C (`app:split`) and the new paragraphs of Sec. V A (Eqs. (res-degree), (res-split), (res-reach-asym)) were added; the MPO comparison was removed from Appendix A and Fig. 5(d), and with it `family_FA/mpo.py`, `family_FA/mpo_tv.py` and `data/family_FA/bench3B.jsonl`, `bench3C.jsonl`, `mpo_tv.jsonl`. `fig05_check_claims.py` passes 8/8. `supplementary/paper-agent-test.md` records the test rerun on the final text.

## Issues needing changes

None open in the repository. Fixed after the agent test of 2026-12-01: the Fig. 5(d) label padding (`labelpad=-1`, now pixel-identical), the page count in `environment/README.md`, $\rho_{\mathcal P_\ell}$ and the qualifiers of Appendix C in `AGENTS.md`, the `n` field note in `data/README.md`, and where the run scripts' output must go in `family_FA/README.md`. Two remarks on the paper's text (the cost statement in the opening paragraph of Appendix A; $N$ used for the grid side and for the number of diagonal products) were passed to the authors; the paper is staged as written.

## Manual verification needed

- The authors should read `AGENTS.md` and `README.md` and confirm that the summary and key results, including Key Results 2 and 4 on Appendices B and C and Key Result 6 on Appendix A, state the paper as they intend.
- Wall times in Fig. 5(d) and the QMC runs of Fig. 5(b) are measurements on one machine; the staged data are checked, the long runs were not repeated.
- Compilation and the figures were tested with TeX Live 2023 and Matplotlib 3.11.2 on Linux.

## Public-release blockers

- Author approval by both authors (Nadav Carmel, Netanel H. Lindner) of this candidate, recorded at release time.
- The public release itself (tag `v1.0.0`, GitHub Release, `APP_PUBLICATION.json` manifest) is not yet made; the repository is private, so the release URL cited in the paper does not resolve yet.

## Sandbox-only deferrals

None.

## Summary

No APP compliance issues remain for this candidate. Checked structure, paths, commands, the reproduction of Figs. 1 and 5, data, environment, privacy, factual consistency of `AGENTS.md` and `README.md` with the paper including Appendices A–C, and reader-agent usability. Release requires the authors' approval and the public tagged release with its manifest.
