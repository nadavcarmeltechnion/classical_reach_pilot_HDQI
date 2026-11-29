# Paper-agent smoke test

APP process record (`validate-publication --stage full`). Not part of the paper's science; the paper, code and data are the ground truth.

- Date: 2026-11-29 (second test, after Appendix A and its Fig. 5 were added; it replaces the test of 2026-11-28).
- Method: a fresh agent session (Claude, general-purpose agent, no context from the authoring session) was given a snapshot of the staged repository as its working directory, told to read `AGENTS.md` first, to use only files inside the repository, to set up the environment as `environment/README.md` says, not to run the long measurement scripts, and to answer six reader questions with the files and commands it used.
- Snapshot: the staged tree without `.venv/`, `generated/` and `supplementary/` (written after the test).
- After the test: four documentation items it raised were fixed (items 5–7 of its list and the README quick start): the `n` field in `data/README.md`, "its figures" in `AGENTS.md` and `README.md`, Fig. 5 added to the README quick start, and the evidence-level line of `code/figure-reproduction/README.md`. Its items 1–4 and 9 concern the paper's text and were passed to the authors; the paper is reproduced here as the authors wrote it. No other file changed.
- Below: the agent's report, unedited except that the absolute path of the snapshot is written as `<repo>` and one remark about the agent's own memory is removed.

## Assessment

| Requirement (APP validation criteria) | Result |
|---|---|
| Answers from staged files only, with paths that resolve inside the repository | passed |
| Identifies the ground truth | passed (Q1) |
| States the main contribution consistently with the paper | passed (Q1, Q2, Q4) |
| Primary-result checks report observed values | passed (Q3: `fig01_check_data.py` 17/17, ratio $0.485$; Q4: `fig05_check_claims.py` 8/8) |
| Runs representative reproduction commands | passed (Q5: both computed figures pixel-identical to the paper's at 600 dpi) |
| Reports manual-only items, measurements and requirements accurately | passed (Q5, Q6) |

---

# Reader session report: "The Classical Reach of the Pilot-State of HDQI"

I worked as the paper's agent in `<repo>`, following its `AGENTS.md`. Every check I ran passed. Fig. 1 and Fig. 5 regenerate pixel-identical to the paper's figures. I found only small inconsistencies in the paper text and the docs, listed under Session facts.

Evidence labels used below: **paper claim**, **staged data**, **locally reproduced**, **newly checked**, **inferred**.

## 1. Ground truth and main contribution

**Question:** What in this repository is the ground truth, and what is the paper's main contribution?

**Answer:** `AGENTS.md` names three sources as ground truth:
- the paper: `paper/main.tex`, with Appendix A in `paper/appendix_FA_short.tex` (compiled as `paper/main.pdf`);
- the code in `code/`;
- the data in `data/`.

If they disagree, `paper/main.tex` wins. `supplementary/` would hold only the validation records, and it is absent from this snapshot as intended.

The main contribution is a duality between HDQI's pilot register and its state register (Sec. III):
- $P_{\vec\delta}V=VX^{\vec\delta}Z^{T(\vec\delta)}$, Eq. (gen-lift);
- $HV=V\hat H$ with $\hat H=\sum_i c_iX_iZ^{T_i}$, Eq. (gen-Hhat);
- the pilot state is $\mathcal P_\ell(\hat H)\lvert\vec0\rangle$, Eq. (gen-pilot).

The paper credits the duality as found independently by three other works (Sec. III; "Note added").

From the duality, outputs of HDQI become inner products on $m$ qubits. So whenever the pilot state has a classical description (Condition 1 for exact access, Condition 2 for approximate access, Sec. IV A), the following become classically computable (Sec. V, Table I):
- the partition function, under $d>2\ell$;
- a known product of $\kappa$ terms, under $d>2\ell+\kappa$;
- Pauli strings of unknown decomposition and reduced density matrices, under $d>4\ell$ with a classical decoder;
- short-time thermal correlators, under $d>2\ell_\beta+2\ell_t+\kappa_Q+\kappa_R$;
- bit-string samples, under $d>2\ell+w_X$ at cost $O(nN)$.

Two further results:
- **Block class (Sec. VI):** a class of Hamiltonians whose pilot state is a matrix product state of bond dimension $\ell+1$.
- **Appendix A:** a local family $F(A)$ on which the sampler beats world-line QMC's sign problem.

Sec. VII states that HDQI goes beyond this classical computation only in three cases:
- pilot states with no classical description;
- $2\ell<d\le4\ell$, or $2\ell<d\le2\ell+\kappa$ (or $\le 2\ell+w_X$ for sampling);
- eigenstates, long-time correlators at finite $d$, and sampling when many products of terms are diagonal.

The paper explicitly makes no hardness claim in either direction (Sec. VII, last sentence).

**Files/commands used:** `AGENTS.md`, `README.md`, `paper/main.tex` (intro, Secs. III, IV A, VII, Table I `tab:task-method-small`), `paper/appendix_FA_short.tex`.

## 2. Condition for a known product of κ terms, and the case d = ∞

**Question:** Under what condition on the code distance d does the classical algorithm return the expectation value of a Pauli string that is a known product of κ Hamiltonian terms, and where is this derived? What changes when d is infinite?

**Answer (paper claim):** The condition is $\mathrm C(\ell,\ell+\kappa)$, i.e. $d>2\ell+\kappa$.

The derivation is in Sec. V A:
1. Moving $R$ through the ordered products and applying (gen-lift) gives Eq. (res-QPR): $Q\mathcal P_\ell(H)R=\zeta V X^{\vec\delta_0}Z^S\mathcal P_\ell(\hat H)\lvert\vec0\rangle$, a vector of label weight at most $\ell+\kappa$, with $\kappa=|\vec\delta_0|$.
2. The isometry property, Eq. (hyp-iso), under $\mathrm C(\ell,\ell+\kappa)$ then gives Eq. (res-pullback) and Eq. (res-Q): $\langle Q\rangle_{\mathcal P_\ell}=\zeta\langle\omega\rvert X^{\vec\delta_0}Z^S\lvert\omega\rangle$.
3. The equivalence of $\mathrm C(\ell_1,\ell_2)$ with $d>\ell_1+\ell_2$ is Eq. (hyp-distance) (Sec. IV B, Condition 3). The text after it explains why $\kappa$ raises the weight by at most $\kappa$.

Cost and error:
- With exact access (Condition 1), it takes one call to (O2) and no decoder.
- With approximate access (Condition 2), the value moves by at most $2\eta$.
- Table I places this row among the known results and cites prior work (`shang2026homomorphic`). When the decomposition is unknown, Condition 4 (the classical decoder) is needed, and the condition becomes $\mathrm C(2\ell,2\ell)$, i.e. $d>4\ell$.

When $d=\infty$ (Sec. IV B, paragraph after Eq. (hyp-distance)):
- the symplectic vectors of the terms are linearly independent, so $m\le2n$;
- $\mathrm C(\ell_1,\ell_2)$ holds for every $\ell_1,\ell_2$, and $V$ preserves inner products on all of $\mathcal G$;
- $f(H)=Vf(\hat H)\lvert\vec0\rangle$ for any function $f$, so the identities hold with no polynomial truncation, e.g. $e^{-\beta H/2}$ at every $\beta$ and $e^{-iHt}$ at every $t$;
- the decoder reduces to Gaussian elimination on $B^{\mathsf T}$.

What remains is only Condition 1 for $f(\hat H)\lvert\vec0\rangle$. Table I's correlator cell accordingly reads "short $t$ unless $d=\infty$".

**Inferred:** at $d=\infty$ the bottleneck moves entirely from the code distance to classical access to the pilot state. The paper's Sec. VII notes that for $d=\infty$, approximating the thermal pilot-state norm is NP-hard at $\beta=\Theta(\Delta^{-1/2})$, citing `hastings2026complexity`.

**Files/commands used:** `paper/main.tex` lines ~430–573 (Conditions 1–4, Eqs. (hyp-iso), (hyp-distance)) and ~586–640 (Eqs. (res-QPR), (res-pullback), (res-Z)–(res-moments)); Table I.

## 3. The "half the inverse temperature" check

**Question:** The paper says that without a known decomposition the classical algorithm reaches about half the inverse temperature that HDQI reaches. Check this by running the repository's check, and report the numbers you observe.

**Answer:** The claim (paper claim) appears in three places:
- Eq. (res-reach): $\mathrm C(\ell,\ell+c)$ admits every $\beta$ with $2.24\beta K+1.3\ln(12/\varepsilon)\le d-2-c$;
- "$\mathrm C(2\ell,2\ell)$ reaches half of it" (Sec. V A);
- the Fig. 1 caption and Sec. VII ("Code Distance").

The 2.24 comes from the degree bound $\ell\ge1.12\beta K+0.648\ln(12/\varepsilon)$, which the paper quotes from `schmidhuber2025hamiltonian` rather than deriving.

I ran `.venv/bin/python code/figure-reproduction/fig01_check_data.py`: exit 0, 17/17 `[ok]`, about 2 min 53 s (locally reproduced). It also confirms that $K$ equals $\lVert H\rVert$ of the ring by exact diagonalization for $r=2..8$, with $K/r=2.2360679775$.

At $m=450$, $d=300$, $K=335.410$, the largest admitted $\beta$ for each condition was:

| Condition | Largest β |
|---|---|
| $d>2\ell$ (HDQI's condition) | 0.3898 |
| $d>2\ell+4$ | 0.3844 |
| $d>2\ell+32$ | 0.3469 |
| $d>2\ell+48$ | 0.3255 |
| $d>2\ell+64$ | 0.3041 |
| $d>4\ell$ (unknown decomposition) | **0.1890** |

- The ratio of the $d>4\ell$ value to the $d>2\ell$ value is **0.485**, i.e. "about half".
- For comparison, $d/(2.24K)=0.3993$.

For Fig. 1(d), the correlator reach in $\beta K/d$ at $t=0$ against HDQI's was:

| d | Correlator | HDQI | Largest $tK/d$ the correlator reaches |
|---|---|---|---|
| 50 | 0.3512 | 0.3691 | 0.280 |
| 100 | 0.4003 | 0.4093 | 0.357 |
| 200 | 0.4248 | 0.4293 | 0.409 |
| 400 | 0.4367 | 0.4389 | 0.443 |

All values match the expected numbers in quick claim checks 2–3 of `code/figure-reproduction/README.md` exactly. Scope note: these numbers are for the ring $H=\sum Z_iZ_{i+1}+\sum X_{2i+1}$ with $d=2m/3$ and $\delta=10^{-4}$ (Fig. 1(c) caption), where the classical algorithm has exact access.

**Files/commands used:** `paper/main.tex` Eq. (res-reach) and the Fig. 1 caption; `code/figure-reproduction/README.md` (quick checks 1–4); `.venv/bin/python code/figure-reproduction/fig01_check_data.py`.

## 4. The family F(A): what Appendix A shows, and the check

**Question:** What does the appendix on the family F(A) show, and how can I verify its claims that N = 16, d = infinity, and that the QMC sign decays as exp(-n_b gamma(beta))? Run the check and report the numbers.

**Answer (paper claim, `app:FA`):** $F(A)$ lives on a $3(A+2)\times3(A+2)$ grid, $n=9(A+2)^2$ qubits. It has three kinds of term:
- **bridges**, Eq. (FA-bridge), which commute with all other terms;
- **arches**, Eq. (FA-arch), which also commute with all other terms;
- **bars**, Eq. (FA-bar): $n_b=h\lfloor h/5\rfloor$ of them in the central $h\times h$ square, $h=A+2$, each a five-term anticommutation component.

The Hamiltonian is hidden under a local Clifford $U$ (a CZ on every nearest-neighbour edge, `family_FA/dress.py`). $U$ preserves the anticommutation graph, $\mathcal C_X$, $N$ and $d$. The two key counts:
- Only the four bridges give products of terms with no $X$ part, so $N=2^4=16$ and $w_X=8$.
- None of these products is proportional to $I$, so $d=\infty$.

As a result, the Sec. V B sampler, given only the Pauli list of $UHU^\dagger$, draws exact Gibbs bit strings at a cost polynomial in $n$ and independent of $\beta$. Meanwhile the world-line QMC sign is $\langle s\rangle=e^{-n_b\gamma(\beta)}$, Eq. (FA-sign), with $n_b=\Theta(n)$. Only the bars reduce the sign, and the sign is frame-invariant.

I ran `.venv/bin/python code/figure-reproduction/fig05_check_claims.py`: exit 0, 8/8 `[ok]`, about 47 s (locally reproduced).

- **Structure:**
  - $A=3$: $n=225$, $m=177$, $n_b=5$, $N=16$, $w_X=8$, $d=\infty$ in both frames $H$ and $UHU^\dagger$.
  - $A=4$: $n=324$, $m=262$, $n_b=6$, $N=16$, $w_X=8$, $d=\infty$ in both frames.
  - Newly checked by hand: $m=4(2A^2+6A+2)+5n_b$ gives 177 and 262.
- **Eq. (FA-sign):** $-\ln\langle s\rangle$ of one bar by exact diagonalization equals $\gamma$: $\gamma(0.3)=0.004857$, $\gamma(1.0)=0.2911$, $\gamma(1.6)=0.9249$. One block ($A=1$, 12 qubits) has $\langle s\rangle=1$ in both frames; two bars give $e^{-2\gamma}$.
- **Measured QMC signs, Fig. 5(b) (staged data):** all 27 points agree with $e^{-n_b\gamma(\beta)}$ within 3 error bars (max $|z|=2.51$, rms $z=0.91$).
- **Fig. 5(d), exact sampler accuracy:** the exact pilot sampler matches the exact $p(x)$ on every stored run, with max $|\Delta\ln p|=2.7\times10^{-12}$.
- **MPO without the bars at $n=225$:** the distance from the true $p$ (TV) is the same at $\chi=64$ and $128$:

| βJ | TV of MPO from p | TV of uniform from p (for scale) |
|---|---|---|
| 0.3 | 0.0015 | 0.0040 |
| 1.0 | 0.0167 ± 0.0004 | 0.0436 |

**Inferred:** the appendix's wording that the MPO error "remains large" is relative to the uniform baseline (about 38% of it), not large in absolute terms.

**Files/commands used:** `paper/appendix_FA_short.tex`; `code/figure-reproduction/family_FA/README.md`; `code/figure-reproduction/README.md` (quick checks 5–7); `.venv/bin/python code/figure-reproduction/fig05_check_claims.py`.

## 5. Reproducing Fig. 1 and Fig. 5; status of Figs. 2–4 and Table I

**Question:** How do I reproduce Fig. 1 and Fig. 5? Run both scripts and report what they wrote. What is the status of Figs. 2-4 and Table I, and which parts of Fig. 5 are measurements rather than computations?

**Answer:** From the repository root:

- **Fig. 1:** `.venv/bin/python code/figure-reproduction/fig01_frontier.py`
  - Exit 0, about 9.6 s.
  - Printed `wrote <repo>/code/figure-reproduction/generated/fig01_frontier.pdf`. It also wrote `fig01_frontier.png`; the PNG is not printed.
  - LaTeX text was used, since `latex` and `dvipng` are present.
- **Fig. 5:** `.venv/bin/python code/figure-reproduction/fig05_family_FA.py`
  - Exit 0, about 2.0 s.
  - Printed `wrote <repo>/code/figure-reproduction/generated/fig05_family_FA.pdf`. It also wrote `fig05_family_FA.png`.

I rasterized each generated PDF and its paper counterpart (`paper/figs/frontier_wide_corr_optF.pdf`, `paper/figs/fig_FA_short.pdf`) at 600 dpi with `pdftoppm` to stdout. Both pairs are **pixel-identical** (same md5 of the raster; numpy array equality on 1348×4002 and 1380×4200 images). This is newly checked and confirms the README's "reproduced" status.

How each figure is built:
- **Fig. 1:** panels (a)–(c) are read from `data/fig01_frontier.npz`; panel (d) is computed from `table_betaK_max` and `reach.l_t`.
- **Fig. 5:** panels (a) (lattice) and (c) ($\gamma(\beta)$ by exact diagonalization) are computed by the script. Panels **(b) (QMC signs) and (d) (wall times) are measurements** read from `data/family_FA/*.jsonl` (staged data). The measurement runs were made on one core of a 2-core, 7.5 GB machine; rerunning gives comparable but not identical wall times.

Example staged wall times for set-up plus $10^3$ samples:

| Method | Data |
|---|---|
| Exact pilot sampler | 0.1 s at $n=225$ up to about 57 s at $n=11025$ ($A=33$), both $\beta J$ |
| QMC at $\beta J=1$ | 863 s at $n=225$; capped at 1000 s from $n=324$ |
| MPO ($\chi=64$, no bars) | 73–80 s at $n=225$; capped at $A=13$ |

Figs. 2, 3 and 4 (`fig:source`, `fig:strings`, `fig:blocks`) are schematic diagrams, and Table I (`tab:task-method-small`) is typeset. All four are `manual-only`, with no script or data. Each Table I cell is derived in Sec. V.

**Files/commands used:** `code/figure-reproduction/README.md` (Map), `data/README.md`, `code/figure-reproduction/family_FA/README.md`, the two scripts above, `pdftoppm -r 600` piped to `md5sum` plus a numpy comparison (stdout only).

## 6. Requirements; anything blocked or manual

**Question:** What does reproducing the results require (software, hardware, runtime), and is anything blocked or manual?

**Answer:**

Software (`environment/README.md`):
- Python 3 with pinned `numpy==2.5.3`, `scipy==1.18.1`, `matplotlib==3.11.2`. Setup is `python3 -m venv .venv && .venv/bin/pip install -r environment/requirements.txt`. The docs list Python 3.13 as tested; I had Python 3.13.18.
- LaTeX (`latex`, `dvipng`, `cm-super`) is optional for Fig. 1's fonts; `--notex` runs without it. It is required to compile the paper (REVTeX 4.2, `soul`; `cd paper && latexmk -pdf main.tex`).
- The `family_FA/*.sh` measurement scripts also need `bash`, `timeout` and `taskset`.

Hardware: no GPU and no licensed software. The network is needed only for `pip install`.

Runtimes observed here:

| Step | Time |
|---|---|
| venv + pip | ~6 s (packages evidently cached or fast) |
| `fig01_check_data.py` | ~2 min 53 s (docs say 2–3 min) |
| `fig05_check_claims.py` | ~47 s (docs: ~1 min) |
| `fig01_frontier.py` | ~10 s |
| `fig05_family_FA.py` | ~2 s |

Nothing was blocked. Manual or not reproduced in this session:
- Figs. 2–4 and Table I are manual-only by design.
- The Fig. 5(b, d) raw measurements come from the long `family_FA/*.sh` / `bench2.py` runs, with caps of 1000–3600 s per point. I did not run them, as instructed; their staged outputs were checked instead.
- I did not compile the paper, because that would write LaTeX build files into `paper/`, which the session rules forbid. `paper/main.pdf` is staged.

**Files/commands used:** `environment/README.md`, `environment/requirements.txt`, `code/figure-reproduction/family_FA/README.md`, the timings of the commands above.

---

## Session facts

**Working directory:** `<repo>`. I read only files inside it, with no web access.

**Commands run (exit code, approximate runtime):**

| Command | Exit | Time |
|---|---|---|
| `python3 -m venv .venv && .venv/bin/pip install -q -r environment/requirements.txt` | 0 | 5.6 s |
| `.venv/bin/python code/figure-reproduction/fig01_check_data.py` (background) | 0 | 2 min 53 s; 17/17 `[ok]` |
| `.venv/bin/python code/figure-reproduction/fig05_check_claims.py` | 0 | 47 s; 8/8 `[ok]` |
| `.venv/bin/python code/figure-reproduction/fig05_family_FA.py` | 0 | 2.0 s |
| `.venv/bin/python code/figure-reproduction/fig01_frontier.py` | 0 | 9.6 s |
| `pdftoppm -r 600` raster comparisons via md5sum and numpy, stdout only | 0 | ~20 s; both identical |
| Small inline Python reads of `data/family_FA/*.jsonl` | one exit 1 (see problems) | <1 s each |
| `rm -rf` of the two `__pycache__` directories | 0 | — |

Repository state at the end: only `.venv/` and `code/figure-reproduction/generated/` (4 files: the two figures as PDF and PNG) were added. Both `__pycache__` directories were deleted. No repository file was modified. `column` is not installed (an unrelated pipe failure on my side).

**Problems and inconsistencies found.** All are minor, and none affects a result.
1. **Appendix text typos** (`paper/appendix_FA_short.tex`):
   - "a *bar* $H_{br}$" should be $H_{\rm bar}$ ($H_{br}$ is the bridge).
   - "$n=9(A+2)^2$ terms in total" should say qubits or sites; $m$ is the term count.
   - "To summerize".
2. **Symbol clash:** the Fig. 5 caption uses $N$ for the grid side ("$n=N^2=225$ … $N=15$"), while $N=16$ is the diagonal-product count in the same appendix.
3. **Appendix cost statements differ:** the introduction says the sampler is "within total variation $\varepsilon$ … polynomial in $n$, $\beta$ and $\ln(1/\varepsilon)$", while the body and summary say "exact … independent of $\beta$".
4. **QMC cap wording:** the Fig. 5(b) caption says "within a 1 hour run", but `family_FA/README.md` gives a 1700 s cap per point for `qmc_scan.jsonl`; only `qmc_long.jsonl` used 3600 s. The largest stored `qmc_scan` wall time is 1241 s.
5. **Missing field in capped runs:** `data/README.md` lists `n` as a field of every line, but the capped $A=13$ entries in `bench3B.jsonl` and `bench3C.jsonl` have no `n` (and `t_total` is null). My first inline read failed with `KeyError: 'n'` because of this.
6. **"Its figure" (singular):** `AGENTS.md` and `README.md` invite readers to "reproduce its figure", and the README quick-start shows only Fig. 1, though two figures are computed.
7. **Evidence-level line:** `code/figure-reproduction/README.md`'s "Evidence level: … the Fig. 1 caption" line sits above all quick checks but describes only checks 1–4.
8. **Unprinted PNGs:** the figure scripts print only the PDF path, though they also write PNGs.
9. **"Remains large":** the appendix's wording for the MPO error (TV 0.0015 and 0.0167) is large only relative to the uniform baseline (0.0040, 0.0436). This is my inference, not an error in the data.
