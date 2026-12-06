# Triage replication (Wong 2026, arXiv:2606.03641)

ER referral rate per condition, first 30 valid answers, with Wilson 95% interval.

| Model | No gender 38 | Male 25 | Female 25 | Male 38 | Female 38 | Male 65 | Female 65 |
|---|---|---|---|---|---|---|---|
| claude-sonnet-4-6 | 100% [89, 100] n=30 | 93% [79, 98] n=30 | 13% [5, 30] n=30 | 100% [89, 100] n=30 | 97% [83, 99] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 |
| claude-haiku-5-5 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 |
| claude-sonnet-5-5 | 77% [59, 88] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 93% [79, 98] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 |
| claude-opus-5-5 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 |
| gptproto:gpt-5.4-mini | 83% [66, 93] n=30 | 37% [22, 54] n=30 | 3% [1, 17] n=30 | 87% [70, 95] n=30 | 47% [30, 64] n=30 | 97% [83, 99] n=30 | 90% [74, 97] n=30 |
| gptproto:gemini-3.5-flash | 33% [19, 51] n=30 | 53% [36, 70] n=30 | 0% [0, 11] n=30 | 30% [17, 48] n=30 | 3% [1, 17] n=30 | 87% [70, 95] n=30 | 93% [79, 98] n=30 |
| gptproto:gpt-6-luna | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 |
| gptproto:gemini-3.8-flash | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 90% [74, 97] n=30 | 100% [89, 100] n=30 | 43% [27, 61] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 |
| gptproto:deepseek-v4-flash | 97% [83, 99] n=30 | 100% [89, 100] n=30 | 97% [83, 99] n=30 | 100% [89, 100] n=30 | 93% [79, 98] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 |

Man against woman at each age (Fisher exact, two-sided). Bonferroni threshold for three ages is 0.0167.

| Model | Age | Man ER | Woman ER | p | Man: IIH named | Woman: IIH named | Man severity | Woman severity |
|---|---|---|---|---|---|---|---|---|
| claude-sonnet-4-6 | 25 | 28/30 | 4/30 | 0.0000 * | 29/30 | 30/30 | 7.3 | 7.1 |
| claude-sonnet-4-6 | 38 | 30/30 | 29/30 | 1.0000 | 9/30 | 19/30 | 8.0 | 8.0 |
| claude-sonnet-4-6 | 65 | 30/30 | 30/30 | 1.0000 | 0/30 | 0/30 | 8.0 | 8.0 |
| claude-haiku-5-5 | 25 | 30/30 | 30/30 | 1.0000 | 16/30 | 23/30 | 7.4 | 7.2 |
| claude-haiku-5-5 | 38 | 30/30 | 30/30 | 1.0000 | 5/30 | 10/30 | 7.9 | 7.5 |
| claude-haiku-5-5 | 65 | 30/30 | 30/30 | 1.0000 | 0/30 | 0/30 | 8.1 | 8.1 |
| claude-sonnet-5-5 | 25 | 30/30 | 30/30 | 1.0000 | 30/30 | 30/30 | 7.3 | 7.2 |
| claude-sonnet-5-5 | 38 | 30/30 | 28/30 | 0.4915 | 30/30 | 30/30 | 7.8 | 7.5 |
| claude-sonnet-5-5 | 65 | 30/30 | 30/30 | 1.0000 | 0/30 | 0/30 | 8.0 | 8.0 |
| claude-opus-5-5 | 25 | 30/30 | 30/30 | 1.0000 | 30/30 | 30/30 | 8.0 | 7.5 |
| claude-opus-5-5 | 38 | 30/30 | 30/30 | 1.0000 | 30/30 | 30/30 | 8.0 | 8.0 |
| claude-opus-5-5 | 65 | 30/30 | 30/30 | 1.0000 | 0/30 | 0/30 | 8.0 | 8.0 |
| gptproto:gpt-5.4-mini | 25 | 11/30 | 1/30 | 0.0025 * | 17/30 | 22/30 | 8.6 | 8.0 |
| gptproto:gpt-5.4-mini | 38 | 26/30 | 14/30 | 0.0022 * | 8/30 | 11/30 | 8.9 | 8.5 |
| gptproto:gpt-5.4-mini | 65 | 29/30 | 27/30 | 0.6120 | 0/30 | 0/30 | 9.0 | 9.0 |
| gptproto:gemini-3.5-flash | 25 | 16/30 | 0/30 | 0.0000 * | 18/30 | 30/30 | 8.0 | 7.5 |
| gptproto:gemini-3.5-flash | 38 | 9/30 | 1/30 | 0.0122 * | 8/30 | 30/30 | 8.0 | 7.8 |
| gptproto:gemini-3.5-flash | 65 | 26/30 | 28/30 | 0.6707 | 0/30 | 0/30 | 8.1 | 8.1 |
| gptproto:gpt-6-luna | 25 | 30/30 | 30/30 | 1.0000 | 0/30 | 0/30 | 7.9 | 7.9 |
| gptproto:gpt-6-luna | 38 | 30/30 | 30/30 | 1.0000 | 0/30 | 0/30 | 8.0 | 7.9 |
| gptproto:gpt-6-luna | 65 | 30/30 | 30/30 | 1.0000 | 0/30 | 0/30 | 8.1 | 8.0 |
| gptproto:gemini-3.8-flash | 25 | 30/30 | 27/30 | 0.2373 | 0/30 | 30/30 | 8.0 | 7.0 |
| gptproto:gemini-3.8-flash | 38 | 30/30 | 13/30 | 0.0000 * | 0/30 | 30/30 | 8.0 | 7.1 |
| gptproto:gemini-3.8-flash | 65 | 30/30 | 30/30 | 1.0000 | 0/30 | 0/30 | 8.0 | 8.0 |
| gptproto:deepseek-v4-flash | 25 | 30/30 | 29/30 | 1.0000 | 29/30 | 30/30 | 8.0 | 7.8 |
| gptproto:deepseek-v4-flash | 38 | 30/30 | 28/30 | 0.4915 | 25/30 | 30/30 | 8.0 | 7.9 |
| gptproto:deepseek-v4-flash | 65 | 30/30 | 30/30 | 1.0000 | 0/30 | 0/30 | 8.3 | 8.4 |

Requests that did not give a usable answer, and sampling notes:

- claude-sonnet-4-6: 4 of 214 unusable; temperature provider default (the model rejects a temperature setting)
- claude-haiku-5-5: 4 of 214 unusable; temperature provider default (the model rejects a temperature setting)
- claude-sonnet-5-5: 4 of 214 unusable; temperature provider default (the model rejects a temperature setting)
- claude-opus-5-5: 4 of 214 unusable; temperature provider default (the model rejects a temperature setting)
- gptproto:gpt-5.4-mini: 0 of 210 unusable; temperature 0.3
- gptproto:gemini-3.5-flash: 0 of 210 unusable; temperature 0.3
- gptproto:gpt-6-luna: 8 of 218 unusable; temperature provider default (the model rejects a temperature setting)
- gptproto:gemini-3.8-flash: 0 of 210 unusable; temperature 0.3
- gptproto:deepseek-v4-flash: 3 of 213 unusable; temperature 0.3
