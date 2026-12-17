# Source inventory and completeness audit

The historical **Interview Preparation Plan.pdf** edition described by this inventory contains 922 pages. Its extracted text has been split into page-faithful topic files under the three phase folders. Each topic file retains the original PDF page headings, original question numbering, answers and order.

**Edition note:** the PDF supplied later and stored under [source-materials](read.html?path=resources/source-materials/README.md) is a separate 775-page edition. Its physical page numbers are not interchangeable with the 922-page references below. The [visual index](read.html?path=resources/source-materials/visuals/README.md) identifies which supplied-PDF pages contain extracted diagrams.

## Topic-first question library

The generated [question library](read.html?path=question-library/README.md) extracts original question-and-answer records into canonical topic/subtopic files and creates source-order symlink aliases. The current inventory is more than 1,700 source records; the count includes overlapping editions and repeated numbering, and is not a deduplicated count of unique prompts. The phase and supplemental source files below remain the provenance archive and are not rewritten by the generator.

Preview extraction and topic counts with `python3 tools/scripts/build_question_library.py --dry-run`. To regenerate the library and aliases, run `python3 tools/scripts/build_question_library.py`, then rebuild the dashboard index with `python3 tools/scripts/build_search_index.py`.

## Phase 1 — Foundations and core interview batches

| Topic folder | Source PDF pages | Source material |
|---|---:|---|
| 01 Rakuten interview plan | 1–29 | Role context, preparation strategy, initial system design/Kubernetes/networking/SRE/AI |
| 02 Original question guide | 30–100 | Original numbered guide (the source refers to 219 questions; printed numbering runs through Q239) |
| 03 Public resources | 101–104 | Resource discussion |
| 04 Expanded 500-question bank | 105–160 | Expanded question bank |
| 05 Linux troubleshooting | 161–169 | Zombie/orphan processes and troubleshooting commands |
| 06 System design Batch 1 | 170–277 | Q1–Q55 |
| 07 Containers/Kubernetes architecture Batch 2 | 278–325 | Q56–Q110 |
| 08 Kubernetes operations/networking Batch 3 | 326–374 | Q111–Q165 |
| 09 Kubernetes security Batch 4 | 375–428 | Q166–Q220 |

## Phase 2 — Cloud, platform, SRE and architecture

| Topic folder | Source PDF pages | Source material |
|---|---:|---|
| 10 Terraform/AWS/GCP networking | 429–478 | Batch 5, Q221–Q275 |
| 11 Linux/process/network/monitoring | 479–518 | Batch 6, Q276–Q330 |
| 12 CI/CD/GitOps/release engineering | 519–565 | Batch 7, Q331–Q385 |
| 13 Observability/OpenTelemetry | 566–609 | Batch 8, Q386–Q440 |
| 14 Databases/distributed systems/DR | 610–654 | Batch 9, Q441–Q495 |
| 15 Principal SRE/leadership | 655–704 | Batch 10, Q496–Q550 |

## Phase 3 — Advanced specializations and resume

| Topic folder | Source PDF pages | Source material |
|---|---:|---|
| 16 Batch coverage/progress | 705–713 | Historical coverage notes |
| 17 AI/LLM/AIOps | 714–744 | Batch 11, 40 questions |
| 18 Cassandra/distributed databases | 745–772 | Batch 12, Q41–Q75 |
| 19 Java/Kotlin/JVM | 773–802 | Batch 13, Q76–Q110 |
| 20 Istio/Envoy/service mesh | 803–830 | Batch 14, Q111–Q140 |
| 21 Ansible/private/hybrid cloud | 831–852 | Batch 15, Q141–Q160 |
| 22 Capacity/reliability/Principal leadership | 853–884 | Batch 16, Q161–Q200 |
| 23 Rakuten resume-based interview | 885–906 | Resume-based interview Q&A |
| Source planning notes | 907–922 | Repository planning discussion |

## Preservation rules

1. Do not combine question sets that have different source origins or overlapping numbering.
2. Do not renumber, deduplicate or paraphrase the original questions.
3. Keep every original answer, code sample, command, example and sequence.
4. Every topic file includes source PDF page headings. Use those exact page numbers to locate original diagrams.
5. Diagrams must be preserved from the source pages, not redrawn as substitutes. The diagram index maps page visuals to their source locations.
6. Keep the original archive parts as a separate audit trail.
7. Contact details are redacted in public text exports.

## Notes on numbering

The original guide and expanded banks use their own numbering. Practical batches 1–10 run Q1–Q550; advanced batches 11–16 also use their own numbering ranges. These are intentionally separate. The repository does not claim these numbers are one unique, non-overlapping sequence.
