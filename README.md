# Network containment · Evaluating LLM schedules

A model can return a better schedule when it succeeds and still lose on average. On five weighted trees, a depth-based prompt raised the number of valid answers from **7 to 12 out of 15**. Its average score rose by **11.00 percentage points** even though its valid answers saved less value on average.

I designed the prompt experiments, evaluated 35 responses and integrated the report for a four-person algorithms project. The team also built an exact branch-and-bound solver. This repository focuses on the model evaluation.

## Why depth matters

Infection starts at the root. Each round, protect one healthy node before infection spreads one edge. The score is the fraction of node value that stays healthy. An illegal move or an incomplete schedule earns zero.

```text
                  root
                 /    \
Round 1       A (4)   B (5)
                |       |
Round 2       C (8)   D (2)
```

| Schedule | Outcome | Saved |
|---|---|---:|
| A → B | B was infected at the end of round 1 | 0/19 |
| A → C | Legal, but protecting A already saved C | 12/19 |
| A → D | Protects both descendants | 14/19 |
| B → C | Protects both descendants and the more valuable parent | 15/19 |

Before round *d*, infection can have travelled at most *d − 1* edges. Taking one ID from each successive depth therefore guarantees a healthy, previously unchosen node. The choice can still waste a turn on a branch that is already safe. In the experiment, **75 of 217** executed depth-based moves did so.

## Measurements

| Prompt | Valid | Illegal | Blank | Mean, all attempts | Mean, valid only |
|---|---:|---:|---:|---:|---:|
| P0 · Baseline | 7/15 | 7 | 1 | 31.72% | 67.97% |
| P1 · Replay pilot | 0/5 | 4 | 1 | 0.00% | — |
| P2 · One ID per depth | 12/15 | 0 | 3 | 42.72% | 53.40% |

**What changed.** P0 suggested a weighted-subtree greedy strategy. P1 required replaying the schedule. In the initial ten trials, eight illegal moves selected a node infected just one round earlier. P2 grouped IDs and values by depth and asked for one choice per line. All 12 nonblank P2 responses followed the rule.

**What the results support.** P2 improved the mean on four of five trees. In the six pairs where both schedules were valid, P0 averaged 66.09% and P2 averaged 55.46%. The gain came from preventing invalid moves. The two sets of valid replies differ, so the valid-only averages need care.

**Limits.** Each trial used a separate non-personalized GPT-6.2 Instant chat with text input and no observed tool use. P0 and P2 each had three trials per tree. P1 was a single-run pilot on each tree. Blank turns counted as zero, and their cause is unknown. P2 changed both presentation and strategy after we saw the initial results. Testing on unseen trees would help assess generalization.

## Run locally

Use Python 3.10+ with the standard library.

```sh
python3 demo.py
python3 evaluate.py
```

[demo.py](demo.py) replays the synthetic example above. [evaluate.py](evaluate.py) recomputes the scores from [35 anonymized measurements](trials.csv). The original course instances, team submission and student identifiers are excluded.
