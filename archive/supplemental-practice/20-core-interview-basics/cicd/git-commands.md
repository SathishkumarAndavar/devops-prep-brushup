# Git branching and everyday history commands

## Q353. How do you choose a Git branching strategy for a team?

**Answer**

Prefer a strategy that keeps integration frequent and releases reviewable. Trunk-based development uses short-lived branches and frequent merges to a protected main branch; Gitflow uses longer-lived develop/release branches and can suit teams with explicit release trains, but increases merge and drift cost. Choose based on release cadence, risk controls, and team size; add automated tests, review, feature flags, and release promotion rather than relying on branch names for safety.

**Reference:** [Trunk Based Development](https://trunkbaseddevelopment.com/) and [Pro Git: workflows](https://git-scm.com/book/en/v2/Distributed-Git-Distributed-Workflows).

## Q354. When should you merge a branch, and when should you rebase it?

**Answer**

Merge records the integration of branch histories and can preserve a merge commit. Rebase replays commits on a new base, creating new commit IDs and a linear history. Rebasing private, unpublished work can simplify review; do not rewrite commits other people may already depend on without an agreed recovery plan. Fetch first, resolve conflicts carefully, run tests, and inspect the resulting graph.

**Reference:** [Pro Git: Rebasing](https://git-scm.com/book/en/v2/Git-Branching-Rebasing).

## Q355. What does squashing commits do, and how is it different from merging?

**Answer**

Interactive rebase can combine commits in a branch into fewer commits before publishing it. `git merge --squash` applies the branch's combined changes to the index and working tree but does not create a merge commit or record the same parent relationship as a normal merge. Squash when the project's review/history policy calls for a single logical commit; preserve useful history when it helps auditing or future investigation.

**Reference:** [`git rebase`](https://git-scm.com/docs/git-rebase) and [`git merge`](https://git-scm.com/docs/git-merge).

## Q356. What is the difference between `git remote prune` and `git prune`?

**Answer**

`git remote prune origin` removes stale remote-tracking references for branches that no longer exist on `origin`; `git fetch --prune` can do this while fetching. `git prune` is low-level object-database maintenance that removes unreachable objects and is normally run by `git gc`. Do not use the latter as a way to delete a remote branch; inspect refs and use the repository's normal garbage-collection workflow.

**Reference:** [`git remote`](https://git-scm.com/docs/git-remote) and [`git prune`](https://git-scm.com/docs/git-prune).
