"""Three-asset figures (zovegalisib, tersolisib, SNV4818) in the style of zovegalisib_vs_tersolisib_sabcs2026."""
import pathlib, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from scipy.stats import beta, fisher_exact
FONTS = pathlib.Path(sys.argv[1]); OUT = pathlib.Path(sys.argv[2]); OUT.mkdir(exist_ok=True)
for t in FONTS.glob("*.ttf"): font_manager.fontManager.addfont(str(t))
PLUM, PLUM_MID, PLUM_LIGHT = "#442142", "#8A6E84", "#B7A6B6"
GOLD_DARK, GOLD_MID, GOLD = "#7A6843", "#998453", "#B4A87D"
TEAL, TEAL_LIGHT = "#1F6F78", "#7FB0B6"          # SNV4818 (colour added for the third asset)
NOTE, BACK, GRIDC = "#585858", "#8F8F8F", "#DDDEDF"
plt.rcParams.update({"font.family": ["Roboto Condensed", "DejaVu Sans"], "font.size": 7, "axes.labelsize": 8,
    "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.fontsize": 7, "axes.labelcolor": NOTE, "xtick.color": NOTE,
    "ytick.color": NOTE, "axes.edgecolor": BACK, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRIDC, "grid.linewidth": 0.6, "legend.frameon": False, "savefig.bbox": "tight",
    "axes.axisbelow": True, "savefig.dpi": 300})
def ci(x, n, level=0.95):
    a = 1 - level
    lo = 0.0 if x == 0 else beta.ppf(a / 2, x, n - x + 1); hi = 1.0 if x == n else beta.ppf(1 - a / 2, x + 1, n - x)
    return 100 * lo, 100 * hi
assert tuple(round(v, 1) for v in ci(15, 35)) == (26.3, 60.6)

def forest(rows, name, xmax, figsize):
    fig, ax = plt.subplots(figsize=figsize); n_rows = len(rows); ticks, labs, cols = [], [], []
    for i, r in enumerate(rows):
        y = n_rows - 1 - i
        if r[1] is None:
            ax.text(0.6, y - 0.12, r[0], fontsize=7.5, fontweight="bold", color=NOTE, va="center"); continue
        lab, x, n, c, tc, conf = r; pct = 100 * x / n; lo, hi = ci(x, n)
        ax.plot([lo, hi], [y, y], color=c, lw=1.4, solid_capstyle="butt")
        ax.plot(pct, y, "o", ms=7, mec=c, mfc=c if conf else "white", mew=1.6, zorder=3)
        ax.text(hi + 1.2, y, f"{pct:.0f}%", va="center", fontsize=7, color=tc)
        ticks.append(y); labs.append(lab); cols.append(tc)
    ax.set_yticks(ticks); ax.set_yticklabels(labs)
    for t, c in zip(ax.get_yticklabels(), cols): t.set_color(c)
    ax.set_xlim(0, xmax); ax.set_ylim(-0.6, n_rows - 0.4); ax.grid(axis="y", visible=False)
    ax.set_xlabel("Objective response rate, % (line: exact 95% CI)")
    ax.plot([], [], "o", mfc=NOTE, mec=NOTE, label="confirmed"); ax.plot([], [], "o", mfc="white", mec=NOTE, label="incl. unconfirmed\nor not stated")
    ax.legend(loc="lower right", fontsize=7, handlelength=1)
    fig.savefig(OUT / name); plt.close(fig)

# Figure 1: response rates by regimen
forest([
    ("With fulvestrant alone (doublet)", None),
    ("Zovegalisib 400 mg BID fed + fulv\nconfirmed (15/35, Jan 2026)", 15, 35, PLUM_MID, PLUM_MID, True),
    ("Zovegalisib 400 mg BID fed + fulv, 2L only\nas reported (11/21, Jan 2026)", 11, 21, PLUM_MID, PLUM_MID, False),
    ("Zovegalisib 600 mg BID fasted + fulv\nconfirmed (12/31, ASCO 2025)", 12, 31, PLUM_MID, PLUM_MID, True),
    ("SNV4818 60-140 mg QD + fulv\nconfirmed (6/11, May 2026)", 6, 11, TEAL, TEAL, True),
    ("Tersolisib + fulv\nas reported (11/31, ASCO 2026)", 11, 31, GOLD, GOLD_DARK, False),
    ("With a CDK4/6 or CDK4 inhibitor + endocrine (triplet)", None),
    ("Zovegalisib + atirmociclib + fulv\nconfirmed (13/34)", 13, 34, PLUM, PLUM, True),
    ("Zovegalisib + atirmociclib + fulv\nall responses (15/34)", 15, 34, PLUM, PLUM, False),
    ("Tersolisib 60 mg + ET + CDK4/6i\nconfirmed (15/70)", 15, 70, GOLD_MID, GOLD_DARK, True),
    ("Tersolisib 60 mg + ET + CDK4/6i\nall responses (18/70)", 18, 70, GOLD_MID, GOLD_DARK, False),
    ("Monotherapy", None),
    ("SNV4818 40-180 mg daily, all tumour types\nconfirmed (5/35, May 2026)", 5, 35, TEAL_LIGHT, TEAL, True),
], "fig1_orr_three_assets.png", 92, (5.3, 5.6))

def bars(cats, series, name, xmax, figsize, pct=True):
    fig, ax = plt.subplots(figsize=figsize); k = len(series); h = 0.8 / k
    for i, (lab, c, tc, vals) in enumerate(series):
        for j, v in enumerate(vals):
            y = len(cats) - 1 - j + (k / 2 - i - 0.5) * h
            if v is None: ax.text(0.8, y, "n.r.", va="center", fontsize=6, color=tc)
            else:
                ax.barh(y, max(v, 0.25), height=h * 0.88, color=c, label=lab if j == 0 else None)
                ax.text(v + xmax * 0.01, y, f"{v:g}", va="center", fontsize=6.5, color=tc)
    ax.set_yticks(range(len(cats))); ax.set_yticklabels(cats[::-1]); ax.set_xlim(0, xmax); ax.grid(axis="y", visible=False)
    ax.set_xlabel("% of patients"); ax.legend(loc="upper center", bbox_to_anchor=(0.4, -0.13), ncol=1, fontsize=7)
    fig.savefig(OUT / name); plt.close(fig)

# Figure 2: baseline
bars(["Prior CDK4/6 inhibitor", "Prior fulvestrant or SERD", "Prior chemotherapy or ADC", "3 or more prior lines", "Visceral metastases", "Prediabetes or diabetes"],
     [("Zovegalisib + fulv, 400 mg BID fed (n = 60)", PLUM_MID, PLUM_MID, [98.3, 43.3, 18.3, None, 71.7, 48.3]),
      ("Zovegalisib + atirmociclib + fulv (n = 62; median 2 prior lines)", PLUM, PLUM, [95.2, 58.1, 29.0, 21.0, 62.9, 46.8]),
      ("Tersolisib 60 mg + ET + CDK4/6i (n = 109; median 1 prior line, at most 2 allowed)", GOLD_MID, GOLD_DARK, [63.2, 34.5, 8.1, 0, 60.2, 51.6]),
      ("SNV4818 + fulv (n = 21; median 1 prior line, range 1 to 3)", TEAL, TEAL, [100, 28.6, None, None, None, 42.9])],
     "fig2_baseline_three_assets.png", 112, (5.3, 4.9))

# Figure 3: wild-type PI3K-alpha side effects
bars(["Hyperglycemia, any grade", "Hyperglycemia, grade 3+", "Rash, any grade", "Rash, grade 3+", "Stomatitis, any grade"],
     [("Zovegalisib + fulv, 400 mg BID fed (n = 60; related)", PLUM_MID, PLUM_MID, [43, 8, None, None, None]),
      ("Zovegalisib + fulv, 600 mg BID fasted (n = 64; related)", PLUM_LIGHT, PLUM_MID, [51.6, 3.1, 12.5, 1.6, 4.7]),
      ("Zovegalisib + atirmociclib + fulv (n = 62; related)", PLUM, PLUM, [23, 0, 34, 7, None]),
      ("Tersolisib 60 mg + ET + CDK4/6i (n = 109; all-cause)", GOLD_MID, GOLD_DARK, [19.3, 0, 9.2, 0, 17.4]),
      ("SNV4818 + fulv (n = 21; all-cause)", TEAL, TEAL, [33.3, 4.8, 19.0, 0, 14.3]),
      ("SNV4818 monotherapy (n = 41; all-cause)", TEAL_LIGHT, TEAL, [19.5, 7.3, 14.6, 0, 4.9])],
     "fig3_wt_side_effects_three_assets.png", 60, (5.3, 5.6))

# Figure 4: kinase vs non-kinase
def dom(rows, name):
    fig, ax = plt.subplots(figsize=(5.3, 6.2)); n_rows = len(rows); ticks, labs, cols = [], [], []
    for i, r in enumerate(rows):
        y = n_rows - 1 - i
        if r is None: continue
        if r[1] is None:
            ax.text(1, y, r[0], fontsize=7, color=r[2], va="center", style="italic"); continue
        lab, x, n, c, filled = r; pct = 100 * x / n; lo, hi = ci(x, n)
        ax.plot([lo, hi], [y, y], color=c, lw=1.4, solid_capstyle="butt"); ax.plot(pct, y, "o", ms=7, mec=c, mfc=c if filled else "white", mew=1.6, zorder=3)
        ax.text(hi + 1.2, y, f"{pct:.0f}% ({x}/{n})", va="center", fontsize=7, color=c); ticks.append(y); labs.append(lab); cols.append(c)
    ax.set_yticks(ticks); ax.set_yticklabels(labs)
    for t, c in zip(ax.get_yticklabels(), cols): t.set_color(c)
    ax.set_xlim(0, 125); ax.set_ylim(-0.6, n_rows - 0.4); ax.grid(axis="y", visible=False); ax.set_xlabel("Objective response rate, % (line: exact 95% CI)")
    fig.savefig(OUT / name); plt.close(fig)
dom([("Zovegalisib + fulv, 400 mg BID fed\nkinase", 12, 19, PLUM_MID, True), ("non-kinase", 3, 12, PLUM_MID, False), None,
     ("Zovegalisib + atirmociclib + fulv\nkinase", 8, 18, PLUM, True), ("non-kinase", 7, 16, PLUM, False), None,
     ("Tersolisib + ET + CDK4/6i, all doses\n(ctDNA subset) kinase", 26, 46, GOLD_DARK, True), ("helical", 11, 42, GOLD_DARK, False), None,
     ("SNV4818 + fulv (read from poster waterfall)\nH1047X alone", 4, 5, TEAL, True), ("double / other", 2, 5, TEAL_LIGHT, True), ("E542X/E545X alone", 0, 1, TEAL, False), None,
     ("SNV4818 monotherapy, all tumour types\nH1047X alone", 3, 18, TEAL, True), ("double / other", 2, 5, TEAL_LIGHT, True), ("E542X/E545X alone", 0, 12, TEAL, False)],
    "fig4_kinase_vs_nonkinase_three_assets.png")

p = lambda a, b: round(fisher_exact([[a[0], a[1] - a[0]], [b[0], b[1] - b[0]]])[1], 3)
print("Fisher p, SNV4818+fulv 6/11 vs zov 400 fed 15/35:", p((6, 11), (15, 35)), "| vs zov 2L 11/21:", p((6, 11), (11, 21)), "| vs terso+fulv 11/31:", p((6, 11), (11, 31)))
print("CI 6/11", ci(6, 11), "5/35", ci(5, 35), "11/31", ci(11, 31), "11/21", ci(11, 21))
print("Fisher SNV pooled H1047X-alone 7/23 vs helical-alone 0/13:", p((7,23),(0,13)), "| any H1047X-containing or double 11/33 vs 0/13:", p((11,33),(0,13)))
print(ci(0,13), ci(4,5), ci(0,12), ci(3,18))
