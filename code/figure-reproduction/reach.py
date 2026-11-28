"""Least polynomial degrees used in Fig. 1.

l_beta: least degree whose Chebyshev truncation of e^{-beta x/2} on [-K,K] has relative error <= delta
        (tail bound 2*sum_{k>l} I_k(a) e^{a}, a = beta K/2, the minimum of the function being e^{-a}).
l_t   : least degree whose Jacobi-Anger truncation of e^{-ixt} on [-K,K] has sup error <= eps,
        computed from the truncated polynomial itself (no upper bound).
Fig. 1(d) condition: d > 2 l_beta + 2 l_t + kQ + kR (classical correlator); d > 2 l_beta (HDQI, any t)."""
import numpy as np
from scipy.special import ive, jv
from scipy.optimize import minimize_scalar


def l_beta(bK, delta=1e-4):
    """Least l with sup_u |e^{-a u} - S_l(u)| e^{a u} <= delta, evaluated from the tail series
    (no forward summation, so no cancellation)."""
    a = bK/2
    if a == 0: return 0
    u = np.cos(np.linspace(0, np.pi, 1201)); th = np.arccos(u)
    kmax = int(a + 60*np.sqrt(a+1) + 80); k = np.arange(kmax)
    c = 2*(-1.0)**k*ive(k, a)                       # Chebyshev coeffs times e^{-a}
    T = np.cos(np.outer(k, th))                     # T_k(u)
    tails = np.cumsum((c[:, None]*T)[::-1], axis=0)[::-1]   # tails[j] = sum_{k>=j}
    with np.errstate(divide='ignore'):
        # sup over u of |tail(u)| e^{a} e^{a u}: take each u separately
        logrel = (np.log(np.abs(tails[1:]) + 1e-300) + a + a*u[None, :]).max(axis=1)
    return int(np.argmax(logrel <= np.log(delta)))


_TH = np.linspace(0, np.pi, 4001)
_cache = {}
def _sup_err(z, l):
    """sup over u in [-1,1] of |S_l(u) - e^{-i z u}|, S_l the degree-l Jacobi-Anger truncation
    S_l(u) = J_0(z) + 2 sum_{k=1}^{l} (-i)^k J_k(z) T_k(u); grid in theta = arccos u, then local refinement."""
    k = np.arange(1, l + 1)
    a = np.concatenate([[jv(0, z)], 2 * (-1j) ** k * jv(k, z)])
    f = lambda th: abs(np.cos(np.outer(np.atleast_1d(th), np.arange(l + 1))) @ a - np.exp(-1j * z * np.cos(th))).max()
    g = np.abs(np.cos(np.outer(_TH, np.arange(l + 1))) @ a - np.exp(-1j * z * np.cos(_TH)))
    best = g.max()
    h = _TH[1]
    for i in np.argsort(g)[-6:]:                                   # refine the largest grid maxima
        r = minimize_scalar(lambda t: -f(t), bounds=(max(0, _TH[i] - h), min(np.pi, _TH[i] + h)), method="bounded",
                            options={"xatol": 1e-12})
        best = max(best, -r.fun)
    return best


def l_t(tK, eps=1e-4):
    """Least degree l whose Jacobi-Anger truncation of e^{-ixt} on [-K,K] has sup error <= eps.
    Degrees with sqrt(2 sum_{k>l} J_k(Kt)^2) > eps are skipped: that quantity is the Chebyshev-weighted
    L2 norm of the truncation error, which never exceeds its sup, so those degrees cannot qualify."""
    key = (float(tK), float(eps))
    if key in _cache: return _cache[key]
    z = float(tK)
    if z == 0: return 0
    kmax = int(z + 40 * z ** (1 / 3) + 60)
    J2 = jv(np.arange(kmax + 1), z) ** 2
    tail2 = 2 * np.cumsum(J2[::-1])[::-1]                          # tail2[j] = 2 sum_{k>=j} J_k^2
    l = int(np.argmax(np.sqrt(tail2[1:]) <= eps))                  # first l with L2 lower bound <= eps
    while _sup_err(z, l) > eps:
        l += 1
    _cache[key] = l
    return l
