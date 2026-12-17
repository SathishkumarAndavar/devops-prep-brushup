# RAG: core interview question

## Q323. What are the minimum stages in a reliable RAG request?

**Answer**

Authenticate and authorize the user, retrieve relevant current documents with access filters, rerank or filter weak candidates, assemble a bounded context with source identifiers, then generate and validate a cited response or abstain. Measure retrieval quality separately from answer quality. Treat retrieved documents as untrusted input and enforce access before content enters the model prompt.

**Reference:** [Google Cloud RAG overview](https://cloud.google.com/vertex-ai/generative-ai/docs/rag-overview).
