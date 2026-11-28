# Paper-agent smoke test

APP process record (`validate-publication --stage full`). Not part of the paper's science; the paper, code and data are the ground truth.

- Date: 2026-11-28.
- Method: a fresh agent session (Claude, general-purpose agent, no context from the authoring session) was given a snapshot of the staged repository as its working directory, told to read `AGENTS.md` first, to use only files inside the repository, to set up the environment as `environment/README.md` says, and to answer five reader questions with the files and commands it used.
- Snapshot: the staged tree without `.venv/`, `generated/`, and without `supplementary/` (written after the test). After the test, one sentence was changed in `environment/README.md` and one in `AGENTS.md` (network access is needed for `pip install`), following the agent's remark under question 5. No other file changed.
- Below: the agent's answers, unedited except that the absolute path of the snapshot is written as `<repo>` and one remark about the agent's own memory is removed.

## Assessment

| Requirement (APP validation criteria) | Result |
|---|---|
| Answers from staged files only, with paths that resolve inside the repository | passed |
| Identifies the ground truth | passed (Q1) |
| States the main contribution consistently with the paper | passed (Q1, Q2) |
| Primary-result check reports observed values, not only a plan | passed (Q3: ran `fig01_check_data.py`, 17/17 `[ok]`, ratio $0.485$ at $m=450$) |
| Runs a representative reproduction command | passed (Q4: `fig01_frontier.py`, output pixel-identical to `paper/figs/frontier_wide_corr_optF.pdf` at 600 dpi) |
| Reports manual-only items and requirements accurately | passed (Q4, Q5) |
| Problems found | `supplementary/` missing at test time (expected; this file and `validation-report.md`); network needed for `pip install` (wording fixed) |

---

# Reader questions answered by the paper's agent

Repository: `<repo>`, used as instructed by its `AGENTS.md`. Evidence labels used below: **paper claim**, **staged data** (`data/fig01_frontier.npz`), **locally reproduced** (I ran it), **inferred** (my own reasoning, not stated in the paper).

## 1. What in this repository is the ground truth, and what is the paper's main contribution?

**Ground truth.** `AGENTS.md` says the ground truth is the paper (`paper/`), the code (`code/`) and the data (`data/`). Where they disagree, `paper/main.tex` wins; `paper/main.pdf` is its compiled form. `AGENTS.md` also says `supplementary/` holds only the APP validation records and is not part of the science, but **that directory does not exist in this repository**.

**Main contribution (paper claim).**
- **Duality, Sec. III.** On HDQI's $m$-qubit pilot register, any Pauli Hamiltonian satisfies $HV=V\hat H$ with $\hat H=\sum_i c_iX_iZ^{T_i}$ (Eqs. (gen-lift), (gen-Hhat)). The pilot state is $\mathcal P_\ell(\hat H)\lvert\vec 0\rangle$ (Eq. (gen-pilot)).
  - The paper itself says (intro and "Note added") that three other works found the same duality independently.
- **Classical algorithms built on the duality.** If the pilot state has a classical description such as an MPS, the duality gives classical algorithms. The paper compares their conditions on the code distance $d$ with HDQI's $d>2\ell$ (Table I, Fig. 1).
- **Rows marked "New in this work" in Table I:**
  - Pauli observables of unknown decomposition, and reduced density matrices, under $d>4\ell$ with a classical decoder.
  - Short-time standard and Wightman thermal correlators under $d>2\ell_\beta+2\ell_t+\kappa_Q+\kappa_R$ (Eq. (res-corr-code)).
  - A bit-string sampler under $d>2\ell+w_X$ at cost $O(nN)$ per sample (Sec. V B).
- **The "block class", Sec. VI.** A class of Hamiltonians whose pilot state is an MPS of bond dimension $\ell+1$. It contains the small-component and predecessor-uniform classes.
- **Conclusion, Sec. VII.** HDQI goes beyond this classical computation only in three cases:
  - pilot states with no classical description;
  - code distances $2\ell<d\le4\ell$ (or $2\ell<d\le2\ell+\kappa$ for known products);
  - eigenstates, long-time correlators, and sampling when many products of terms are diagonal.
- The paper explicitly makes **no hardness claim** in either direction.

Files/commands used: `AGENTS.md`, `README.md`, `paper/main.tex` (abstract, Secs. I, III, VI, VII, Table I at lines 105–146), `ls -d supplementary` (exit 2: no such directory).

## 2. Under what condition on the code distance d does the classical algorithm return the expectation value of a Pauli string that is a known product of κ Hamiltonian terms, and where in the paper is this derived?

**The condition (paper claim):** $\mathrm C(\ell,\ell+\kappa)$, i.e. $d>2\ell+\kappa$.
- With **exact access (Condition 1)**, $\langle Q\rangle_{\mathcal P_\ell}=\zeta\langle\omega\rvert X^{\vec\delta_0}Z^S\lvert\omega\rangle$ holds exactly, with one call to (O2) and no decoder (Eq. (res-Q)).
- With **approximate access (Condition 2)**, the value moves by at most $2\eta$ (Eq. (res-stability)).
- For the energy ($\kappa=1$) the condition is $d>2\ell+1$. The paper notes this is the condition of HDQI's semicircle theorem in the cited Schmidhuber et al. work.
- This result sits above the "New in this work" line of Table I. The paper credits it to Shang et al. (cited in the intro) and re-derives it.

**Where it is derived:**
1. **Sec. II, after Assumption 2a:** the "splitting argument" shows that no two weight-$\le\ell$ labels collide iff $d>2\ell$.
2. **Sec. IV B (`sec:hyp-code`):** this argument is generalised to Condition $\mathrm C(\ell_1,\ell_2)$.
   - $\mathrm C(\ell_1,\ell_2)$ holds iff $V$ preserves inner products between weight-$\ell_1$ and weight-$\ell_2$ vectors (Eq. (hyp-iso)).
   - It holds iff $d>\ell_1+\ell_2$ (Eq. (hyp-distance)).
   - The next paragraph applies this to a known product of $\kappa$ terms, which acts as $X^{\vec\delta_0}Z^S$ with $|\vec\delta_0|=\kappa$.
3. **Sec. V A:**
   - Eq. (res-QPR) lifts $Q\,\mathcal P_\ell(H)\,R=\zeta VX^{\vec\delta_0}Z^S\mathcal P_\ell(\hat H)\lvert\vec 0\rangle$, a vector of weight at most $\ell+\kappa$.
   - Eq. (res-hyp-iso) then gives Eq. (res-pullback), and the pair $(I,Q)$ gives Eq. (res-Q).
4. **Table I:** the row "Pauli $Q$, product of $\kappa$ terms" reads $d>2\ell+\kappa$ (one call to (O2)) for exact access, and $+2\eta$ for approximate access.

**Contrast with an unknown product.** If the product is not known, the label must first be decoded (Condition 3, a classical weight-$2\ell$ decoder), and the condition becomes $\mathrm C(2\ell,2\ell)$, i.e. $d>4\ell$.

Files/commands used: `paper/main.tex` lines 249–255 (Assumption 2a and splitting argument), 503–571 (Sec. IV B, Eqs. (hyp-iso), (hyp-distance), Condition 3), 584–638 (Sec. V A, Eqs. (res-QPR), (res-pullback), (res-Z)–(res-moments)), 133 and 136 (Table I rows), 99 (intro attribution).

## 3. Without a known decomposition the classical algorithm reaches only about half of HDQI's inverse temperature. How can I check this, and what numbers do you observe?

**Where the paper says it (paper claim).**
- Eq. (res-reach), Sec. V A: a condition $\mathrm C(\ell,\ell+c)$ admits every $\beta$ with $2.24\,\beta K+1.3\ln(12/\varepsilon)\le d-2-c$. So any fixed surplus $c$ reaches $\beta\approx d/(2.24K)$, which is HDQI's reach. The text then says $\mathrm C(2\ell,2\ell)$ "reaches half of it".
- The same claim appears in the Fig. 1 caption and in Sec. VII ("Code Distance").
- Eq. (res-reach) rests on the degree bound $\ell\ge1.12\beta K+0.648\ln(12/\varepsilon)$, which the paper **quotes** from Schmidhuber et al.

**My algebra check (inferred).**
- Take $\ell<1.12\beta K+0.648L+1$ with $L=\ln(12/\varepsilon)$. Then $X+2\le d-c$ with $X=2.24\beta K+1.296L$ is enough for $2\ell+c\le d-1$, so Eq. (res-reach) is a valid sufficient condition.
- The same steps for $d>4\ell$ give $4.48\,\beta K+2.592L\le d-4$. That is $\beta\approx d/(4.48K)$ at large $d$, exactly half.

**How to check it numerically.** Run `.venv/bin/python code/figure-reproduction/fig01_check_data.py` (quick claim check 2 in `code/figure-reproduction/README.md`).
- The script recomputes every array of `data/fig01_frontier.npz` from the Fig. 1 caption's definitions. These use the exact least Chebyshev degree at relative error $\delta=10^{-4}$, not the quoted bound.
- It also checks $K=\lVert H\rVert$ of the panel (c) ring by exact diagonalization.

**Locally reproduced.** Exit 0, all 17 lines `[ok]`, 164 s. At $m=450$, $d=300$, $K=335.410$, the largest $\beta$ for each condition is:

| Condition | Largest $\beta$ |
|---|---|
| $d>2\ell$ (HDQI) | 0.3898 |
| $d>2\ell+4$ | 0.3844 |
| $d>2\ell+32$ | 0.3469 |
| $d>2\ell+48$ | 0.3255 |
| $d>2\ell+64$ | 0.3041 |
| $d>4\ell$ | 0.1890 |

The ratio $4\ell/2\ell$ is **0.485**, and $d/(2.24K)=0.3993$. The script also confirms $K/r=2.2360679775$ is the same for every $m$, and that the implied $K$ matches exact diagonalization for $r=2..8$ (max relative difference $2.8\times10^{-15}$). All of these match the README's expected values exactly.

**Newly checked (read-only, from the staged npz).** The ratio $\beta(d>4\ell)/\beta(d>2\ell)$ on the ring is:

| $d$ | Ratio |
|---|---|
| 30 | 0.368 |
| 60 | 0.415 |
| 120 | 0.460 |
| 210 | 0.483 |
| 300 | 0.485 |

From `table_betaK_max`, which does not depend on $K$, the ratio is 0.463, 0.482 and 0.492 at $d=101$, 201 and 441. So "half" holds asymptotically, approached from below.
- My reading (inferred): the shortfall at finite $d$ comes from the $\ln(1/\delta)$ offset in the degree.
- Even the $d>2\ell$ reach is 2.4% below $d/(2.24K)$ at $d=300$, which fits the paper's "$\approx$".

Files/commands used: `paper/main.tex` lines 660–675 (Eq. (res-reach)), 150–173 (Fig. 1 caption), 955 (Sec. VII); `code/figure-reproduction/README.md` (quick claim check 2); `code/figure-reproduction/reach.py`; `code/figure-reproduction/fig01_check_data.py`; `data/fig01_frontier.npz`; `.venv/bin/python code/figure-reproduction/fig01_check_data.py`; a read-only inline `.venv/bin/python -c "...np.load('data/fig01_frontier.npz')..."` computing the ratios above.

## 4. How do I reproduce Fig. 1, and what is the status of Figs. 2–4 and Table I?

**Fig. 1: `reproduced`, and locally reproduced.**
- Command, from the repository root after setup: `.venv/bin/python code/figure-reproduction/fig01_frontier.py`. Add `--notex` to run without LaTeX; only the fonts change.
- Panels (a)–(c) are read from `data/fig01_frontier.npz`. Panel (d) is computed by the script from `table_betaK_max` and `reach.l_t`.
- My run: exit 0 in 9.8 s. It printed `wrote <repo>/code/figure-reproduction/generated/fig01_frontier.pdf`.
- It wrote `code/figure-reproduction/generated/fig01_frontier.pdf` (131,638 bytes, 480.24×161.76 pt) and `fig01_frontier.png` (260,558 bytes). The PNG is written but not mentioned on stdout.
- I rasterized the generated PDF and the paper's `paper/figs/frontier_wide_corr_optF.pdf` at 600 dpi with `pdftoppm -r 600 -singlefile`. Both give byte-identical 4002×1348 PPM images (SHA-256 `c867e27a…807d3e`), which confirms the README's "pixel-identical at 600 dpi" with TeX Live 2023.
- Visually, the PNG shows the four panels: (a) least $d$ vs $\beta K$; (b) least $d$ vs $\delta$; (c) reach vs $m$ on the ring; (d) correlators.

**Figs. 2, 3, 4 and Table I: all `manual-only`.**
- Figs. 2, 3 and 4 are schematic diagrams with no data or script. The artifacts are `paper/figs/generator_ladder.pdf`, `string_regimes.pdf` and `fig4_blocks.pdf`.
- Table I is typeset directly in `paper/main.tex` (lines 105–146). Per the README and the caption, each classical cell is derived in Sec. V, using the conditions of Sec. IV.

Files/commands used: `code/figure-reproduction/README.md` (map), `code/figure-reproduction/fig01_frontier.py`, `data/README.md`, `.venv/bin/python code/figure-reproduction/fig01_frontier.py`, `pdfinfo` and `pdftoppm -r 600 -singlefile <pdf> | sha256sum` on both PDFs, viewing `generated/fig01_frontier.png`.

## 5. What does reproducing the results require, and is anything blocked or manual?

**Software (per `environment/README.md`).**
- Python 3 (tested 3.13; here 3.13.18) in a `.venv` inside the repository.
- Pinned packages: `numpy==2.5.3`, `scipy==1.18.1`, `matplotlib==3.11.2` (installed exactly these).
- LaTeX is optional for the figure: it is used for TeX text when `latex` is found, and needs `latex`, `dvipng`, `cm-super`, `amsmath`/`amssymb`. LaTeX is required to compile the paper (REVTeX 4.2 and `soul`; `cd paper && latexmk -pdf main.tex`).
- This machine has TeX Live 2023 with `revtex4-2.cls`, `soul.sty` and `cm-super` present.

**Hardware.** No GPU, licensed software or network is needed to run the scripts. This machine had 2 cores and 7 GB RAM, and that was enough.
- Inferred caveat: `pip install` itself needs a package index or a cache. Mine finished in 5.7 s through whatever source the machine provides.

**Runtime (locally reproduced):**

| Step | Time | README says |
|---|---|---|
| venv + pip install | 5.7 s | — |
| `fig01_frontier.py` | 9.8 s | ~10 s |
| `fig01_check_data.py` | 164 s | 2–3 min |

**Blocked or manual.**
- Nothing in the figure pipeline is blocked.
- Figs. 2–4 and Table I are manual-only by design.
- I did **not** compile the paper, because `latexmk` writes build files into `paper/`, which my constraints forbid. The README's compile claim ("13 pages, TeX Live 2023") is therefore unverified by me, although the required class and style files are installed.
- I did not run the `--notex` variant.
- The `supplementary/` validation records that `AGENTS.md` refers to are missing.

Files/commands used: `environment/README.md`, `environment/requirements.txt`, `README.md`, `code/figure-reproduction/README.md`, `python3 -m venv .venv && .venv/bin/pip install -r environment/requirements.txt`, `latex --version`, `kpsewhich revtex4-2.cls soul.sty type1ec.sty`, `nproc`, `free -g`.

## Session facts

**Working directory:** `<repo>`. Every command `cd`'d there explicitly.

**Commands run (exit code, approximate runtime):**

| # | Command | Exit | Time |
|---|---|---|---|
| 1 | `cat AGENTS.md; find . -type f` | 0 | <1 s |
| 2 | `cat CLAUDE.md README.md environment/README.md environment/requirements.txt code/figure-reproduction/README.md data/README.md .gitignore` | 0 | <1 s |
| 3 | `python3 --version; which latex dvipng latexmk pdflatex; python3 -m venv .venv && .venv/bin/pip install -r environment/requirements.txt` | 0 | 5.7 s |
| 4 | `.venv/bin/python code/figure-reproduction/fig01_check_data.py` (17/17 `[ok]`) | 0 | 163.7 s |
| 5 | `grep -n` for sections/labels in `paper/main.tex`, then reading all of it | 0 | <1 s |
| 6 | `cat` of `reach.py`, `fig01_check_data.py`, head of `fig01_frontier.py` | 0 | <1 s |
| 7 | `.venv/bin/python code/figure-reproduction/fig01_frontier.py` | 0 | 9.8 s |
| 8 | `pdftoppm -r 600 -singlefile -png <pdf> - \| sha256sum` on both PDFs | 0, but empty output | ~2 s |
| 9 | `pdftoppm -r 600 -singlefile <pdf> \| sha256sum` on both PDFs (identical hashes) | 0 | ~5 s |
| 10 | Inline `.venv/bin/python -c` reading the npz to compute reach ratios | 0 | ~1 s |
| 11 | `nproc; free -g; latex --version; kpsewhich ...; version print; rm -rf code/figure-reproduction/__pycache__; ls -d supplementary` | 2 (only from the final `ls` of the missing directory) | <1 s |

**Problems and deviations:**
- **Missing directory:** `supplementary/`, referenced in `AGENTS.md`, does not exist.
- **Side effect in the repository:** running the scripts created `code/figure-reproduction/__pycache__/` (gitignored, from `import reach`). This is outside the allowed `.venv/` and `generated/`, so I deleted it at the end. The repository now has only `.venv/` and `code/figure-reproduction/generated/` added.
- **Path-rule deviation:** in command 3 I sent the pip output to a log file outside the repository and read its tail. It held only pip's install log.
- **Failed command (my error, not the repository's):** `pdftoppm -png` to stdout (`-`) produced empty output, the hash of the empty string. Writing raw PPM to stdout worked.
- **Not done:** paper compilation (it would write into `paper/`) and the `--notex` run.
- **Wording note:** the "half" claim is approximate at the plotted sizes (0.485 at $d=300$). `AGENTS.md` Key Result 4 says "half"; the Fig. 1 README says "close to the half".
