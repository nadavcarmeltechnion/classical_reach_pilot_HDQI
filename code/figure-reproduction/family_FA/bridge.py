"""One block of F(A): A arches around one bridge on an (A+2) x (2A+2) grid, Eqs. (FA-bridge) and (FA-arch).
Site (r, c) -> r W + c, row 0 at the top, bottom row rb = Hg - 1.
  bridge: g = (rb-1, A), b = L = (rb, A), b' = R = (rb, A+1);  H_br = -J_b (X_g Z_b + X_g Z_b'),  J_b = hb.
  arch j = 1..A (j = 1 innermost): path v_0 = (rb, A-j) up to (rb-j-1, A-j), across row rb-j-1 to (rb-j-1, A+1+j),
          down to (rb, A+1+j); the terms of Eq. (FA-arch) along the path, coupling -J (1 + spread u), u uniform in [-1, 1].
Terms are returned as (xvec, zvec, coeff) meaning coeff * X^x Z^z (X and Z never on the same site)."""
import numpy as np

def build(A, J=1.0, hb=0.5, only=None, spread=0.0, seed=0):
    """only: optional set of arch labels j to keep (others omitted; their sites idle)"""
    W, Hg = 2 * A + 2, A + 2; rb = Hg - 1; n = W * Hg
    idx = lambda r, c: r * W + c
    terms, paths = [], []; rngJ = np.random.default_rng(seed)
    def add(xs, zs, c):
        x = np.zeros(n, np.uint8); z = np.zeros(n, np.uint8); x[xs] = 1; z[zs] = 1; terms.append((x, z, c))
    g, L, R = idx(rb - 1, A), idx(rb, A), idx(rb, A + 1)
    if hb: add([g], [L], -hb); add([g], [R], -hb)
    for j in range(1, A + 1):
        if only is not None and j not in only: continue
        cl, cr, top = A - j, A + 1 + j, rb - j - 1
        path = [idx(r, cl) for r in range(rb, top - 1, -1)] + [idx(top, c) for c in range(cl + 1, cr)] \
               + [idx(r, cr) for r in range(top, rb + 1)]
        paths.append(path); rot = set(path[1:-1])
        for i, v in enumerate(path):
            ops = [(v, 'X')] + [(path[k], 'Z') for k in (i - 1, i + 1) if 0 <= k < len(path)]
            xs, zs = [], []
            for s, o in ops:
                if s in rot: o = 'Z' if o == 'X' else 'X'
                (xs if o == 'X' else zs).append(s)
            add(xs, zs, -J * (1 + spread * rngJ.uniform(-1, 1)))
    return dict(W=W, Hg=Hg, n=n, terms=terms, paths=paths, g=g, L=L, R=R, A=A, J=J, hb=hb)
