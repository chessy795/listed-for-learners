"""Figure 1: token coverage of held-out speech vs list size, learner list vs equal-size spoken list, per language."""
import json, os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, matplotlib.ticker as mt

D = os.path.dirname(os.path.abspath(__file__)) + '/../'
SETS = [('Chinese', 'GF 0025-2021', 'zh_results_aligned.json'), ('Japanese', 'JLPT N5–N1', 'ja_results.json'),
        ('Korean', 'NIKL levels 1–6', 'ko_results_nikl.json'), ('English', 'CEFR-J + Octanove', 'en_results.json')]
BLUE, ORANGE, INK, INK2, GRID = '#257de0', '#f47230', '#191919', '#6b6b6b', '#ececec'
plt.rcParams.update({'font.family': ['Segoe UI', 'DejaVu Sans'], 'font.size': 9, 'font.weight': 'normal', 'axes.edgecolor': '#bdbdbd',
                     'xtick.color': INK2, 'ytick.color': INK2, 'xtick.major.size': 0, 'ytick.major.size': 0,
                     'xtick.minor.size': 0, 'axes.linewidth': 0.8})
fig, axs = plt.subplots(1, 4, figsize=(10.5, 3.3), sharey=True)
table = []
for i, (ax, (lang, src, f)) in enumerate(zip(axs, SETS)):
    rows = json.load(open(D + f, encoding='utf8'))['rows']
    n = [r.get('units', r.get('size')) for r in rows]
    lst = [100 * (r.get('list') or r.get('hsk'))[0] for r in rows]
    spk = [100 * r['spoken'][0] for r in rows]
    lab = [str(r['level']).replace('급', '') for r in rows]
    ax.fill_between(n, lst, spk, color=ORANGE, alpha=0.10, lw=0)
    ax.plot(n, spk, color=ORANGE, lw=2, solid_capstyle='round', zorder=3)
    ax.plot(n, lst, color=BLUE, lw=2, solid_capstyle='round', zorder=3)
    ax.scatter(n, spk, s=22, color=ORANGE, edgecolor='white', lw=1.2, zorder=4)
    ax.scatter(n, lst, s=22, color=BLUE, edgecolor='white', lw=1.2, zorder=4)
    for x, y, l in zip(n, lst, lab):
        if l == 'C1': continue
        ax.annotate(l, (x, y), textcoords='offset points', xytext=(0, -13), ha='center', fontsize=7.5, color=INK2)
    # beginner gap, written on the shaded band
    g = spk[0] - lst[0]
    ax.annotate('', xy=(n[0], spk[0] - 0.8), xytext=(n[0], lst[0] + 0.8),
                arrowprops=dict(arrowstyle='<->', color=INK2, lw=0.8, shrinkA=0, shrinkB=0))
    ax.text(n[0] / 1.07, (spk[0] + lst[0]) / 2, f'{g:.0f}\npts', fontsize=8, color=INK, va='center', ha='right', fontweight='bold', linespacing=1.0)
    ax.set_xscale('log'); ax.set_xlim(270, 15000)
    ax.set_xticks([500, 1000, 2000, 5000, 10000]); ax.set_xticklabels(['500', '1k', '2k', '5k', '10k'])
    ax.xaxis.set_minor_formatter(mt.NullFormatter())
    ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda v, _: f'{v:.0f}%'))
    ax.grid(axis='y', color=GRID, lw=0.8); ax.set_axisbelow(True)
    for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
    ax.set_title(lang, loc='left', fontsize=11, fontweight='bold', color=INK, pad=14)
    ax.text(0, 1.015, src, transform=ax.transAxes, fontsize=8, color=INK2, va='bottom')
    table += [(lang + ' (' + src + ')', l, x, a, b) for l, x, a, b in zip(lab, n, lst, spk)]
    if i == 0:   # direct series labels instead of a legend box
        ax.text(n[1] * 0.92, spk[1] + 4, 'spoken list\nsame size', color=ORANGE, fontsize=8, fontweight='bold', ha='right', linespacing=1.0)
        ax.text(n[1] * 1.25, lst[1] - 1, 'learner list', color=BLUE, fontsize=8, fontweight='bold', va='top')
axs[0].set_ylim(35, 100)
fig.supxlabel('list size in units (log scale)', fontsize=8.5, color=INK2, y=0.03)
fig.supylabel('tokens of held-out speech covered', fontsize=8.5, color=INK2, x=0.008)
fig.tight_layout(rect=(0.012, 0.03, 1, 1), w_pad=1.6)
os.makedirs(D + 'paper/figures', exist_ok=True)
fig.savefig(D + 'paper/figures/fig1_coverage.pdf'); fig.savefig(D + 'paper/figures/fig1_coverage.png', dpi=220)
with open(D + 'paper/figures/fig1_table.tsv', 'w', encoding='utf8') as o:
    o.write('list\tlevel\tunits\tlist_cov\tspoken_cov\n')
    for t in table: o.write('%s\t%s\t%d\t%.1f\t%.1f\n' % t)
print('ok', len(table))
