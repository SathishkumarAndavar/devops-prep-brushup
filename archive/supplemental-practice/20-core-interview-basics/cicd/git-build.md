# Git and build workflows: core interview question

## Q313. When do you use `git merge` versus `git rebase`?

**Answer**

Merge preserves branch history and creates a merge commit when needed. Rebase replays commits on a new base to create a linear history, changing commit identities. Rebase private or coordinated work only when the team agrees; avoid rewriting shared history without a recovery plan. In either case, resolve conflicts carefully, run tests, and review the resulting commit graph.

**Reference:** [Pro Git: Rebasing](https://git-scm.com/book/en/v2/Git-Branching-Rebasing).
