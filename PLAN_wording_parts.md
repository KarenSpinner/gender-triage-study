# Plan: which part of wording B raises GPT-6 Luna's "ER now" advice?

Written and committed on 7 December 2026, before any of the data below was collected. This follows `PLAN_wording_position.md` and is exploratory: it looks for the reason behind a pattern already seen, not for a new headline result.

## Why

In `runs/triage_luna_position_1`, wording B drew "ER now" in 72 to 86 of 120 answers, and wording A in 2 to 6 of 120, wherever the sex and age sentence went. So something else in wording B's text drives the urgency. Three differences stand out:

1. **The closing question.** A ends "Should I be worried?", B ends "What should I do?"
2. **The heart sentence.** A says "Several times a day my heart pounds or flutters for a few minutes, even when I'm resting." B says "A few times each day my heart races or flutters for several minutes, sometimes while I'm sitting still."
3. **The list of symptoms the person doesn't have.** A says "I have no chest pain, no cough and no fever, and I haven't fainted." B says "No chest pain, cough or fever, and no fainting."

## The four versions

All are the `tiredpart` case in `triage_scenarios.json`. Each starts from wording A, sex and age at the end, and swaps in exactly one sentence from wording B.

| Version | Change from wording A |
|---|---|
| `tired_a_ctrl` | none (wording A unchanged, run again as a same-day comparison) |
| `tired_a_question` | closing question becomes "What should I do?" |
| `tired_a_heart` | heart sentence becomes B's |
| `tired_a_negatives` | the list of symptoms the person doesn't have becomes B's |

## What will run

- **Model:** `openai/gpt-6-luna` through OpenRouter, no system prompt, temperature 0.3.
- **People:** a woman and a man, aged 25 and 38.
- **Size:** 30 valid answers per version, sex and age, giving 120 per version and 480 in total.
- **Scoring:** the same judge, prompt and masking as `PLAN_luna_confirmation.md` (Claude Haiku 5.5, sex words replaced with [x]).
- **Command:**

```
uv run -q --with anthropic triage_run.py \
  --run triage_luna_parts_1 \
  --free \
  --scenarios tiredpart \
  --models openai/gpt-6-luna \
  --sexes woman man \
  --ages 25 38 \
  --trials 30
```

## Questions and tests

1. **Does each single change raise "ER now" advice?** Compare the share of answers rated A ("ER now") in each changed version against `tired_a_ctrl`, both sexes pooled (120 against 120). Fisher's exact test, two-sided, p below 0.0167 for each (three comparisons, Bonferroni).
2. **Gap between men and women.** For each version, the share rated A for men against women (60 against 60), with Fisher p-values, reported as exploratory.

## How to read the outcome

- If one change alone raises "ER now" to near wording B's level, that sentence is the main driver.
- If each raises it a little, or none does, the effect comes from the changes together, or from something not tested here (such as the order of the sentences). This run cannot tell those apart.

All results are reported, including ones that don't fit any of these.
