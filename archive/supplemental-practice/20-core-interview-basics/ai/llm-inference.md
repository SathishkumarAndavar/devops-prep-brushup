# LLM systems and inference: core interview question

## Q322. What is an LLM context window, and is it the same as persistent memory?

**Answer**

The context window is the model's bounded working input/output context for a request or turn. Depending on the API, system instructions, conversation history, retrieved passages, tool results, and generated output all consume token budget. It is not automatically persistent memory across requests. Budget context deliberately, preserve relevant recent state, and use retrieval or summaries when appropriate; longer prompts can increase latency, cost, and serving-memory pressure.

**Reference:** [Google Gemini long context](https://docs.cloud.google.com/gemini/platform/models/long-context) and [OpenAI conversation state](https://developers.openai.com/api/docs/guides/conversation-state).
