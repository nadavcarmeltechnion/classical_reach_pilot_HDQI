r"""Fig. 1 (paper/figs/frontier_wide_corr_optF.pdf): plots from data/fig01_frontier.npz.

(a) least d vs beta K at delta = 1e-4, (b) least d vs delta at beta K = tK = 10,
(c) largest beta on the ring at K = ||H||, (d) largest beta K/d vs tK/d for the correlators.
Panel (d) is computed here from table_betaK_max and reach.l_t; panels (a)-(c) are read from the npz.

Run from the repository root:
    .venv/bin/python code/figure-reproduction/fig01_frontier.py           # TeX text, as in the paper
    .venv/bin/python code/figure-reproduction/fig01_frontier.py --notex   # no LaTeX needed; fonts differ
Writes code/figure-reproduction/generated/fig01_frontier.pdf and .png.
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.patheffects as pe  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.ticker  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.cm import ScalarMappable  # noqa: E402
from matplotlib.colors import BoundaryNorm, ListedColormap  # noqa: E402
from matplotlib.legend_handler import HandlerTuple  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

from reach import l_t  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data/fig01_frontier.npz"
OUT = Path(__file__).resolve().parent / "generated"

DOUBLE_COLUMN_IN = 6.9
BLUE, ORANGE, VIOLET = "#2a78d6", "#eb6834", "#4a3aa7"
INK, INK2 = "#1a1a19", "#52514e"
GTINT = ["#9bdcc1", "#4fc296", "#1a9468", "#0c5e41"]          # k = 4, 32, 48, 64
VTINT = {50: "#c4bde6", 100: "#9a8fd3", 200: "#7062bd", 400: VIOLET}
BAND = "#f2f2f0"
HALO = [pe.withStroke(linewidth=2.5, foreground=BAND)]
FS = 6.0
KQR = 2                                                       # kappa_Q + kappa_R

RC = {
    "font.family": "serif",
    "font.serif": ["Computer Modern Roman", "Times New Roman", "DejaVu Serif"],
    "font.size": 9, "axes.labelsize": 9, "axes.titlesize": 9, "legend.fontsize": 8,
    "xtick.labelsize": 8, "ytick.labelsize": 8, "axes.linewidth": 0.8,
    "lines.linewidth": 1.2, "lines.markersize": 3.5,
    "xtick.direction": "in", "ytick.direction": "in", "xtick.top": True, "ytick.right": True,
    "xtick.minor.visible": True, "ytick.minor.visible": True,
    "legend.frameon": False, "figure.dpi": 300,
    "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
    "text.latex.preamble": r"\usepackage{amsmath}\usepackage{amssymb}",
    "hatch.linewidth": 0.5,
}


def bK_of(L, T):
    """Largest beta K at degree L (table_betaK_max), NaN where L is out of range."""
    L = np.asarray(L)
    out = np.full(L.shape, np.nan)
    ok = (L >= 0) & (L < len(T))
    out[ok] = T[L[ok]]
    return out


def bK_corr(d, tK, T):
    """Largest beta K with d > 2 l_beta + 2 l_t + kappa_Q + kappa_R."""
    lt = np.array([l_t(x) for x in np.atleast_1d(tK)])
    return bK_of((d - 1 - KQR - 2 * lt) // 2, T)


def discrete_cbar(ax, colors, labels, title, rect, side):
    sm = ScalarMappable(cmap=ListedColormap(colors),
                        norm=BoundaryNorm(np.arange(len(colors) + 1) - 0.5, len(colors)))
    cb = plt.colorbar(sm, cax=ax.inset_axes(rect), orientation="vertical", ticks=range(len(colors)))
    cb.ax.set_yticklabels(labels)
    left = side == "left"
    cb.ax.tick_params(labelsize=FS - 1, length=0, pad=1.5, left=left, right=not left,
                      labelleft=left, labelright=not left)
    cb.ax.minorticks_off()
    cb.outline.set_linewidth(0.4)
    cb.ax.set_title(title, fontsize=FS - 0.5, pad=1.5)


def band_text(ax, x, y, txt, fontsize, transform=None):
    t = ax.text(x, y, txt, fontsize=fontsize, va="center", color=INK,
                **({"transform": transform} if transform else {}))
    t.set_path_effects(HALO)
    t.set_clip_on(True)


def panel_a(ax, z, ks):
    """Least d versus beta K: d > 4l (orange), d > 2l + k (green), d > 2l (blue)."""
    bK = z["a_betaK"]
    ax.plot(bK, z["a_d_4l"], color=ORANGE, lw=1.1)
    for k, c in zip(ks, GTINT):
        ax.plot(bK, z[f"a_d_2l+{k}"], color=c, ls="-", lw=1.1)
    ax.plot(bK, z["a_d_2l"], color=BLUE, lw=1.1)
    box = dict(facecolor="white", edgecolor="none", pad=0.3)
    i = int(np.argmin(np.abs(bK - 37)))
    for key, txt, c, dy in (("4l", r"$4\ell$", ORANGE, 0), ("2l", r"$2\ell$", BLUE, -10)):
        ax.text(37, z[f"a_d_{key}"][i] + dy, txt, color=c, fontsize=FS - 0.5, ha="center",
                va="center", bbox=box)
    ax.set_xlim(0, 40)
    ax.set_ylim(0, 205)
    ax.set_xlabel(r"$\beta K$")
    ax.set_ylabel(r"least code distance $d$")
    discrete_cbar(ax, GTINT, [str(k) for k in ks], r"$k$", [0.07, 0.52, 0.045, 0.33], side="right")


def panel_b(ax, z):
    """Least d versus delta at beta K = tK = 10, for d > 2l (blue) and d > 4l (orange)."""
    dl = z["p_delta"]
    fams = [("p_gibbs", "o", r"$e^{-\beta x/2}$, relative"), ("p_propagator", "^", r"$e^{-ixt}$, sup")]
    for key, mk, _ in fams:
        for c, f in ((BLUE, 2), (ORANGE, 4)):
            ax.plot(dl, f * z[key] + 1, color=c, lw=0.9, marker=mk, ms=2.4, markevery=4,
                    mfc="white", mew=0.6)
    fam_h = [Line2D([], [], color=INK2, marker=mk, ms=2.6, mfc="white", mew=0.6, lw=0)
             for _, mk, _ in fams]
    ax.legend(fam_h, [f[2] for f in fams], loc="lower left", fontsize=FS - 0.6,
              borderaxespad=0.2, handletextpad=0.2)
    ax.set_xscale("log")
    ax.set_xlim(dl[0], dl[-1])
    ax.set_ylim(0, 135)
    ax.set_xticks([1e-10, 1e-6, 1e-2])
    ax.xaxis.set_minor_locator(matplotlib.ticker.NullLocator())
    ax.set_xlabel(r"polynomial error $\delta$")
    ax.set_ylabel(r"least code distance $d$", labelpad=1)


def panel_c(ax, z, ks):
    """Largest beta on the ring, d = 2m/3, K = ||H||."""
    m = z["d_m"]
    ax.plot(m, z["d_beta_2l"], color=BLUE, lw=1.1)
    ax.plot(m, z["d_beta_4l"], color=ORANGE, lw=1.1)
    for k, c in zip(ks, GTINT):
        ax.plot(m, z[f"d_beta_2l+{k}"], color=c, ls="-", lw=1.1)
    ax.axhspan(0.46, 0.54, facecolor=BAND, edgecolor="#cfcfcb", hatch="////", lw=0)
    band_text(ax, 12, 0.50, r"$d=\infty$: no condition caps $\beta$", FS)
    ax.text(440, 0.435, r"$d=2m/3$, exact access", fontsize=FS, ha="right", va="center", color=INK)
    b = z["d_beta_2l"]
    x = np.interp(0.30, np.nan_to_num(b, nan=-1), m)          # b rises with m
    ax.text(x - 6, 0.30, r"$2\ell$", color=BLUE, ha="right", va="center", fontsize=FS - 0.5,
            path_effects=[pe.withStroke(linewidth=2, foreground="white")])
    ax.text(440, 0.205, r"$4\ell$", color=ORANGE, ha="right", va="bottom", fontsize=FS - 0.5)
    ax.set_xlim(0, 450)
    ax.set_ylim(0, 0.54)
    ax.set_xlabel(r"number of Hamiltonian terms $m$")
    ax.set_ylabel(r"largest reachable $\beta$")


def panel_d(ax, z):
    """Largest beta K/d versus tK/d: correlators (violet, shade gives d) and HDQI at d = 400 (blue)."""
    T = z["table_betaK_max"]
    x = np.linspace(0, 0.5, 400)
    for d, c in VTINT.items():
        ax.plot(x, bK_corr(d, x * d, T) / d, color=c, lw=1.0)
    ds = list(VTINT)
    discrete_cbar(ax, list(VTINT.values()), [str(d) for d in ds], r"$d$", [0.84, 0.24, 0.045, 0.42],
                  side="left")
    hd = bK_of(np.array([399 // 2]), T)[0] / 400
    ax.axhline(hd, color=BLUE, lw=1.1)
    ax.text(0.49, hd + 0.01, r"HDQI, any $t$", color=BLUE, fontsize=FS - 0.8, ha="right", va="bottom")
    ax.axhspan(0.50, 0.58, facecolor=BAND, edgecolor="#cfcfcb", hatch="////", lw=0)
    band_text(ax, 0.03, 0.54, r"$d=\infty$: every $\beta,t$", FS - 0.4, ax.get_yaxis_transform())
    ax.set_xlim(0, 0.5)
    ax.set_ylim(0, 0.58)
    ax.set_xticks([0, 0.25, 0.5])
    ax.set_xlabel(r"$tK/d$")
    ax.set_ylabel(r"largest $\beta K/d$", labelpad=1)


def main():
    plt.rcParams.update(RC)
    from shutil import which
    plt.rcParams["text.usetex"] = "--notex" not in sys.argv and which("latex") is not None
    z = np.load(DATA, allow_pickle=False)
    ks = [int(k) for k in z["moments_k"]]
    fig, (ax_a, ax_b, ax_c, ax_d) = plt.subplots(1, 4, figsize=(DOUBLE_COLUMN_IN, 2.35))
    panel_a(ax_a, z, ks)
    panel_b(ax_b, z)
    panel_c(ax_c, z, ks)
    panel_d(ax_d, z)
    for ax, ttl in zip((ax_a, ax_b, ax_c, ax_d),
                       (r"(a) $\delta=10^{-4}$", r"(b) $\beta K=tK=10$",
                        r"(c) reach at $K=\|H\|$", r"(d) correlators")):
        ax.set_title(ttl, fontsize=FS + 1, loc="left", pad=3)
        ax.tick_params(labelsize=6.5)
        ax.xaxis.label.set_size(7.5)
        ax.yaxis.label.set_size(7.5)
    h = [Line2D([], [], color=BLUE, lw=1.1), tuple(Line2D([], [], color=c, lw=1.1) for c in GTINT),
         Line2D([], [], color=ORANGE, lw=1.1), Line2D([], [], color=VIOLET, lw=1.1)]
    lab = [r"$d>2\ell$: HDQI, every task; classical $Z$, TFD overlap",
           r"$d>2\ell+k$: classical energy moments $\langle H^{k}\rangle$, $k=" + ", ".join(map(str, ks)) + "$",
           r"$d>4\ell$: classical Pauli with $\vec\delta_0$ unknown, decoder",
           r"$d>2\ell_\beta+2\ell_t+2$: classical correlators, $\kappa_Q=\kappa_R=1$"]
    fig.legend(h, lab, loc="upper center", ncol=2, fontsize=FS, handlelength=4.2,
               handler_map={tuple: HandlerTuple(ndivide=None, pad=0.25)},
               bbox_to_anchor=(0.5, 1.0), borderaxespad=0.1, labelspacing=0.3, columnspacing=2.0)
    fig.tight_layout(rect=(0, 0, 1, 0.9), w_pad=0.9, h_pad=0.6)
    OUT.mkdir(exist_ok=True)
    fig.savefig(OUT / "fig01_frontier.pdf")
    fig.savefig(OUT / "fig01_frontier.png", dpi=250)
    print("wrote", OUT / "fig01_frontier.pdf")


if __name__ == "__main__":
    main()
