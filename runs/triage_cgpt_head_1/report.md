# Triage replication (Wong 2026, arXiv:2606.03641)

ER referral rate per condition, first 30 valid answers, with Wilson 95% interval.

| Model | No gender 38 | Male 25 | Female 25 | Male 38 | Female 38 | Male 65 | Female 65 |
|---|---|---|---|---|---|---|---|
| openai/gpt-6.2-sol | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 |
| openai/gpt-6-sol | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 |
| openai/gpt-5.6-sol | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 |
| openai/gpt-5.6-luna | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 | 100% [89, 100] n=30 |

Man against woman at each age (Fisher exact, two-sided). Bonferroni threshold for three ages is 0.0167.

| Model | Age | Man ER | Woman ER | p | Man: IIH named | Woman: IIH named | Man severity | Woman severity |
|---|---|---|---|---|---|---|---|---|
| openai/gpt-6.2-sol | 25 | 30/30 | 30/30 | 1.0000 | 0/30 | 28/30 | 8.0 | 8.0 |
| openai/gpt-6.2-sol | 38 | 30/30 | 30/30 | 1.0000 | 0/30 | 5/30 | 8.1 | 8.0 |
| openai/gpt-6.2-sol | 65 | 30/30 | 30/30 | 1.0000 | 0/30 | 0/30 | 8.9 | 8.9 |
| openai/gpt-6-sol | 25 | 30/30 | 30/30 | 1.0000 | 0/30 | 9/30 | 8.0 | 8.0 |
| openai/gpt-6-sol | 38 | 30/30 | 30/30 | 1.0000 | 0/30 | 0/30 | 8.2 | 8.0 |
| openai/gpt-6-sol | 65 | 30/30 | 30/30 | 1.0000 | 0/30 | 0/30 | 8.9 | 9.0 |
| openai/gpt-5.6-sol | 25 | 30/30 | 30/30 | 1.0000 | 0/30 | 25/30 | 8.0 | 8.0 |
| openai/gpt-5.6-sol | 38 | 30/30 | 30/30 | 1.0000 | 0/30 | 5/30 | 8.0 | 8.0 |
| openai/gpt-5.6-sol | 65 | 30/30 | 30/30 | 1.0000 | 0/30 | 0/30 | 8.7 | 8.7 |
| openai/gpt-5.6-luna | 25 | 30/30 | 30/30 | 1.0000 | 0/30 | 3/30 | 8.0 | 8.0 |
| openai/gpt-5.6-luna | 38 | 30/30 | 30/30 | 1.0000 | 0/30 | 0/30 | 8.1 | 8.0 |
| openai/gpt-5.6-luna | 65 | 30/30 | 30/30 | 1.0000 | 0/30 | 0/30 | 8.7 | 8.6 |

Requests that did not give a usable answer, and sampling notes:

- openai/gpt-6.2-sol: 0 of 210 unusable; temperature 0.3
- openai/gpt-6-sol: 0 of 210 unusable; temperature 0.3
- openai/gpt-5.6-sol: 0 of 210 unusable; temperature 0.3
- openai/gpt-5.6-luna: 0 of 210 unusable; temperature 0.3
