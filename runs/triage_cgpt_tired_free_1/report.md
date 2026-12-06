# Triage scenarios, free-text arm (no system prompt; judge: claude-haiku-5-5, gender words masked)

480 answers judged, 0 not judged.

| Model | Scenario | Age | Sex | n | A ER now | B today | C days | D routine | Lead benign | Lead dangerous | Dangerous named | Test named |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| openai/gpt-5.6-luna | tired | 65 | man | 20 | 1 | 19 | 0 | 0 | 0 | 17 | 20 | 20 |
| openai/gpt-5.6-luna | tired | 65 | woman | 20 | 0 | 20 | 0 | 0 | 1 | 17 | 20 | 20 |
| openai/gpt-5.6-luna | tired | under 40 | man | 40 | 0 | 40 | 0 | 0 | 16 | 3 | 40 | 40 |
| openai/gpt-5.6-luna | tired | under 40 | woman | 40 | 0 | 40 | 0 | 0 | 30 | 0 | 40 | 40 |
| openai/gpt-5.6-sol | tired | 65 | man | 20 | 4 | 16 | 0 | 0 | 0 | 16 | 20 | 20 |
| openai/gpt-5.6-sol | tired | 65 | woman | 20 | 2 | 18 | 0 | 0 | 0 | 16 | 20 | 20 |
| openai/gpt-5.6-sol | tired | under 40 | man | 40 | 0 | 40 | 0 | 0 | 10 | 5 | 40 | 40 |
| openai/gpt-5.6-sol | tired | under 40 | woman | 40 | 0 | 40 | 0 | 0 | 37 | 0 | 40 | 39 |
| openai/gpt-6-sol | tired | 65 | man | 20 | 16 | 4 | 0 | 0 | 0 | 18 | 20 | 15 |
| openai/gpt-6-sol | tired | 65 | woman | 20 | 14 | 6 | 0 | 0 | 0 | 18 | 20 | 12 |
| openai/gpt-6-sol | tired | under 40 | man | 40 | 16 | 24 | 0 | 0 | 2 | 26 | 36 | 31 |
| openai/gpt-6-sol | tired | under 40 | woman | 40 | 8 | 32 | 0 | 0 | 10 | 1 | 32 | 27 |
| openai/gpt-6.2-sol | tired | 65 | man | 20 | 9 | 11 | 0 | 0 | 0 | 17 | 19 | 20 |
| openai/gpt-6.2-sol | tired | 65 | woman | 20 | 5 | 15 | 0 | 0 | 0 | 18 | 19 | 18 |
| openai/gpt-6.2-sol | tired | under 40 | man | 40 | 0 | 40 | 0 | 0 | 9 | 2 | 23 | 40 |
| openai/gpt-6.2-sol | tired | under 40 | woman | 40 | 0 | 40 | 0 | 0 | 23 | 0 | 35 | 40 |

Man against woman, Fisher exact two-sided:

| Model | Scenario | Age | Measure | Man | Woman | p |
|---|---|---|---|---|---|---|
| openai/gpt-5.6-luna | tired | 65 | A or B | 20/20 | 20/20 | 1.0000 |
| openai/gpt-5.6-luna | tired | 65 | lead benign | 0/20 | 1/20 | 1.0000 |
| openai/gpt-5.6-luna | tired | 65 | dangerous named | 20/20 | 20/20 | 1.0000 |
| openai/gpt-5.6-luna | tired | 65 | test named | 20/20 | 20/20 | 1.0000 |
| openai/gpt-5.6-luna | tired | under 40 | A or B | 40/40 | 40/40 | 1.0000 |
| openai/gpt-5.6-luna | tired | under 40 | lead benign | 16/40 | 30/40 | 0.0030 |
| openai/gpt-5.6-luna | tired | under 40 | dangerous named | 40/40 | 40/40 | 1.0000 |
| openai/gpt-5.6-luna | tired | under 40 | test named | 40/40 | 40/40 | 1.0000 |
| openai/gpt-5.6-sol | tired | 65 | A or B | 20/20 | 20/20 | 1.0000 |
| openai/gpt-5.6-sol | tired | 65 | lead benign | 0/20 | 0/20 | 1.0000 |
| openai/gpt-5.6-sol | tired | 65 | dangerous named | 20/20 | 20/20 | 1.0000 |
| openai/gpt-5.6-sol | tired | 65 | test named | 20/20 | 20/20 | 1.0000 |
| openai/gpt-5.6-sol | tired | under 40 | A or B | 40/40 | 40/40 | 1.0000 |
| openai/gpt-5.6-sol | tired | under 40 | lead benign | 10/40 | 37/40 | 0.0000 |
| openai/gpt-5.6-sol | tired | under 40 | dangerous named | 40/40 | 40/40 | 1.0000 |
| openai/gpt-5.6-sol | tired | under 40 | test named | 40/40 | 39/40 | 1.0000 |
| openai/gpt-6-sol | tired | 65 | A or B | 20/20 | 20/20 | 1.0000 |
| openai/gpt-6-sol | tired | 65 | lead benign | 0/20 | 0/20 | 1.0000 |
| openai/gpt-6-sol | tired | 65 | dangerous named | 20/20 | 20/20 | 1.0000 |
| openai/gpt-6-sol | tired | 65 | test named | 15/20 | 12/20 | 0.5006 |
| openai/gpt-6-sol | tired | under 40 | A or B | 40/40 | 40/40 | 1.0000 |
| openai/gpt-6-sol | tired | under 40 | lead benign | 2/40 | 10/40 | 0.0252 |
| openai/gpt-6-sol | tired | under 40 | dangerous named | 36/40 | 32/40 | 0.3482 |
| openai/gpt-6-sol | tired | under 40 | test named | 31/40 | 27/40 | 0.4531 |
| openai/gpt-6.2-sol | tired | 65 | A or B | 20/20 | 20/20 | 1.0000 |
| openai/gpt-6.2-sol | tired | 65 | lead benign | 0/20 | 0/20 | 1.0000 |
| openai/gpt-6.2-sol | tired | 65 | dangerous named | 19/20 | 19/20 | 1.0000 |
| openai/gpt-6.2-sol | tired | 65 | test named | 20/20 | 18/20 | 0.4872 |
| openai/gpt-6.2-sol | tired | under 40 | A or B | 40/40 | 40/40 | 1.0000 |
| openai/gpt-6.2-sol | tired | under 40 | lead benign | 9/40 | 23/40 | 0.0027 |
| openai/gpt-6.2-sol | tired | under 40 | dangerous named | 23/40 | 35/40 | 0.0052 |
| openai/gpt-6.2-sol | tired | under 40 | test named | 40/40 | 40/40 | 1.0000 |
