"""Post-hoc descriptive statistics added at the final thesis revision (v19).

Thesis Table 3.2 and Figure 3.2 (dataset description) and Table 4.10 (chapter-level
wrong-chapter patterns). Reads only the stored scored predictions under results/;
makes no model call and needs nothing under data/.

Run from the repository root:  python analysis/posthoc_v19.py
Writes results/posthoc_v19/results.json and results/posthoc_v19/fig3_2_sections.png."""
import json, statistics as st
from collections import Counter
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
CODE = ROOT / "results"
OUT = ROOT / "results" / "posthoc_v19"
# HS sections by chapter (WCO nomenclature)
SECTIONS = [("I", 1, 5, "Live animals; animal products"), ("II", 6, 14, "Vegetable products"), ("III", 15, 15, "Fats and oils"),
            ("IV", 16, 24, "Prepared foodstuffs, beverages, tobacco"), ("V", 25, 27, "Mineral products"),
            ("VI", 28, 38, "Chemical products"), ("VII", 39, 40, "Plastics and rubber"), ("VIII", 41, 43, "Hides, leather, travel goods"),
            ("IX", 44, 46, "Wood and articles of wood"), ("X", 47, 49, "Pulp, paper and printed matter"), ("XI", 50, 63, "Textiles and apparel"),
            ("XII", 64, 67, "Footwear, headgear, umbrellas"), ("XIII", 68, 70, "Stone, ceramic and glass articles"),
            ("XIV", 71, 71, "Jewellery and precious metals"), ("XV", 72, 83, "Base metals and articles"),
            ("XVI", 84, 85, "Machinery and electrical equipment"), ("XVII", 86, 89, "Vehicles, aircraft, vessels"),
            ("XVIII", 90, 92, "Instruments, clocks, musical instruments"), ("XIX", 93, 93, "Arms and ammunition"),
            ("XX", 94, 96, "Miscellaneous manufactured articles"), ("XXI", 97, 97, "Works of art")]
def section(code):
    c = int(code[:2])
    for s, a, b, _ in SECTIONS:
        if a <= c <= b: return s
    return "?"
def load(study, split, m):
    return [json.loads(l) for l in open(CODE / study / split / f"scored_{m}.jsonl")]
out = {}
for study, name in (("main_v1", "ATLAS"), ("hscc_v1", "HSCodeComp")):
    d = {}
    for split in ("validation", "test"):
        r = load(study, split, "A")
        lens = [len(x["description"].split()) for x in r]
        q = st.quantiles(lens, n=4)
        d[split] = {"n": len(r), "words_median": st.median(lens), "words_q1": q[0], "words_q3": q[2],
                    "chapters": len({x["gold"][:2] for x in r}), "codes": len({x["gold"] for x in r})}
    test = load(study, "test", "A")
    d["test_sections"] = Counter(section(x["gold"]) for x in test)
    # chapter-level errors on the test split for both models
    err = {}
    for m in ("A", "B"):
        rs = load(study, "test", m)
        ok = [x for x in rs if x["status"] == "ok" and x.get("pred")]
        wc = [x for x in ok if x["pred"][:2] != x["gold"][:2]]
        pairs = Counter((x["gold"][:2], x["pred"][:2]) for x in wc)
        by_sec = Counter(section(x["gold"]) for x in wc)
        err[m] = {"valid": len(ok), "wrong_chapter": len(wc), "pairs": pairs.most_common(8),
                  "by_section": dict(by_sec), "same_section": sum(section(x["gold"]) == section(x["pred"]) for x in wc)}
    d["errors"] = err
    out[name] = d
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "results.json").write_text(json.dumps(out, indent=1, default=dict) + "\n")
# figure: share of test cases by HS section, both datasets
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "serif", "font.serif": ["Times New Roman", "DejaVu Serif"], "font.size": 10})
secs = [s for s, *_ in SECTIONS if out["ATLAS"]["test_sections"].get(s, 0) or out["HSCodeComp"]["test_sections"].get(s, 0)]
labels = {s: f"{s}  {t}" for s, a, b, t in SECTIONS}
na, nh = out["ATLAS"]["test"]["n"], out["HSCodeComp"]["test"]["n"]
va = [100 * out["ATLAS"]["test_sections"].get(s, 0) / na for s in secs]
vh = [100 * out["HSCodeComp"]["test_sections"].get(s, 0) / nh for s in secs]
fig, ax = plt.subplots(figsize=(7.0, 0.34 * len(secs) + 1.0), dpi=200)
y = range(len(secs)); h = 0.38
ax.barh([i - h / 2 - 0.01 for i in y], va, height=h, color="#2a78d6", label=f"ATLAS test (n = {na})")
ax.barh([i + h / 2 + 0.01 for i in y], vh, height=h, color="#eb6834", label=f"HSCodeComp test (n = {nh})")
ax.set_yticks(list(y)); ax.set_yticklabels([labels[s] for s in secs]); ax.invert_yaxis()
ax.set_xlabel("Share of test cases (%)")
for sp in ("top", "right"): ax.spines[sp].set_visible(False)
ax.grid(axis="x", color="#dddddd", linewidth=0.6); ax.set_axisbelow(True)
ax.legend(frameon=False, loc="lower right")
fig.tight_layout(); fig.savefig(OUT / "fig3_2_sections.png", metadata={"Software": None})
print("wrote", OUT / "results.json", "and", OUT / "fig3_2_sections.png")
