"""Our sampler (Sec. V B) for d = infinity and small anticommutation components, built only from the Pauli list:
the exact pilot state exp(-beta Hhat/2)|0>, one component at a time.
terms: (xvec, zvec, c) meaning c X^x Z^z (X left of Z on each site)."""
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components

def f2_rref(A):
    A = A.copy() % 2; piv = []; r = 0
    for c in range(A.shape[1]):
        p = np.nonzero(A[r:, c])[0]
        if len(p) == 0: continue
        p = r + p[0]; A[[r, p]] = A[[p, r]]
        rows = np.nonzero(A[:, c])[0]; rows = rows[rows != r]; A[rows] ^= A[r]
        piv.append(c); r += 1
        if r == A.shape[0]: break
    return A[:r], piv

def f2_kernel(A):
    """basis (rows) of {x : A x = 0}"""
    R, piv = f2_rref(A); n = A.shape[1]; free = [c for c in range(n) if c not in piv]
    K = np.zeros((len(free), n), dtype=np.uint8)
    for t, f in enumerate(free):
        K[t, f] = 1
        for i, p in enumerate(piv): K[t, p] = R[i, f]
    return K

X2, Z2, I2 = np.array([[0, 1], [1, 0.]]), np.diag([1., -1]), np.eye(2)
def kron_list(ops):
    out = np.ones((1, 1))
    for o in ops: out = np.kron(out, o)
    return out

class Ours:
    def __init__(self, terms, n, beta):
        m = len(terms); self.n, self.m = n, m
        c = np.array([t[2] for t in terms], float)
        Xp = np.array([t[0] for t in terms], np.uint8); Zp = np.array([t[1] for t in terms], np.uint8)
        self.Xp, self.Zp = Xp, Zp
        A = ((Xp.astype(np.float32) @ Zp.T.astype(np.float32) + Zp.astype(np.float32) @ Xp.T.astype(np.float32)) % 2).astype(np.uint8)
        ncomp, lab = connected_components(csr_matrix(A), directed=False)
        self.comps = [np.nonzero(lab == k)[0] for k in range(ncomp)]
        self.tab = []
        for comp in self.comps:
            q = len(comp); Ls = []
            for a, i in enumerate(comp):
                ops = [X2 if b == a else (Z2 if A[i, comp[b]] and b < a else I2) for b in range(q)]
                Ls.append(kron_list(ops))
            Hc = sum(c[i] * L for i, L in zip(comp, Ls))
            ev, V = np.linalg.eigh(Hc)
            w = V @ (np.exp(-beta / 2 * (ev - ev[0])) * V[0])
            w /= np.linalg.norm(w)
            tab = np.empty(2 ** q)
            for pat in range(2 ** q):
                O = np.eye(2 ** q)
                for a in range(q):
                    if (pat >> a) & 1: O = O @ Ls[a]
                tab[pat] = w @ O @ w
            self.tab.append(tab)
        Kb = f2_kernel(Xp.T)
        self.k = Kb.shape[0]; self.Kb = Kb
        Vb = (Kb.astype(np.int64) @ Zp % 2).astype(np.uint8)
        assert f2_rref(Vb)[0].shape[0] == self.k, "v map not injective (d < inf?)"
        self.M = Vb
        a = ((np.arange(2 ** self.k)[:, None] >> np.arange(self.k)) & 1).astype(np.int64)
        Q = np.triu(((Zp.astype(np.float32) @ Xp.T.astype(np.float32)) % 2).astype(np.int64), 1)
        G = Kb.astype(np.int64) @ Q @ Kb.T.astype(np.int64)
        alpha = 1 - 2 * (np.einsum('ai,ij,aj->a', a, G, a) % 2)
        val = np.ones(2 ** self.k)
        for comp, tab in zip(self.comps, self.tab):
            Kc = Kb[:, comp].astype(np.int64)
            if not Kc.any(): continue
            pat = (((a @ Kc) % 2) << np.arange(len(comp))).sum(1)
            val *= tab[pat]
        Zv = val * alpha
        q = Zv.copy(); h = 1
        while h < len(q):
            q = q.reshape(-1, 2, h); q = np.stack([q[:, 0] + q[:, 1], q[:, 0] - q[:, 1]], 1).reshape(-1); h *= 2
        self.q = np.clip(q / 2 ** self.k, 0, None); self.q /= self.q.sum(); self.Zv = Zv

    def logp(self, x):
        s = (self.M.astype(np.int64) @ x) % 2
        return (self.k - self.n) * np.log(2) + np.log(self.q[int((s << np.arange(self.k)).sum())])

def _sample(self, rng, nsamp):
    """s ~ q; x uniform on {Mx = s}: free bits random, pivot bits from the RREF of [M | 1]."""
    out = np.zeros((nsamp, self.n), np.uint8)
    idx = rng.choice(len(self.q), size=nsamp, p=self.q)
    S = ((idx[:, None] >> np.arange(self.k)) & 1).astype(np.uint8)
    aug, piv = f2_rref(np.hstack([self.M, np.eye(self.k, dtype=np.uint8)]))
    R, E = aug[:, :self.n], aug[:, self.n:]
    free = np.setdiff1d(np.arange(self.n), piv[:self.k])
    for t in range(nsamp):
        x = np.zeros(self.n, np.uint8); x[free] = rng.integers(0, 2, len(free))
        rhs = (E.astype(np.int64) @ S[t]) % 2
        for i, p in enumerate(piv[:self.k]):
            x[p] = (rhs[i] + R[i, free].astype(np.int64) @ x[free]) % 2
        out[t] = x
    return out
Ours.sample = _sample
