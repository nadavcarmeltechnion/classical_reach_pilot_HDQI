"""The frame U of the appendix: CZ on every nearest-neighbour edge of the N x N grid.
U (c X^x Z^z) U^dag = c (-1)^{e(x)} X^x Z^{z + Gamma x}, Gamma the grid adjacency, e(x) the number of grid edges inside supp x."""
import numpy as np, family

def grid_adj(N):
    G = np.zeros((N * N, N * N), np.uint8)
    for r in range(N):
        for c in range(N):
            i = r * N + c
            if c + 1 < N: G[i, i + 1] = G[i + 1, i] = 1
            if r + 1 < N: G[i, i + N] = G[i + N, i] = 1
    return G

def dress(terms, G):
    nb = [np.flatnonzero(G[i]) for i in range(G.shape[0])]
    out = []
    for x, z, c in terms:
        xs = np.flatnonzero(x); z2 = z.copy(); e = 0; xset = set(xs.tolist())
        for i in xs:
            z2[nb[i]] ^= 1; e += sum(1 for j in nb[i] if j in xset)
        out.append((x.copy(), z2, c * (-1) ** (e // 2)))
    return out

def build(A, centre=True, **kw):
    terms, info = family.build(A, centre=centre, **kw)
    info['dressed'] = True
    return dress(terms, grid_adj(info['N'])), info
