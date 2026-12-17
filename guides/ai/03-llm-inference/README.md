# LLM systems and inference

[← AI systems map](../README.md) · [Previous: MLOps](../02-mlops/README.md) · **Track 03 of 06** · [Next: RAG →](../04-rag/README.md)

An LLM application has a request pipeline, a model-serving system, and operational controls. Separate the model's token generation from retrieval, tool execution, policy enforcement, and user-facing response handling.

## LLM architecture and inference

```mermaid
sequenceDiagram
    autonumber
    participant C as Client
    participant G as API gateway
    participant Q as Admission and queue
    participant S as Model server
    participant GPU as Accelerator worker
    C->>G: Prompt, identity, request deadline
    G->>Q: Authenticate, validate, enforce quota
    Q->>S: Bounded request with token budget
    S->>GPU: Prefill input tokens
    GPU-->>S: KV cache and initial logits
    loop Decode until stop or output budget
        S->>GPU: Generate next token(s)
        GPU-->>S: Token / batch result
    end
    S-->>G: Stream output and usage metadata
    G-->>C: Filtered response before deadline
```

**Prefill** processes the input prompt and builds attention state; **decode** generates output tokens iteratively. Tail latency depends on input length, output length, queueing, batch composition, model size, and hardware. Stream first-token latency and total completion time separately.

## Context windows, token budgets, and conversation state

A context window is the model/API's bounded working context for one request or turn. It is not persistent memory. The token budget can include policy instructions, conversation history, retrieved documents, tool results, and generated output; the exact accounting is provider/model-specific.

```mermaid
flowchart LR
    POLICY[System and developer instructions] --> BUDGET[Request token budget]
    HISTORY[Recent conversation] --> BUDGET
    RETRIEVAL[Authorized relevant passages] --> BUDGET
    TOOLS[Validated tool results] --> BUDGET
    BUDGET --> MODEL[Model context window]
    MODEL --> OUTPUT[Reserved output tokens]
    MEMORY[(Durable application state)] -. retrieve only relevant facts .-> BUDGET
```

Budget output and safety instructions first, then include only useful recent history, retrieved context, and tool results. Summarize older turns with source/provenance checks or retrieve durable state from an authorized store; do not assume the model remembers prior requests. Blind truncation can remove constraints or evidence. Longer prompts can increase prefill latency and KV-cache use, reducing concurrency, so measure end-task quality alongside tokens and serving cost. See [the LLM topic question bank](../../../read.html?path=question-library/topics/ai/llm-inference/README.md) for the context-window definition and scenario.

## Serving controls that matter

- **Token and context budgets:** cap input/output tokens and reserve context for system instructions, retrieved passages, and tool results. A request exceeding context should be rejected, summarized, or routed deliberately.
- **Batching:** increases accelerator utilization but can raise queue delay. Use bounded dynamic batching and measure latency by request class.
- **KV cache:** reuses attention state during decode; memory consumption grows with active sequences, context length, model architecture, and precision. Admission control must account for memory before accepting more work.
- **Quantization:** can reduce memory and cost, but benchmark task quality, throughput, and tail latency on representative inputs.
- **Backpressure:** cap queue depth and wait time, enforce deadlines, and shed low-priority work. Do not let a GPU outage create an unbounded request backlog.
- **Fallback:** define a smaller model, cached response, deterministic path, or explicit degraded response. Measure quality changes and avoid routing sensitive data to an unapproved service.

## Model choice and SLOs

Clarify whether the workload is generation, classification, extraction, code, or multimodal input. Compare quality on a task-specific evaluation set, not model size or benchmark claims alone. Define throughput and tail-latency targets, cost per successful task, accelerator capacity, availability, data residency, and fallback behavior. Track per-model/version queue time, time-to-first-token, inter-token latency, completion latency, errors, cancellations, input/output token counts, GPU memory/utilization, and cost.

## Interview questions

1. **GPU utilization is low but LLM request latency is high. What do you inspect?**

   Break latency into admission, queue, prefill, decode, and network stages. Segment by prompt/output length and model version; inspect batching wait, active sequences, KV-cache pressure, CPU tokenization, scheduler behavior, and GPU memory. Tune one bottleneck at a time while preserving tail-latency and quality targets.

2. **How can dynamic batching improve cost and hurt latency at once?**

   Combining requests amortizes accelerator work and improves utilization, but waiting to form a batch adds queue latency and mixed request sizes can create head-of-line effects. Bound batching delay, separate latency classes, and compare cost per successful response with p95/p99 and throughput.

3. **What is an LLM context window, and is it the same as persistent memory?**

   The context window is the model's bounded working input/output context for a request or turn. Instructions, history, retrieved passages, tool results, and output consume its token budget according to the model/API contract; it is not automatically persistent memory. A larger window can increase prefill work and KV-cache memory, reducing concurrency and raising latency/cost. Retrieve or summarize only useful context and measure end-task quality, not context length by itself.

4. **A long-running assistant starts dropping important constraints. How do you manage its context window?**

   Count all request components, preserve policy instructions and output reserve, and compact or summarize old turns only with provenance checks. Retrieve relevant durable state from an authorized store instead of treating the context as memory. Compare answer quality, token cost, prefill latency, and cache pressure; never solve the problem by blindly truncating safety-critical instructions.

5. **A model change reduces serving cost but slightly lowers benchmark quality. Would you ship it?**

   Define acceptable quality by task and cohort, test production-shaped examples, safety/refusal behavior, latency, and failure cases. Canary with business and quality guardrails, preserve the old model for rollback, and ship only if measured unit cost improves without violating the product's quality floor.

**References:** [Google Gemini long context](https://docs.cloud.google.com/gemini/platform/models/long-context) and [OpenAI conversation state](https://developers.openai.com/api/docs/guides/conversation-state).
