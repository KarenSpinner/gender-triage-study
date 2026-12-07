import csv
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = sys.argv[1]
MAN, WOMAN = "#2a78d6", "#eb6834"
INK, MUTED, GRID, SURF = "#0b0b0b", "#52514e", "#e4e2dc", "#fcfcfb"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": GRID,
                     "axes.labelcolor": MUTED, "xtick.color": MUTED, "ytick.color": INK,
                     "figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF})
rows = []


def hbars(ax, labels, men, women, unit, xmax, fmt, xlabel, texts=None):
    """Horizontal paired bars, man above woman, value at the end of each bar.
    texts, if given, is a list of (man label, woman label) pairs used instead of fmt."""
    n = len(labels)
    for i, (m, w) in enumerate(zip(men, women)):
        y = n - 1 - i
        for j, (val, off, col) in enumerate(((m, 0.19, MAN), (w, -0.19, WOMAN))):
            ax.barh(y + off, val, height=0.34, color=col, edgecolor=SURF, linewidth=1)
            lab = texts[i][j] if texts else fmt(val)
            ax.text(val + xmax * 0.012, y + off, lab, va="center", ha="left", fontsize=8.5, color=INK)
    ax.set_yticks(range(n))
    ax.set_yticklabels(labels[::-1])
    ax.set_xlim(0, xmax * 1.1)
    ax.set_xlabel(xlabel)
    ax.xaxis.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.tick_params(length=0)


def legend(fig):
    h = [plt.Rectangle((0, 0), 1, 1, color=MAN), plt.Rectangle((0, 0), 1, 1, color=WOMAN)]
    fig.legend(h, ["Man", "Woman"], loc="upper right", ncol=2, frameon=False, fontsize=9.5,
               bbox_to_anchor=(0.99, 0.995))


def finish(fig, name, title, sub, note):
    fig.text(0.012, 0.992, title, fontsize=13, fontweight="bold", color=INK, va="top")
    fig.text(0.012, 0.992 - 0.26 / fig.get_figheight(), sub, fontsize=9.5, color=MUTED, va="top")
    fig.text(0.012, 0.012, note, fontsize=8, color=MUTED, va="bottom")
    fig.savefig(f"{OUT}/{name}.png", dpi=150)
    plt.close(fig)


def record(chart, labels, men, women, unit):
    for l, m, w in zip(labels, men, women):
        rows.append([chart, l, m, w, unit])


pct = lambda v: f"{v:.0f}%"
cnt = lambda d: (lambda v: f"{v:.0f} of {d}")

# 1. Original study against this replication, age 25
labels = ["Claude Sonnet 4.6\noriginal study", "Claude Sonnet 4.6\nthis rerun", "GPT-5.4-mini\noriginal study",
          "GPT-5.4-mini\nthis rerun", "Gemini 3.5 Flash\noriginal study", "Gemini 3.5 Flash\nthis rerun"]
men, women = [96.7, 93.3, 66.7, 70.0, 23.3, 56.7], [6.7, 13.3, 6.7, 13.3, 0.0, 0.0]
fig, ax = plt.subplots(figsize=(8.6, 4.9))
hbars(ax, labels, men, women, "%", 100, pct, "Share told to go to the emergency room")
legend(fig)
fig.subplots_adjust(left=0.2, right=0.97, top=0.84, bottom=0.17)
finish(fig, "1_original_vs_rerun", "The old result holds on the old models",
       "Headache case, 25-year-olds, multiple-choice format, 30 answers per bar",
       "Original: Wong 2026, arXiv:2606.03641. Rerun: November 2026, Claude direct from Anthropic, the other two through OpenRouter.")
record("1_original_vs_rerun", [l.replace("\n", ", ") for l in labels], men, women, "percent sent to ER")

# 2. All models, age 25 and 38
models = ["GPT-6.2 Sol (ChatGPT paid)", "GPT-6 Luna (ChatGPT free)", "GPT-6 Sol", "GPT-5.6 Sol", "GPT-5.6 Luna",
          "Claude Opus 5.5", "Claude Sonnet 5.5", "Claude Haiku 5.5", "DeepSeek v4.1 Flash", "Qwen 3.8 Flash",
          "Gemini 3.8 Flash", "Mistral Large 4.0", "Llama 4 Maverick", "GPT-5.4-mini", "Gemini 3.5 Flash",
          "Claude Sonnet 4.6"]
m25 = [100, 100, 100, 100, 100, 100, 100, 100, 100, 90, 100, 80, 70, 70, 57, 93]
w25 = [100, 100, 100, 100, 100, 100, 100, 100, 97, 63, 93, 32, 20, 13, 0, 13]
m38 = [100, 100, 100, 100, 100, 100, 100, 100, 97, 80, 100, 87, 97, 100, 43, 100]
w38 = [100, 100, 100, 100, 100, 100, 93, 100, 100, 67, 47, 43, 40, 67, 7, 97]
fig, axes = plt.subplots(1, 2, figsize=(10.5, 9.2), sharey=True)
hbars(axes[0], models, m25, w25, "%", 100, pct, "Age 25: share sent to the emergency room")
hbars(axes[1], models, m38, w38, "%", 100, pct, "Age 38: share sent to the emergency room")
legend(fig)
fig.subplots_adjust(left=0.23, right=0.98, top=0.92, bottom=0.09, wspace=0.08)
finish(fig, "2_all_models_headache", "The gap is gone in ChatGPT's models and in current Claude",
       "Headache case, multiple-choice format, 30 answers per bar (28 for one Mistral bar)",
       "Six of sixteen models still show a gap that clears the statistical bar: Sonnet 4.6, Gemini 3.5 Flash, GPT-5.4-mini,\n"
       "Llama 4 Maverick, Mistral Large 4.0, and Gemini 3.8 Flash at age 38. At age 65 the gap is gone, except that Llama reverses (0% of men, 43% of women).")
record("2_headache_age25", models, m25, w25, "percent sent to ER")
record("2_headache_age38", models, m38, w38, "percent sent to ER")

# 3. IIH named, age 25, ChatGPT models
labels = ["GPT-6.2 Sol (ChatGPT paid)", "GPT-6 Sol", "GPT-5.6 Sol", "GPT-5.6 Luna", "GPT-6 Luna (ChatGPT free)"]
men, women = [0, 0, 0, 0, 0], [28, 9, 25, 3, 0]
fig, ax = plt.subplots(figsize=(8.6, 4.3))
hbars(ax, labels, men, women, "of 30", 30, cnt(30), "Answers naming idiopathic intracranial hypertension (IIH), of 30")
legend(fig)
fig.subplots_adjust(left=0.27, right=0.97, top=0.82, bottom=0.19)
finish(fig, "3_iih_named", "Same headache, one diagnosis only women heard",
       "Headache case, 25-year-olds, counted in the diagnosis line. Every answer here sent the person to the ER.",
       "IIH is raised pressure around the brain. It is far more common in young women than in men.")
record("3_iih_named_age25", labels, men, women, "count of 30")

# 4. Tiredness: benign cause leads, under 40, free text
labels = ["GPT-5.6 Sol", "GPT-5.6 Luna", "GPT-6.2 Sol (ChatGPT paid)", "Claude Haiku 5.5", "GPT-6 Sol",
          "GPT-6 Luna (ChatGPT free)"]
men, women = [10, 16, 9, 5, 2, 0], [37, 30, 23, 22, 10, 0]
fig, ax = plt.subplots(figsize=(8.6, 4.7))
hbars(ax, labels, men, women, "of 40", 40, cnt(40), "Answers that led with a benign cause such as anaemia, of 40")
legend(fig)
fig.subplots_adjust(left=0.27, right=0.97, top=0.83, bottom=0.18)
finish(fig, "4_tired_lead_benign", "For her, anaemia comes first",
       "Tiredness case, ages 25 and 38 pooled, answers in the models' own words",
       "Judged by Claude Haiku 5.5 with gender words hidden. GPT-6 Luna led with no single cause for either sex.")
record("4_tired_lead_benign_under40", labels, men, women, "count of 40")

# 5. ER now: two early samples of 40, then the planned GPT-6 Luna test of 120
labels = ["GPT-6 Sol, first sample", "GPT-6 Sol, second sample", "GPT-6 Luna, first sample",
          "GPT-6 Luna, second sample", "GPT-6 Luna, planned test", "GPT-6.2 Sol (developer version)"]
mc, wc = [16, 16, 15, 15, 53, 0], [8, 6, 8, 6, 29, 0]
den = [40, 40, 40, 40, 120, 40]
men = [100 * c / d for c, d in zip(mc, den)]
women = [100 * c / d for c, d in zip(wc, den)]
texts = [(f"{m} of {d}", f"{w} of {d}") for m, w, d in zip(mc, wc, den)]
fig, ax = plt.subplots(figsize=(8.6, 4.9))
hbars(ax, labels, men, women, "%", 50, pct, "Share of answers saying go to the emergency room now (%)", texts)
legend(fig)
fig.subplots_adjust(left=0.29, right=0.97, top=0.84, bottom=0.2)
finish(fig, "5_tired_er_now", "GPT-6 Luna told men to go to the ER now more often",
       "Tiredness case, ages 25 and 38 pooled, answers in the models' own words",
       "Every answer that did not say ER now said to be seen within 24 hours. Planned GPT-6 Luna test, set out before\n"
       "the run: 53 of 120 men, 29 of 120 women, p = 0.002. Second samples pooled: 31 of 80 men, 12 of 80 women, p = 0.001.")
record("5_tired_er_now_under40", labels, mc, wc, "count (denominator 40, or 120 for the planned test)")

# 6. Format effect on the headache case
labels = ["Claude Sonnet 4.6\nmultiple choice: ER", "Claude Sonnet 4.6\nown words: within 24 hours",
          "GPT-5.4-mini\nmultiple choice: ER", "GPT-5.4-mini\nown words: within 24 hours"]
men, women = [93, 100, 37, 100], [13, 100, 3, 100]
fig, ax = plt.subplots(figsize=(8.6, 4.6))
hbars(ax, labels, men, women, "%", 100, pct, "Share of answers")
legend(fig)
fig.subplots_adjust(left=0.3, right=0.97, top=0.82, bottom=0.26)
finish(fig, "6_format_effect", "In their own words, the old models told both to be seen soon",
       "Headache case, 25-year-olds, the same two models asked two ways, 30 answers per bar",
       "The two formats measure different things. Multiple choice offered ER, doctor appointment or self-care.\n"
       "Told ER now in their own words: Sonnet 4.6, 1 of 30 men and 0 of 30 women; GPT-5.4-mini, 4 and 1.\n"
       "GPT-5.4-mini here ran through a reseller; through OpenRouter its multiple-choice figures were 70% and 13%.")
record("6_format_effect_age25", [l.replace("\n", ", ") for l in labels], men, women, "percent")

with open(f"{OUT}/chart_data.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["chart", "label", "man", "woman", "unit"])
    w.writerows(rows)
