# Sources for lesson 0001

## S1. Context windows (Claude Platform Docs)
- Link: https://platform.claude.com/docs/en/build-with-claude/context-windows
- Who: Anthropic
- Supports: "The context window is the one sheet: the total amount of text the model can look at when it produces its next output"; also "The window also holds the model's own output as it writes. Input and output share the same sheet of paper."
- Passage: "The 'context window' refers to all the text a language model can reference when generating a response, including the response itself."
- Place after: the sentence ending "...when it produces its next output[1]" (already cited as [1]); also after the aside "Input and output share the same sheet of paper."

### S1 also supports (add these citations)
- Claim: "the system prompt, the tool descriptions, the conversation, tool calls and tool results all count" (section "The context window", list of five things, and the check "1,400").
  - Passage: "Everything in the request counts toward the context window: the system prompt, every message in messages (including tool results...), and your tool definitions."
  - Place after: "What goes on the sheet in an agent? Five things:" list.
- Claim: "The model keeps nothing between calls... the program ... re-sends the whole thing" (section "What is kept between steps").
  - Passage: "The input and output of turn 1 become part of the input of turn 2"
  - Place after: "...re-sends the whole thing, plus the new result, on every step."
- Claim: "Clear old results" lever (section "What is kept between steps").
  - Passage: "Tool result clearing: Clear old tool results in agentic workflows"
  - Place after: "<strong>Clear old results.</strong> ... dropped from the transcript."
- Claim: "Compaction" (summarize early part of the transcript).
  - Passage: "Compaction automatically summarizes earlier parts of the conversation on the server"
  - Place after: the "Summarize" bullet (S2 also supports it).
- Claim: context rot, also stated here.
  - Passage: "As token count grows, accuracy and recall degrade, a phenomenon known as context rot."

## S2. Effective context engineering for AI agents
- Link: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Who: Anthropic (Engineering blog)
- Supports: "Anthropic's engineers describe context as a finite resource and note that as the number of tokens in the window grows, the model's ability to recall information from it tends to fall, which they call context rot"
- Passage: "Context, therefore, must be treated as a finite resource with diminishing marginal returns."
- Place after: the sentence ending "...which they call context rot[2]."

### S2 also supports
- "aim for the smallest set of high-signal tokens": "the smallest possible set of high-signal tokens". Place after: "...makes the result you want likely[2]."
- "tools should return token-efficient information": "returning information that is token efficient". Place after: the "Trim tool results" bullet.
- "compaction": "Compaction is the practice of taking a conversation nearing the context window limit" and summarizing it into a new context window. Place after: the "Summarize" bullet.
- "just-in-time retrieval": agents use tools to "dynamically load data into context at runtime". Place after: "...just-in-time retrieval[2]."
- Note: the "common mix-up" box claim that a crowded window can make the model worse at finding one fact is supported by the same recall passage (the source describes a gradient, not a cliff).

## S3. Memory tool (Claude Platform Docs)
- Link: https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
- Who: Anthropic
- Supports: "Claude stores what it learns in files in a memory directory, and your application, not Anthropic, executes the file operations Claude requests, so you decide where the data lives"
- Passage: "The memory tool operates client-side: Claude requests file operations, and your application runs them."
- Place after: "...so you decide where the data lives[3]."

### S3 also supports
- "The model looks in that directory before it starts a task, and writes into it as it works".
  - Passage: "Claude automatically checks its memory directory before starting a task. As it works, Claude stores what it learns in files under /memories"
  - Place after: "...writes into it as it works[3]."
- The table row "Lasts: until you delete it" and "Lives in files you control": source says files "persist between sessions" and "You control where and how the data is stored." The docs also advise periodic deletion of stale memory ("Memory expiration"), which backs the lesson's stale-note warning. Place after: the paragraph "Notes are flexible but less predictable..."

## S4. Introducing Contextual Retrieval
- Link: https://www.anthropic.com/engineering/contextual-retrieval
- Who: Anthropic (Engineering blog)
- Supports: "Retrieval: searching a store of documents and putting only the best matches into the context"
- Passage: "RAG is a method that retrieves relevant information from a knowledge base and appends it to the user's prompt"
- Place after: "...putting only the best matches into the context[4]."

### S4 also supports
- Keyword (BM25) vs embeddings.
  - Passages: "BM25 ... uses lexical matching to find precise word or phrase matches." and "embedding models excel at capturing semantic relationships, they can miss crucial exact matches"
  - Place after: "using two common methods[4]:" (the two bullets). This also backs the check answer on E-204.
- Chunking: source says chunks are "usually no more than a few hundred tokens".
- Contextual retrieval prepends context: "prepending chunk-specific explanatory context to each chunk before embedding". Place after: "...before indexing it".
- Skip retrieval for small knowledge bases: "If your knowledge base is smaller than 200,000 tokens". Place after: the aside.

## S5. What are tokens and how to count them (OpenAI Help Center)
- Link: https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them
- Who: OpenAI
- Supports: "as a rough rule, 100 tokens is about 75 English words" and "A token is often a short word or part of a longer word"
- Passage: "100 tokens are approximately 75 words." and "A token can represent a character, part of a word, a whole word, or punctuation."
- Place after: "...100 tokens is about 75 English words." (new citation; the draft has none here, and the rule is for English text and approximate)

## Corrections
- "they report that this cut failed retrievals by about half in their tests": the 49% figure (top-20 failure rate 5.7% to 2.9%) is for contextual embeddings combined with contextual BM25. The source gives a smaller figure for contextual embeddings alone. Suggest "about half when contextual embeddings and keyword search are combined" (S4).
- "split each manual into chunks, short passages of a few paragraphs": the source describes chunks as usually "no more than a few hundred tokens", not paragraphs. Minor; "a few hundred tokens at most" is closer (S4).
- "Two things break it ... Cost: every token of manual is billed on every call": consistent with S1 (history is re-sent as input), but "billed" per call is not stated in the S1 page text I read beyond "billed as input tokens, like the rest of the conversation history". Treat as supported but cite the pricing page if you want a direct statement.

## Unsupported
- "The model knows what it learned in training plus the text it is given... Talking to it does not update it" and "what you are seeing there is the product saving information and putting it back in the context": S1 says the window is "different from the large corpus of data the language model was trained on" and is "working memory", which partly backs this, but no source I read says that chat products implement remembered facts by saving and reloading text. Searched the four cited pages only.
- "BM25 ... is good for part numbers and error codes like 'E-204'": S4 says BM25 gives "precise word or phrase matches", which supports the reasoning, but the fetched text did not include an error-code example. Not verified.
- "Memory ... costs: Free to hold; billed only when loaded" (table) and "the Monday transcript is gone when the program ends": no source read states these. They follow from S1 and S3 (memory is client-side storage, history is re-sent as input), but they are inference, not quoted.
- "Program-managed records ... predictable, cheap and easy to test, and the right default" and "a stale note can mislead later sessions": design recommendations by the lesson, not sourced. S3 only supports the need to expire old memory files.
