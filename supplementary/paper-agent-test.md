# Paper-agent smoke test

APP process record (`validate-publication --stage full`). Not part of the paper's science; the paper, code and data are the ground truth.

- Date: 2026-12-01 (third test, on the authors' final text with Appendices B and C and the Data availability statement; it replaces the tests of 2026-11-28 and 2026-11-29).
- Method: a fresh agent session (Claude, general-purpose agent, no context from the authoring session) was given a snapshot of the staged repository as its working directory. It was told to read `AGENTS.md` first, to use only files inside the repository, to set up the environment as `environment/README.md` says, not to run the long measurement scripts, and to answer seven reader questions with the files and commands it used.
- Snapshot: the staged tree without `.venv/`, `generated/` and `supplementary/`. The test record and the validation report are written after the test, which is why the agent found no `supplementary/` (its fact 1).
- After the test:
  - Fig. 5 (facts 4 and 5 of question 5): the agent ran `fig05_family_FA.py` before a fix that set the panel-(d) label padding to the paper figure's value (`labelpad=-1`). The figure is now pixel-identical to `paper/figs/fig_FA_short.pdf` at 600 dpi, and the figure map says so.
  - Fixed in the documentation: the page count in `environment/README.md` (fact 2); the state $\rho_{\mathcal P_\ell}$ in `AGENTS.md` now written as in Eq. (hdqi-rho) (fact 8); Key Result 4 now states the qualifiers of Appendix C (fact 7); the `n` field note in `data/README.md` (fact 9); where the run scripts write and where the data must go, in `family_FA/README.md` (fact 10).
  - Facts 5 and 6 concern the paper's text and were passed to the authors; the paper is reproduced here as the authors wrote it.
- Below: the agent's report, unedited except that the absolute path of the snapshot is written as `<repo>`.

## Assessment

| Requirement (APP validation criteria) | Result |
|---|---|
| Answers from staged files only, with paths that resolve inside the repository | passed |
| Identifies the ground truth | passed (Q1) |
| States the main contribution consistently with the paper | passed (Q1, Q2, Q4, Q7) |
| Primary-result checks report observed values | passed (Q3: `fig01_check_data.py` 17/17, ratio $0.485$; Q4: `fig05_check_claims.py` 8/8) |
| Runs representative reproduction commands | passed (Q5: Fig. 1 pixel-identical; Fig. 5 identical except the panel-(d) label, fixed after the test) |
| Reports manual-only items, measurements and requirements accurately | passed (Q5, Q6) |
| Explains the new appendices with their equations | passed (Q7) |

---

# Reader report: "The Classical Reach of the Pilot-State of Hamiltonian Decoded Quantum Interferometry"

## Setup
- Read `<repo>/AGENTS.md`, `README.md`, `environment/README.md`, `code/figure-reproduction/README.md`, `code/figure-reproduction/family_FA/README.md`, `data/README.md`, all of `paper/main.tex` that the questions touch, and all three appendices.
- `python3 -m venv .venv && .venv/bin/pip install -r environment/requirements.txt` worked with Python 3.13.18. Installed versions are numpy 2.5.3, scipy 1.18.1 and matplotlib 3.11.2, matching the pins.
- Tools already present, nothing installed: `latex`, `dvipng`, `latexmk`, `pdftoppm`.
- I did not run any of `family_FA/*.sh` or `bench2.py`.

---

## 1. Ground truth and main contribution

**Ground truth.** `AGENTS.md` names three sources: the paper (`paper/main.tex` plus the three appendices it pulls in with `\input`: `appendix_FA_short.tex`, `appendix_list_decoder.tex`, `appendix_split.tex`), the code (`code/`) and the data (`data/fig01_frontier.npz`, `data/family_FA/*.jsonl`). If they disagree, `paper/main.tex` wins. `supplementary/` is described as validation records only, but it does not exist (Session fact 1). [paper claim / AGENTS.md]

**Main contribution** (Sec. I, Sec. III, Sec. VII):
- **Duality.** For every Pauli Hamiltonian, $P_{\vec\delta}V=VX^{\vec\delta}Z^{T(\vec\delta)}$ (Eq. (gen-lift)) and $HV=V\hat H$ with $\hat H=\sum_i c_iX_iZ^{T_i}$ (Eq. (gen-Hhat)). The pilot state is $\mathcal P_\ell(\hat H)\lvert\vec0\rangle$ (Eq. (gen-pilot)). The paper notes that this duality was found independently by Refs. shang2026homomorphic, hastings2026complexity and ShangWangStilckFranca2026 (Sec. I, "Note added").
- **Classical algorithms.** If the pilot state has a classical description (Condition 1 exact, Condition 2 approximate, Sec. IV A), the classical algorithm obtains:
  - the partition function under $d>2\ell$;
  - expectations of known $\kappa$-term products under $d>2\ell+\kappa$;
  - Paulis of unknown decomposition and reduced density matrices under $d>4\ell$, using a classical decoder;
  - thermal correlators under $d>2\ell_\beta+2\ell_t+\kappa_Q+\kappa_R$;
  - bit-string samples under $d>2\ell+w_X$ at cost $O(nN)$ (Secs. V A–B, Table I).
- **Block class.** A new class of Hamiltonians whose pilot states are matrix product states of bond dimension $\ell+1$ (Sec. VI).
- **Where HDQI stays ahead.** The paper lists:
  - pilot states with no classical description;
  - $2\ell<d\le 4\ell$ with an ordinary decoder;
  - eigenstates, long-time correlators at finite $d$, and sampling when $N$ is large.
- **No hardness claim.** The paper makes none in either direction (Sec. VII, last sentence). [paper claim]

---

## 2. Expectation of a known product of $\kappa$ terms

**Condition.** $\mathrm C(\ell,\ell+\kappa)$, that is, $d>2\ell+\kappa$. [paper claim]

**Where it is derived:**
- **Sec. V A, Eq. (res-QPR):** $Q\,\mathcal P_\ell(H)\,R=\zeta VX^{\vec\delta_0}Z^S\mathcal P_\ell(\hat H)\lvert\vec0\rangle$. The right-hand side is $V$ applied to a vector of label weight at most $\ell+\kappa$, where $\kappa=|\vec\delta_0|$.
- **Sec. IV B:** Eq. (hyp-iso) states that $V$ preserves inner products between weight-$\ell_1$ and weight-$\ell_2$ vectors if and only if $\mathrm C(\ell_1,\ell_2)$ holds. Eq. (hyp-distance) states that this is equivalent to $d>\ell_1+\ell_2$. The text after Eq. (hyp-distance) applies this to "a Pauli string that is a known product of $\kappa$ terms".
- **Result:** Eq. (res-pullback) and Eq. (res-Q), $\langle Q\rangle_{\mathcal P_\ell}=\zeta\langle\omega\rvert X^{\vec\delta_0}Z^S\lvert\omega\rangle$ under $\mathrm C(\ell,\ell+\kappa)$.

**Cost and error:**
- One call to (O2), no decoder.
- Under approximate access (Condition 2) it moves by at most $2\eta$ (Eq. (res-stability)).
- The energy is the case $\kappa=1$, $d>2\ell+1$. Energy moments $\langle H^k\rangle$ need $d>2\ell+k$ (Eq. (res-moments)).
- If no decomposition is known, the decoder of Condition 4 supplies it, and the requirement becomes $\mathrm C(2\ell,2\ell)$, i.e. $d>4\ell$.

**When $d=\infty$** (Sec. IV B, paragraph after Eq. (hyp-distance)):
- The vectors $\mathrm{Symp}(P_i)$ are linearly independent over $\mathbb F_2$, so $m\le 2n$.
- $\mathrm C(\ell_1,\ell_2)$ holds for all $\ell_1,\ell_2$, and $V$ is an isometry on all of $\mathcal G$.
- $f(H)=Vf(\hat H)\lvert\vec0\rangle$ for every function $f$, so the identities hold with no truncation, e.g. for $e^{-\beta H/2}$ at every $\beta$ and $e^{-iHt}$ at every $t$.
- The decoder becomes Gaussian elimination on $B^{\mathsf T}$.
- The only remaining requirement is Condition 1 (classical access) for $f(\hat H)\lvert\vec0\rangle$. This is also why correlators reach all times when $d=\infty$ (Table I; Fig. 1(d), hatched band). [paper claim]

---

## 3. The "half the inverse temperature" check (Fig. 1(c), Eq. (res-reach))

**Paper claim.** Eq. (res-reach): a condition $\mathrm C(\ell,\ell+c)$ admits every $\beta$ with $2.24\beta K+1.3\ln(12/\varepsilon)\le d-2-c$. At large $d$ this gives $\beta\approx d/(2.24K)$, as HDQI does, while $\mathrm C(2\ell,2\ell)$ "reaches half of it" (Sec. V A, Sec. VII, Fig. 1 caption).

**Command:** `.venv/bin/python code/figure-reproduction/fig01_check_data.py`. Wall time 2 min 51 s, exit code 0, 17/17 `[ok]`. [locally reproduced]

Values printed for the ring at $m=450$, $d=300$, $K=\lVert H\rVert=335.410$, $\delta=10^{-4}$:

| condition | largest $\beta$ |
|---|---|
| $d>2\ell$ (HDQI / partition function) | 0.3898 |
| $d>2\ell+4$ | 0.3844 |
| $d>2\ell+32$ | 0.3469 |
| $d>2\ell+48$ | 0.3255 |
| $d>2\ell+64$ | 0.3041 |
| $d>4\ell$ (unknown decomposition) | 0.1890 |
| ratio $4\ell/2\ell$ | 0.485 |
| $d/(2.24K)$ | 0.3993 |

**Other lines of the check:**
- `table_betaK_max` matches its recomputation to a relative difference of $1.7\times10^{-14}$.
- The $K$ implied by the data equals $\lVert H\rVert$ from exact diagonalization for $r=2\ldots8$ (difference $1.2\times10^{-15}$), and $K/r=2.2360679775=\sqrt5$.
- Fig. 1(d) values:

| $d$ | HDQI largest $\beta K/d$ (all $t$) | correlator largest $\beta K/d$ at $t=0$ | largest $tK/d$ reached |
|---|---|---|---|
| 50 | 0.3691 | 0.3512 | 0.280 |
| 100 | 0.4093 | 0.4003 | 0.357 |
| 200 | 0.4293 | 0.4248 | 0.409 |
| 400 | 0.4389 | 0.4367 | 0.443 |

All of these match the quick-check values in `code/figure-reproduction/README.md`.

**Newly checked:**
- From `table_betaK_max`, entry $L=149$ gives $\beta K=130.727$, so $\beta=0.3898$; entry $L=74$ gives $\beta K=63.397$, so $\beta=0.1890$. These are the $d>2\ell$ and $d>4\ell$ caps at $d=300$.
- Eq. (res-reach) with $\varepsilon=6\delta$ gives the sufficient bound $\beta\le0.3795$. That is consistent with, and conservative relative to, the exact-degree value 0.3898.
- I re-derived the constant $d-2-c$ by hand from $\ell=\lceil 1.12\beta K+0.648\ln(12/\varepsilon)\rceil$ together with integrality of $2\ell$ and $d$. It is correct.

**Conclusion:** "half" means a ratio of 0.485 at $d=300$, approaching 1/2 as $d$ grows. This is the symmetric split with exact access (the ring's pilot state is an exact MPS).

---

## 4. Appendix A, the family $F(A)$

**What it shows** (`appendix_FA_short.tex`, `app:FA`, Eqs. (FA-bridge), (FA-arch), (FA-bar), (FA-sign); Fig. 5):
- **Construction.** A local Hamiltonian on a $3(A+2)\times3(A+2)$ grid, $n=9(A+2)^2$, with three kinds of term:
  - arches and bridges, which commute with every other term;
  - $n_b=h\lfloor h/5\rfloor$ five-term bars, $h=A+2$, which form anticommutation components;
  - $m=4(2A^2+6A+2)+5n_b$ terms in total.
- **Hidden frame.** It is hidden under a CZ-layer Clifford $U$. $U$ preserves the anticommutation graph, $\mathcal C_X$, $N$ and $d$.
- **Diagonal products.** Only the bridges give diagonal products ($Z_bZ_{b'}$ per block), so $N=2^4=16$ and $w_X=8$. None is $\propto I$, so $d=\infty$.
- **Sampler.** The sampler of Sec. V B prepares the exact $e^{-\beta\hat H/2}\lvert\vec0\rangle$ and draws exact Gibbs bit strings at a cost polynomial in $n$ and independent of $\beta$.
- **QMC.** World-line QMC in the same frames has $\langle s\rangle=e^{-n_b\gamma(\beta)}$ with $n_b=\Theta(n)$, so it needs $e^{2n_b\gamma}$ configurations.
- **No hardness claim for other samplers.** [paper claim]

**Command:** `.venv/bin/python code/figure-reproduction/fig05_check_claims.py`. 50 s, exit code 0, 8/8 `[ok]`. [locally reproduced]
- Structure, $A=3$, in both the $H$ and $UHU^\dagger$ frames: $n=225$, $m=177$, $n_b=5$, $N=16$, $w_X=8$, $d=\infty$.
- Structure, $A=4$, in both frames: $n=324$, $m=262$, $n_b=6$, $N=16$, $w_X=8$, $d=\infty$.
- Eq. (FA-sign): $-\ln\langle s\rangle$ of one bar from exact diagonalization equals $\gamma$, with $\gamma(0.3)=0.004857$, $\gamma(1.0)=0.2911$, $\gamma(1.6)=0.9249$.
- One block ($A=1$, 12 qubits) has $\langle s\rangle=1$ in both frames. Two bars give $e^{-2\gamma}$ in both frames.
- Panel (b): the 27 measured QMC signs agree with $e^{-n_b\gamma(\beta)}$ within 3 error bars. Max $|z|=2.51$, rms $z=0.91$. These are **measured data**. [staged data, checked]
- Panel (d): the exact pilot sampler matches the exact $p(x)$ on every stored run. Max $|\Delta\ln p|=2.7\times10^{-12}$.

**Newly checked by hand:**
- $m$: $4(18+18+2)+25=177$ and $4(32+24+2)+30=262$.
- $n_b$: $5\cdot1=5$ and $6\cdot1=6$.
- Predicted sign at $A=4$, $\beta J=1.6$: $e^{-6\cdot0.9249}\approx3.9\times10^{-3}$.

**Staged wall times** (`rerun_e.jsonl`, **measurements**, machine-dependent):
- The exact sampler takes 0.10 s at $n=225$ and about 57 s at $n=11025$.
- Times are the same at $\beta J=0.3$ and $1.0$.
- QMC at $\beta J=0.3$ takes 22.7 s at $n=225$ and 414 s at $n=900$; at $n=2025$ it hit the 1000 s cap.

---

## 5. Reproducing Fig. 1 and Fig. 5; status of the other figures

**Commands** (from `<repo>`):
- `.venv/bin/python code/figure-reproduction/fig01_frontier.py`: 10.2 s, exit 0. Printed `wrote <repo>/code/figure-reproduction/generated/fig01_frontier.pdf` and also wrote `fig01_frontier.png`. It used TeX text because `latex` is installed.
- `.venv/bin/python code/figure-reproduction/fig05_family_FA.py`: 1.0 s, exit 0. Printed `wrote <repo>/code/figure-reproduction/generated/fig05_family_FA.pdf` and also wrote `.png`.

**Pixel comparison** at 600 dpi (`pdftoppm -r 600`), each against `paper/figs/`: [newly checked]
- **Fig. 1** against `frontier_wide_corr_optF.pdf`: both 1348×4002, **0 differing pixels**, i.e. pixel-identical.
- **Fig. 5** against `fig_FA_short.pdf`: both 1380×4200, 14,682 differing pixels.
  - All differences lie in the box $x=3069$–$3178$, $y=370$–$833$, which is exactly the panel-(d) y-label "wall time (s)".
  - In the generated figure the label sits about 42 px (about 5 pt) farther left than in the paper figure, and abuts the right spine of panel (c).
  - Everything else is identical. The README predicts this difference ("about 4 pt"; Session fact 4).

**Status of the remaining figures and table** (`code/figure-reproduction/README.md`): Fig. 2 (`generator_ladder.pdf`), Fig. 3 (`string_regimes.pdf`), Fig. 4 (`fig4_blocks.pdf`) and Table I are `manual-only`, i.e. schematic or typeset. No script or data produces them.

**Measured versus computed parts of Fig. 5:**
- (a) the lattice and (c) $\gamma(\beta)$ from exact diagonalization are computed by the script.
- (b) QMC signs and (d) wall times are **measurements**, read from `data/family_FA/*.jsonl`.

---

## 6. Requirements, runtime, blocked or manual steps

**Software.** Python 3.13 (tested), with numpy 2.5.3, scipy 1.18.1, matplotlib 3.11.2.
- LaTeX is optional for figure fonts (`--notex` fallback). It is required to compile the paper: REVTeX 4.2, `soul`, `latexmk`.
- The measurement scripts also need `bash`, `timeout` and `taskset` (Linux).
- No GPU, no licensed software. Network is needed only for `pip install`.

**Runtimes observed (local):**
- pip install: about a minute.
- Fig. 1: 10 s. Fig. 5: 1 s.
- `fig01_check_data.py`: 2 min 51 s (README: 2–3 min).
- `fig05_check_claims.py`: 50 s (README: about 1 min).

**Paper build.** `latexmk -pdf main.tex`, run in a temporary copy of `paper/`, succeeded: 3 pdflatex passes and 2 bibtex passes. It produced **17 pages** with no undefined references, and its text is identical (`pdftotext` diff empty) to the staged `paper/main.pdf`, which also has 17 pages. Two "A float is stuck" warnings appear (main.tex line 897).

**Blocked or manual:**
- Re-measuring Fig. 5(b, d) requires the long scripts. These were not run, by instruction. Per `family_FA/README.md` they are 1700–3600 s caps per QMC point, run on a 2-core machine.
- Wall times are machine-dependent, so a rerun would give comparable, not identical, numbers.
- Figs. 2–4 and Table I are manual-only.
- Nothing else was blocked.

---

## 7. Appendix B (list decoder) and the unequal thermal split

**List decoder** (Appendix B, `app:list-decoder`): [paper claim]
- **Setup.** For $d\le4\ell$ several labels can explain $QR$. The set of explanations is $E=\{\vec e: |\vec e|\le2\ell,\ QR=\zeta_{\vec e}P_{\vec e}\}$ (Eq. (list-E)).
- **Formula.** Each contributing pair $(\vec y_1,\vec y_2)$ belongs to exactly one $\vec e=\vec y_1+\vec y_2\in E$. This gives Eq. (list-sum):
$$\frac{\mathrm{Tr}[\mathcal P_\ell(H)^\dagger Q\mathcal P_\ell(H)R]}{2^n\mathcal N^2}=\sum_{\vec e\in E}\zeta_{\vec e}\langle\omega\rvert X^{\vec e}Z^{S_{\vec e}}\lvert\omega\rangle$$
  This holds for every $H$.
- **Reduction.** Under $\mathrm C(2\ell,2\ell)$, $|E|\le1$ and the formula reduces to Eq. (res-pullback).
- **Requirements for efficiency:**
  - a list decoder that returns all of $E$ in time polynomial in $n$;
  - one call to (O2) per label, with error at most $2\eta|E|$ under Condition 2;
  - $|E|$ polynomial in $m$.
- **Open points.** The paper gives no list decoder and does not quantify $|E|$. Sec. VII leaves both the cost and the identification of Hamiltonians where it is polynomial to future work.
- **HDQI comparison.** HDQI evaluates the same sum in one measurement of $Q\otimes R^{\mathsf T}$, without listing $E$.

**Unequal split** (Sec. V A, Eqs. (res-split), (res-reach-asym); Appendix C, Eqs. (split-bound), (split-var)): [paper claim]

*Gain:*
- By cyclicity of the trace, $\mathrm{Tr}(e^{-\beta H}Q)=\mathrm{Tr}(e^{-\beta_LH}Qe^{-\beta_RH})$.
- Eq. (res-split) gives the ratio $\zeta\langle\omega_L\rvert X^{\vec\delta_0}Z^S\lvert\omega_R\rangle/\langle\omega_L\vert\omega_R\rangle$ under $\mathrm C(\ell_L,\ell_R+\kappa)$.
- At $\beta_L=0$ a single pilot state for $e^{-\beta x}$ suffices. The expectation becomes a ratio of two amplitudes, $\pm\zeta\,\omega_{\vec\delta_0}/\omega_{\vec0}$, under $d>\ell'+\kappa$.
- The reach is then $2.24\beta K+0.65\ln(12/\varepsilon)\le d-1-c$ (Eq. (res-reach-asym)), compared with $1.3\ln$ and $d-2-c$ for the symmetric split. The accuracy term is counted once instead of twice.

*Cost:*
- Under approximate access, the access error is divided by $\langle\omega_L\vert\omega_R\rangle\approx Z_\beta/\sqrt{Z_{2\beta_L}Z_{2\beta_R}}$.
- At $\beta_L=0$ this is $\approx e^{-(n\ln2-S_2)/2}$.
- Appendix C bounds the amplification under $\mathrm C(\ell_L,\ell_R)$: $1/\langle\omega_L\vert\omega_R\rangle\gtrsim\sqrt{Z_{2\beta_L}Z_{2\beta_R}}/(\sqrt{N_{2\ell_L}N_{2\ell_R}}Z_\beta)$ (Eq. (split-bound)).
- Eq. (split-var) shows $\ln(\sqrt{Z_{2\beta_L}Z_{2\beta_R}}/Z_\beta)\ge2\Delta^2v_{\min}$. This is extensive for local Hamiltonians, so the amplification is exponential in $n$ for every $\Delta>0$.
- The paper argues that $N_{2\ell}$ grows only polynomially, "in the cases we examined".
- Conclusion: the split is preferable with exact access, or when $\eta\ll\langle\vec0\vert\omega\rangle$.

*Newly checked with `reach.l_beta`* ($d=300$, $K=335.41$, $\delta=10^{-4}$):
- Symmetric $d>2\ell$: $\beta=0.3898$.
- Single pilot state with $\ell'\le299$ for $e^{-\beta x}$: $\beta=0.3954$, a gain of 1.45%.
- Analytic bounds: Eq. (res-reach) gives 0.3795 and Eq. (res-reach-asym) gives 0.3894.
- So the gain is the logarithmic accuracy term, small at large $d$, as Sec. VII says ("lower by a term logarithmic in the accuracy").

*Inferred:* the main-text "$\approx$" for the overlap uses the exact norms, which need $d>2\ell_L$ and $d>2\ell_R$. Appendix C works only under $\mathrm C(\ell_L,\ell_R)$, hence its $N_{2\ell}$ prefactor.

---

## Session facts
1. `AGENTS.md` says `supplementary/` holds the APP validation records, but there is no `supplementary/` directory in `<repo>`.
2. `environment/README.md` says `latexmk -pdf main.tex` gives "15 pages". Both the staged `paper/main.pdf` and my rebuild have **17 pages**, with text identical to each other. The build logs two "LaTeX Warning: A float is stuck (cannot be placed) on input line 897".
3. Fig. 1 reproduction is pixel-identical at 600 dpi, as documented.
4. Fig. 5 differs only in the panel-(d) label "wall time (s)", as documented. I measured the shift as about 42 px at 600 dpi (about 5 pt), slightly more than the README's "about 4 pt". In the generated figure the label abuts panel (c)'s right spine.
5. Appendix A is internally inconsistent on cost. Its opening paragraph says the sampler draws bit strings "within total variation distance $\varepsilon$ … at a cost polynomial in $n$, $\beta$ and $\ln(1/\varepsilon)$". Its summary, and `AGENTS.md`, say the samples are exact Gibbs draws "at a cost polynomial in $n$ and independent of $\beta$".
6. There is a notation clash. In the Fig. 5 caption and in `family.py` (`info['N']`), $N$ is the grid side ($N=15$). Elsewhere $N$ is the number of diagonal products ($N=16$).
7. `AGENTS.md` Key Result 4 says the overlap is "exponentially small in $n$ for every unequal split" without Appendix C's qualifiers: local Hamiltonian with extensive variance, the $N_{2\ell}$ prefactor, and "in the cases we examined".
8. `AGENTS.md` writes HDQI's state as $\mathcal P_\ell^2(H)/\mathrm{Tr}\,\mathcal P_\ell^2(H)$. The paper (Eq. (hdqi-rho)) writes $\mathcal P_\ell^\dagger\mathcal P_\ell$. The two agree for real polynomials only.
9. `data/README.md` says `n` is "absent on a few runs that hit their cap". Every line of every `data/family_FA/*.jsonl` file contains `n`; capped runs have `t_total: null`.
10. `family_FA/README.md` says the run scripts append to files in the working directory (`family_FA/`), not `data/family_FA/`. A rerun would need its output moved by hand. Not tested.
11. The figure scripts print only the `.pdf` path, although each also writes a `.png`. This is documented in the figure README.
12. Not done, by instruction: the long measurement scripts (`*.sh`, `bench2.py`). The Fig. 5(b, d) measurements were therefore not re-measured, only checked against the model by `fig05_check_claims.py`.
13. No failed commands. All checks passed: 17/17 and 8/8, both exit 0. Generated files are in `<repo>/code/figure-reproduction/generated/` (gitignored). The paper build was done in `/tmp/papercopy`, so `<repo>/paper/` was left unchanged.
