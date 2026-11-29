"""Bars of the family F(A), Eq. (FA-bar):
H_bar = J (X_a + Z_a X_p + Z_a Z_p X_t) + J' (Z_a X_q + Z_a X_r),  J = 1, J' = 0.7,
on rows of five sites a, p, t, q, r of a W x Hgt grid (W a multiple of 5), site (r, c) -> r W + c.
Exact: log p(x) of the bars' Gibbs distribution, one bar at a time (the bars act on disjoint sites)."""
import numpy as np
from functools import reduce
from scipy.linalg import expm

J, h = 1.0, 0.7

def bars(W, Hgt):
    assert W % 5 == 0
    return [(r, j) for r in range(Hgt) for j in range(W // 5)]

def build_grid(W, Hgt, dressed=True):
    """returns terms (s, S, c) meaning c X_s Z^S, comps (term indices of each bar), role (sites a, p, t, q, r of each bar)"""
    site = lambda r, c: r * W + c
    B = bars(W, Hgt)
    role = {(r, j): dict(zip('aptqr', [site(r, 5 * j + k) for k in range(5)])) for (r, j) in B}
    terms, comps = [], []
    for b in B:
        R = role[b]
        a = R['a']
        idx = len(terms)
        terms += [(a, frozenset(), J), (R['p'], frozenset([a]), J), (R['t'], frozenset([a, R['p']]), J),
                  (R['q'], frozenset([a]), h), (R['r'], frozenset([a]), h)]
        comps.append(list(range(idx, idx + 5)))
    if dressed:
        nb = lambda i: {site(r, c) for r, c in [(i // W + 1, i % W), (i // W - 1, i % W), (i // W, i % W + 1), (i // W, i % W - 1)]
                        if 0 <= r < Hgt and 0 <= c < W}
        terms = [(s, S ^ nb(s), c) for (s, S, c) in terms]
    return terms, comps, role

I2, X2, Z2 = np.eye(2), np.array([[0, 1], [1, 0.]]), np.diag([1., -1])

def term_mat(t, sites):
    s, S, c = t
    ops = [X2 if q == s else (Z2 if q in S else I2) for q in sites]
    return c * reduce(np.kron, ops)

class Exact:
    def __init__(self, W, Hgt, beta):
        terms0, comps, role = build_grid(W, Hgt, dressed=False)
        self.items = []
        for b, comp in zip(bars(W, Hgt), comps):
            sites = [role[b][k] for k in 'aptqr']
            Hc = sum(term_mat(terms0[k], sites) for k in comp)
            self.items.append((sites, expm(-beta * Hc)))
        self.logZ = sum(np.log(np.trace(O)) for _, O in self.items)

    def logp(self, x):
        v = 0.0
        for sites, O in self.items:
            i = int(''.join(str(x[s]) for s in sites), 2)
            v += np.log(O[i, i])
        return v - self.logZ
