# Misconception to work on: the model runs the tools itself (M4), and remembers on its own (M3)

In quiz 0001 (s1) Riley chose that the model opens the booking system itself (q2) and said the model runs three tools inside one call (q4). Riley also added that the model remembers earlier tool choices across sessions on its own (q6). Riley does know the loop (q1), the need for a stop condition (q3), and that tools are chosen from names and descriptions (q6).

**Evidence:** quiz 0001, submission s1, items q2, q4 and q6; grades/0001-s1.json.

**Implications:** Teach the split between what the model writes (text, including tool requests) and what the program does (runs tools, calls the model again). Count model calls in examples. Connect to context and memory: the model sees only what the program sends it. Submission s2 (taken later) shows whether this has been corrected.
