"""Wall time of set-up + 10^3 samples, one process per run, dressed F(A) (frame U_CZ). Usage: bench2.py method A beta [chi]
 exact : our sampler, exact pilot exp(-beta Hhat/2)|0> (allowed since d = inf), with the bars
 mpo   : MPO purification at bond chi, without the bars (the bar factors do not commute)
 qmc   : world-line QMC, with the bars; time until 10^3 decorrelated configurations and <s> to 10% (cap: env CAP, default 100 s)"""
import sys, time, json, resource, numpy as np, dress, family
method, A, beta = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]); chi = int(sys.argv[4]) if len(sys.argv) > 4 else 64
rng = np.random.default_rng(0); t0 = time.perf_counter(); r = dict(method=method, A=A, beta=beta)
if method == 'exact':
    from ours import Ours
    terms, info = dress.build(A); O = Ours(terms, info['n'], beta); xs = O.sample(rng, 1000)
    r.update(n=info['n'], dlogp=float(max(abs(O.logp(x.astype(np.int64)) - family.logp_exact(info, beta, x.astype(np.int64))) for x in xs[:10])))
elif method == 'mpo':
    import mpo
    M, order, info = mpo.build(A, beta, chi); xs = [M.sample(rng) for _ in range(1000)]; r.update(n=info['n'], chi=chi)
elif method == 'qmc':
    import qmc
    terms, info = dress.build(A); import os; q = qmc.run(terms, beta, float(os.environ.get('CAP', '100')), rng, ess=os.environ.get('ESS') == '1'); r.update(n=info['n'], **q)
    r['t_total'] = q['t']; print(json.dumps(r), flush=True); sys.exit()
r['t_total'] = time.perf_counter() - t0; r['peak_MB'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
print(json.dumps(r), flush=True)
