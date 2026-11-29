"""World-line (continuous-time path-integral) QMC in the computational basis, given only the Pauli list
(terms (x, z, c) = c X^x Z^z). Terms are grouped by X part u; the group matrix element of -H is
f_u(y) = sum_j -c_j (-1)^{z_j . y}, since X^u Z^z |y> = (-1)^{z.y} |y+u>. Moves (checked against exact
diagonalization in __main__): insertion/removal of a pair of kicks of one group, and bit flips of the initial state.
Configurations have weight |W| and sign s = sign W; estimates are reweighted by s.
Vectorized weights: states before each kick by cumulative XOR, all matrix elements at once."""
import numpy as np, time
from math import comb

class WorldLine:
    def __init__(self, terms, beta, rng):
        self.beta, self.rng = beta, rng; n = len(terms[0][0]); self.n = n
        groups = {}
        for i, (x, z, c) in enumerate(terms): groups.setdefault(x.tobytes(), []).append(i)
        G = len(groups); w = max(len(g) for g in groups.values())
        self.U = np.zeros((G, n), np.uint8); self.Wz = np.zeros((G, w, n), np.uint8); self.cf = np.zeros((G, w))
        for k, g in enumerate(groups.values()):
            self.U[k] = terms[g[0]][0]
            for t, j in enumerate(g): self.Wz[k, t] = terms[j][1]; self.cf[k, t] = -terms[j][2]
        self.G = G; self.x0 = rng.integers(0, 2, n).astype(np.uint8); self.ks = np.zeros(0, int); self.taus = np.zeros(0)
        self.logw, self.sign = 0.0, 1.0

    def weight(self, x0, ks):
        if len(ks) == 0: return 0.0, 1.0
        kicks = self.U[ks]
        X = np.bitwise_xor.accumulate(np.vstack([x0[None], kicks[:-1]]), axis=0)      # state before each kick
        par = np.einsum('jtn,jn->jt', self.Wz[ks].astype(np.int32), X.astype(np.int32)) & 1
        v = (self.cf[ks] * (1 - 2 * par)).sum(1)
        if np.any(v == 0): return -np.inf, 0.0
        return float(np.log(np.abs(v)).sum()), float(np.prod(np.sign(v)))

    def acc(self, lw, extra=1.0):
        return np.isfinite(lw) and self.rng.random() < np.exp(min(0.0, lw - self.logw)) * min(1.0, extra) \
            if False else (np.isfinite(lw) and self.rng.random() < np.exp(lw - self.logw) * extra)

    def sweep(self):
        for _ in range(self.G):
            k = self.rng.integers(self.G); mine = np.flatnonzero(self.ks == k); nk = len(mine)
            if self.rng.random() < 0.5:
                ta, tb = np.sort(self.rng.random(2) * self.beta)
                taus = np.concatenate([self.taus, [ta, tb]]); ks = np.concatenate([self.ks, [k, k]]); o = np.argsort(taus)
                taus, ks = taus[o], ks[o]; lw, s = self.weight(self.x0, ks)
                if self.acc(lw, self.beta ** 2 / (2 * comb(nk + 2, 2))): self.taus, self.ks, self.logw, self.sign = taus, ks, lw, s
            elif nk >= 2:
                a, b = self.rng.choice(mine, 2, replace=False); keep = np.ones(len(self.ks), bool); keep[[a, b]] = False
                lw, s = self.weight(self.x0, self.ks[keep])
                if self.acc(lw, 2 * comb(nk, 2) / self.beta ** 2):
                    self.taus, self.ks, self.logw, self.sign = self.taus[keep], self.ks[keep], lw, s
        for _ in range(self.n):
            j = self.rng.integers(self.n); x0 = self.x0.copy(); x0[j] ^= 1; lw, s = self.weight(x0, self.ks)
            if self.acc(lw): self.x0, self.logw, self.sign = x0, lw, s

def tau_int(y):
    y = np.asarray(y, float); N = len(y); var = y.var(); best = 1.0
    if var == 0: return 1.0
    for B in (8, 16, 32, 64, 128):
        if N // B < 4: break
        m = y[:N // B * B].reshape(-1, B).mean(1); best = max(best, 0.5 * B * m.var() / var)
    return best

def run(terms, beta, tmax, rng, therm=50, nsamp=1000, rel=0.1, ess=False):
    """Wall time until nsamp configurations spaced by 2 tau_int sweeps are collected and <s> has relative standard
    error <= rel (both needed to reweight nsamp samples). Returns the time, or None if tmax is reached first."""
    t0 = time.perf_counter(); wl = WorldLine(terms, beta, rng)
    for _ in range(therm): wl.sweep()
    S = []
    while time.perf_counter() - t0 < tmax:
        wl.sweep(); S.append(wl.sign)
        if len(S) >= 200 and len(S) % 50 == 0:
            tau = tau_int(S); m = np.mean(S); err = np.std(S) / np.sqrt(len(S) / (2 * tau))
            need = nsamp / m ** 2 if (ess and m > 0) else nsamp       # ess: effective sample size N_cfg <s>^2 >= nsamp
            if m > 0 and len(S) / (2 * tau) >= need and err <= rel * m:
                return dict(t=time.perf_counter() - t0, sweeps=len(S), sign=float(m), err=float(err), tau=float(tau))
    S = np.array(S); tau = tau_int(S) if len(S) > 8 else 1.0
    return dict(t=None, sweeps=len(S), sign=float(S.mean()) if len(S) else None,
                err=float(S.std() / np.sqrt(max(1, len(S) / (2 * tau)))) if len(S) else None, tau=float(tau))

if __name__ == '__main__':
    # validation against exact diagonalization: two bars (n = 10), -ln<s> = 0.582 at beta J = 1
    import bars
    tb, *_ = bars.build_grid(5, 2, dressed=False)
    terms = [(np.eye(10, dtype=np.uint8)[s], np.isin(np.arange(10), list(S)).astype(np.uint8), c) for s, S, c in tb]
    wl = WorldLine(terms, 1.0, np.random.default_rng(1)); [wl.sweep() for _ in range(500)]
    S = []
    for _ in range(20000): wl.sweep(); S.append(wl.sign)
    S = np.array(S); tau = tau_int(S)
    print('QMC <s> =', S.mean(), '+-', S.std() / np.sqrt(len(S) / (2 * tau)), ' ED:', np.exp(-0.582166))
