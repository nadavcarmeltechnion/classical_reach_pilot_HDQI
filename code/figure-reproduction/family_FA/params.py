"""Parameters of F(A): n = 9 h^2 qubits (h = A + 2), n_b = h floor(h/5) bars, m = 4 (2A^2 + 6A + 2) + 5 n_b terms,
K = sum |c_i|, N = 16; and gamma(beta) of Eq. (FA-sign) by exact diagonalization of one bar."""
import numpy as np, bridge
from functools import reduce

def params(A):
    h = A + 2; n = 9 * h * h; nb = h * (h // 5)
    blk = bridge.build(A, J=1.0, hb=0.15, spread=0.2, seed=3)['terms']
    m = 4 * len(blk) + 5 * nb; K = 4 * sum(abs(c) for *_, c in blk) + nb * (3 * 1.0 + 2 * 0.7)
    return dict(A=A, h=h, n=n, nb=nb, m=m, K=K, N=16)

I2, X, Z = np.eye(2), np.array([[0, 1], [1., 0]]), np.diag([1., -1])
def gamma(beta, J=1.0, Jp=0.7):
    """-ln[Tr e^{-beta H_bar} / prod_i 2 cosh(beta |c_i|)], bar sites a,p,t,q,r"""
    op = lambda d: reduce(np.kron, [d.get(s, I2) for s in 'aptqr'])
    H = J * (op({'a': X}) + op({'a': Z, 'p': X}) + op({'a': Z, 'p': Z, 't': X})) + Jp * (op({'a': Z, 'q': X}) + op({'a': Z, 'r': X}))
    ev = np.linalg.eigvalsh(H)
    return -(np.log(np.exp(-beta * (ev - ev.min())).sum()) - beta * ev.min() - sum(np.log(2 * np.cosh(beta * c)) for c in (J, J, J, Jp, Jp)))
