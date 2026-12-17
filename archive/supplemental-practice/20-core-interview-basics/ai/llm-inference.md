# LLM systems and inference: core interview question

## Q322. What is an LLM context window, and is it the same as persistent memory?

**Answer**

The context window is the model's bounded working input/output context for a request or turn. Depending on the API, system instructions, conversation history, retrieved passages, tool results, and generated output all consume token budget. It is not automatically persistent memory across requests. Budget context deliberately, preserve relevant recent state, and use retrieval or summaries when appropriate; longer prompts can increase latency, cost, and serving-memory pressure.

**Reference:** [Google Gemini long context](https://docs.cloud.google.com/gemini/platform/models/long-context) and [OpenAI conversation state](https://developers.openai.com/api/docs/guides/conversation-state).

## Q430. A long-running assistant starts dropping important constraints. How do you manage its context window?

**Answer**

Treat the context window as a bounded token budget for the current model request, not durable memory. Count system/developer instructions, recent turns, retrieved passages, tool results, and reserved output tokens according to the provider's API. Preserve safety and task constraints, then compact or summarize older conversation with provenance, retrieve only relevant durable state, and validate summaries rather than blindly truncating history. Store persistent state outside the model context with appropriate access, retention, and user controls. Measure answer quality, token usage, prefill latency, and KV-cache/concurrency impact.

**Reference:** [Google Gemini long context](https://docs.cloud.google.com/gemini/platform/models/long-context) and [OpenAI conversation state](https://developers.openai.com/api/docs/guides/conversation-state).

## Q426. An LLM service's p95 latency and queue age rise during a traffic burst. What do you check first?

**Answer**

Separate queue wait, prompt prefill, token generation, network, and downstream/tool latency. Inspect request rate, prompt and output token distributions, batch size, GPU memory/utilization, concurrency, model-load/cold-start time, throttles, and per-stage p95/p99. Apply bounded queues and deadlines, shed or rate-limit excess work, and scale only when capacity and model-load time justify it. Tune maximum context/output, batching, and concurrency against quality and tail-latency tests; consider quantization or a smaller model only after measuring the quality impact. Keep overload behavior explicit rather than allowing an unbounded queue.

**Reference:** [Google Cloud: generative AI inference](https://cloud.google.com/vertex-ai/generative-ai/docs/learn/models).
