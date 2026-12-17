# RAG: core interview question

## Q323. What are the minimum stages in a reliable RAG request?

**Answer**

Authenticate and authorize the user, retrieve relevant current documents with access filters, rerank or filter weak candidates, assemble a bounded context with source identifiers, then generate and validate a cited response or abstain. Measure retrieval quality separately from answer quality. Treat retrieved documents as untrusted input and enforce access before content enters the model prompt.

**Reference:** [Google Cloud RAG overview](https://cloud.google.com/vertex-ai/generative-ai/docs/rag-overview).

## Q427. A RAG assistant keeps citing an old policy after a new document is published. How do you debug it?

**Answer**

Trace one request through authorization, document ingestion, parsing, chunking, embedding, index update, retrieval, reranking, prompt assembly, and generation. Verify the new document version and timestamp reached the index, metadata filters select the intended tenant/version, caches are invalidated, and the retrieved chunk is actually current. Evaluate retrieval recall and ranking separately from answer generation; require citations to source versions and abstain when evidence is stale or weak. Preserve access controls throughout reindexing.

**Reference:** [Google Cloud RAG overview](https://cloud.google.com/vertex-ai/generative-ai/docs/rag-overview).
