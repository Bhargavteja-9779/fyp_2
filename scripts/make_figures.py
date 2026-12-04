#!/usr/bin/env python3
"""H.1: build figures ONLY from results/ (and the analysis panel for the descriptive figure).
Output: figures/figN_*.png (300 dpi, 180 mm wide) and .tif. Palette: validated categorical
slots 1-3 (blue, orange, aqua) with distinct marker shapes as secondary encoding."""
import json
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
M = json.load(open(os.path.join(ROOT, "results", "metrics.json")))
OUT = os.path.join(ROOT, "figures")
os.makedirs(OUT, exist_ok=True)
C1, C2, C3 = "#257de0", "#f47230", "#00b894"
INK, INK2, GRID = "#191919", "#666666", "#e5e5e5"
MM = 1 / 25.4
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "axes.edgecolor": INK2, "axes.labelcolor": INK,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.5, "legend.frameon": False,
                     "lines.linewidth": 1.5, "savefig.dpi": 300, "axes.axisbelow": True})
LABEL = {"MRSA": "MRSA", "3GCREC": "E. coli 3GC-R", "CRKP": "K. pneumoniae carbapenem-R",
         "FQREC": "E. coli FQ-R", "3GCRKP": "K. pneumoniae 3GC-R", "CRPA": "P. aeruginosa carbapenem-R",
         "CRACI": "Acinetobacter carbapenem-R", "VREFM": "E. faecium vancomycin-R"}


def save(fig, name):
    from PIL import Image
    fig.savefig(os.path.join(OUT, f"{name}.png"), bbox_inches="tight")
    png = os.path.join(OUT, f"{name}.png")
    Image.open(png).convert("RGB").save(os.path.join(OUT, f"{name}.tif"), compression="tiff_lzw", dpi=(300, 300))
    plt.close(fig)


def panel_labels(axes):
    # letter is prefixed to the (left-aligned) title so that it can never overlap it
    for lab, ax in zip("ABCDEFGH", axes):
        title = ax.get_title()
        ax.set_title(f"{lab}   {title}" if title else lab, loc="left", fontsize=8, fontweight="bold", color=INK)
        ax.set_title("")


# Figure 1: study flow ----------------------------------------------------------------
f = M["flow"]
boxes = [f"EARS-Net country-year-pathogen rows\n(30 countries excl. Liechtenstein, 2000–2025): {f['ears_rows_all']}",
         f"Within 2005–2024: {f['after_year_window']}",
         f"≥ 30 tested isolates: {f['after_min_isolates']}",
         f"Matched to ESAC-Net total consumption: {f['after_merge_consumption']}",
         f"Consumption available for lags 0–2: {f['after_complete_lags']}",
         f"Series with ≥ 8 development years: {f['after_min_dev_years']}"]
fig, ax = plt.subplots(figsize=(85 * MM, 105 * MM))
ax.axis("off")
for i, t in enumerate(boxes):
    y = 1 - i * 0.17
    ax.text(0.5, y, t, ha="center", va="center", fontsize=7, color=INK,
            bbox={"boxstyle": "round,pad=0.4", "fc": "white", "ec": INK2, "lw": 0.8})
    if i:
        ax.annotate("", xy=(0.5, y + 0.05), xytext=(0.5, y + 0.12), arrowprops={"arrowstyle": "-|>", "color": INK2, "lw": 0.8})
ax.text(0.5, 1 - 6 * 0.17 + 0.02, f"Countries analysed for target combinations: 20 of 30\n(excluded: {M['countries']['excluded_primary']})\nDevelopment 2005–2019  |  held-out test 2020–2024",
        ha="center", va="center", fontsize=7, color=INK2)
ax.set_ylim(-0.1, 1.08)
save(fig, "fig1_flow")

# Figure 2: forest plot of associations ----------------------------------------------
CLASS = {"MRSA": "class_J01C", "3GCREC": "class_J01D", "CRKP": "class_J01D", "3GCRKP": "class_J01D", "FQREC": "class_J01M"}
pairs = [p for p in LABEL if f"assoc.{p}" in M]
fig, ax = plt.subplots(figsize=(134 * MM, 105 * MM))
ys = np.arange(len(pairs))[::-1]
for y, p in zip(ys, pairs):
    a = M[f"assoc.{p}"]
    ax.errorbar(a["beta_cum"], y + 0.22, xerr=[[a["beta_cum"] - a["boot_lo"]], [a["boot_hi"] - a["beta_cum"]]], fmt="o",
                color=C1, ms=5, capsize=0, lw=1.5, label="Total J01, EU (cluster bootstrap 95% CI)" if y == ys[0] else None)
    c = M.get(f"sens.{CLASS[p]}.{p}") if p in CLASS else None
    if c and "beta_cum" in c:
        ax.errorbar(c["beta_cum"], y, xerr=[[c["beta_cum"] - c["lo"]], [c["hi"] - c["beta_cum"]]], fmt="s", color=C2, ms=5,
                    capsize=0, lw=1.5, label="Class-specific, EU (cluster-robust 95% CI)" if p == "MRSA" else None)
    g = M.get(f"glass.{p}")
    if g:
        ax.errorbar(g["beta_cum"], y - 0.22, xerr=[[g["beta_cum"] - g["boot_lo"]], [g["boot_hi"] - g["beta_cum"]]], fmt="D",
                    color=C3, ms=5, capsize=0, lw=1.5, label="Total, non-EU WHO GLASS (cluster bootstrap 95% CI)" if p == "MRSA" else None)
ax.axvline(0, color=INK2, lw=0.8)
ax.set_yticks(ys, [LABEL[p] for p in pairs])
ax.set_xlabel(r"Cumulative coefficient $\beta_{cum}$ (change in log-odds of resistance per unit change in log consumption)")
ax.set_xlim(-8, 11)
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=2, fontsize=6.5, frameon=False)
ax.grid(axis="y", visible=False)
save(fig, "fig2_associations")

# Figure 3: specification curve vs required coefficient -------------------------------
mv = pd.read_csv(os.path.join(ROOT, "results", "multiverse_specs.csv")).dropna(subset=["est"])
fig, axes = plt.subplots(1, 3, figsize=(170 * MM, 70 * MM))
for ax, p in zip(axes, prim := ["MRSA", "3GCREC", "CRKP"]):
    d = mv[mv["pair"] == p].sort_values("est").reset_index(drop=True)
    bstar = M[f"a1.required.{p}"]["beta_star"]
    prim_mask = (d["exposure"] == "J01_total") & (d["estimator"] == "fe_w") & (d["lags"] == 2) & (d["sample"] == "primary")
    ylo, yhi = max(d["lo"].min(), -6) - 0.5, min(d["hi"].max(), 12) + 0.5
    ax.vlines(d.index, d["lo"].clip(lower=ylo), d["hi"].clip(upper=yhi), color=C1, alpha=0.6, lw=1)
    cl_hi, cl_lo = d["hi"] > yhi, d["lo"] < ylo
    ax.scatter(d.index[cl_hi], [yhi] * int(cl_hi.sum()), marker="^", s=12, color=INK2, zorder=5, clip_on=False,
               label="Interval truncated at axis limit")
    ax.scatter(d.index[cl_lo], [ylo] * int(cl_lo.sum()), marker="v", s=12, color=INK2, zorder=5, clip_on=False)
    tot = d["exposure"] == "J01_total"
    ax.scatter(d.index[tot], d.loc[tot, "est"], s=10, color=C1, zorder=3, label="Total consumption (95% CI)")
    ax.scatter(d.index[~tot], d.loc[~tot, "est"], s=10, marker="^", color=C3, zorder=3, label="Community, hospital or class-specific")
    ax.scatter(d.index[prim_mask], d.loc[prim_mask, "est"], s=30, marker="D", color=C2, zorder=4, label="Primary specification")
    ax.axhline(bstar, color=INK, lw=1.5, ls="--", label="Required coefficient β*")
    ax.axhline(0, color=INK2, lw=0.8)
    ax.set_title(f"{LABEL[p]}\nβ* = {bstar:.2f}", fontsize=8)
    ax.set_xlabel("Specifications, ranked by estimate")
    ax.set_ylim(ylo, yhi)
axes[0].set_ylabel(r"$\beta_{cum}$ (log-odds per unit log consumption)")
panel_labels(axes)
h, lab = axes[0].get_legend_handles_labels()
fig.legend(h, lab, loc="lower center", ncol=3, fontsize=6.5, bbox_to_anchor=(0.5, -0.1))
for ax in axes:
    ax.grid(axis="x", visible=False)
fig.tight_layout()
save(fig, "fig3_specification_curve")

# Figure 4: locked test accuracy -----------------------------------------------------
NAMES = {"M0": "Persistence", "M1": "Linear trend", "M2": "Exp. smoothing", "M3": "FE, no consumption",
         "M4": "Gradient boosting", "M5": "FE + consumption", "M6": "FE + asym. consumption"}
fig, axes = plt.subplots(1, 3, figsize=(170 * MM, 70 * MM), sharey=True)
for ax, p in zip(axes, prim):
    vals = [M[f"test.{p}.{m}"]["mae_pp"] for m in NAMES]
    cols = [C2 if m in ("M4", "M5", "M6") else C1 for m in NAMES]
    ax.barh(range(len(NAMES))[::-1], vals, color=cols, height=0.6)
    for k, v in enumerate(vals):
        ax.text(v + 0.05, len(NAMES) - 1 - k, f"{v:.2f}", va="center", fontsize=6.5, color=INK)
    ax.set_title(LABEL[p], fontsize=8, color=INK)
    ax.set_xlabel("MAE, percentage points")
    ax.grid(axis="y", visible=False)
axes[0].set_yticks(range(len(NAMES))[::-1], list(NAMES.values()))
panel_labels(axes)
from matplotlib.patches import Patch
fig.legend(handles=[Patch(color=C1, label="Consumption-free models"), Patch(color=C2, label="Models using consumption (incl. gradient boosting)")],
           loc="upper center", ncol=2, fontsize=7, bbox_to_anchor=(0.55, 1.08))
save(fig, "fig4_locked_test")

# Figure 5: descriptive trends (analysis panel) ---------------------------------------
from amrtargets.data.load import load_ears, load_esac  # noqa: E402
from amrtargets.preprocessing.panel import build_panel  # noqa: E402

panel, _ = build_panel(load_ears(), load_esac())
fig, axes = plt.subplots(2, 2, figsize=(170 * MM, 110 * MM))
axes = axes.ravel()
cons = panel.drop_duplicates(["country", "year"])
keep_years = list(range(2010, 2025))  # fixed window: 14-15 countries observed in every year (R04-11)
cons = cons[cons["year"].isin(keep_years)]


def balanced(d, col):
    """Keep only countries observed in every plotted year (fixed composition; R04-11)."""
    d = d.dropna(subset=[col])
    n = d.groupby("country")["year"].nunique()
    return d[d["country"].isin(n[n == len(keep_years)].index)]


cons = balanced(cons, "ddd")
FIG5_N = {"J01": cons["country"].nunique()}
q = cons.groupby("year")["ddd"].quantile([0.25, 0.5, 0.75]).unstack()
axes[0].fill_between(q.index, q[0.25], q[0.75], color=C1, alpha=0.2, lw=0)
axes[0].plot(q.index, q[0.5], color=C1)
axes[0].set_title(f"Total J01 (n = {FIG5_N['J01']})", fontsize=8)
axes[0].set_ylabel("DDD per 1 000 inhabitants per day")
for ax, p, col in zip(axes[1:], prim, (C1, C1, C1)):
    d = balanced(panel[(panel["pair"] == p) & panel["year"].isin(keep_years)], "p")
    FIG5_N[p] = d["country"].nunique()
    q = d.groupby("year")["p"].quantile([0.25, 0.5, 0.75]).unstack() * 100
    ax.fill_between(q.index, q[0.25], q[0.75], color=col, alpha=0.2, lw=0)
    ax.plot(q.index, q[0.5], color=col)
    ax.set_title(f"{LABEL[p]} (n = {FIG5_N[p]})", fontsize=8)
    ax.set_ylabel("% resistant")
for ax in axes:
    ax.axvspan(2019.5, 2024.5, color=GRID, alpha=0.6, lw=0)
    ax.set_xlabel("Year")
    ax.set_xticks([2010, 2015, 2020, 2024])
panel_labels(axes)
fig.text(0.99, -0.01, "Median (line) and interquartile range (band) across a fixed set of n countries observed in every year 2010–2024; shaded: held-out test period",
         ha="right", fontsize=6.5, color=INK2)
fig.tight_layout()
save(fig, "fig5_trends")
# Figure S1: descriptive change 2019-2024 (A2.6) -----------------------------------
import glob as _g  # noqa: E402
dsc = pd.read_csv(_g.glob(os.path.join(ROOT, "results", "runs", "a2", "*", "seed_0", "predictions.csv"))[0])
fig, axes = plt.subplots(1, 3, figsize=(170 * MM, 60 * MM))
for ax, p in zip(axes, prim):
    d = dsc[dsc["pair"] == p]
    ax.scatter(d["dcons_pct"], d["dres_pp"], s=14, color=C1)
    for _, rr in d.iterrows():
        ax.annotate(rr["country"], (rr["dcons_pct"], rr["dres_pp"]), fontsize=5.5, color=INK2, xytext=(2, 2), textcoords="offset points")
    ax.axvline(-20, color=INK, ls="--", lw=1)
    ax.axhline(0, color=INK2, lw=0.8)
    ax.axvline(0, color=INK2, lw=0.8)
    ax.set_title(LABEL[p], fontsize=8)
axes[0].set_ylabel("Change in % resistant (pp)")
panel_labels(axes)
fig.tight_layout(rect=(0, 0.06, 1, 1))
fig.supxlabel("Change in total consumption 2019–2024 (%); dashed line: −20% (the EU target)", fontsize=8)
save(fig, "figS1_change_2019_2024")
print("figures:", sorted(x for x in os.listdir(OUT) if x.endswith(".png")))
