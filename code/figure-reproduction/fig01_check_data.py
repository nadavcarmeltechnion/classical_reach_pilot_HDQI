r"""Recompute the arrays of data/fig01_frontier.npz from the definitions in the Fig. 1 caption
and compare them with the cached values. Read-only; prints one line per check and exits nonzero on a mismatch.

Definitions (Fig. 1 caption, Sec. V A): l(beta K) is the least degree whose Chebyshev truncation of
e^{-beta x/2} on [-K,K] has relative error delta = 1e-4 (reach.l_beta); l_t the least Jacobi-Anger degree
of e^{-ixt} with sup error delta, from the truncated polynomial (reach.l_t). The least d under d > c is c + 1.
Panel (c): ring H = sum_i Z_i Z_{i+1} + sum_i X_{2i+1}, n = 2r sites, m = 3r terms, d = n = 2m/3, K = ||H||.

Run from the repository root (about 3 minutes):
    .venv/bin/python code/figure-reproduction/fig01_check_data.py
"""
import sys
from pathlib import Path

import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh

from reach import l_beta, l_t

z = np.load(Path(__file__).resolve().parents[2] / "data/fig01_frontier.npz")
ks = [int(k) for k in z["moments_k"]]
fails = 0


def check(name, ok, detail=""):
    global fails
    fails += not ok
    print(f"[{'ok' if ok else 'FAIL'}] {name}{': ' + detail if detail else ''}")


# table_betaK_max[L]: largest beta K with l_beta <= L, by bisection
T = z["table_betaK_max"]
Tre = np.empty_like(T)
for L in range(len(T)):
    lo, hi = 0.0, 2.0 * L + 2.0
    for _ in range(55):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if l_beta(mid) <= L else (lo, mid)
    Tre[L] = lo
rel = np.max(np.abs(Tre[1:] - T[1:]) / T[1:])
check("table_betaK_max (largest beta K at degree L, L = 0..220)", rel < 1e-9, f"max relative difference {rel:.1e}")

# panel (a): least d versus beta K
ell = np.array([l_beta(b) for b in z["a_betaK"]])
check("(a) d > 2l", np.array_equal(z["a_d_2l"], 2 * ell + 1), f"{len(ell)} points")
check("(a) d > 4l", np.array_equal(z["a_d_4l"], 4 * ell + 1))
for k in ks:
    check(f"(a) d > 2l + {k}", np.array_equal(z[f"a_d_2l+{k}"], 2 * ell + k + 1))

# panel (b): least degree versus delta at beta K = tK = 10
dl = z["p_delta"]
check("(b) e^{-beta x/2}, relative error", np.array_equal(z["p_gibbs"], [l_beta(10.0, x) for x in dl]), f"{len(dl)} values of delta")
check("(b) e^{-ixt}, sup error", np.array_equal(z["p_propagator"], [l_t(10.0, x) for x in dl]), "least degree, exact sup error")


# panel (c): K = ||H|| of the ring, by exact diagonalization for r <= 8
def ring_norm(r):
    n, idx = 2 * r, np.arange(2 ** (2 * r))
    s = 1 - 2 * ((idx[:, None] >> np.arange(n)) & 1)
    H = sp.diags(sum(s[:, i] * s[:, (i + 1) % n] for i in range(n)).astype(float)).tocsr()
    for i in range(r):
        H = H + sp.csr_matrix((np.ones(len(idx)), (idx, idx ^ (1 << (2 * i + 1)))), shape=H.shape)
    return max(abs(eigsh(H, k=1, which=w, return_eigenvectors=False)[0]) for w in ("LA", "SA"))


m = z["d_m"]
d = 2 * m // 3
K = T[(d - 1) // 2] / z["d_beta_2l"]                       # K implied by the cached d > 2l curve
ed = {r: ring_norm(r) for r in range(2, 9)}
dev = max(abs(K[m == 3 * r][0] - v) / v for r, v in ed.items())
check("(c) implied K equals ED ||H|| for r = 2..8", dev < 1e-9, f"max relative difference {dev:.1e}")
Kr = K / (m // 3)
check("(c) implied K/r is the same for every m = 6..450", np.ptp(Kr) < 1e-9 * Kr[0], f"K/r = {Kr[0]:.10f}")
for key, L in [("2l", (d - 1) // 2), ("4l", (d - 1) // 4)] + [(f"2l+{k}", (d - 1 - k) // 2) for k in ks]:
    ref = np.where(L >= 0, T[np.maximum(L, 0)], np.nan) / K
    check(f"(c) d > {key}", np.allclose(z[f"d_beta_{key}"], ref, rtol=1e-12, equal_nan=True))

# headline values
i = -1
print(f"\nFig. 1(c) at m = {m[i]}, d = {d[i]}, K = {K[i]:.3f}: largest beta for d > 2l {z['d_beta_2l'][i]:.4f}, "
      + ", ".join(f"d > 2l+{k} {z[f'd_beta_2l+{k}'][i]:.4f}" for k in ks)
      + f", d > 4l {z['d_beta_4l'][i]:.4f}; ratio 4l/2l = {z['d_beta_4l'][i] / z['d_beta_2l'][i]:.3f}; "
      + f"d/(2.24 K) = {d[i] / (2.24 * K[i]):.4f}")
for dd in (50, 100, 200, 400):
    hd = T[(dd - 1) // 2] / dd
    tK = np.arange(0, dd, 0.25)
    reach = [x for x in tK if (dd - 1 - 2 - 2 * l_t(x)) // 2 >= 0]
    print(f"Fig. 1(d) d = {dd}: HDQI largest beta K/d = {hd:.4f} at every t; "
          f"correlator largest beta K/d at t = 0: {T[(dd - 3) // 2] / dd:.4f}; largest tK/d reached = {max(reach) / dd:.3f}")
sys.exit(1 if fails else 0)
