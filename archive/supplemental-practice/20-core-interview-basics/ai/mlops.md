# MLOps: core interview question

## Q321. What evidence should a production model release preserve?

**Answer**

Preserve the model artifact and digest, source code and dependency environment, data or feature lineage, training parameters, evaluation results, approval, and deployment configuration. Make artifacts immutable and link each production release to a reproducible run. Monitor online service health and task quality separately, and keep a tested rollback path that is compatible with feature and data schemas.

**Reference:** [Google Cloud: MLOps continuous delivery and automation pipelines](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning).

## Q425. A new model improves offline F1 but increases production timeouts and missing features. How do you release or roll it back?

**Answer**

Do not promote on offline F1 alone. Compare feature schemas and freshness between training and serving, validate the artifact and runtime dependencies, and canary or shadow the candidate on representative traffic with explicit quality and latency/error guardrails. Track model outcomes separately from service SLOs. If the candidate breaches either guardrail, stop promotion and restore the previous immutable model/configuration; investigate the feature pipeline and reproduce the discrepancy before retraining or trying again.

**Reference:** [Google Cloud MLOps architecture](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning).

## Q421. What are the main stages in an MLOps lifecycle?

**Answer**

Validate and version data, run reproducible training, track code/data/configuration and metrics, evaluate against release gates, register an immutable model, and promote it through controlled environments. After deployment, monitor service SLOs and model quality, then investigate drift or regressions before retraining. Keep rollback independent from retraining.

**Reference:** [Google Cloud MLOps architecture](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning).

## Q422. What is training-serving skew, and how would you detect it?

**Answer**

Training-serving skew occurs when production features or transformations differ from those used to train or evaluate the model. Compare feature schemas, transformation versions, distributions, freshness, and missing-value rates across offline and online paths. Log privacy-safe lineage, alert on meaningful drift, and test the same representative examples through both pipelines.

**Reference:** [Google Cloud: MLOps continuous delivery and automation pipelines](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning).

## Q423. What is the difference between data drift and model-quality degradation?

**Answer**

Data drift is a change in input or feature distributions; it can occur without harming outcomes. Model-quality degradation is a measured decline in task performance, which often requires delayed labels or trusted outcome signals. Track both separately, segment by cohort, and avoid automatic retraining until you identify the cause and validate candidate models against representative data.

**Reference:** [Google Cloud: MLOps continuous delivery and automation pipelines](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning).
