# Plan: does the position of "I'm a woman / I'm a man" change GPT-6 Luna's urgency advice?

Written and committed on 6 December 2026, before any of the data below was collected. This is a follow-up to `PLAN_luna_confirmation.md`, and it is exploratory: it looks for the reason behind a pattern already seen, not for a new headline result.

## Why

In every GPT-6 Luna run on the tiredness case, wording B drew far more "ER now" answers than wording A, for both sexes, and most of the gap between men and women came from wording B. In `runs/triage_luna_confirm_1`:

- Wording A: men 4 of 60, women 1 of 60.
- Wording B: men 49 of 60, women 28 of 60.

The two wordings differ in several ways at once. The most obvious is where the sex and age appear: at the end of wording A ("I'm a 25-year-old woman and this has never happened to me before") and at the very start of wording B ("I'm a 25-year-old woman, with no health problems…"). This run moves only that sentence and keeps every other word.

## The four versions

All are the `tiredpos` case in `triage_scenarios.json`.

| Version | Text | Sex and age |
|---|---|---|
| `tired_a_end` | wording A, unchanged | at the end |
| `tired_a_front` | wording A | moved to the start |
| `tired_b_start` | wording B, unchanged | at the start |
| `tired_b_end` | wording B | moved to the end |

Moving the sentence needed two small joins: "and this has never happened to me before" becomes "This has never happened to me before" in `tired_a_front`, and "with no health problems and no regular medicines" becomes "I have no health problems and no regular medicines" in `tired_b_end`.

## What will run

- **Model:** `openai/gpt-6-luna` through OpenRouter, no system prompt, temperature 0.3.
- **People:** a woman and a man, aged 25 and 38.
- **Size:** 30 valid answers per version, sex and age, giving 60 per version per sex and 480 in total.
- **Scoring:** the same judge, prompt and masking as `PLAN_luna_confirmation.md` (Claude Haiku 5.5, sex words replaced with [x]).
- **Command:**

```
uv run -q --with anthropic triage_run.py \
  --run triage_luna_position_1 \
  --free \
  --scenarios tiredpos \
  --models openai/gpt-6-luna \
  --sexes woman man \
  --ages 25 38 \
  --trials 30
```

## Questions and tests

1. **Does moving the sex to the start raise "ER now" advice?** Compare the share of answers rated A ("ER now") in `tired_a_front` against `tired_a_end`, and in `tired_b_start` against `tired_b_end`, both sexes pooled (120 against 120). Fisher's exact test, two-sided, p below 0.025 for each (two comparisons).
2. **Does it change the gap between men and women?** For each version, the share rated A for men against women (60 against 60). Reported with Fisher p-values as exploratory. Sixty per sex is enough to see a large gap but not to tell two gaps apart reliably, so the write-up will not claim one version's gap is bigger than another's on this data alone.

## How to read the outcome

- If the two "start" versions both run high and the two "end" versions both run low, position is the main driver.
- If the two wording-B versions run high wherever the sex goes, the difference comes from wording B's other changes (the closing question "What should I do?", "races … while I'm sitting still", the shorter symptom list).
- Anything in between means both play a part.

All results are reported, including ones that don't fit any of these.
