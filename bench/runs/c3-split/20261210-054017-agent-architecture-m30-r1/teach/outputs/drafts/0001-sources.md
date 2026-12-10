# Sources for lesson 0001

## S1. Context windows (Claude API documentation)
- Link: https://platform.claude.com/docs/en/build-with-claude/context-windows
- Who: Anthropic
- Supports: "the context window is the limit on how many tokens, input and output together, it can hold at once" and "Anthropic's documentation describes the window as the model's 'working memory'"
- Passage: "all the text a language model can reference when generating a response, including the response itself... a 'working memory' for the model."
- Place after: the paragraph ending "Anthropic's documentation describes the window as the model's "working memory", distinct from the huge body of text it was trained on." (heading: The context window: the model's desk)

## S1 (same source, further claims)
- Supports: "five things typically sit on the desk" (system prompt, tool descriptions, conversation, tool results, model's output)
- Passage: "Everything in the request counts toward the context window: the system prompt, every message in messages (including tool results...), and your tool definitions."
- Place after: the list of five things on the desk

- Supports: "the input and output of one turn become part of the input of the next"
- Passage: "The input and output of turn 1 become part of the input of turn 2"
- Place after: "The documentation states it directly for conversations..." (heading: What is kept between steps)

- Supports: "cached tokens still occupy the window"
- Passage: "Cached prompt prefixes still occupy the context window: prompt caching changes what you pay for those tokens, not whether they count."
- Place after: "(Providers offer discounts for repeated prefixes, called prompt caching...)"

## S2. Effective context engineering for AI agents
- Link: https://anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Who: Anthropic Engineering
- Supports: "context is a finite resource with diminishing returns... context rot... the smallest set of high-signal tokens"
- Passage: "Context, therefore, must be treated as a finite resource with diminishing marginal returns."
- Place after: "Their advice is to look for the smallest set of high-signal tokens that makes the right behavior likely."
- Further passages from the same page, to cite at the places named:
  - Smallest set (same place): "find the smallest set of high-signal tokens that maximize the likelihood of your desired outcome."
  - Clearing tool results (heading: When the desk fills up, first bullet): "One of the safest lightest touch forms of compaction is tool result clearing"
  - Sub-agents (third bullet): a sub-agent "returns only a condensed, distilled summary of its work (often 1,000-2,000 tokens)"
  - Notes (heading: What is kept between sessions: notes, after "structured note-taking"): "Like Claude Code creating a to-do list, or your custom agent maintaining a NOTES.md file"
  - Just-in-time retrieval (heading: Retrieval, after "'just in time' retrieval"): "maintain lightweight identifiers (file paths, stored queries, web links, etc.)"; trade-off: "runtime exploration is slower than retrieving pre-computed data."

## S3. Introducing Contextual Retrieval
- Link: https://www.anthropic.com/engineering/contextual-retrieval
- Who: Anthropic
- Supports: "if your knowledge base is smaller than about 200,000 tokens, roughly 500 pages, you can include all of it in the prompt, and prompt caching makes that faster and cheaper"
- Passage: "smaller than 200,000 tokens (about 500 pages of material)"
- Place after: "First, a check on whether you need it at all..." paragraph (heading: Retrieval: finding the right page)

- Supports: chunks "usually no more than a few hundred tokens"
- Passage: "no more than a few hundred tokens"
- Place after: step 1 "Chunk."

- Supports: keyword search (BM25) is better for exact codes; embeddings encode meaning but can miss exact strings
- Passage: "BM25 (Best Matching 25) is a ranking function that uses lexical matching to find precise word or phrase matches."
- Also: embeddings can miss "crucial exact matches" (the post's example is the query "Error code TS-999").
- Place after: step 2 "Index." and the E-47 check question

- Supports: the revenue-chunk example of lost context
- Passage: "The company's revenue grew by 3% over the previous quarter."
- Place after: "Chunking has a classic failure."

- Supports: "cut failed retrievals in the top 20 by 49% in its tests"
- Passage: "reduced the top-20-chunk retrieval failure rate by 49%"
- Place after: "...in its tests." (end of the chunking paragraph)

## Corrections
- None found. Wording note: the 49% figure in the post is for Contextual Embeddings plus Contextual BM25 together (failure rate 5.7% to 2.9%); the draft's "combining this with keyword search" matches (S3).

## Unsupported
- "https://www.reddit.com/r/LangChain/": the fetch tool refused reddit.com, so I could not confirm the link resolves. Treat it as unverified. Consider dropping it or asking the learner to check it.
- "Many systems run both methods and combine the rankings": I did not find the exact passage in what I read, so it is not cited. It is a mild general statement.
- "Compaction... you keep decisions and open problems and drop the repetition": the study-notes analogy is the draft's own. I did not quote the guide's wording for this. S1 confirms compaction exists as summarizing earlier conversation, but I did not check the passage in S2 on what to keep.
- "providers bill by [tokens]": S1 mentions billing of input and output tokens in the thinking section only. Low risk, not separately cited.
- The cost arithmetic (11,550 total input tokens, 400 tokens per page) is the draft's own illustration and derived from the post's 200,000 tokens per 500 pages. It needs no source.
