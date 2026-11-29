# Code for the appendix on the family F(A) (Fig. 5)

Modules imported by `../fig05_family_FA.py` and `../fig05_check_claims.py`, and the samplers and run scripts that produced the measured data in `data/family_FA/`. The model follows `paper/appendix_FA_short.tex`.

## Model

- `bridge.py` — one block: $A$ arches (Eq. (FA-arch)) around one bridge (Eq. (FA-bridge)), with $J_b=0.15$ and arch couplings $J(1+0.2u)$, $u$ uniform in $[-1,1]$, $J=1$ (seed 3).
- `bars.py` — the bars of Eq. (FA-bar), $J=1$, $J'=0.7$, and the exact bar probabilities.
- `family.py` — $F(A)$: four blocks (block 0 and its rotations by $90^\circ$, $180^\circ$, $270^\circ$) on the $3(A+2)\times3(A+2)$ grid and $h\lfloor h/5\rfloor$ bars in the $h\times h$ centre, $h=A+2$; `logp_exact` gives the exact $\ln p(x)$.
- `dress.py` — the frame $U$: a CZ on every nearest-neighbour edge of the grid.
- `params.py` — $n$, $n_b$, $m$, $K$, $N$ of $F(A)$, and $\gamma(\beta)$ of Eq. (FA-sign) by exact diagonalization of one bar.

## Samplers

- `ours.py` — the sampler of Sec. V B for $d=\infty$, from the Pauli list of $UHU^\dagger$ only: the exact pilot state $e^{-\beta\hat H/2}\lvert\vec 0\rangle$, one anticommutation component at a time.
- `qmc.py` — world-line QMC in the computational basis, from the Pauli list only.
- `mpo.py` — MPO purification of $e^{-\beta H/2}$ at bond dimension $\chi$, bars left out.
- `bench2.py` — driver: `python bench2.py {exact|qmc|mpo} A beta [chi]` prints one JSON line (set-up plus $10^3$ samples, wall time `t_total`).
- `mpo_tv.py` — `python mpo_tv.py A beta chi`: MPO wall time and its total variation from $p$.
- `walltime.py` — draws panel (d).

## How the data in `data/family_FA/` were produced

All runs use the frame $U$ (`dress.build`), one process per run on one core of a 2-core, 7.5 GB machine. Run the scripts inside this folder; they append JSON lines to files in the working directory.

| File | Panel | Command |
|---|---|---|
| `qmc_scan.jsonl` | (b) | `qmc_scan2.sh CORE WAIT_PID A:beta ...` → `bench2.py qmc A beta`, cap 1700 s per point; the $(A,\beta)$ pairs are those in the file |
| `qmc_long.jsonl` | (b) | `qmc_long.sh CORE CAP A:beta ...`, cap 3600 s for $A=3$, $\beta J=1.6$ |
| `rerun_e.jsonl` | (d) | `rerun_qe.sh` (function `e`): `bench2.py exact A beta`, $A=3,5,8,13,18,23,28,33$, $\beta J=0.3,1$ |
| `bench4Q.jsonl`, `rerun_q.jsonl` | (d) | `bench4Q.sh` ($A\le7$) and `rerun_qe.sh` (function `q`, $A=8,13$, $\beta J=0.3$): `ESS=1 CAP=1000 bench2.py qmc A beta` |
| `bench3B.jsonl`, `bench3C.jsonl` | (d) | `bench2.py mpo A beta 64` for $\beta J=0.3$ and $1$, $A=1,\dots,8,10,13$, cap 1000 s |
| `mpo_tv.jsonl` | text | `mpo_tv.py 3 beta chi`, $\beta J=0.3,1$, $\chi=64,128$ |

## Measurement rules

- **QMC sign, panel (b).** A run stops when $\langle s\rangle$ has relative standard error at most $10\%$ with at least $10^3$ decorrelated configurations, or at its cap. The error bar is $\sigma_s/\sqrt{N_{\rm sweeps}/2\tau_{\rm int}}$. A point is plotted only if $\langle s\rangle>2\,\delta\langle s\rangle$; where two runs share $(n,\beta)$, the one with the smaller error is used.
- **Wall time, panel (d).** Cap 1000 s; a run that hits the cap is drawn at the cap with an upward arrow. Exact pilot sampler: `dlogp` is the largest $|\Delta\ln p|$ against `family.logp_exact` over 10 samples. QMC (`ESS=1`): configurations until $N_{\rm cfg}\langle s\rangle^2\ge10^3$. MPO purification: $\chi=64$, bars left out.
- Wall times depend on the machine; rerunning gives comparable, not identical, numbers. The sign and accuracy data are checked by `../fig05_check_claims.py`.
