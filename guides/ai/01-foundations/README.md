# AI and machine-learning foundations

[← AI systems map](../README.md) · **Track 01 of 06** · [Next: MLOps →](../02-mlops/README.md)

## AI vs. ML vs. deep learning

**Artificial intelligence** is the broad goal of systems performing tasks associated with perception, reasoning, prediction, or generation. **Machine learning** is a family of methods that infer a function or policy from data. **Deep learning** uses multi-layer neural networks and is one approach within ML. Not every automation needs ML: deterministic rules are often cheaper, easier to explain, and safer when the rules are known.

| Learning setup | Signal available | Common use | Failure to watch |
|---|---|---|---|
| Supervised | Labeled examples | Classification, regression, ranking | Label error, imbalance, leakage, distribution shift |
| Unsupervised / self-supervised | Structure or pretext signal without task labels | Clustering, representation learning, anomaly candidates | A detected pattern is not automatically meaningful or actionable |
| Reinforcement learning | Rewards from actions over time | Sequential decisions and control | Reward misspecification, unsafe exploration, delayed feedback |
| Generative modeling | Learned data distribution and prompts/conditions | Text, image, audio, or code generation | Plausible output can be false, unsafe, or non-deterministic |

## Training and inference are different operating phases

Training consumes a dataset and compute to produce a model artifact. Inference serves predictions from that artifact under online latency, availability, privacy, and cost constraints. Training may be a large batch job; inference may be a high-QPS online service or a scheduled batch. Keep lineage from data and code through model artifact and production deployment so a result can be reproduced and rolled back.

```mermaid
flowchart LR
    DATA[Versioned data and labels] --> SPLIT[Train/validation/test split]
    SPLIT --> TRAIN[Training and experiment tracking]
    TRAIN --> EVAL[Offline evaluation and safety checks]
    EVAL -->|Pass| ARTIFACT[Versioned model artifact]
    EVAL -->|Fail| ITERATE[Inspect error slices and improve data/model]
    ITERATE --> TRAIN
    ARTIFACT --> DEPLOY[Controlled model release]
    DEPLOY --> SERVE[Online or batch inference]
    SERVE --> MONITOR[Quality, drift, latency, cost, incidents]
    MONITOR -->|Evidence for retraining| DATA
    MONITOR -->|Regression| ROLLBACK[Rollback or use baseline]
```

## Evaluation: choose metrics from the cost of errors

- **Classification:** precision, recall, F1, confusion matrix, and calibration. For rare incidents, accuracy alone can look excellent while recall is unusable.
- **Ranking/retrieval:** recall@k, precision@k, NDCG, MRR, and human relevance judgments.
- **Regression:** MAE/RMSE plus error distribution by important cohort; average error can hide severe subgroup failures.
- **Generative systems:** task success, groundedness, refusal correctness, citation quality, latency, and human review. LLM-as-judge is one signal, not ground truth.
- Split data by time/entity when leakage is possible. Deduplicate related examples across train and test, and evaluate on realistic production-shaped cohorts.

## Interview questions

1. **When would you use rules instead of machine learning?**

   Use deterministic rules when requirements are stable, inputs are well defined, and decisions must be explainable or exact. Use ML when relationships are too complex to hand-code and representative labeled or feedback data exists. Compare quality against a simple baseline, then account for monitoring, drift, inference cost, and human review.

2. **A model has 99% accuracy but misses important production incidents. What do you check?**

   Inspect class balance and confusion matrix, then measure recall/precision for the costly class and relevant cohorts. Check label quality, decision threshold, data leakage, and training-to-serving feature parity. Build a representative time-based test set and compare against a clear baseline before changing the model.

3. **How do you distinguish model drift from a serving regression?**

   Compare input and prediction distributions with latency, errors, artifact version, feature pipeline, and infrastructure signals. If serving behavior changed without input/quality shift, inspect deployment and runtime. If inputs or outcomes shifted, examine data freshness, cohort mix, labels, and delayed ground truth. Keep rollback and retraining as separate decisions.

4. **Why can a random train/test split overstate model quality?**

   Related records, future information, entities, or duplicate examples can leak across splits. Choose splits that mimic production—often time-based or entity-based—fit preprocessing only on training data, and report cohort-level metrics.
