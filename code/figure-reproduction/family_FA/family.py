"""The family F(A) of the appendix: four blocks of arches and a bridge on an N x N grid, N = 3h, h = A + 2,
and the bars in the h x h centre (floor(h/5) bars per row, W5 = 5 floor(h/5) columns).
Block 0: rows 0..h-1, columns 0..2h-1 (bridge.build with one idle column on each side).
Blocks 1..3: block 0 rotated by 90, 180, 270 degrees about the grid centre, (r, c) -> (c, N-1-r).
Terms: (xvec, zvec, coeff) meaning coeff * X^x Z^z on n = N^2 qubits, site (r, c) -> r*N + c."""
import numpy as np, bars, bridge

def rot(r, c, N, k):
    for _ in range(k): r, c = c, N - 1 - r
    return r, c

def build(A, J=1.0, hb=0.15, spread=0.2, seed=3, centre=True, dressed_centre=False):
    h = A + 2; N = 3 * h; n = N * N
    Bk = bridge.build(A, J=J, hb=hb, spread=spread, seed=seed); Wl = Bk['W']
    loc = lambda i: (i // Wl, i % Wl + 1)                                     # local (r, c) in the h x 2h block
    terms, bridges = [], []
    for k in range(4):
        g = lambda i: (lambda rc: rc[0] * N + rc[1])(rot(*loc(i), N, k))
        for x, z, c in Bk['terms']:
            X = np.zeros(n, np.uint8); Z = np.zeros(n, np.uint8)
            X[[g(i) for i in np.flatnonzero(x)]] = 1; Z[[g(i) for i in np.flatnonzero(z)]] = 1
            terms.append((X, Z, c))
        bridges.append(dict(L=g(Bk['L']), R=g(Bk['R']), gsite=g(Bk['g']), k=k))
    info = dict(A=A, h=h, N=N, n=n, hb=hb, J=J, bridges=bridges, centre=None)
    W5 = 5 * (h // 5)                                                          # filled centre: floor(h/5) bars per row
    if centre and W5 > 0:
        t0, comps, role = bars.build_grid(W5, h, dressed=dressed_centre)
        gi = lambda i: (h + i // W5) * N + (h + i % W5)
        for s, S, c in t0:
            X = np.zeros(n, np.uint8); Z = np.zeros(n, np.uint8); X[gi(s)] = 1; Z[[gi(q) for q in S]] = 1
            terms.append((X, Z, c))
        info['centre'] = dict(W=W5, Hg=h, map=[gi(i) for i in range(W5 * h)], bars=len(comps))
    return terms, info

def logp_exact(info, beta, x):
    """p(x) = prod_bridges (1 + tanh(beta h_b)^2 z_L z_R)/4 * p_centre(x_centre) * 2^{-(other sites)}"""
    eps = np.tanh(beta * info['hb']) ** 2; lp = 0.0; nfree = info['n']
    for b in info['bridges']:
        lp += np.log(1 + eps * (1 - 2 * x[b['L']]) * (1 - 2 * x[b['R']]))
    if info['centre'] is not None:
        E = bars.Exact(info['centre']['W'], info['centre']['Hg'], beta); xc = np.array([x[i] for i in info['centre']['map']])
        lp += E.logp(xc); nfree -= len(xc)
    return lp - nfree * np.log(2)
