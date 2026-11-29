"""Panel (d) of the F(A) figure: measured wall time (set-up + 10^3 samples) on F(A) in the frame U, one core:
exact pilot sampler, QMC, MPO purification. Data in data/family_FA/: rerun_e.jsonl (exact), bench4Q.jsonl + rerun_q.jsonl (QMC, N_cfg <s>^2 >= 10^3, cap 1000 s),
bench3B.jsonl / bench3C.jsonl (MPO, chi = 64, bars left out, cap 1000 s). Runs that hit the cap are drawn at the cap
with an upward arrow."""
import json, numpy as np
from pathlib import Path
DATA = Path(__file__).resolve().parents[3] / 'data' / 'family_FA'
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.size': 9, 'xtick.labelsize': 8, 'ytick.labelsize': 8, 'legend.fontsize': 7.5, 'font.family': 'serif',
                     'mathtext.fontset': 'cm', 'axes.linewidth': 0.6, 'xtick.direction': 'in', 'ytick.direction': 'in',
                     'xtick.top': True, 'ytick.right': True})
L = lambda f: [json.loads(l) for l in open(DATA / f) if l.strip()]
CAP = 1000.0
n_of = {}                                             # n for capped runs that did not record it
for f in ('rerun_e.jsonl', 'bench3B.jsonl', 'bench3C.jsonl', 'bench4Q.jsonl', 'rerun_q.jsonl'):
    for r in L(f):
        if r.get('n'): n_of[r['A']] = r['n']
n_of.setdefault(13, 2025)

def series(rows):
    done = sorted([(r['n'], r['t_total']) for r in rows if r.get('t_total') is not None], key=lambda p: p[0])
    capped = sorted({n_of[r['A']] for r in rows if r.get('t_total') is None})
    return done, capped

qmc = {b: [r for r in L('bench4Q.jsonl') if r['beta'] == b and r['A'] <= 7] + [r for r in L('rerun_q.jsonl') if r['beta'] == b] for b in (0.3, 1.0)}
mpo = {0.3: L('bench3B.jsonl'), 1.0: L('bench3C.jsonl')}
mpo = {b: [r for r in v if r['method'] == 'mpo' and r['beta'] == b] for b, v in mpo.items()}
ex = {b: [r for r in L('rerun_e.jsonl') if r['beta'] == b] for b in (0.3, 1.0)}

def draw(ax, legend=True, ms=4):
    sty = {'exact': ('#1b7837', 'o', 'exact pilot state'), 'mpo': ('#2166ac', 's', r'MPO, $\chi=64$'), 'qmc': ('#b2182b', '^', 'QMC')}
    for key, data in (('exact', ex), ('mpo', mpo), ('qmc', qmc)):
        col, mk, lab = sty[key]
        for b, ls, fill in ((0.3, '--', 'none'), (1.0, '-', col)):
            done, capped = series(data[b])
            if done: ax.plot(*zip(*done), mk + ls, color=col, mfc=fill, mec=col, ms=4, lw=0.9)
            off = {'mpo': 0.9, 'qmc': 1.1, 'exact': 1.0}[key]
            for n in capped:
                n = n * off
                ax.plot(n, CAP, mk, color=col, mfc=fill, mec=col, ms=4)
                ax.annotate('', (n, CAP * 6), (n, CAP * 1.3), arrowprops=dict(arrowstyle='->', color=col, lw=0.8))
    ax.axhline(CAP, color='0.5', lw=0.6, ls=':')
    ax.set_xscale('log'); ax.set_yscale('log'); ax.set_xlim(60, 2e4); ax.set_ylim(0.03, 1e4)
    ax.set_xlabel('number of qubits $n$'); ax.set_ylabel('wall time (s)')
    from matplotlib.lines import Line2D
    h = [Line2D([], [], color=sty[k][0], marker=sty[k][1], ls='-', ms=4, lw=0.9, label=sty[k][2]) for k in ('exact', 'mpo', 'qmc')]
    h += [Line2D([], [], color='0.3', ls='-', marker='o', ms=4, label=r'$\beta J=1$'), Line2D([], [], color='0.3', ls='--', marker='o', mfc='none', ms=4, label=r'$\beta J=0.3$')]
    if legend: ax.legend(handles=h, frameon=False, loc='upper left', ncol=2, handlelength=1.8, columnspacing=0.8, labelspacing=0.2, borderaxespad=0.3)
