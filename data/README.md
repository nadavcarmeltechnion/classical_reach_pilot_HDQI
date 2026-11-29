# Data

## `fig01_frontier.npz`

Numerical arrays drawn in Fig. 1 of the paper. Small (about 100 kB), stored in the repository, required for `code/figure-reproduction/fig01_frontier.py`. Load with `numpy.load("data/fig01_frontier.npz")`.

How it was produced: by the authors' Fig. 1 code, from the definitions in the Fig. 1 caption. Every array is recomputed and compared by `code/figure-reproduction/fig01_check_data.py`. Below, $\ell(\beta K)$ is the least degree whose Chebyshev truncation of $e^{-\beta x/2}$ on $[-K,K]$ has relative error at most $\delta=10^{-4}$, and $\ell_t$ the least degree whose Jacobi–Anger truncation of $e^{-ixt}$ has supremum error at most $\delta$.

| Array | Shape | Content | Panel |
|---|---|---|---|
| `delta` | scalar | $\delta=10^{-4}$ | all |
| `table_betaK_max` | (221,) | largest $\beta K$ with $\ell(\beta K)\le L$, for $L=0,\dots,220$ | (c), (d) |
| `moments_k` | (4,) | $k=4,32,48,64$ | (a), (c) |
| `a_betaK` | (1601,) | $\beta K$ grid, $0$ to $40$ | (a) |
| `a_d_2l`, `a_d_4l`, `a_d_2l+k` | (1601,) | least $d$: $2\ell+1$, $4\ell+1$, $2\ell+k+1$ | (a) |
| `p_delta` | (45,) | $\delta$ grid, $10^{-12}$ to $10^{-1}$ | (b) |
| `p_gibbs` | (45,) | $\ell(10)$ at each $\delta$, $e^{-\beta x/2}$, relative error | (b) |
| `p_propagator` | (45,) | $\ell_t$ at $tK=10$ and each $\delta$, supremum error | (b) |
| `d_m` | (149,) | number of terms $m=6,9,\dots,450$ of the ring of the Fig. 1 caption | (c) |
| `d_beta_2l`, `d_beta_4l`, `d_beta_2l+k` | (149,) | largest $\beta$ admitted by $d>2\ell$, $d>4\ell$, $d>2\ell+k$ at $d=2m/3$ and $K=\lVert H\rVert$ (NaN where none) | (c) |

## `family_FA/`

Measured data of Fig. 5 (the appendix on $F(A)$), one JSON object per line, written by `code/figure-reproduction/family_FA/bench2.py` and `mpo_tv.py`; how each file was made is in `code/figure-reproduction/family_FA/README.md`. Fields: `method` (`exact`, `qmc`, `mpo`), `A`, `beta` ($\beta J$), `n` (absent on a few runs that hit their cap; $n=9(A+2)^2$), `t_total` (wall time of set-up plus $10^3$ samples in seconds; `null` if the run hit its cap).

| File | Content | Panel |
|---|---|---|
| `qmc_scan.jsonl`, `qmc_long.jsonl` | QMC sign `sign` and its error `err` at $n=225$, $324$ | (b) |
| `rerun_e.jsonl` | exact pilot sampler: `t_total`, `dlogp` (largest $\lvert\Delta\ln p\rvert$ against the exact $p$) | (d) |
| `bench4Q.jsonl`, `rerun_q.jsonl` | QMC until $N_{\rm cfg}\langle s\rangle^2\ge10^3$: `t_total`, `sign`, `err` | (d) |
| `bench3B.jsonl`, `bench3C.jsonl` | MPO purification, $\chi=64$, bars left out, $\beta J=0.3$ and $1$ | (d) |
| `mpo_tv.jsonl` | MPO total variation `TV` from $p$ at $n=225$, $\chi=64,128$ | text |

No external datasets are used.
