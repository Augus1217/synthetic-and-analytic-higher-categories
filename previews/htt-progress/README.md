# HTT progress display previews

[Ledger resolution](#a-ledger-resolution) · [Proof target coverage](#b-proof-target-coverage) · [Items remaining](#c-items-remaining) · [Pending ledger proposal](#pending-ledger-proposal)

Three ways to present the HTT block on the front page. Each uses the same 1,730 entries in the April 2017 ledger mounted by the Hub. [Ledger at `915c8eff`](https://github.com/higher-category-formalization/higher-topos-theory/blob/915c8eff3d27dc7584b1dd732fe93bba6cb40ec3/docs/ledger.csv)

## A. Ledger resolution

**97.5% of HTT source items resolved**<br>
1,686 of 1,730 · 44 open

![The resolved share rises to 97.5%. The amber refutation band is at the bottom beneath the blue band for proofs and reuse.](ledger-resolution.png)

1,560 proved · 60 reused · 66 refuted<br>
**Lean proof coverage for the whole book** — 93.6%

Each item contributes once when its printed statement has a proof, reuse, a refutation or an approved whole-item exclusion. The line reaches **100%** when all entries have one of those outcomes. The lower band gives credit for resolving a source question by refutation. Any work required on corrected statements or surviving clauses has its own scope.

## B. Proof target coverage

**97.4% of HTT proof targets covered in Lean**<br>
1,620 of 1,664 · 44 open

![The blue proof-target coverage line reaches 97.4%. The dashed comparison uses the whole book and ends at 93.6%.](proof-target.png)

1,560 proved · 60 reused<br>
66 refuted · **Lean proof coverage for the whole book** — 93.6%

The denominator counts entries eligible for a proof of the printed statement. It omits refuted entries and approved whole-item exclusions. **100%** means every item in that denominator has a proof or reuse. The denominator can change as refutations and exclusions are accepted. The dashed line keeps the fixed book-wide denominator visible.

## C. Items remaining

**44 HTT source items still open**<br>
1,620 proved or reused · 66 refuted · 1,730 total

![The number of open HTT items falls from 1,729 to 44.](items-remaining.png)

**Lean proof coverage for the whole book** — 93.6%

Blocked and deferred items and entries with external premises stay in the count. Completion is **0 items open**.

## Pending ledger proposal

The figures below illustrate the proposed whole-item dispositions after approval and mounting. The proposed revision remains under human review. It has the same 1,620 proofs and reuses and the same 66 refutations, with 27 entries proposed for exclusion. [Book #2746](https://github.com/higher-category-formalization/higher-topos-theory/pull/2746) · [Reporting PR #5883](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5883)

- **A** would show **99.0% resolved** · 1,713 of 1,730.
- **B** would show **99.0% proof target coverage** · 1,620 of 1,637.
- **C** would show **17 items open** · 5 blocked, 9 deferred and 3 with external premises.

The published ledger still has 44 open entries. Its 29 exclusions, 11 deferrals and 4 external decisions apply to specific clauses. These previews count scope exclusions only at the whole-item level. [Mounted scope register](https://github.com/higher-category-formalization/higher-topos-theory/blob/915c8eff3d27dc7584b1dd732fe93bba6cb40ec3/docs/scope-decisions.csv)

The charts use the mounted ledger’s first-parent history in JST from its first recorded outcome, 1 resolved item out of 1,730. Book-wide proof coverage is 1,620 of 1,730 in each example.
