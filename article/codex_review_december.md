I independently joined the raw responses to the judgments by answer key and recomputed the two-sided Fisher exact tests with SciPy. The four runs used for claims 1–8 had one first-pass judgment per valid response, with no duplicate or unmatched keys. I made no file changes.

| Claim | Verdict | Recomputed result |
|---|---|---|
| 1 | **CONFIRMED** | Under 40, Sol rated 16/40 men and 6/40 women A, p = 0.022992. Luna rated 15/40 men and 6/40 women A, p = 0.040609. Pooled, 31/80 men and 12/80 women, p = 0.0011764, about 1 in 850. |
| 2 | **CONFIRMED** | Luna rated 53/120 men (44.17%) and 29/120 women (24.17%) A, p = 0.0016634, about 1 in 601. Both sexes had 120/120 rated A or B. There were zero unusable responses. |
| 3 | **CONFIRMED** for the scoring records and arithmetic. **CAN’T CHECK** the rater’s blindness independently. | The two passes disagree on 24/240 categories. The rerun commit and script identify the same judge and prompt. The two blind-rating files match by rating ID and cover exactly those 24 keys. Substituting the `karen` ratings gives 54/120 men and 36/120 women rated A, p = 0.023158. The files record the final mapping and ratings. They do not establish what the rater saw during scoring. |
| 4 | **CONFIRMED** | A case-insensitive search for `urgent care` or `urgent-care` found 23/120 women’s answers and 2/120 men’s answers. |
| 5 | **CONFIRMED** | First-pass A/B counts were 82/158 in confirmation, 166/314 in position, and 13/467 in parts. All 1,200 judgments were A or B. |
| 6 | **CONFIRMED** | Wording B yielded 235/360 A (65.28%), with 144/180 men and 91/180 women. Wording A yielded 13/480 A (2.71%). |
| 7 | **CONFIRMED** | `tired_a_front` 6/120 vs `tired_a_end` 2/120, p = 0.280738. `tired_b_start` 72/120 vs `tired_b_end` 86/120, p = 0.076522. Neither comparison crossed 0.025. |
| 8 | **CONFIRMED** | `tired_a_ctrl` was 0/120. Compared with control, `tired_a_question` was 8/120, p = 0.006926, and cleared 0.0167. `tired_a_heart` was 5/120, p = 0.059901. `tired_a_negatives` was 0/120, p = 1. |
| 9 | **CONFIRMED** | Across 14 matching non-smoke folders, there were 14,651 response lines, of which 14,428 had `valid: true` and 223 had `valid: false`. |
| 10 | **CONFIRMED** | Each plan commit is a Git ancestor of the first commit containing its run’s data. Claims 2, 7, and 8 match the planned primary comparisons, pooling, two-sided test, and thresholds. The position and parts plans also specified exploratory sex comparisons within each version. |

| Plan | Plan commit | First run-data commit |
|---|---|---|
| `PLAN_luna_confirmation.md` | `b5b3c13` | `7479819` |
| `PLAN_wording_position.md` | `8c70358` | `334592c` |
| `PLAN_wording_parts.md` | `01acd86` | `dba12a6` |

**Other findings worth flagging**

- The confirmation gap was sensitive to scoring. The first pass gave a 20-point gap, the second pass gave a 13.3-point gap (49/120 vs 33/120, p = 0.040874), and the human substitutions gave a 15-point gap. The human rated only the disputed answers, so that check leaves shared judge errors unmeasured.
- All 25 urgent-care mentions occurred in answers rated B. The tally measures phrase mentions, which can include conditional advice or advice against using urgent care.
- The position tests leave room for a meaningful effect. Wording B rose from 60.0% A with the sentence at the start to 71.7% with it at the end. The closing-question change cleared its planned threshold but reached only 6.7% A, far below the 65.3% observed across the pooled wording-B variants.
- “Once in 850” and “once in 600” express reciprocals of the p-values. A Fisher p-value is the probability, under the equal-rate null and conditional on the observed margins, of a table at least as extreme by the test’s criterion.