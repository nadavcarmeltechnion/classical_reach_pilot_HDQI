"""Fig. 5 (paper/figs/fig_FA_short.pdf), the figure of the appendix on the family F(A).
(a) F(3) on the 15 x 15 grid: arches, bridges, bars; (b) measured QMC sign against beta J (data/family_FA/qmc_*.jsonl);
(c) gamma = -ln<s>/n_b by exact diagonalization of one bar, J' = 0.7 J, with the small- and large-beta asymptotes;
(d) measured wall time for set-up + 10^3 samples (family_FA/walltime.py).
Run from the repository root: .venv/bin/python code/figure-reproduction/fig05_family_FA.py
Writes code/figure-reproduction/generated/fig05_family_FA.pdf and .png (about 2 s)."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
DATA, OUT = HERE.parents[1] / 'data' / 'family_FA', HERE / 'generated'
sys.path.insert(0, str(HERE / 'family_FA'))
import numpy as np, family, bridge
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.size': 9, 'xtick.labelsize': 8, 'ytick.labelsize': 8, 'legend.fontsize': 8, 'font.family': 'serif', 'mathtext.fontset': 'cm', 'axes.linewidth': 0.6})
INK, MUT, BR, BAR, IDLE, CZC = '#1f1f1e', '#8a887f', '#c8432a', '#1b9e6a', '#cfcfcf', '#e3e3e3'
A = 3; terms, info = family.build(A); N, h, n = info['N'], info['h'], info['n']
Bk = bridge.build(A); Wl = Bk['W']; ACOL = plt.cm.Blues(np.linspace(0.5, 0.95, A))
xy = lambda i: (i % N, -(i // N))
glob_ = lambda k, i: (lambda p: p[0] * N + p[1])(family.rot(i // Wl, i % Wl + 1, N, k))
used = np.zeros(n, bool)
for x, z, c in terms: used |= (x | z).astype(bool)
fig = plt.figure(figsize=(7.0, 2.3))
ax = fig.add_axes([0.0, 0.0, 0.215, 0.95]); bx = None; cx = None
dx = fig.add_axes([0.29, 0.2, 0.18, 0.73]); gx = fig.add_axes([0.55, 0.2, 0.18, 0.73]); wx = fig.add_axes([0.81, 0.2, 0.185, 0.73])
# (a)
for r in range(N):
    ax.plot([0, N - 1], [-r, -r], color=CZC, lw=0.6, zorder=0); ax.plot([r, r], [0, -(N - 1)], color=CZC, lw=0.6, zorder=0)
for k in range(4):
    for j, path in enumerate(Bk['paths']):
        P = np.array([xy(glob_(k, v)) for v in path]); ax.plot(P[:, 0], P[:, 1], '-', color=ACOL[j], lw=1.5, zorder=2)
    g, L, R = (glob_(k, Bk[s]) for s in ('g', 'L', 'R'))
    for s in (L, R): ax.plot(*zip(xy(g), xy(s)), '-', color=BR, lw=1.5, zorder=2)
cen = info['centre']
for b in range(cen['bars']):
    r, c0 = divmod(5 * b, cen['W']); P = np.array([xy(cen['map'][r * cen['W'] + c0 + t]) for t in range(5)])
    ax.plot(P[:, 0], P[:, 1], '-', color=BAR, lw=1.5, zorder=2)
for i in range(n): ax.plot(*xy(i), 'o', ms=1.6, color=INK if used[i] else IDLE, zorder=3)
for tx, ty, s in [(h - .5, 0.9, 'block 0'), (N + .1, -h + .5, '1'), (2 * h - .5, -N - .1, '2'), (-1.1, -2 * h + .5, '3')]:
    ax.text(tx, ty, s, ha='center', va='center', fontsize=8, color=MUT)
ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-1.8, N + 0.7); ax.set_ylim(-N - 0.7, 1.5)
fig.text(0.005, 0.99, '(a)', fontsize=10, va='top')
# (b) QMC average sign against beta J: measured only
from matplotlib.lines import Line2D
L = lambda f: [json.loads(l) for l in open(DATA / f) if l.strip()]
Qall = {}
for r in (r for f in ('qmc_scan.jsonl', 'qmc_long.jsonl') for r in L(f)):
    if r.get('sign') is None or r['sign'] <= 2 * r['err']: continue
    k = (r['A'], r['beta'])
    if k not in Qall or r['err'] < Qall[k]['err']: Qall[k] = r
Qall = list(Qall.values())
from params import params
hd = []
for a, col in [(3, '#6baed6'), (4, '#08306b')]:
    Q = sorted([r for r in Qall if r['A'] == a], key=lambda r: r['beta']); p = params(a)
    dx.errorbar([r['beta'] for r in Q], [r['sign'] for r in Q], yerr=[r['err'] for r in Q], fmt='s-', ms=3.5, color=col, mfc=col, lw=0.8, elinewidth=0.6, capsize=1, zorder=2)
    hd.append(Line2D([], [], color=col, marker='s', ms=3.5, lw=0.7, label=f"$n={p['n']}$"))
dx.set_xlabel(r'$\beta J$', labelpad=0); dx.set_xlabel(r'$\beta J$', labelpad=0); dx.set_yscale('log'); bmax = max(r['beta'] for r in Qall); dx.set_xlim(0, bmax + 0.15); dx.set_ylim(min(r['sign'] - r['err'] for r in Qall) / 2, 1.5)
dx.set_ylabel(r'QMC sign $\langle s\rangle$', labelpad=1)
dx.legend(handles=hd, fontsize=8, frameon=False, loc='lower left', handlelength=1.4, labelspacing=0.15, borderaxespad=0.2)
# (c) per-bar sign rate gamma(beta): exact diagonalization of the 5-qubit bar, with both asymptotes
from functools import reduce
Jb, Jp = 1.0, 0.7; Ep = np.sqrt(3 * Jb ** 2 + 4 * np.sqrt(2) * Jb * Jp + 4 * Jp ** 2); Dl = 3 * Jb + 2 * Jp - Ep; c4 = (3 * Jb ** 4 + 2 * Jb ** 2 * Jp ** 2) / 6
I2_, X2_, Z2_ = np.eye(2), np.array([[0, 1], [1., 0]]), np.diag([1., -1])
pl = lambda xs, zs: reduce(np.kron, [X2_ if k in xs else (Z2_ if k in zs else I2_) for k in range(5)])
bt = [(Jb, [0], []), (Jb, [1], [0]), (Jb, [2], [0, 1]), (Jp, [3], [0]), (Jp, [4], [0])]
Eb = np.linalg.eigvalsh(sum(c * pl(x, z) for c, x, z in bt)); cs = np.array([c for c, _, _ in bt])
lch = lambda x: np.abs(x) + np.log1p(np.exp(-2 * np.abs(x))) - np.log(2)
g_ed = lambda b: 5 * np.log(2) + lch(b * cs).sum() - (np.log(np.exp(-b * (Eb - Eb[0])).sum()) - b * Eb[0])
bs = np.geomspace(0.05, 20, 14); bb = np.geomspace(0.03, 30, 400); lo_, hi_ = bb[bb <= 1.5], bb[bb >= 2.5]
gx.loglog(lo_, c4 * lo_ ** 4, '--', lw=0.9, color='#2a6fdb'); gx.loglog(hi_, Dl * hi_ - 2 * np.log(2), '--', lw=0.9, color='#d1495b')
gx.loglog(bs, [g_ed(b) for b in bs], 'o', ms=3.5, mfc='none', mec='k', mew=0.7)
gx.text(0.04, 3e-3, r'$\propto\beta^4$', color='#2a6fdb', fontsize=9); gx.text(4, 0.02, r'$\propto\beta$', color='#d1495b', fontsize=9)
gx.set_xlim(0.03, 30); gx.set_ylim(1e-7, 60); gx.set_yticks([1e-6, 1e-3, 1]); gx.set_xlabel(r'$\beta J$', labelpad=1)
gx.set_ylabel(r'$\gamma=-\ln\langle s\rangle/n_b$', labelpad=1)
fig.text(0.478, 0.99, '(c)', fontsize=10, va='top')
fig.text(0.738, 0.99, '(d)', fontsize=10, va='top')
import walltime as W; W.draw(wx, legend=False)
wx.set_xticks([100, 1000, 10000]); wx.set_yticks([0.1, 10, 1000])
wx.text(900, 0.045, 'exact pilot', color='#1b7837', fontsize=8, ha='left', va='center')
wx.text(75, 180, 'MPO', color='#2166ac', fontsize=8, ha='left')
wx.text(330, 8, 'QMC', color='#b2182b', fontsize=8, ha='left')
fig.text(0.215, 0.99, '(b)', fontsize=10, va='top')
OUT.mkdir(exist_ok=True); out = str(OUT / 'fig05_family_FA')
fig.savefig(out + '.pdf'); fig.savefig(out + '.png', dpi=220); print('wrote', out + '.pdf')
