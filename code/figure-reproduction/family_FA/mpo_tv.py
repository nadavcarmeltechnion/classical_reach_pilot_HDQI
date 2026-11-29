"""MPO purification at bond chi: wall time of set-up + 10^3 samples, and the total variation distance
TV(p_MPO, p) = E_{x~p}[max(0, 1 - p_MPO(x)/p(x))] estimated with exact samples of p,
where p = prod_bridges (1 + eps_b z_b z_b')/4 x uniform: the distribution of H without the bars, which the MPO leaves out). Usage: mpo_tv.py A beta chi [M]"""
import sys, time, json, numpy as np, mpo
A, beta, chi = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]); Ms = int(sys.argv[4]) if len(sys.argv) > 4 else 4000
rng = np.random.default_rng(0); t0 = time.perf_counter()
M, order, info = mpo.build(A, beta, chi); xs = [M.sample(rng) for _ in range(1000)]; t_run = time.perf_counter() - t0
def lnZ(M):                                   # ln sum_{x,x'} M(x,x')^2
    E = np.ones((1, 1)); ln = 0.0
    for t in M.T:
        E = mpo.ein('ab,apc,bpd->cd', E, t, t); mx = np.abs(E).max(); E /= mx; ln += np.log(mx)
    return ln + np.log(E[0, 0])
lz = lnZ(M); n = info['n']; eps = np.tanh(beta * info['hb']) ** 2
x = rng.integers(0, 2, (Ms, n)); lp = np.full(Ms, -(n - 8) * np.log(2))
for b in info['bridges']:                      # exact pair distribution (1 + eps z z')/4
    u = rng.random(Ms); same = u < (1 + eps) / 2; xl = rng.integers(0, 2, Ms)
    x[:, b['L']] = xl; x[:, b['R']] = np.where(same, xl, 1 - xl); lp += np.log(np.where(same, 1 + eps, 1 - eps) / 4)
lq = np.array([M.logp(xi[order]) for xi in x]) - lz
f = np.maximum(0, 1 - np.exp(lq - lp))
print(json.dumps(dict(A=A, n=n, beta=beta, chi=chi, t_total=t_run, maxbond=int(max(t.shape[2] for t in M.T)),
                      TV=float(f.mean()), TV_err=float(f.std() / np.sqrt(Ms)), TV_uniform=float(1 - (1 - eps / 2) ** 4))), flush=True)
