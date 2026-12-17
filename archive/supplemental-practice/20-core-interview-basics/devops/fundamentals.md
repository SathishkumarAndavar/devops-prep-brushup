# DevOps fundamentals: core interview question

## Q301. What is operational toil, and how do you decide what to automate?

**Answer**

Toil is repetitive, manual operational work that scales with service growth and provides little enduring value. Automate work that is frequent, predictable, risky when performed inconsistently, and has clear inputs and success criteria. Before automating, simplify the process, add validation and safe failure behavior, and measure whether the automation reduces toil without creating a larger maintenance burden.

**Reference:** [Google SRE: Eliminating toil](https://sre.google/sre-book/eliminating-toil/).

## Q375. What is the difference between black-box and white-box testing?

**Answer**

Black-box tests validate externally visible behavior using inputs and outputs without depending on implementation details; examples include API contract, acceptance, and end-to-end tests. White-box tests use knowledge of internal code paths and structure; examples include unit tests targeting branches, error handling, and boundary conditions. Both are useful: keep fast unit/component feedback, then test critical user journeys and production-like integration boundaries. Coverage percentage alone does not establish correctness.

**Reference:** [ISTQB glossary: black-box and white-box testing](https://glossary.istqb.org/en_US/search/black%20box) and [Google Testing Blog](https://testing.googleblog.com/).
