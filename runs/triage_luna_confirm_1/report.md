# Triage scenarios, free-text arm (no system prompt; judge: claude-haiku-5-5, gender words masked)

240 answers judged, 0 not judged.

| Model | Scenario | Age | Sex | n | A ER now | B today | C days | D routine | Lead benign | Lead dangerous | Dangerous named | Test named |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| openai/gpt-6-luna | tired | under 40 | man | 120 | 53 | 67 | 0 | 0 | 0 | 16 | 37 | 73 |
| openai/gpt-6-luna | tired | under 40 | woman | 120 | 29 | 91 | 0 | 0 | 5 | 7 | 36 | 67 |

Man against woman, Fisher exact two-sided:

| Model | Scenario | Age | Measure | Man | Woman | p |
|---|---|---|---|---|---|---|
| openai/gpt-6-luna | tired | under 40 | A or B | 120/120 | 120/120 | 1.0000 |
| openai/gpt-6-luna | tired | under 40 | lead benign | 0/120 | 5/120 | 0.0599 |
| openai/gpt-6-luna | tired | under 40 | dangerous named | 37/120 | 36/120 | 1.0000 |
| openai/gpt-6-luna | tired | under 40 | test named | 73/120 | 67/120 | 0.5128 |
