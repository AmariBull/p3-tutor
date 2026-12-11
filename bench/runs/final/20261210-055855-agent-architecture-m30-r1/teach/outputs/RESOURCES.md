# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source on context as a finite resource, compaction, tool-result clearing, structured note-taking and just-in-time retrieval. Use for: anything on what an agent keeps in context and how to manage it.
- [Docs: Context windows (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  How the window fills as a conversation grows, and context rot. Use for: window limits and what counts toward them.
- [Docs: Messages API reference (Anthropic)](https://platform.claude.com/docs/en/api/messages)
  Describes stateless multi-turn use. Use for: the fact that your program supplies the history each call.
- [Docs: Pricing (Anthropic)](https://platform.claude.com/docs/en/about-claude/pricing)
  Token-based billing, including tool results. Use for: budget estimates.
- [Docs: Prompt caching (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
  Reducing the cost of re-sending an unchanged prefix. Use for: cutting per-request cost.
- [Docs: Embeddings (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/embeddings)
  What embeddings are and how nearest-neighbor search finds documents. Use for: designing manual search.
- [Paper: "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks" by Lewis et al.](https://arxiv.org/abs/2005.11401)
  The original RAG paper. Use for: the origin and definition of retrieval-augmented generation.
- [Help article: "What are tokens and how to count them" (OpenAI)](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
  Rule of thumb of about 75 words per 100 tokens. Use for: rough token estimates; check your chosen model's own tokenizer.

## Wisdom (Communities)

- Local: the senior design team's own design review
  Use for: testing the context / notes / library split against teammates' objections.

## Gaps

- No community for agent builders has been vetted yet; add one once the learner says whether they want one.
