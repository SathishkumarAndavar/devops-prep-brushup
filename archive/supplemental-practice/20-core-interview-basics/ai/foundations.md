# AI and ML foundations: core interview question

## Q320. How do you recognize overfitting, and what can you do about it?

**Answer**

Overfitting occurs when a model performs well on training examples but generalizes poorly to unseen data. Compare training and validation performance using a split that reflects production, check for leakage and duplicate entities, and inspect errors by cohort. Possible responses include better data, regularization, simpler models, or revised features; choose using a representative holdout set rather than training accuracy.

**Reference:** [Google Machine Learning Crash Course: generalization](https://developers.google.com/machine-learning/crash-course/overfitting).

## Q424. A classifier has 99% training accuracy but only 72% on validation and performs poorly for new customers. How do you investigate?

**Answer**

First verify the split matches production: prevent the same customer, near-duplicate record, or future information from leaking across train and validation, and use time-based or entity-based splitting when appropriate. Compare metrics to a simple baseline, inspect errors by customer cohort and class, check label quality and feature freshness, and evaluate precision/recall at the operating threshold rather than accuracy alone. Only then change model complexity, regularization, features, or data. Keep a representative holdout set for the final decision.

**Reference:** [Google Machine Learning Crash Course: training and validation sets](https://developers.google.com/machine-learning/crash-course/overfitting/dividing-datasets).
