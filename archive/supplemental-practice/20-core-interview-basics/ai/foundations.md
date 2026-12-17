# AI and ML foundations: core interview question

## Q320. How do you recognize overfitting, and what can you do about it?

**Answer**

Overfitting occurs when a model performs well on training examples but generalizes poorly to unseen data. Compare training and validation performance using a split that reflects production, check for leakage and duplicate entities, and inspect errors by cohort. Possible responses include better data, regularization, simpler models, or revised features; choose using a representative holdout set rather than training accuracy.

**Reference:** [Google Machine Learning Crash Course: generalization](https://developers.google.com/machine-learning/crash-course/overfitting).
