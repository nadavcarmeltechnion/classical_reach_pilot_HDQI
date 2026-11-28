# Figure and table reproduction

Source of truth for how each figure and table of the paper (`paper/main.tex`) is produced. Run every command from the repository root, with the runner prefix of `environment/README.md` (`.venv/bin/python`). Generated files go to `code/figure-reproduction/generated/`, which is not committed.

## Map

| Figure / table | Paper artifact | Script | Inputs | Generated output | Status | Notes |
|---|---|---|---|---|---|---|
| Fig. 1 (`fig:frontier`) | `paper/figs/frontier_wide_corr_optF.pdf` | `fig01_frontier.py` | `data/fig01_frontier.npz`, `reach.py` | `generated/fig01_frontier.pdf`, `.png` | `reproduced` | Pixel-identical to the paper figure at 600 dpi with the environment of `environment/README.md` and TeX text (about 10 s). `--notex` runs without LaTeX; only the fonts differ. Panels (a)–(c) are read from the data file; panel (d) is computed by the script from `table_betaK_max` and `reach.l_t`. |
| Fig. 2 (`fig:source`) | `paper/figs/generator_ladder.pdf` | none | — | — | `manual-only` | Schematic diagram; no data or computation. The PDF in `paper/figs/` is the artifact. |
| Fig. 3 (`fig:strings`) | `paper/figs/string_regimes.pdf` | none | — | — | `manual-only` | Schematic diagram; no data or computation. |
| Fig. 4 (`fig:blocks`) | `paper/figs/fig4_blocks.pdf` | none | — | — | `manual-only` | Schematic diagram; no data or computation. |
| Table I (`tab:task-method-small`) | typeset in `paper/main.tex` | none | — | — | `manual-only` | Typeset table; each cell is derived in Sec. V of the paper. |

## Files

- `fig01_frontier.py` — draws Fig. 1 from `data/fig01_frontier.npz`.
- `reach.py` — the two least-degree functions behind Fig. 1:
  `l_beta(bK, delta)`, the least degree $\ell$ whose Chebyshev truncation of $e^{-\beta x/2}$ on $[-K,K]$ has relative error at most $\delta$;
  `l_t(tK, eps)`, the least degree $\ell_t$ whose Jacobi–Anger truncation of $e^{-ixt}$ on $[-K,K]$ has supremum error at most $\epsilon$, evaluated on the truncated polynomial itself.
- `fig01_check_data.py` — recomputes every array of `data/fig01_frontier.npz` from these definitions and compares (about 2–3 minutes, read-only, exits nonzero on a mismatch).

## Quick claim checks

Each check names the paper anchor, the staged artifact, the command, and the expected output. Evidence level: staged data recomputed from the definitions in the Fig. 1 caption.

1. **Fig. 1(a), least code distance versus $\beta K$** (caption of Fig. 1; Eqs. (res-Z), (res-moments), (res-pullback), (hyp-distance)).
   The plotted least $d$ equals $2\ell+1$ (blue), $2\ell+k+1$ for $k=4,32,48,64$ (green) and $4\ell+1$ (orange), with $\ell=$ `l_beta`$(\beta K, 10^{-4})$.
   Command: `.venv/bin/python code/figure-reproduction/fig01_check_data.py` → lines `[ok] (a) ...` (1601 values of $\beta K$).
2. **Fig. 1(c), reach at $K=\lVert H\rVert$ on the ring** (caption of Fig. 1, Eq. (res-reach), Sec. VII).
   Same command; it prints the values at $m=450$ ($d=300$, $K=335.410$): largest $\beta$ $0.3898$ for $d>2\ell$; $0.3844$, $0.3469$, $0.3255$, $0.3041$ for $d>2\ell+4, 32, 48, 64$; $0.1890$ for $d>4\ell$. The ratio $4\ell/2\ell$ is $0.485$, close to the "half" of the caption and of Sec. VII; $d/(2.24K)=0.3993$ for comparison with Eq. (res-reach). The check also confirms that the $K$ implied by the data equals $\lVert H\rVert$ of the ring by exact diagonalization for $r=2\ldots8$, with $K/r$ the same for every $m$.
3. **Fig. 1(d), correlators versus HDQI** (caption of Fig. 1, Eq. (res-corr-code)).
   Same command; it prints, for $d=50, 100, 200, 400$: HDQI largest $\beta K/d=0.3691, 0.4093, 0.4293, 0.4389$ at every $t$; correlator largest $\beta K/d$ at $t=0$: $0.3512, 0.4003, 0.4248, 0.4367$; largest $tK/d$ the correlator reaches: $0.280, 0.357, 0.409, 0.443$.
4. **Fig. 1(b), least $d$ versus $\delta$ at $\beta K=tK=10$** (caption of Fig. 1).
   Same command, lines `[ok] (b) ...`: the stored degrees equal `l_beta(10, delta)` and `l_t(10, delta)` on all 45 values of $\delta$.

Expected summary: 17 lines `[ok]`, exit code 0.
