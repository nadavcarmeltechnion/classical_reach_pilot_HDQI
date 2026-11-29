r"""Checks of the appendix on the family F(A) (paper/appendix_FA_short.tex) and of the data behind Fig. 5.
Read-only; prints one line per check and exits nonzero on a mismatch (about 30 s).

1. Structure, for A = 3, 4 and in both frames (H and U H U^dag): n = 9(A+2)^2, m = 4(2A^2+6A+2) + 5 n_b,
   arch and bridge terms commute with every term, each bar is a five-vertex anticommutation component,
   products with no X part come only from the bridges (dim C_X = 4, N = 16, w_X = 8), and d = infinity.
2. Eq. (FA-sign): -ln<s> of one bar by exact diagonalization equals gamma(beta); one block (A = 1) has <s> = 1 in both
   frames; two bars have <s> = e^{-2 gamma} in both frames.
3. Panel (b): every measured QMC sign in data/family_FA/qmc_*.jsonl against e^{-n_b gamma(beta)}.
4. Panel (d): the exact pilot sampler's |Delta ln p| and the MPO total variation stored in data/family_FA/.

Run from the repository root:
    .venv/bin/python code/figure-reproduction/fig05_check_claims.py
"""
import itertools, json, sys
from functools import reduce
from pathlib import Path

import numpy as np
from scipy.linalg import eigvalsh

HERE = Path(__file__).resolve().parent
DATA = HERE.parents[1] / 'data' / 'family_FA'
sys.path.insert(0, str(HERE / 'family_FA'))
import bars, bridge, dress, family, params  # noqa: E402

fails = 0


def check(name, ok, detail=''):
    global fails
    fails += not ok
    print(f"[{'ok' if ok else 'FAIL'}] {name}{': ' + detail if detail else ''}")


def f2_reduce(M):
    """Row-reduce a 0/1 matrix over F_2; returns (rank, reduced matrix, pivot columns)."""
    M = M.copy() % 2
    piv, r = [], 0
    for c in range(M.shape[1]):
        p = np.nonzero(M[r:, c])[0]
        if len(p) == 0:
            continue
        p = r + p[0]
        M[[r, p]] = M[[p, r]]
        rows = np.nonzero(M[:, c])[0]
        M[rows[rows != r]] ^= M[r]
        piv.append(c)
        r += 1
        if r == M.shape[0]:
            break
    return r, M[:r], piv


def f2_kernel(A):
    """Basis (rows) of {y : A y = 0 mod 2}."""
    _, R, piv = f2_reduce(A)
    free = [c for c in range(A.shape[1]) if c not in piv]
    K = np.zeros((len(free), A.shape[1]), np.uint8)
    for t, f in enumerate(free):
        K[t, f] = 1
        for i, p in enumerate(piv):
            K[t, p] = R[i, f]
    return K


# 1. structure
for A in (3, 4):
    for frame, (terms, info) in (('H', family.build(A)), ('UHU^dag', dress.build(A))):
        h = A + 2
        nb, m = h * (h // 5), len(terms)
        nblock = 4 * (2 * A * A + 6 * A + 2)
        Xp = np.array([t[0] for t in terms], np.int64)
        Zp = np.array([t[1] for t in terms], np.int64)
        L = (Xp @ Zp.T + Zp @ Xp.T) % 2
        bar_ok = all(L[np.ix_(idx, idx)].sum() == 10 and not L[idx][:, [j for j in range(m) if j not in idx]].any()
                     for idx in (list(range(nblock + 5 * b, nblock + 5 * b + 5)) for b in range(nb)))
        K = f2_kernel(Xp.T.astype(np.uint8))
        Kall = np.array([(np.array(c) @ K) % 2 for c in itertools.product([0, 1], repeat=K.shape[0])])
        bridges = {i for k in range(4) for i in (k * nblock // 4, k * nblock // 4 + 1)}
        d_inf = f2_reduce(np.hstack([Xp, Zp]).astype(np.uint8))[0] == m
        ok = (info['n'] == 9 * h * h and m == nblock + 5 * nb and not L[:nblock].any() and bar_ok and K.shape[0] == 4
              and int(Kall.sum(1).max()) == 8 and all(set(np.flatnonzero(y)) <= bridges for y in Kall) and d_inf)
        check(f"structure, A = {A}, frame {frame}", ok,
              f"n = {info['n']}, m = {m}, n_b = {nb}, N = {2 ** K.shape[0]}, w_X = {int(Kall.sum(1).max())}, d = {'inf' if d_inf else 'finite'}")

# 2. Eq. (FA-sign)
I2, X2, Z2 = np.eye(2), np.array([[0, 1], [1., 0]]), np.diag([1., -1])


def dense(terms, n):
    return sum(c * reduce(np.kron, [X2 @ Z2 if (x[q] and z[q]) else (X2 if x[q] else (Z2 if z[q] else I2)) for q in range(n)])
               for x, z, c in terms)


def sign(H, beta):
    """<s> = Tr e^{-beta H} / Tr e^{-beta H_abs}, H_abs = diag(H) - |offdiag(H)|."""
    D = np.diag(np.diag(H))
    e, ea = eigvalsh(H), eigvalsh(D - np.abs(H - D))
    s = min(e.min(), ea.min())
    return np.exp(np.log(np.exp(-beta * (e - s)).sum()) - np.log(np.exp(-beta * (ea - s)).sum()))


def grid_terms(t, W, Hg, dressed):
    terms = [(np.eye(W * Hg, dtype=np.uint8)[s], np.isin(np.arange(W * Hg), list(S)).astype(np.uint8), c) for s, S, c in t]
    if not dressed:
        return terms
    G = np.zeros((W * Hg, W * Hg), np.uint8)
    for r in range(Hg):
        for c in range(W):
            i = r * W + c
            if c + 1 < W: G[i, i + 1] = G[i + 1, i] = 1
            if r + 1 < Hg: G[i, i + W] = G[i + W, i] = 1
    return dress.dress(terms, G)


H1 = dense(grid_terms(bars.build_grid(5, 1, dressed=False)[0], 5, 1, False), 5)
check("Eq. (FA-sign): -ln<s> of one bar (ED) = gamma(beta)",
      all(np.isclose(-np.log(sign(H1, b)), params.gamma(b), rtol=1e-9, atol=1e-13) for b in (0.05, 0.3, 1.0, 1.6, 5.0)),
      ", ".join(f"gamma({b}) = {params.gamma(b):.4g}" for b in (0.3, 1.0, 1.6)))
Bk = bridge.build(1, hb=0.15, spread=0.2, seed=3)
G = np.zeros((Bk['n'], Bk['n']), np.uint8)
for r in range(Bk['Hg']):
    for c in range(Bk['W']):
        i = r * Bk['W'] + c
        if c + 1 < Bk['W']: G[i, i + 1] = G[i + 1, i] = 1
        if r + 1 < Bk['Hg']: G[i, i + Bk['W']] = G[i + Bk['W'], i] = 1
HB, HBd = dense(Bk['terms'], Bk['n']), dense(dress.dress(Bk['terms'], G), Bk['n'])
t2 = bars.build_grid(5, 2, dressed=False)[0]
H2, H2d = dense(grid_terms(t2, 5, 2, False), 10), dense(grid_terms(t2, 5, 2, True), 10)
check("one block (A = 1, 12 qubits): <s> = 1 in both frames; two bars: <s> = e^{-2 gamma} in both frames",
      all(np.isclose(sign(HB, b), 1) and np.isclose(sign(HBd, b), 1) and np.isclose(sign(H2d, b), sign(H2, b))
          and np.isclose(-np.log(sign(H2, b)), 2 * params.gamma(b)) for b in (0.5, 2.0)))

# 3. panel (b) data
Lj = lambda f: [json.loads(l) for l in open(DATA / f) if l.strip()]
z = []
for r in Lj('qmc_scan.jsonl') + Lj('qmc_long.jsonl'):
    if r.get('sign') is not None and r['err']:
        z.append((r['sign'] - np.exp(-params.params(r['A'])['nb'] * params.gamma(r['beta']))) / r['err'])
z = np.array(z)
check("panel (b): measured QMC signs agree with e^{-n_b gamma(beta)} within 3 error bars", np.abs(z).max() < 3,
      f"{len(z)} points, max |z| = {np.abs(z).max():.2f}, rms z = {np.sqrt((z ** 2).mean()):.2f}")

# 4. panel (d) data
dl = max(r['dlogp'] for r in Lj('rerun_e.jsonl'))
check("panel (d): exact pilot sampler matches the exact p(x) on every stored run", dl < 1e-10, f"max |Delta ln p| = {dl:.1e}")
for r in Lj('mpo_tv.jsonl'):
    print(f"     MPO without the bars, n = {r['n']}, beta J = {r['beta']}, chi = {r['chi']}: TV(p_MPO, p) = {r['TV']:.4f} "
          f"+- {r['TV_err']:.4f}  (TV(uniform, p) = {r['TV_uniform']:.4f})")
sys.exit(1 if fails else 0)
