# Task 5: Comparison of Coding Assistant Answers

| Setup | Average score / 10 |
|---|---:|
| Basic (Task 1) | 7.50 |
| Rude prompt (Task 2) | 7.50 |
| AGENTS.md (Task 3) | 8.00 |
| AGENTS.md + grep (Task 4) | 7.50 |

**Best overall: AGENTS.md (Task 3) (8.00/10).** It has the strongest balance of evidence-backed explanations and careful caveats. Across all four setups, the schema-creation and Spring-instantiation answers are consistently strong. The CSS question is the weakest area because the screenshots recommend modifying and rebuilding the dependency, while the assistant answers mostly propose conditional overrides that are not established as built-in hooks. 

## Token and inference-time comparison

Token counts are estimates; inference times are recorded wall-clock durations.

| Setup | Total tokens | Avg. tokens/question | Total inference time | Avg. time/question |
|---|---:|---:|---:|---:|
| Basic (Task 1) | 5,831 | 1,458 | 333.31 s | 83.33 s |
| Rude prompt (Task 2) | 4,900 | 1,225 | 98.30 s | 24.57 s |
| AGENTS.md (Task 3) | 5,705 | 1,426 | 221.45 s | 55.36 s |
| AGENTS.md + grep (Task 4) | 5,705 | 1,426 | 94.64 s | 23.66 s |

Task 2 used the fewest tokens. It is understandable as I continued working in the same session from Task 1.

Task 4 had the lowest average inference time which I spotted very well while doing the task as the results came very quickly.

Task 3 received the highest answer-quality score, it was much faster than basic approach. It alo gave nice answers and I liked working with AGENTS.md files.

I will definitely continue experimenting with these approaches, as I think I may spot more differences and gain further insights into how different  techniques and repository context influence the accuracy, consistency, and quality of the generated answers.
