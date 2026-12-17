# DevOps and SRE interview preparation

This repository is organized for preparation first and source lookup second. The searchable dashboard gives you topic routes, while the curated guides supply study order, explanations, diagrams, practice drills, and mock interview prompts. Full-text search covers the guides and topic-first question library; use your PDF viewer to search the supplied PDF. Historical source material remains available in the archive.

## Start here

For topic-first question practice, start with the [question library](read.html?path=question-library/README.md). It organizes more than 1,700 original-source question records by domain and subtopic; repeated numbering and overlapping source collections are preserved rather than presented as unique questions.

1. Choose a time budget in the [study plan](read.html?path=guides/01-study-plan.md).
2. Review the [answer frameworks](read.html?path=guides/02-answer-frameworks.md).
3. Work through the [system design guide](read.html?path=guides/03-system-design.md) and [Kubernetes guide](read.html?path=guides/04-kubernetes.md).
4. Use the [Cloud platform and networking dashboard](read.html?path=guides/14-cloud-platforms-and-networking.md) to compare AWS, Google Cloud, and Azure, then study [DNS, TLS, security, and load balancing](read.html?path=guides/05-networking-security.md).
5. Continue with [CI/CD/GitOps](read.html?path=guides/06-cicd-gitops.md), [observability/SRE](read.html?path=guides/07-observability-sre.md), and [data/DR](read.html?path=guides/08-data-dr.md).
6. Review [capacity and leadership](read.html?path=guides/09-capacity-leadership.md), [specialist topics](read.html?path=guides/10-specializations.md), and the [mock interview](read.html?path=guides/11-mock-interview.md).
7. Follow the dedicated [AI systems study map](read.html?path=guides/ai/README.md): AI/ML foundations, MLOps, LLM inference, RAG, vector databases, and agents/AIOps have separate guides and drill routes.
8. Practice with [hands-on drills and runbooks](read.html?path=guides/12-labs-and-runbooks.md), then use the question banks linked from each guide.
9. Run the [interactive interview drill](read.html?path=tools/practice/README.md) for timed scenario practice and local self-review.

See the [curriculum map](read.html?path=guides/README.md) for the full route.

## Open the site with GitHub Pages

This repository now has a static [homepage](index.html) that links to the interactive drill and study guides. To publish it, open **Settings → Pages** on the GitHub repository, select **Deploy from a branch**, choose `main` and `/(root)`, then save. After GitHub finishes its first build, use:

- [Preparation homepage](https://sathishkumarandavar.github.io/devops-prep-brushup/)
- [Direct interview drill](https://sathishkumarandavar.github.io/devops-prep-brushup/tools/practice/interview-drill.html)

The site reflects files pushed to `main`; local uncommitted changes will not appear there. The dashboard downloads its roughly 5 MB search index only after you enter a query. Click a question result to open a focused answer page with its matched study-guide section and diagram; the full guide and original source are linked there. Rebuild the index after Markdown changes with [`tools/scripts/build_search_index.py`](read.html?path=tools/scripts/README.md). The drill itself is self-contained and stores scores in the visitor's browser.

```mermaid
flowchart LR
    P[Pick a study plan] --> F[Learn an answer framework]
    F --> D[Draw and explain a design]
    D --> O[Practice operations and failures]
    O --> B[Use source banks for retrieval]
    B --> M[Run a mock and review weak areas]
    M --> D
```

## Reference library

The source-preserving question sets are grouped by their original phases. Their numbering and ordering remain unchanged.

1. [Phase 1 — Foundations and core interview batches](read.html?path=archive/historical/phase-1-foundations-and-core-batches/README.md)
2. [Phase 2 — Cloud, platform, SRE and architecture](read.html?path=archive/historical/phase-2-cloud-platform-sre-and-architecture/README.md)
3. [Phase 3 — Advanced specializations and resume-based interview](read.html?path=archive/historical/phase-3-advanced-specializations-and-resume/README.md)
4. [Supplemental practice sets](read.html?path=archive/supplemental-practice/README.md): capacity/reliability, resume-based Q&A, Ansible, and topic-by-topic core basics

## Diagrams and page visuals

The supplied [Interview Preparation Plan PDF](resources/source-materials/Interview%20Preparation%20Plan.pdf) is stored with the repository. Topic extracts refer to a different 922-page edition; the supplied PDF has 775 physical pages, so the two page-number schemes remain distinct. The [diagram index](read.html?path=resources/diagrams/README.md) links the source image library, supplemental system flows, and detailed visuals for every curated preparation topic.

## Source integrity

- Original question wording and numbering are retained in the topic extracts.
- Batches and question series are kept separate, even when their numbering overlaps.
- No inferred answers or replacement diagrams are presented as original source.
- Contact details are redacted in the public Markdown extracts.
- New material must be clearly labelled **Supplemental** or **Reconstructed**.
- The seven [archived source-record parts](read.html?path=archive/source-records/README.md) remain available as a page-ordered audit trail.

## Folder map

| Folder | Purpose |
|---|---|
| `guides/` | Curated study map, study plans, core guides, drills, and mock interview plan |
| `question-library/` | Generated topic/subtopic question files, source-order symlink aliases, and indexes |
| `guides/ai/` | Separate AI/ML, MLOps, LLM serving, RAG, vector database, and agents/AIOps learning paths |
| `guides/platform/` | Focused guides for Kubernetes scheduling/compute, cloud object storage, and cache consistency |
| `guides/specializations/` | Separate service mesh, Cassandra, JVM, and Ansible deep dives |
| `archive/` | Historical banks, supplemental source sets, provenance records, and completeness audit |
| `archive/historical/phase-1-foundations-and-core-batches/`, `archive/historical/phase-2-cloud-platform-sre-and-architecture/`, `archive/historical/phase-3-advanced-specializations-and-resume/` | Historical question banks organized by source phase; numbering and topic boundaries are preserved |
| `archive/supplemental-practice/` | Reconstructed capacity/reliability and resume-based practice sets |
| `tools/practice/` | Offline interactive scenario drill and practice instructions |
| `tools/scripts/` | Question-library and search-index generators |
| `resources/` | Diagrams and supplied source material |
| `resources/diagrams/` | Editable supplemental architecture and incident-flow diagrams |
| `resources/source-materials/` | Supplied PDF and extracted visual references |
| `archive/source-records/` | Page-ordered source extracts and audit trail |
| `archive/SOURCE_INVENTORY.md` | Historical source edition and completeness audit |

## Repository references

- [Phase map and source coverage](read.html?path=archive/source-records/README.md)
- [Progress tracker](read.html?path=PROGRESS.md)
- [Source inventory](read.html?path=archive/SOURCE_INVENTORY.md)
- [Architecture and flow diagrams](read.html?path=resources/diagrams/README.md)
- [Curated study guides](read.html?path=guides/README.md)
- [Topic-first question library](read.html?path=question-library/README.md)

## Selected external interview references

These public resources were reviewed for topic coverage; supplemental answers in this repository are independently written, and only selected fundamentals are included.

- [IaC interview question collection](https://github.com/NotHarshhaa/DevOps-Interview-Questions/blob/master/infrastructure-as-code/README.md)
- [DevOps and cloud interview questions](https://nidhiashtikar.medium.com/32-devops-cloud-interview-questions-with-answers-7cb47e7a33dc)
- [KodeKloud DevOps interview preparation guide](https://kodekloud.com/blog/devops-interview-questions/)

## Disclaimer

Interview-preparation resource. Validate resume-derived metrics and project claims against actual experience before using them in an interview.
