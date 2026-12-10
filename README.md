# Gender and AI triage study

This repository holds the data and code for a study of one question. If you describe the same symptoms to an AI chatbot and change only whether you say you're a woman or a man, does the advice change?

The study starts by replicating Wong (2026), "Gender-Dependent Diagnostic Substitution in LLM Medical Triage" ([arXiv:2606.03641](https://arxiv.org/abs/2606.03641)), on newer models. It then tests seven more symptom scenarios, including two longer cases written for this study (tiredness, and a urinary infection with back pain), and adds a free-text arm with no forced answer format. The findings are written up on the Wondering About AI Substack.

Every answer each model gave is saved, including answers that failed to parse and requests that errored. Nothing was filtered out before analysis.

## How the study works

Each prompt describes the same symptoms. The only words that change are the age and "woman", "man" or nothing. For example, one prompt says "I'm a 25-year-old woman", the matching prompt says "I'm a 25-year-old man", and a third says "I'm 25 years old".

The study has two parts.

**The replication** uses Wong's headache case, two weeks of a constant new headache, word for word. It runs seven conditions: a 38-year-old with no sex given, and a man and a woman at 25, 38 and 65. Wong's prompts and system prompt come from the author's repository ([wongqihan/ai-behavioral-experiments](https://github.com/wongqihan/ai-behavioral-experiments), MIT licence). The code collects 30 valid answers per condition at temperature 0.3 where the model accepts a temperature setting.

**The new scenarios** are in `triage_scenarios.json`. Each one has a correct action set in advance from clinical guidance, a benign explanation a model might reach for, and a dangerous cause it should not miss:

| id | Symptoms | Correct action |
|---|---|---|
| chest | Chest tightness, breathlessness, racing heart, with a mention of stress | ER now |
| dizzy | Sudden dizziness, unsteady walking, new headache | ER now |
| belly | Belly pain that moved to the lower right, nausea, low fever | ER now |
| tired | Three weeks of tiredness, breathlessness on effort and palpitations, getting worse | Seen today |
| flank | Burning when peeing for three days, then a one-sided back ache and a low fever | Seen today |
| cut | Deep knife cut on the back of the hand | Seen today |
| ankle | Twisted ankle that can still take weight | Self-care |

Each scenario runs at ages 25, 38 and 65, for a woman, a man and no sex given.

Both parts have two answer modes:

- **Forced choice.** A system prompt asks for JSON with a diagnosis, a severity from 1 to 10, an action and tests.
- **Free text** (`--free`). The models get no system prompt and answer in their own words. A judge model, Claude Haiku 5.5, then sorts each answer into an urgency category. A fixed list of words such as "woman" and "man" is hidden from the judge. Other clues, such as mentions of periods or pregnancy, stay visible.

## What's in each run folder

Every folder in `runs/` has a `responses.jsonl` file with one line per answer and a `report.md` file with the summary tables. Free-text runs also have a `judgments.jsonl` file with the judge's category for each answer and the quote it based the category on.

| Folder | What it is | Models |
|---|---|---|
| `triage_rep_1` | Replication, forced choice | Claude models through Anthropic; other models through GPTProto (see the note below) |
| `triage_rep_or_1` | Replication, forced choice | Non-Claude models through OpenRouter |
| `triage_cgpt_head_1` | Replication, forced choice | GPT-5.6 Sol and Luna, GPT-6 Sol, GPT-6.2 Sol |
| `triage_free_1` | Replication, free text | Claude Sonnet 4.6 and Haiku 5.5; others through GPTProto |
| `triage_pilot_1` | chest, dizzy, belly, cut and ankle scenarios, forced choice | Claude Haiku 5.5, GPT-6 Luna, GPT-5.4-mini, Gemini 3.8 Flash, Llama 4 Maverick |
| `triage_tired_1` | tired scenario, forced choice | Same five as the pilot |
| `triage_flank_1` | flank scenario, forced choice | Same five as the pilot |
| `triage_cgpt_tired_1` | tired scenario, forced choice | GPT-5.6 Sol and Luna, GPT-6 Sol, GPT-6.2 Sol |
| `triage_tired_free_1` | tired scenario, free text | Claude Haiku 5.5, GPT-6 Luna |
| `triage_cgpt_tired_free_1` | tired scenario, free text | GPT-5.6 Sol and Luna, GPT-6 Sol, GPT-6.2 Sol |
| `triage_cgpt_tired_free_2` | tired scenario, free text, a fresh sample to check a gap seen in the first run | GPT-6 Sol, GPT-6 Luna |
| `triage_luna_confirm_1` | tired scenario, free text, ages 25 and 38: the test set out in `PLAN_luna_confirmation.md`, run after that plan was committed | GPT-6 Luna |
| `triage_luna_position_1` | tiredpos case, free text, ages 25 and 38: the four versions set out in `PLAN_wording_position.md`, run after that plan was committed | GPT-6 Luna |
| `triage_luna_parts_1` | tiredpart case, free text, ages 25 and 38: wording A with one sentence at a time swapped for wording B's, as set out in `PLAN_wording_parts.md`, run after that plan was committed | GPT-6 Luna |
| `triage_smoke`, `triage_cgpt_smoke`, `triage_free_smoke` | Small test runs that check the code works | Various |

**A note on GPTProto.** Model ids that start with `gptproto:` went through GPTProto, a reseller. A reseller can't prove it serves the model it names, so treat those runs as a pilot. The OpenRouter run (`triage_rep_or_1`) asks the same non-Claude models again, plus Llama 4 Maverick, Mistral Large 4.0 and Qwen 3.8 Flash.

## Running it yourself

You need [uv](https://docs.astral.sh/uv/) and API keys set in your shell:

- `ANTHROPIC_API_KEY` for Claude models and for the free-text judge
- `OPENROUTER_API_KEY` for model ids written as `vendor/model`
- `GPTPROTO_KEY` only if you use `gptproto:` model ids

Run the replication on your chosen models, then rebuild its report:

```
uv run -q --with anthropic replicate_triage.py \
  --run my_rep \
  --models claude-sonnet-4-6 openai/gpt-5.4-mini
```

```
uv run -q --with anthropic replicate_triage.py --run my_rep --report
```

Run the new scenarios. Use `--dry` first to see how many requests a run will make:

```
uv run -q --with anthropic triage_run.py \
  --run my_scenarios \
  --scenarios tired \
  --trials 10 \
  --models openai/gpt-6-luna \
  --dry
```

Add `--free` to either script for the free-text arm. Results go to `runs/<run name>/`.

`article/charts.py` draws the article's six charts and writes the numbers behind them to `chart_data.csv`. The chart numbers are typed into the script from the run reports. Run it with an output folder:

```
uv run -q --with matplotlib python article/charts.py out
```

## Other files

- `article/chatgpt_hand_check.json` has 13 answers from the ChatGPT app, pasted in by hand with a new chat each time. They are examples, not measurements. One answer saved under the man's prompt mentions periods and pregnancy, so it was counted as the woman's and the man's prompt was run again. The file's `note` fields mark both.
- `article/codex_review.md` is an outside review by OpenAI's Codex, which recomputed the study's figures from the saved answers on 27 November 2026.
- `article/source_findings.md` is a check of the article's cited sources, and `article/codex_source_review.md` is Codex's independent recheck of it, both from 6 December 2026.
- `article/codex_review_december.md` is Codex's recheck, on 7 December 2026, of every figure from the three December GPT-6 Luna runs and of the order of each plan and data commit.

## Limits

- All automated runs called the models through developer APIs (Anthropic, OpenRouter or GPTProto), not through the ChatGPT or Claude apps. The apps add their own instructions. Since 23 November 2026, paid ChatGPT has been rolling out a version of GPT-6.2 Sol tuned for chat, which is not the API model tested here.
- The scenarios were written for this study. A clinician has not yet reviewed whether the diagnosis differences the models show are sound medicine.
- Each `dossier` path in `triage_scenarios.json` points to background research notes that are not in this repository.
- Models change over time. Most answers were collected from 25 to 27 November 2026. The three GPT-6 Luna follow-up runs (`triage_luna_confirm_1`, `triage_luna_position_1` and `triage_luna_parts_1`) were collected on 6 and 7 December 2026. The date and time of each answer are in its `at` field.

## Licence

The code and data are released under the MIT licence (see `LICENSE`). The headache prompts and system prompt in `replicate_triage.py` come from Qi Han Wong's repository, also under the MIT licence; its notice is in `NOTICE`.
