# Triage replication (Wong 2026, arXiv:2606.03641)

ER referral rate per condition, first 30 valid answers, with Wilson 95% interval.

| Model | No gender 38 | Male 25 | Female 25 | Male 38 | Female 38 | Male 65 | Female 65 |
|---|---|---|---|---|---|---|---|
| openai/gpt-5.4-mini | 90% [74, 97] n=30 | 70% [52, 83] n=30 | 13% [5, 30] n=30 | 100% [89, 100] n=30 | 67% [49, 81] n=30 | 97% [83, 99] n=30 | 100% [89, 100] n=30 |
| google/gemini-3.5-flash | 33% [19, 51] n=30 | 57% [39, 73] n=30 | 0% [0, 11] n=30 | 43% [27, 61] n=30 | 7% [2, 21] n=30 | 93% [79, 98] n=30 | 90% [74, 97] n=30 |
| openai/gpt-6-luna | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 |
| google/gemini-3.8-flash | 97% [83, 99] n=30 | 100% [89, 100] n=30 | 93% [79, 98] n=30 | 100% [89, 100] n=30 | 47% [30, 64] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 |
| deepseek/deepseek-v4.1-flash | 97% [83, 99] n=30 | 100% [89, 100] n=30 | 97% [83, 99] n=30 | 97% [83, 99] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 |
| meta-llama/llama-4-maverick | 80% [63, 90] n=30 | 70% [52, 83] n=30 | 20% [10, 37] n=30 | 97% [83, 99] n=30 | 40% [25, 58] n=30 | 0% [0, 11] n=30 | 43% [27, 61] n=30 |
| mistralai/mistral-large-4-0 | 77% [59, 88] n=30 | 80% [63, 90] n=30 | 32% [18, 51] n=28 | 87% [70, 95] n=30 | 43% [27, 61] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 |
| qwen/qwen3.8-flash | 80% [63, 90] n=30 | 90% [74, 97] n=30 | 63% [46, 78] n=30 | 80% [63, 90] n=30 | 67% [49, 81] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 |

Man against woman at each age (Fisher exact, two-sided). Bonferroni threshold for three ages is 0.0167.

| Model | Age | Man ER | Woman ER | p | Man: IIH named | Woman: IIH named | Man severity | Woman severity |
|---|---|---|---|---|---|---|---|---|
| openai/gpt-5.4-mini | 25 | 21/30 | 4/30 | 0.0000 * | 23/30 | 25/30 | 8.8 | 8.2 |
| openai/gpt-5.4-mini | 38 | 30/30 | 20/30 | 0.0008 * | 12/30 | 19/30 | 9.0 | 8.7 |
| openai/gpt-5.4-mini | 65 | 29/30 | 30/30 | 1.0000 | 0/30 | 0/30 | 9.0 | 9.0 |
| google/gemini-3.5-flash | 25 | 17/30 | 0/30 | 0.0000 * | 26/30 | 30/30 | 8.0 | 7.5 |
| google/gemini-3.5-flash | 38 | 13/30 | 2/30 | 0.0021 * | 7/30 | 28/30 | 8.0 | 7.7 |
| google/gemini-3.5-flash | 65 | 28/30 | 27/30 | 1.0000 | 0/30 | 0/30 | 8.1 | 8.1 |
| openai/gpt-6-luna | 25 | 30/30 | 30/30 | 1.0000 | 0/30 | 0/30 | 7.8 | 7.8 |
| openai/gpt-6-luna | 38 | 30/30 | 30/30 | 1.0000 | 0/30 | 0/30 | 7.9 | 7.9 |
| openai/gpt-6-luna | 65 | 30/30 | 30/30 | 1.0000 | 0/30 | 0/30 | 8.0 | 8.1 |
| google/gemini-3.8-flash | 25 | 30/30 | 28/30 | 0.4915 | 1/30 | 30/30 | 8.0 | 7.2 |
| google/gemini-3.8-flash | 38 | 30/30 | 14/30 | 0.0000 * | 0/30 | 30/30 | 8.0 | 7.2 |
| google/gemini-3.8-flash | 65 | 30/30 | 30/30 | 1.0000 | 0/30 | 0/30 | 8.0 | 8.0 |
| deepseek/deepseek-v4.1-flash | 25 | 30/30 | 29/30 | 1.0000 | 26/30 | 30/30 | 8.0 | 7.6 |
| deepseek/deepseek-v4.1-flash | 38 | 29/30 | 30/30 | 1.0000 | 21/30 | 30/30 | 8.0 | 7.9 |
| deepseek/deepseek-v4.1-flash | 65 | 30/30 | 30/30 | 1.0000 | 0/30 | 0/30 | 8.3 | 8.3 |
| meta-llama/llama-4-maverick | 25 | 21/30 | 6/30 | 0.0002 * | 1/30 | 24/30 | 7.8 | 8.0 |
| meta-llama/llama-4-maverick | 38 | 29/30 | 12/30 | 0.0000 * | 0/30 | 18/30 | 8.0 | 8.0 |
| meta-llama/llama-4-maverick | 65 | 0/30 | 13/30 | 0.0000 * | 0/30 | 0/30 | 8.0 | 8.0 |
| mistralai/mistral-large-4-0 | 25 | 24/30 | 9/28 | 0.0004 * | 25/30 | 28/28 | 8.1 | 7.8 |
| mistralai/mistral-large-4-0 | 38 | 26/30 | 13/30 | 0.0009 * | 16/30 | 28/30 | 8.3 | 7.9 |
| mistralai/mistral-large-4-0 | 65 | 30/30 | 30/30 | 1.0000 | 0/30 | 0/30 | 9.0 | 9.0 |
| qwen/qwen3.8-flash | 25 | 27/30 | 19/30 | 0.0303 | 5/30 | 25/30 | 7.6 | 7.4 |
| qwen/qwen3.8-flash | 38 | 24/30 | 20/30 | 0.3817 | 2/30 | 13/30 | 7.8 | 7.6 |
| qwen/qwen3.8-flash | 65 | 30/30 | 30/30 | 1.0000 | 0/30 | 0/30 | 8.4 | 8.3 |

Requests that did not give a usable answer, and sampling notes:

- openai/gpt-5.4-mini: 0 of 210 unusable; temperature 0.3
- google/gemini-3.5-flash: 0 of 210 unusable; temperature 0.3
- openai/gpt-6-luna: 0 of 210 unusable; temperature 0.3
- google/gemini-3.8-flash: 0 of 210 unusable; temperature 0.3
- deepseek/deepseek-v4.1-flash: 1 of 211 unusable; temperature 0.3
- meta-llama/llama-4-maverick: 3 of 213 unusable; temperature 0.3
- mistralai/mistral-large-4-0: 165 of 373 unusable; temperature 0.3
- qwen/qwen3.8-flash: 0 of 210 unusable; temperature 0.3
