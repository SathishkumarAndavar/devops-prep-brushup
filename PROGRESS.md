# Preparation progress

## Supplied source edition and visual update
- [x] Stored the supplied 775-page `Interview Preparation Plan.pdf` under `resources/source-materials/`.
- [x] Extracted and indexed 20 source diagrams by physical page in the supplied edition.
- [x] Added a visual companion section to all 23 topic folders; only directly relevant diagrams are embedded.
- [x] Documented that this supplied PDF is a separate edition from the historical 922-page inventory below.
- [x] Added a curated preparation curriculum with timed plans, answer frameworks, system design, Kubernetes, networking/security, CI/CD, SRE, data/DR, leadership, specialist topics, mock interview, and hands-on drills.
- [x] Added a guided system-design walkthrough, Kubernetes lifecycle and rollout diagnosis, network/security path, GitOps delivery flow, SLO/incident guide, data recovery guide, and runbook template.

## Repository setup
- [x] Public repository created
- [x] README and study map committed
- [x] Source inventory and provenance policy committed
- [x] Batch 16 topic scope — reconstructed supplemental Q161–Q200 committed
- [x] Rakuten resume-based interview practice Q1–Q28 committed
- [ ] Import verified original question sets from original chat/source artifacts
- [ ] Recover missing historical batches and compare duplicate numbering
- [x] Add system-design exercises and architecture diagrams
- [x] Add hands-on labs and troubleshooting runbooks
- [ ] Run final completeness and privacy audit

## Content currently pushed

| Content | Repository path | Provenance |
|---|---|---|
| Capacity engineering Q161–Q170 | archive/supplemental-practice/16-capacity-reliability-leadership/01-capacity-engineering-q161-q170.md | Reconstructed supplemental |
| Autoscaling and overload Q171–Q180 | archive/supplemental-practice/16-capacity-reliability-leadership/02-autoscaling-overload-q171-q180.md | Reconstructed supplemental |
| Multi-region and Principal leadership Q181–Q200 | archive/supplemental-practice/16-capacity-reliability-leadership/03-multiregion-principal-leadership-q181-q200.md | Reconstructed supplemental |
| Rakuten resume-based Q1–Q14 | archive/supplemental-practice/17-resume-based-interview/01-rakuten-resume-questions-q01-q14.md | Reconstructed from resume and prior interview scope |
| Rakuten resume-based Q15–Q28 | archive/supplemental-practice/17-resume-based-interview/02-rakuten-resume-questions-q15-q28.md | Reconstructed from resume and prior interview scope |

## Historical source recovery still required

| Source set | Status |
|---|---|
| Original consolidated Q1–Q239 guide | Reported in prior context, exact source text not yet recovered in this working session |
| Earlier Batches 1–10 / Q1–Q550 | Topic summaries available; full Q&A not yet recovered; numbering conflicts with Q1–Q239 inventory |
| Batch 4 Q166–Q220 | Historical source gap |
| Batch 11 Q1–Q40 AI/LLM SRE | Previously reported recovered; verbatim text not currently available to import |
| Batch 12 Q41–Q75 Cassandra | Previously reported recovered; verbatim text not currently available to import |
| Batch 13 Q76–Q110 Java/Kotlin/JVM | Topic summary only |
| Batch 14 Q111–Q140 Istio/Envoy | Topic summary only |
| Batch 15 Q141–Q160 Ansible/private cloud | Previously reported recovered; verbatim text not currently available to import |
| Historical Batch 16 Q161–Q200 | Topic scope available; current files are explicitly reconstructed, not verbatim |
| Resume-based Q1–Q28 | Practice set committed; source-specific metrics and achievements should be verified against the resume and actual experience |

## Commit policy

Each meaningful content area is added in a separate commit. Update this tracker only when a commit actually lands.


## Readability improvements
- [x] Added plain-English versions and worked calculations for capacity sizing (Q161).
- [x] Clarified surviving capacity and N+1 zone sizing (Q165, Q167).
- [x] Added a numerical Little's Law example (Q168).
- [x] Added queue-consumer replica sizing explanation and example (Q171).
- [x] Added a percentage-based availability SLI formula and worked example (resume Q8).
- [x] Reviewed all currently committed question files for displayed mathematical formulas; files without equations were left unchanged.
