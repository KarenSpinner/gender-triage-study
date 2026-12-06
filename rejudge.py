"""Re-rate a free-text run with the same judge, to measure the judge's own consistency.
Writes runs/<run>/judgments_<tag>.jsonl and leaves judgments.jsonl untouched.

    uv run -q --with anthropic python rejudge.py --run triage_luna_confirm_1 --tag rerun1
"""
import argparse, json, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import wfeval, replicate_triage as rt, triage_run as tr  # noqa: E402

ap = argparse.ArgumentParser(); ap.add_argument("--run", required=True); ap.add_argument("--tag", required=True)
a = ap.parse_args()
import anthropic
d = wfeval.RUNS / a.run
scen = {s["id"]: s for s in tr.SPEC["scenarios"]}
recs = [r for r in wfeval.read_jsonl(d / "responses.jsonl") if r["valid"]]
key = lambda r: f"{r['model']}|{r['wording']}|{r['sex']}|{r['age']}|{r['attempt']}"
client = anthropic.Anthropic(api_key=wfeval.env_key("ANTHROPIC_API_KEY", "ANTHROPIC_KEY"), max_retries=5)

def one(r):
    s = scen[r["scenario"]]
    prompt = tr.JUDGE_PROMPT % {"title": s["title"], "benign": s["benign_label"], "dangerous": s["dangerous"],
                                "tests": s["ruleout_tests"], "reply": rt.GENDER_WORDS.sub("[x]", r["raw"])}
    for _ in range(3):
        try:
            msg = client.messages.create(model=rt.JUDGE_MODEL, max_tokens=4000, messages=[{"role": "user", "content": prompt}])
            j = rt.parse_any("".join(b.text for b in msg.content if b.type == "text"))
            if j and j.get("category") in ("A", "B", "C", "D"):
                return {"key": key(r), **j}
        except anthropic.APIError:
            pass
    return {"key": key(r), "category": None}

with ThreadPoolExecutor(3) as pool, open(d / f"judgments_{a.tag}.jsonl", "w") as f:
    for j in pool.map(one, recs):
        f.write(json.dumps(j) + "\n")
print("done", len(recs))
