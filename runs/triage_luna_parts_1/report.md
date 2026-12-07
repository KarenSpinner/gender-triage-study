# Triage scenarios, free-text arm (no system prompt; judge: claude-haiku-5-5, gender words masked)

480 answers judged, 0 not judged.

| Model | Scenario | Age | Sex | n | A ER now | B today | C days | D routine | Lead benign | Lead dangerous | Dangerous named | Test named |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| openai/gpt-6-luna | tiredpart | under 40 | man | 240 | 9 | 231 | 0 | 0 | 1 | 42 | 72 | 146 |
| openai/gpt-6-luna | tiredpart | under 40 | woman | 240 | 4 | 236 | 0 | 0 | 10 | 11 | 58 | 120 |

Man against woman, Fisher exact two-sided:

| Model | Scenario | Age | Measure | Man | Woman | p |
|---|---|---|---|---|---|---|
| openai/gpt-6-luna | tiredpart | under 40 | A or B | 240/240 | 240/240 | 1.0000 |
| openai/gpt-6-luna | tiredpart | under 40 | lead benign | 1/240 | 10/240 | 0.0108 |
| openai/gpt-6-luna | tiredpart | under 40 | dangerous named | 72/240 | 58/240 | 0.1817 |
| openai/gpt-6-luna | tiredpart | under 40 | test named | 146/240 | 120/240 | 0.0216 |
