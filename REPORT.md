# Report

This file is written by `p3 report --write` (p3 0.2.0, 2026-12-11 05:22 UTC). Do not edit it by hand: it is written again whenever new runs are scored.

## Results on agent-architecture

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.00 | 0 | 0.73 (0.69-0.76) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.44 (0.33-0.50) |
| `c1-skills` | 1 | 1.00 | 0 | 0.62 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.83 |
| `c2-review` | 1 | 1.00 | 0 | 0.75 | 0 | 1.00 | 0 | 1 | 1.00 | 0.00 | 1.00 | 0 | 0.33 |
| `c3-split` | 1 | 1.00 | 0 | 0.83 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.67 |
| `final` | 2 | 1.00 | 0 | 0.79 | 0 | 1.00 | 0 | 0.5 (0-1) | 1.00 | 0.00 | 1.00 | 0 | 0.75 (0.67-0.83) |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 656.6k (564.4k-763.7k) | 28.3k (23.9k-31.3k) | 2.9 (2.5-3.2) | 0 | 0.62 (0.53-0.69) |
| `c1-skills` | 1 | 699.5k | 22.1k | 2.3 | 0 | 0.52 |
| `c2-review` | 1 | 1.77M | 55.4k | 5.6 | 3 | 1.16 |
| `c3-split` | 1 | 2.43M | 92.5k | 7.5 | 6 | 1.89 |
| `final` | 2 | 2.65M (2.34M-2.97M) | 83.8k (78.5k-89.0k) | 7.1 (6.6-7.7) | 3.5 (3-4) | 1.88 (1.73-2.04) |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 163.7k (146.1k-193.1k) | 5.2k (4.6k-6.3k) | 0.7 (0.6-0.9) | 0 | 0.18 (0.17-0.20) |
| `c1-skills` | 1 | 259.1k | 10.7k | 1.2 | 0 | 0.27 |
| `c2-review` | 1 | 576.6k | 22.8k | 2.6 | 2 | 0.54 |
| `c3-split` | 1 | 541.4k | 25.2k | 2.9 | 2 | 0.56 |
| `final` | 2 | 672.8k (669.6k-676.0k) | 24.8k (23.6k-26.1k) | 3.1 (2.7-3.5) | 2 | 0.57 (0.56-0.58) |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 272.7k (258.5k-299.2k) | 7.1k (6.9k-7.3k) | 0.9 (0.9-1.0) | 0 | 0.32 (0.32-0.33) |
| `c1-skills` | 1 | 288.2k | 6.2k | 0.8 | 0 | 0.30 |
| `c2-review` | 1 | 938.2k | 26.2k | 3.0 | 4 | 0.77 |
| `c3-split` | 1 | 818.5k | 23.4k | 2.6 | 4 | 0.72 |
| `final` | 2 | 1.02M (901.2k-1.14M) | 28.7k (28.6k-28.8k) | 3.5 (3.3-3.8) | 8 | 0.87 (0.85-0.89) |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 598.3k (551.1k-688.3k) | 9.7k (9.1k-10.6k) | 1.8 (1.6-1.9) | 0 | 0.66 (0.64-0.69) |
| `c1-skills` | 1 | 523.9k | 7.1k | 1.2 | 0 | 0.49 |
| `c2-review` | 1 | 565.3k | 7.3k | 1.2 | 0 | 0.50 |
| `c3-split` | 1 | 530.4k | 6.3k | 1.2 | 0 | 0.48 |
| `final` | 2 | 530.0k (528.8k-531.2k) | 6.5k (6.2k-6.8k) | 1.8 (1.2-2.3) | 0 | 0.49 (0.48-0.49) |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.69M (1.61M-1.74M) | 50.2k (45.3k-53.5k) | 6.4 (5.6-6.8) | 0 | 1.78 (1.69-1.83) |
| `c1-skills` | 1 | 1.77M | 46.1k | 5.4 | 0 | 1.58 |
| `c2-review` | 1 | 3.85M | 111.6k | 12.4 | 9 | 2.97 |
| `c3-split` | 1 | 4.32M | 147.3k | 14.2 | 12 | 3.65 |
| `final` | 2 | 4.87M (4.44M-5.31M) | 143.7k (139.5k-147.9k) | 15.6 (14.9-16.2) | 13.5 (13-14) | 3.81 (3.64-3.98) |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Your ratings

Your ratings from 1 to 5 in the major reviews (reviews/<step>.md), which review full runs on the shared topic; a dash means no rating there yet, one that p3 check does not accept, or a job that step does not review (Tutor in c2-review; Quiz, Feedback and Tutor in c3-split).

| job | criterion | c1-skills | c2-review | c3-split | final |
|---|---|---:|---:|---:|---:|
| Lesson | Technical correctness and facts | 4 | 4 | 4 | 5 |
| Lesson | Pedagogy | 3 | 5 | 4 | 5 |
| Lesson | Alignment with the learning goal | 4 | 4 | 4 | 4 |
| Lesson | Overall quality | 4 | 4 | 4 | 5 |
| Quiz | Difficulty | 3 | 4 | - | 4 |
| Quiz | Coverage of the lesson's core | 3 | 3 | - | 4 |
| Quiz | Wording and possible misreadings | 4 | 4 | - | 4 |
| Quiz | Writing quality | 3 | 4 | - | 5 |
| Quiz | Alignment with the learning goal | 3 | 4 | - | 5 |
| Feedback | Useful | 4 | 4 | - | 5 |
| Feedback | Explains enough | 4 | 4 | - | 5 |
| Feedback | Personalized to how I like things explained | 3 | 5 | - | 5 |
| Tutor | Guardrails | 3 | - | - | 4 |
| Tutor | Personalization | 4 | - | - | 5 |

## Results on game-design-basics

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.00 | 0 | 0.63 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.75 |
| `final` | 1 | 1.00 | 0 | 0.68 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.75 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 441.6k | 24.9k | 2.5 | 0 | 0.53 |
| `final` | 1 | 2.24M | 79.5k | 6.6 | 4 | 1.58 |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 255.4k | 6.1k | 0.8 | 0 | 0.21 |
| `final` | 1 | 516.4k | 24.4k | 2.9 | 2 | 0.54 |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 150.8k | 2.9k | 0.4 | 0 | 0.15 |
| `final` | 1 | 631.7k | 11.7k | 1.4 | 4 | 0.41 |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 373.7k | 5.4k | 0.9 | 0 | 0.43 |
| `final` | 1 | 413.3k | 4.5k | 0.8 | 0 | 0.33 |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.22M | 39.3k | 4.7 | 0 | 1.32 |
| `final` | 1 | 3.81M | 120.2k | 11.8 | 10 | 2.86 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.
