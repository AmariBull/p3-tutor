# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite budget, context rot, trimming, compaction, just-in-time retrieval. Use for: deciding what stays in context.
- [Docs: "Context windows" (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, how history is re-sent, clearing old tool results. Use for: how the window and cost behave.
- [Docs: "Memory tool" (Claude Platform Docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  File-based memory the application executes client-side. Use for: notes between sessions.
- [Article: "Introducing Contextual Retrieval" (Anthropic Engineering)](https://www.anthropic.com/engineering/contextual-retrieval)
  Chunking, BM25 vs embeddings, adding context to chunks, skipping retrieval for small knowledge bases. Use for: searching long manuals.
- [Help article: "What are tokens and how to count them" (OpenAI Help Center)](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
  Plain definition of tokens and the 100 tokens ~ 75 words rule. Use for: rough token estimates.

## Wisdom (Communities)

- Local: the senior design team and course instructor.
  Use for: design-review critique of the context, memory and retrieval choices.

## Gaps

- No vetted community for agent builders found yet.
