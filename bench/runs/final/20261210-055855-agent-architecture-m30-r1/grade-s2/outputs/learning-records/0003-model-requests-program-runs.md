# Riley mixes up what the model does and what the program does in the agent loop

On the second attempt at quiz 0001 (submission s2), Riley knew the loop structure and that the model only outputs a tool request (q1, q2, q5). Riley still said the model runs the tools itself (M4, q4), said it picks a tool by name alone (q6), and trusted a stuck agent to fix the bug if left to run (M6, q3).
The next lesson should draw a clear line between the model's output (text, including tool requests) and the program's actions (running tools, feeding results back, stopping the loop), and should cover step limits.

**Evidence:** quiz 0001, submission s2, items q3, q4 and q6.
**Implications:** M4 and M6 are open. Check them again when context and memory are taught.
