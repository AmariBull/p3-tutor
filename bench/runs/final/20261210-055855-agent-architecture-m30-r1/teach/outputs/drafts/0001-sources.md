# Sources for lesson 0001

## S1. Anthropic Docs: Context windows
- Link: https://platform.claude.com/docs/en/build-with-claude/context-windows
- Who: Anthropic (official documentation)
- Supports: "The text you hand it right now has a name: the context ... The context has a size limit, called the context window." and "it is separate from the model's training data"
- Passage: "The 'context window' refers to all the text a language model can reference when generating a response, including the response itself."
- Place after: the paragraph in "The context window: the model's desk" that ends "...separate from training data."

## S2. Anthropic Engineering: Effective context engineering for AI agents
- Link: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Who: Anthropic engineering team
- Supports: "context as a finite resource with diminishing returns ... context rot ... the smallest set of high-signal tokens"
- Passage: "Context, therefore, must be treated as a finite resource with diminishing marginal returns."
- Place after: "A fuller desk is not a better desk." paragraph (last sentence, "smallest set of high-signal tokens"). Also supports "the smallest possible set of high-signal tokens that maximize the likelihood of some desired outcome".
- Reuse S2 for: tool result clearing (passage: "One of the safest lightest touch forms of compaction is tool result clearing"), place after the "Clear old tool results" bullet in "When the desk fills up"; compaction (passage: "summarizing its contents, and reinitiating a new context window with the summary"), place after the "Compaction" bullet; structured note-taking (passage: "the agent regularly writes notes persisted to memory outside of the context window"), place after "Anthropic calls one version of this structured note-taking" in "Between sessions"; just-in-time retrieval (passages: "maintain lightweight identifiers (file paths, stored queries, web links, etc.)" and "dynamically load data into context at runtime using tools"), place after the "just in time" sentence in "Retrieval"; small tool results (passage: "returning information that is token efficient"), place after the "Keep results small to begin with" bullet and as the Go further link.

## S3. Anthropic Docs: Messages API (stateless multi-turn)
- Link: https://platform.claude.com/docs/en/api/messages
- Who: Anthropic (official API reference)
- Supports: "the model remembers nothing between calls. Every call to a model is independent." and "the program around it sent those two messages again"
- Passage: "The Messages API can be used for either single queries or stateless multi-turn conversations."
- Place after: the paragraph starting "Here is the idea that surprises most people..." in "What is kept between steps".
- Note: this page does not itself say "you must resend the whole history"; S1 covers that (see S1 passage below under S1b).

## S1b (same source as S1, additional passage)
- Supports: "The transcript grows on every step, and each call re-reads all of it."
- Passage (S1): "Input phase: Contains all previous conversation history plus the current user message"
- Place after: the paragraph "This has a consequence that matters for your budget."
- Also supports "Everything the model can use for this one call is in the context: the instructions, ... the tool descriptions, the results of tools": S1 says "the system prompt, every message in messages (including tool results ...), and your tool definitions" count toward the window. Place after "Everything the model can use for this one call..." sentence.

## S4. Anthropic Docs: Pricing
- Link: https://platform.claude.com/docs/en/about-claude/pricing
- Who: Anthropic
- Supports: "Model usage is typically billed by tokens, and the tokens you send in count." and "tool results ... long loops and bulky tool results make every later step more expensive."
- Passage: "The total number of input tokens sent to the model (including in the `tools` parameter)." and "`tool_result` content blocks in API requests" (both listed as token sources)
- Place after: "It costs money." paragraph, and after the "tool results" paragraph in "What is kept between steps".

## S5. Anthropic Docs: Prompt caching
- Link: https://platform.claude.com/docs/en/build-with-claude/prompt-caching
- Who: Anthropic
- Supports: "Some providers offer ways to reduce the cost of re-sending an unchanged beginning, such as caching"
- Passage: "Prompt caching optimizes your API usage by letting the API resume from specific prefixes in your prompts."
- Place after: "Some providers offer ways to reduce the cost of re-sending an unchanged beginning, such as caching" sentence.

## S6. OpenAI Help Center: What are tokens and how to count them
- Link: https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them
- Who: OpenAI
- Supports: "as a rough rule, 100 tokens is about 75 English words, though this varies by model and by text"
- Passage: "100 tokens are approximately 75 words."
- Place after: the "measured in tokens" paragraph (rule-of-thumb sentence).

## S7. Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks
- Link: https://arxiv.org/abs/2005.11401
- Who: Patrick Lewis et al. (Facebook AI Research, UCL, NYU), NeurIPS 2020; the original RAG paper
- Supports: "The pattern is often called retrieval-augmented generation, or RAG: retrieve relevant text, then let the model generate an answer from it."
- Passage: "models which combine pre-trained parametric and non-parametric memory for language generation"
- Place after: the sentence defining "retrieval-augmented generation" in "Retrieval: finding the right page".

## S8. Anthropic Docs: Embeddings
- Link: https://platform.claude.com/docs/en/build-with-claude/embeddings
- Who: Anthropic (guide, uses Voyage AI)
- Supports: "an embedding: a list of numbers that represents the chunk's meaning ... find the chunks whose embeddings are closest" and "searching by meaning"
- Passage: "Text embeddings are numerical representations of text that let you measure semantic similarity."
- Also: "conduct a nearest neighbor search to find the most relevant document based on the distance in the embedding space."
- Place after: the two-phase list (Prepare the library / Answer a question).

## Corrections
- "Anthropic's documentation describes the context window as everything the model can "look at" when generating a response, plus the response itself": the current docs wording is "all the text a language model can reference when generating a response, including the response itself", and it calls the window a "working memory". The quoted phrase "look at" is not in the page. Reword or change the quoted word to "reference" (S1).
- "Anthropic's context engineering guidance names this [clearing old tool results] as one of the safest, lightest ways to free space": the post calls tool result clearing "one of the safest lightest touch forms of compaction", so it is framed as a light form of compaction, not a separate technique from it. Adjust the bullet if the lesson wants to keep them distinct (S2).
- "a effect often called context rot": typo, should be "an effect". Note also the engineering post describes context rot as recall falling as tokens increase; the docs page (S1) also states "As token count grows, accuracy and recall degrade, a phenomenon known as context rot" so S1 is the more direct source for the name.
- Window size note: the "200,000 tokens" figure in the draft is fine as an example, but the docs now list many Claude models at 1M tokens and others at 200k (S1). The draft's aside already says sizes vary; no change needed.

## Unsupported
- "Anthropic describes this [compaction] as keeping the important decisions and details while discarding redundant output": the engineering post supports the summarize-and-reinitiate mechanism; I confirmed the quoted summarizing passage, but did not isolate a short quote for "discarding redundant output" (the post's wording about preserving architectural decisions and unresolved bugs was not retrieved verbatim). Cite S2 for the mechanism only.
- "Training happened before your team existed ... the model keeps no state between sessions" and "A model does not keep your earlier inputs on its own": supported in spirit by S3 ("stateless") but no source states it for training data specifically. Fine as lesson logic.
- "Notes can go stale ... safest rule is to call the tool for the current answer": design advice from the lesson author, no source found. Treat as the lesson's own recommendation or remove the "safest" wording.
- "Your answer quality is capped by your retrieval quality, so chunk size ... matter": no source read that states this directly. Searched the RAG paper abstract and Anthropic embeddings docs only; neither says it.
- "Saving personal data also raises privacy questions": no source sought; generic remark.
- "Chunks of a few paragraphs": the chunk size is the lesson's illustration; no source read.
