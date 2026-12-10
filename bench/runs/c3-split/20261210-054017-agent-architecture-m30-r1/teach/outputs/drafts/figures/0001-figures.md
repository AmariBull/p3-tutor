# Figures for lesson 0001

1. File: `0001-1-context-growth.svg` (replaces `fig-placeholder-growth`)
   Place after: the paragraph ending "...but cached tokens still occupy the window.)" in "What is kept between steps" (the placeholder's current position).
   Caption: Each call re-sends everything from the call before (plain) and adds something new (hatched), so the desk grows 1,550, 1,900, 3,950, 4,150 and 11,550 tokens are paid for in all.

2. File: `0001-2-where-info-lives.svg` (replaces `fig-placeholder-where`)
   Place after: the table in "What is kept between sessions: notes" (the row "Jordan prefers morning slots...").
   Caption: Only the system prompt and this session's chat sit on the desk by default; notes, records and manuals stay outside until loaded, looked up or searched.

3. File: `0001-3-retrieval-pipeline.svg` (replaces `fig-placeholder-retrieval`)
   Place after: the list item "Add to the desk. Put the top few chunks in front of the model with the question." in "Retrieval: finding the right page".
   Caption: Retrieval splits a manual into chunks, indexes them, searches with the question, and puts only the best few chunks on the desk.

Notes for the teach skill
- Figure 1 new-token amounts (350, 2,050, 200) are the differences between the table's totals (the table gives 1,550 / 1,900 / 3,950 / 4,150, and the sum 11,550).
- Each SVG has its own light background rectangle so it stays readable in the dark theme.
- Suggested `<figure>` markup: put the `<svg>` inline or via `<img src="figures/...svg" alt="...">`, using each figure's `<title>` text as the alt, then a `<figcaption>`.
