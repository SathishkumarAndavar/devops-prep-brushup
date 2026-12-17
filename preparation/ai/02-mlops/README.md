# MLOps: model lifecycle and production operations

[← AI systems map](../README.md) · [Previous: foundations](../01-foundations/README.md) · **Track 02 of 06** · [Next: LLM inference →](../03-llm-inference/README.md)

MLOps applies software delivery, data governance, reproducibility, and operations to the ML lifecycle. It connects data and code changes to a model artifact that can be evaluated, promoted, observed, and rolled back. A pipeline is not reproducible merely because its training script is in Git.

## MLOps lifecycle and model governance

```mermaid
flowchart LR
    SRC[Source data and labels] --> VALID[Schema, quality, privacy, and lineage checks]
    CODE[Versioned code and dependencies] --> TRAIN[Reproducible training job]
    VALID --> TRAIN
    TRAIN --> TRACK[Metrics, parameters, environment, and artifacts]
    TRACK --> REG[Model registry and immutable version]
    REG --> GATE[Offline, robustness, bias, and security gates]
    GATE -->|Approved| STAGE[Staging / shadow / canary]
    GATE -->|Rejected| FIX[Investigate data or model]
    FIX --> TRAIN
    STAGE --> ONLINE[Production inference]
    ONLINE --> OBS[Quality, drift, SLO, cost, and safety monitoring]
    OBS -->|Regression| ROLL[Rollback to known-good model]
    OBS -->|New evidence| SRC
```

Version and retain: source snapshot or data reference, labels, feature transformation code, training code, dependency/runtime image, random seeds where relevant, parameters, evaluation report, model artifact digest, approval, and deployed configuration. Store large data and models in an artifact store with access control; Git should hold code and references, not mutable model blobs or private datasets.

## Training pipelines vs. online inference

| Concern | Training / batch | Online inference |
|---|---|---|
| Main objective | Reproducibility, throughput, experiment quality | Latency, availability, tail behavior, cost per request |
| Scaling unit | Dataset size, parallelism, accelerator-hour budget | QPS, concurrency, model size, token/request cost |
| Failure response | Retry safe stages, checkpoint, quarantine bad data | Timeout, bounded retry, fallback, shed load safely |
| Data concern | Provenance, leakage, labels, retention | Feature freshness, schema compatibility, privacy |
| Release signal | Evaluation gate and review | Canary SLOs plus model-quality/ business signals |

## Promotion and rollback

- Register immutable model versions; promote a version by changing an explicit alias or deployment reference, not overwriting the artifact.
- Validate schema, dependency vulnerabilities, offline metrics, representative cohorts, latency and memory, license/usage constraints, and approval ownership.
- Shadow or canary first when safe. Compare the candidate with baseline using model-quality and service metrics; avoid declaring success from CPU health alone.
- Make feature and API contracts backward compatible during overlap. Rollback may require a compatible feature pipeline and data schema, not just an old model image.
- Retraining is not automatically a fix for drift. Diagnose whether the change is input mix, label delay, upstream feature bug, policy change, or model degradation.

## Monitoring and operational failure modes

Monitor service signals (availability, p50/p95/p99, queue age, saturation, memory/GPU utilization, cost), model signals (prediction distribution, confidence/calibration, feature freshness), and outcome signals (precision/recall or business KPI once labels arrive). Include cohort breakdowns while controlling privacy and cardinality. Detect silent feature skew and training-serving skew, and alert on missing data as well as threshold violations.

## Interview questions

1. **What would you put in a model registry, and why?**

   Store immutable versions and lineage to the producing run, data/feature references, code and environment, evaluation results, approval state, and deployment history. Use access control and clear promotion semantics. A registry supports traceability and rollback; it does not itself prove a model is safe or reproducible.

2. **A retrained model improves offline accuracy but lowers conversion in production. What is your response?**

   Stop promotion or roll back using the release gate. Segment by cohort, compare input and feature distributions, threshold/calibration, latency, and business outcome. Check offline/online parity and delayed-label bias; do not retrain repeatedly until the metric improves without diagnosing the mismatch.

3. **How do you make training reproducible when the input data changes?**

   Record immutable dataset snapshots or stable partition/time references, schema and transformation versions, code/dependency image, parameters, and artifact digest. Re-run a candidate from the same inputs and compare expected outputs within known nondeterminism bounds.

References: [MLflow experiment tracking](https://mlflow.org/docs/latest/tracking/) and [MLflow model registry](https://mlflow.org/docs/latest/registry/).
