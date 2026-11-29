"""MPO purification sampler (RCM order, exact commuting factors, SVD truncation to chi), with chain-rule sampling
of p_MPO(x) ~ sum_x' M(x,x')^2."""
import numpy as np, scipy.linalg as sl, family, dress
_es = np.einsum
def ein(*a): return _es(*a, optimize=True)   # BLAS contraction order (same result)
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import reverse_cuthill_mckee
I2, X2, Z2 = np.eye(2), np.array([[0, 1], [1., 0]]), np.diag([1., -1])
def svd(M):
    try: return np.linalg.svd(M, full_matrices=False)
    except np.linalg.LinAlgError: return sl.svd(M, full_matrices=False, lapack_driver='gesvd')
def rcm_order(terms, n):
    Adj = np.zeros((n, n), np.uint8)
    for x, z, c in terms:
        s = np.flatnonzero(x | z); Adj[np.ix_(s, s)] = 1
    np.fill_diagonal(Adj, 0)
    return reverse_cuthill_mckee(csr_matrix(Adj), symmetric_mode=True)
class MPO:
    def __init__(self, n):
        self.T = [I2.reshape(1, 4, 1).copy() for _ in range(n)]; self.cen = 0
    def move(self, j):
        T = self.T
        while self.cen < j:
            i = self.cen; a, d, b = T[i].shape; Q, R = np.linalg.qr(T[i].reshape(a * d, b))
            T[i] = Q.reshape(a, d, -1); T[i + 1] = ein('ab,bdc->adc', R, T[i + 1]); self.cen += 1
        while self.cen > j:
            i = self.cen; a, d, b = T[i].shape; Q, R = np.linalg.qr(T[i].reshape(a, d * b).T)
            T[i] = Q.T.reshape(-1, d, b); T[i - 1] = ein('adb,cb->adc', T[i - 1], R); self.cen -= 1
    def apply(self, ops, cfac, sfac, chi):
        pos = dict(ops); lo, hi = min(pos), max(pos); T = self.T
        self.move(lo)
        for j in range(lo, hi + 1):
            P = pos.get(j, I2); t = T[j]; a, _, b = t.shape
            t4 = t.reshape(a, 2, 2, b); tI = t4; tP = ein('ot,atib->aoib', P, t4)
            if lo == hi:
                T[j] = (cfac * tI - sfac * tP).reshape(a, 4, b); continue
            if j == lo: new = np.concatenate([cfac * tI, -sfac * tP], axis=3)
            elif j == hi: new = np.concatenate([tI, tP], axis=0)
            else:
                new = np.zeros((2 * a, 2, 2, 2 * b)); new[:a, :, :, :b] = tI; new[a:, :, :, b:] = tP
            T[j] = new.reshape(new.shape[0], 4, new.shape[3])
        if lo == hi: return
        for j in range(lo, hi):
            a, d, b = T[j].shape; Q, R = np.linalg.qr(T[j].reshape(a * d, b))
            T[j] = Q.reshape(a, d, -1); T[j + 1] = ein('ab,bdc->adc', R, T[j + 1])
        for j in range(hi, lo, -1):
            a, d, b = T[j].shape; U, s, Vt = svd(T[j].reshape(a, d * b))
            k = max(1, min(chi, int((s > 1e-14 * s[0]).sum())))
            T[j] = Vt[:k].reshape(k, d, b); T[j - 1] = ein('adb,bc->adc', T[j - 1], U[:, :k] * s[:k])
        T[lo] /= np.linalg.norm(T[lo]); self.cen = lo
    def envs(self):
        """right environments R[i] = sum over sites >= i of both layers, all indices traced"""
        R = [None] * (len(self.T) + 1); R[-1] = np.ones((1, 1))
        for i in range(len(self.T) - 1, -1, -1):
            t = self.T[i]; E = ein('apb,cpd,bd->ac', t, t, R[i + 1]); R[i] = E / np.abs(E).max()
        self.R = R
    def sample(self, rng):
        L = np.ones((1, 1)); x = np.zeros(len(self.T), np.uint8)
        for i, t in enumerate(self.T):
            a, _, b = t.shape; t4 = t.reshape(a, 2, 2, b)
            Y = ein('ac,aoib->coib', L, t4)                       # (a', o, in, b)
            w = ein('coib,coid,bd->o', Y, t4, self.R[i + 1])
            p0 = w[0] / (w[0] + w[1]); o = 0 if rng.random() < p0 else 1; x[i] = o
            L = ein('cib,cid->bd', Y[:, o], t4[:, o]); L /= np.abs(L).max()
        return x
def build(A, beta, chi, dressed=True):
    terms, info = (dress.build if dressed else family.build)(A, centre=False); n = info['n']
    order = rcm_order(terms, n); pos = np.empty(n, int); pos[order] = np.arange(n)
    facs = []
    for x, z, c in terms:
        ops = [(int(pos[i]), (X2 if x[i] else I2) @ (Z2 if z[i] else I2)) for i in np.flatnonzero(x | z)]
        facs.append((min(p for p, _ in ops), ops, np.cosh(beta * c / 2), np.sinh(beta * c / 2)))
    facs.sort(key=lambda f: f[0])
    M = MPO(n)
    for _, ops, cf, sf in facs: M.apply(ops, cf, sf, chi)
    M.envs(); return M, order, info
if __name__ == '__main__':
    # check: undressed A=1 is exact at chi = 4; compare bridge correlation of samples with eps_b
    M, order, info = build(1, 1.0, 8, dressed=False); rng = np.random.default_rng(0)
    xs = np.array([M.sample(rng) for _ in range(20000)]); xg = np.empty(xs.shape, int); xg[:, order] = xs
    eps = np.tanh(info['hb']) ** 2
    print('undressed bridge <zLzR>/eps_b:', [float(np.mean((1 - 2 * xg[:, b['L']]) * (1 - 2 * xg[:, b['R']])) / eps) for b in info['bridges']])

def _logp(self, xo):
    """ln sum_{x'} M(x, x')^2 for x in MPO order """
    E = np.ones((1, 1)); ln = 0.0
    for t, xi in zip(self.T, xo):
        a, _, b = t.shape; v = t.reshape(a, 2, 2, b)[:, xi]
        E = ein('ac,asb,csd->bd', E, v, v); mx = np.abs(E).max(); E /= mx; ln += np.log(mx)
    return ln + np.log(E[0, 0])
MPO.logp = _logp

def bridge_ratios(M, order, info, beta, seed=0):
    """for each bridge: <z_b z_b'> of p_MPO at fixed random other bits, divided by eps_b = tanh^2(beta J_b) (exact: 1)"""
    n = info['n']; pos = np.empty(n, int); pos[order] = np.arange(n); eps = np.tanh(beta * info['hb']) ** 2; out = []
    for b in info['bridges']:
        x = np.random.default_rng(seed + b['k']).integers(0, 2, n); lv = []
        for xl in (0, 1):
            for xr in (0, 1):
                x[b['L']], x[b['R']] = xl, xr; lv.append(M.logp(x[order]))
        lv = np.array(lv); w = np.exp(lv - lv.max()); out.append(float((w * np.array([1, -1, -1, 1])).sum() / w.sum() / eps))
    return out
