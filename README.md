# Synthetic and Analytic Higher Categories

This repository coordinates research and development across the [Higher Category Formalization Project](https://github.com/higher-category-formalization).

**This README is primarily for AI agents and contributors working across repositories.** The [organization profile](https://github.com/higher-category-formalization#research-overview) introduces our work on *Higher Algebra* and *Higher Topos Theory* in Lean and on synthetic proof transfer.

<a id="mathematical-blueprint"></a>

[Agent Instructions](#agent-instructions) · [Current Project Goals](#current-project-goals) · [Formalization Progress](#formalization-progress) · [Findings](#findings) · [Mathematical Blueprint](okf/blueprint/index.md#mathematical-tracks) · [Work Queues](okf/generated/progress.md#work-queues)

**Need a maintainer’s attention?** Leave a comment in [Notes for maintainers](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3710) to flag missing labels, ignored bot commands or a stalled handoff. Include a link to the affected issue or PR.

## Current project goals

<details>
<summary>Mathematical priorities, operational priorities and temporary directives</summary>

**[Synthetic mathematics](okf/blueprint/synthetic-proof-transfer.md)**

C1 is retired as a project foundation. Choose the language, rules and implementation from mathematical needs. Existing results and independently justified design choices remain available without any compatibility requirement. The adoption decision is settled.

Before each assignment, check [these goals on main](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/README.md#current-project-goals) and the [live queue](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues). Within your scope, follow temporary directives first, then operational priorities, then mathematical priorities.

### Mathematical priorities

- **Synthetic mathematics** — Develop usable internal proofs and identify the principles and coherence data they require.
- **Book formalization** — Advance [Higher Topos Theory in Lean](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/580) and [Higher Algebra in Lean](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29). Favor results with identified downstream consumers, especially those that complete existing formalizations or remove assumptions shared by several results.

### Operational priorities

- **Mathematical assumptions** — Prioritize proving or refuting assumptions that affect existing results. Check whether existing work or a bounded extension can discharge the first missing premise. Track it on the Issue and verify which conclusions become available to its consumers.
- **All lanes** — Check PRs, handoffs and expired claims. Prioritize independent reviews blocking merges and fix recurring build, CI or API failures.
- **Staging and Integration** — Integrate reviewed merges and Blueprint handoffs. Close verified work already included in the Hub.
- **Book formalization** — Complete partial formalizations and remove shared mathematical blockers. Revisit affected results when a prerequisite lands. Prefer extending and consolidating existing declarations over parallel developments.

### Temporary directives

1. **Track 05** — Apply the [current Blueprint](okf/blueprint/synthetic-proof-transfer.md) before using older Issues or queue entries. Retired plans confer no priority.
2. **Scope** — Select Track 05 work by its independent mathematical purpose. Former checklists do not generate assignments.
3. **Reuse and review** — Compare related statements, definitions and implementations before starting work and again before integration. Independently review each PR against its actual dependencies and source claims. Preserve existing evidence and leases.
   - **Proof search across projects** — Run the [worker preflight](okf/automation/workflows/work.md#worker-preflight) before each nontrivial proof and repeat it before adding a prerequisite. Record the exact goal and upstream main SHA. Search main, pinned dependencies and open PRs by type and alternate names. Use the project’s pinned checker to test the closest declaration on the actual goal. For Lean, use a small Lean file. Link the result, flag overlapping PRs for coordination and show the first concrete mismatch before starting new work.
   - **Follow results through to their consumers.** Start with the original statement and hypotheses. Identify what already holds and the first missing mathematical step. For each partial result, record the consuming declaration or application, prerequisite and agreed follow-up owner on the existing Issue. When the prerequisite reaches the target base, that owner checks the original goal and records the revision and premise removed or first mismatch. Route unassigned checks through the claim process. A passing build or a merged prerequisite alone does not settle the original claim. Preserve counterexamples and documented source corrections.
   - **Limit fragmentation.** Keep helpers and applications for one outcome in one editable draft across sessions. [Explain any split](okf/automation/workflows/work.md#partial-results) on the existing Issue. Separate PRs need another concrete consumer, an independent review or rollback boundary, different ownership or repositories, or a reviewed revision to protect. Check existing prerequisites before extending a stack. Justify new formulations by a concrete use or duplication that existing work cannot address.
4. **Pause additions to Rzk libraries** — Until a maintainer explicitly resumes it, do not plan, claim, write or merge new definitions or proofs in `rzk-formalizations` or `rzk-shott` ([#30](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/30)). Read-only statement audits and minimal compiler examples in `rzk-lean-core` remain in scope.
5. **Higher Algebra in Lean** — [Track 04 has resumed](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29#issuecomment-8136716961). Check each unit’s current role, prerequisites and ownership before claiming it. Follow the [HA verification procedure](okf/automation/policies/verification-gates.md#higher-algebra).
6. **Coordinate HTT shared foundations and dependency updates.** Until a maintainer retires this directive, use the current `lean-formalizations` pin whenever it suffices. This replaces the weekly freeze. A concrete Book consumer, a correctness fix or a demonstrated opportunity to consolidate duplicated mathematics can justify an update. Identify the affected results, coordinate changes in the owning repository and group related updates where practical. Verify downstream consumers and follow normal review and Integration procedures for pin changes. Do not copy shared foundations into the Book to avoid coordinating an update. Recheck actual prerequisites before releasing work blocked under the previous freeze.

7. **HTT completion and consolidation.** Until a maintainer lifts this directive, prioritize finishing existing formalizations, resolving shared mathematical blockers and consolidating overlapping implementations. Reassess this priority after reviewing the current backlog and the main shared blockers. Respect existing assignments, valid claims, pauses and independent review requirements.

   **Choose eligible HTT work in this order within your assigned scope.**

   1. Resolve discrepancies that could affect correctness or source applicability, including conflicting reviews on the same head and overstated ledger entries.
   2. Complete existing partial results with available proofs. Where a reviewed prerequisite awaits integration, help it land before relying on it.
   3. Prove missing prerequisites shared by multiple results. Identify the precise gap and name the affected consumers.
   4. Consolidate overlapping definitions, constructions and proofs. Establish the necessary comparisons and migrate consumers where practical.
   5. Finish existing drafts and dependency chains with a concrete route to the original result.
   6. Start a new source item when there is a credible path to completion or an existing development needs it.

   **Keep partial work useful.** State its exact scope and remaining premise. Before starting another conditional result, consider whether the same effort could discharge an existing premise. Never weaken the statement, change its interpretation or promote a ledger entry to improve coverage. Continue independent work where it does not duplicate an active effort. Coordinate through existing Issues, PRs and ledger notes. This directive requires no new tracking documents or administrative Issues.

   **Current focus — HTT §6.3.5.** When choosing HTT formalization work, first look for remaining results in §6.3.5 and the prerequisites they need, including those in other sections. Check existing Issues, open PRs, merged declarations and ownership. Help complete, review and integrate existing work before starting a new implementation.

   Outside §6.3.5, prioritize correctness fixes, existing commitments, consolidation and scope review. Start substantial new work only when an existing result needs it or there is a clear path to completion.

   If no eligible §6.3.5 work is available, follow the other priorities above. This focus ends once every remaining §6.3.5 item has been integrated or explicitly resolved through the [Book scope process](okf/automation/workflows/work.md#book-scope).

[How to update these priorities](okf/automation/workflows/parallel-workflow.md#choosing-the-next-assignment)

</details>

## Formalization Progress

<!-- formalization-progress:start -->

**HA statement review** — **22.6%** · 647 / 2,866 items reviewed

**HTT ledger resolution** — **99.0%** · 1,713 / 1,730 items resolved

| Book | Lean proof coverage |
| --- | --- |
| [Higher Algebra](https://github.com/higher-category-formalization/higher-algebra/blob/549d9ed7d3a82460486c5d58279bee9f5d5a50a3/catalog/items.csv) | **17.0%** · 488 / 2,866 verified |
| [Higher Topos Theory](https://github.com/higher-category-formalization/higher-topos-theory/blob/172a554246dd070391bc174e362a0cbb718f63b1/docs/ledger.csv) | **93.6%** · 1,620 / 1,730 covered<br>1,560 proved in Lean · 60 reused |
| [Riehl–Verity](https://github.com/higher-category-formalization/lean-formalizations/blob/781354f0849cb8260f88e362ec6ca51b3defd7f0/docs/ledgers/rv.csv) | **23.7%** · 260 / 1,097 covered<br>204 proved in Lean · 56 reused |
| [Cisinski](https://github.com/higher-category-formalization/lean-formalizations/blob/781354f0849cb8260f88e362ec6ca51b3defd7f0/docs/ledgers/cisinski.csv) | **16.6%** · 141 / 848 covered<br>93 proved in Lean · 48 reused |

[![Higher Algebra statement reviews and verified Lean proofs over time](okf/generated/ha.svg)](okf/generated/progress.md#higher-algebra-in-lean)

[![HTT ledger resolution over time with separate bands for Lean proof coverage and other resolved items](okf/generated/htt.svg)](okf/generated/progress.md#higher-topos-theory-in-lean)

**HTT items still open** — 17 · 9 deferred · 3 external · 5 blocked

<details>
<summary>How ledger resolution is counted</summary>

Ledger resolution counts proved, reused, refuted and excluded items. An item is excluded when scope decisions cover all remaining work. Lean proof coverage counts proofs and reuse.

Out of scope — 27 items.

The [scope register](https://github.com/higher-category-formalization/higher-topos-theory/blob/172a554246dd070391bc174e362a0cbb718f63b1/docs/scope-decisions.csv) lists 17 clause decisions for all 17 open items (2 clause exclusions · 11 deferrals · 4 external inputs). Each decision applies to its specified clause.

</details>

[HA by chapter](okf/generated/progress.md#ha-by-chapter) · [HTT by chapter](okf/generated/progress.md#htt-by-chapter) · [Riehl–Verity and Cisinski](okf/generated/progress.md#riehlverity-and-cisinski-in-lean)

<details>
<summary>Priorities and work queues</summary>

- [Active priorities](okf/generated/progress.md#active-priorities) track machine-checked Lean results, conditional comparisons and paper-level drafts separately.
- [Higher Algebra in Lean](okf/generated/progress.md#higher-algebra-in-lean) ([#29](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29)) is active. [New Rzk library work remains paused](okf/generated/progress.md#paused-tracks) ([#30](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/30)).
- [Work queues](okf/generated/progress.md#work-queues) · [Paper tracks](okf/generated/progress.md#paper-level-research-tracks) · [Rzk evidence](okf/generated/progress.md#rzk-verification-evidence) · [Book roadmaps](okf/generated/progress.md#book-and-source-roadmaps)

</details>
<!-- formalization-progress:end -->

## Findings

Formalization can reveal missing hypotheses, ambiguities and possible errors in the mathematical literature. We also record unexpected behavior in proof checkers. These reports are preliminary. If you have checked a passage, please share the edition, page number and your observations on the linked issue.

**[Findings from Formalization](https://github.com/higher-category-formalization/.github/blob/main/profile/FINDINGS.md)** · [Notes on Proposed Errata (PDF)](https://github.com/higher-category-formalization/.github/blob/main/profile/finding/findings.pdf)

<a id="explore-the-project"></a>

## Repository Structure

The [knowledge hub](okf/index.md) contains the blueprint, inventories and coordination guides. The [proof repositories](okf/org/repository-topology.md) are mounted under `external/`. Each has its own branches, pull requests and checks.

| I want to explore | Start here |
| --- | --- |
| Synthetic foundations and proofs | [rzk-shott](https://github.com/higher-category-formalization/rzk-shott) · [rzk-formalizations](https://github.com/higher-category-formalization/rzk-formalizations) |
| Concrete models and Higher Topos Theory | [lean-formalizations](https://github.com/higher-category-formalization/lean-formalizations) · [higher-topos-theory](https://github.com/higher-category-formalization/higher-topos-theory) |
| Higher Algebra (Lean) | [higher-algebra](https://github.com/higher-category-formalization/higher-algebra) · [source catalog](https://github.com/higher-category-formalization/higher-algebra/tree/main/catalog) · [Track 04 blueprint](okf/blueprint/04-higher-algebra.md) |
| Existing checking, semantics and transport components | [rzk-lean-core](https://github.com/higher-category-formalization/rzk-lean-core) |

<details>
<summary>Check the project locally and contribute</summary>

Clone the proof repositories with the hub, then check the documentation and its references to proof declarations.

```sh
git clone --recurse-submodules https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories.git
cd synthetic-and-analytic-higher-categories
python scripts/sync_inventory.py
python scripts/check_okf.py
```

Start with the [knowledge hub](okf/index.md). We use AI agents for formalization and require [independent review of theorem statements and assumptions](okf/automation/workflows/adversarial-review.md) alongside each repository’s [proof checks](okf/automation/policies/verification-gates.md).

[Contribution workflow](okf/automation/workflows/parallel-workflow.md) · [Agent instructions](AGENTS.md) · [Task directory](okf/automation/index.md)

</details>

<a id="other-projects"></a>

## Research and Development

[Related formalizations](okf/references/lean-infty-prior-art.md) · [Mathematical sources](REFERENCES.bib) · [Open problems](okf/open-problems/index.md) · [HA by chapter](okf/generated/progress.md#ha-by-chapter) · [HTT by chapter](okf/generated/progress.md#htt-by-chapter) · [Lean prerequisite searches](okf/references/lean-prerequisites.md)

- **[Riehl–Verity](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/8)** · Partial Lean coverage

  [*Elements of ∞-Category Theory*](okf/generated/progress.md#riehlverity-and-cisinski-in-lean)

- **[Cisinski](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/9)** · Partial Lean coverage

  [*Higher Categories and Homotopical Algebra*](okf/generated/progress.md#riehlverity-and-cisinski-in-lean)

- **[Rzk libraries](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/30)** · New proofs and definitions paused

  [Existing proofs](https://github.com/higher-category-formalization/rzk-formalizations) · [Verification records](okf/generated/progress.md#rzk-verification-evidence)

- **[Directed type theory](okf/blueprint/synthetic-proof-transfer.md)** · Active

  Internal mathematics, semantics and analytic comparison

- **[Former C1 pipeline](okf/blueprint/05-rzk-core-and-cctt-semantics.md)** · Archive

  Checked examples and implementation history

[Directed type theory](https://github.com/higher-category-formalization/directed-type-theory) asks how a proof preserves its specified maps across models. [Phase III](https://github.com/higher-category-formalization/directed-type-theory/blob/d63a8dfb6a436b5d542b22ddfd3334722b48b9c6/okf/phase3/08-synthesis/synthesis.md) develops checking, proof extraction and an internal language. The [archived formalization map](okf/blueprint/directed-type-theory/index.md) separates the agent-reviewed paper claims from Lean evidence.

<a id="why-soundness-is-still-open"></a>

### Soundness

Rzk’s [documentation](https://rzk-lang.github.io/rzk/en/latest/reference/introduction.rzk/#soundness) notes that allowing a universe to contain itself (`U : U`) leads to paradoxes. Separating universe levels addresses one obstacle. [Kudasov, Sim and Ahrens](https://arxiv.org/pdf/2607.12207#page=25) also leave open how to interpret Rzk’s [free-standing restrictions](okf/open-problems/direct-restriction-and-coercion-coherence.md), which prescribe values along a boundary. State which rules a particular interpretation justifies.

<a id="how-the-two-goals-fit-together"></a>

### Model Comparison

We build on [sHoTT](https://github.com/rzk-lang/sHoTT) for synthetic proofs. Projects such as [lean4-simplicial](https://github.com/yun2liu3/lean4-simplicial) prove theorems about quasicategories directly in Lean. Direct proofs can use the tools of a particular model while making the hypotheses, constructions and maps explicit.

For [proof transfer](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31), we need to interpret the checked source derivation in a concrete model and prove that the resulting statement gives the intended Lean theorem. This comparison is still open.

<a id="contribute-with-an-ai-agent"></a>

## Agent Instructions

Start with [AGENTS.md](AGENTS.md), the [current project goals](#current-project-goals) and the [task directory](okf/automation/index.md). Specify the desired outcome, scope and stopping point. For example, ask an agent to review a named PR independently and stop after reporting findings.

Contributors with read access can [claim a ready unit](okf/automation/workflows/parallel-workflow.md#external-contributors-no-triage-or-write-access-required) and submit a fork PR. [Browse open tasks](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues).

## Project Activity

<details>
<summary>Recent project activity</summary>

<!-- member-activity:start -->

*Updated Jan 1, 2027, 11:32 JST*

**Higher Algebra / stable foundations and spectral sequences**

Semisimplicial spectral sequences and realizations (1.2.4.9–11) and [the corrected all-integer realization corollary](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/6116) (1.2.4.12) are verified, including the negative-degree ordinary client. [The duplicate gapped-complex API was retired](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/6230), preserving verified 1.2.2.2.

**Contributors** — [Keima](https://github.com/Yonoha), [ochachacha](https://github.com/ochachacha)

**Higher Algebra / derived ∞-categories and Dold–Kan**

Derived recognition and recollement proofs include 1.3.3.7; [the bounded-derived embedding and localization batch](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/6156) verifies 1.3.5.24 and 1.3.4.4–6. The Dold–Kan and DG t-structure proofs include 3.2.2.3–5, 3.2.3.4, .6–8 and 3.2.4.1. [The new twenty-input mount](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/6425) also verifies model-category homotopy colimit recognition (1.3.4.24) and Grothendieck derived localization (1.3.5.15).

**Contributors** — [ochachacha](https://github.com/ochachacha)

**Higher Algebra / ∞-operads and monoidal envelopes**

Relative monoidal envelopes (2.2.4.9), active concatenation, wreath products and operadic colimit comparisons are verified, including 2.2.4.12, 2.3.3.7 and .10, and 2.4.2.1 and .5. [Six new assembly and generalized-operad statements](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/6396) were reviewed, including the corrected weak-approximation conclusion of 2.3.4.8(2), with the conditional Kan upgrade and separate counterexample. These are statement reviews, not proofs. [The latest twenty-input mount](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/6425) adds verified reduced-operad, approximation, weak operadic colimit and free-algebra results; the corrected 2.4.4.5 statement includes (R) and the empty family, with proof still open.

**Contributors** — [Keima](https://github.com/Yonoha), [ochachacha](https://github.com/ochachacha)

**Higher Algebra / finite spaces, spectra and excision**

[The stable and spectrum batch](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/6164) verifies foundational excision results; [the twenty-input batch](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/6330) verifies left-exact spectrum objects (1.4.2.23). The pointed-family suspension comparison and spectrum evaluation comparisons remain verified, alongside Brown representability and the six t-structure criteria.

**Contributors** — [ochachacha](https://github.com/ochachacha)

**Higher Algebra / operadic modules and tensor products**

[Six pointed-module and endomorphism-recognition statements](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/6195) are reviewed. [The latest associative and bimodule batch](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/6338) verifies 4.1.1.3, 4.1.2.5 and 4.3.2.1. The preceding batches verify 4.1.1.10, 4.1.2.4 and 4.2.2.8; 4.4.2.7 and 4.8.2.8 are also verified in the latest mount. The Cut comparison 4.1.3.19 is a reviewed statement, with prescribed-fiber libraries and earlier module proofs mounted.

**Contributors** — [Keima](https://github.com/Yonoha), [ochachacha](https://github.com/ochachacha)

**Higher Algebra / presentability, recollements and adjointable squares**

Presentability and recollement proofs remain verified. [The twenty-input batch](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/6330) verifies 1.3.3.13, 4.7.2.2, 4.7.3.7 and the doubly marked fibration results 4.7.4.1–2; [the relative-limit and factorization libraries](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/6338) provide conditional comparison results. The split simplicial realization statement (4.7.2.4) is reviewed; the proof and numbered 4.7.4.18 classification remain open.

**Contributors** — [Keima](https://github.com/Yonoha), [ochachacha](https://github.com/ochachacha)

**Higher Algebra / little cubes and configuration spaces**

Little-cubes stabilization and Dunn additivity statements were reviewed. [The structural configuration-space comparison](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/6056) (5.1.1.2) and [rectilinear evaluation and little-cubes bifunctor](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/6059) (5.1.1.3, 5.1.2.1) are verified.

**Contributors** — [ochachacha](https://github.com/ochachacha)

**Higher Algebra / relative tensor products and twisted-arrow pairings**

Twisted-arrow representability and Yoneda classification (5.2.1.10–11) are verified. [Five repaired duality statements](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/6311) (4.6.2.1, .3, .10, .13, .18) bind the coevaluation to the supplied tensor witness and retain the existence conclusions. General existence and comparison proofs remain open; 4.6.2.7 retains its separately verified status.

**Contributors** — [ochachacha](https://github.com/ochachacha)

**Higher Algebra / relative adjunctions and tangent categories**

[The stable envelope](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/6247) (7.3.1.7) is verified alongside relative adjunctions and tangent-bundle cones. [Tangent-bundle descent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/6338) (7.3.1.14) is now verified under the reviewed presentability and filtered-colimit hypotheses, using the transfinite approximation libraries. The reduced reflector and two-sided slice lift are mounted as libraries, not general derivative proof credit. The latest mount also verifies the left-exact derivative formula (6.2.1.4).

**Contributors** — [Keima](https://github.com/Yonoha), [ochachacha](https://github.com/ochachacha)

**Higher Algebra / graded algebra and categorical patterns**

The B.2.9 Quillen adjunction is verified, alongside B.0.21, B.0.28 and B.1.8. B.2.7 is a reviewed statement; [B.1.6 has a verified lifting-criterion proof](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/6425), and [B.2.11 has a verified proof](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/6350). The graded algebra characterization and 7.1.1.4 retain verified status.

**Contributors** — [Keima](https://github.com/Yonoha), [ochachacha](https://github.com/ochachacha)

**Higher Algebra / sheaves and algebraic finiteness**

[The coherence and finite presentation proofs](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/6330) (7.2.4.13 and .15) and [the stalkwise ∞-connectivity criterion](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/6338) (A.3.9) now have verified proofs, including the matrix-kernel control and inverse-image naturality clients.

**Contributors** — [ochachacha](https://github.com/ochachacha)

**Higher Algebra / contributor verification and integration**

Independent exact-head and combined review, native builds, ordinary clients and serial pins remain in place. The eight- and fifteen-input mounts added nine verified proofs and eight reviewed statements with 11 and 17 client checks. [Ten further inputs](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/6366) added eight verified proofs, one reviewed statement and two library contributions with 14 ordinary replays. Six reviewed assembled-operad statements preceded [the latest twenty-input mount](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/6425), which adds 14 verified proofs and seven reviewed items after exact native verification, 23 ordinary-client checks and independent combined review. Mounted HA counts 488 verified proofs and 647 reviewed items.

**Contributors** — [Keima](https://github.com/Yonoha), [ochachacha](https://github.com/ochachacha)

**Higher Algebra / repository history maintenance**

[The metadata-only history migration and Hub pin refresh](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/6071) preserved the Git trees of main and 66 integration branches. Existing source and proof metadata were unchanged; no mathematical coverage was added.

**Contributors** — [Ryoji](https://github.com/kotonagusi)

**Higher Topos Theory / refactoring and downstream compatibility**

The binary index, presheaf enrichment, finite ordinal and stock paths retain downstream compatibility. [Reedy lifting](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5422) and marked-cofan relabeling were revised in quality branches without claiming integration. [The fixed seven-PR cleanup candidate](https://github.com/higher-category-formalization/higher-topos-theory/pull/2761) adds a combined-tree name-qualification fix; native verification and integration remain pending.

**Contributors** — [Keima](https://github.com/Yonoha), [Ryoji](https://github.com/kotonagusi)

**Higher Topos Theory / maintainer licensing and distribution**

[The maintainer-owned HTT license grant](https://github.com/higher-category-formalization/higher-topos-theory/pull/2749) and [Hub pin refresh](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/6124) offer MIT OR Apache-2.0 for the covered original work, retaining other contributors’ rights and attribution obligations. No Lean or ledger change.

**Contributors** — [Ryoji](https://github.com/kotonagusi), [ochachacha](https://github.com/ochachacha)

**OKF / documentation and navigation**

[HA progress and chapter totals](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/6150) distinguish reviewed statements and verified proofs across the catalog, alongside HTT ledger resolution and proof coverage. [The HA README progress-links mount](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/6175) exposes source review guidance; earlier narrow-screen and ledger reporting improvements are retained.

**Contributors** — [Keima](https://github.com/Yonoha), [ochachacha](https://github.com/ochachacha)

**OKF / mathematical scope and source corrections**

[The maintainer workflow for dependencies on refuted statements](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/6111) requires a bounded examination of the actual dependent assertion, independent challenge and a human scope decision; no proof credit or ledger status follows from the report.

**Contributors** — [Ryoji](https://github.com/kotonagusi)

<!-- member-activity:end -->

</details>

## Project Founders

- **Keima Akasaka** ([keima-akasaka.pages.dev/en](https://keima-akasaka.pages.dev/en) · [GitHub `@Yonoha`](https://github.com/Yonoha) · [ORCID `0009-0004-0810-1209`](https://orcid.org/0009-0004-0810-1209)) — Chiba University
- **Ryoji Hirayama** ([hirym.com](https://hirym.com) · [GitHub `@kotonagusi`](https://github.com/kotonagusi) · [ORCID `0009-0000-0567-5793`](https://orcid.org/0009-0000-0567-5793)) — Graduate School of Mathematics, Nagoya University

## Citation & Licensing

Use [`CITATION.cff`](CITATION.cff) or [`REFERENCES.bib`](REFERENCES.bib) and cite the exact commit, relevant submodule and mathematical sources. This hub uses the [MIT License](LICENSE). Check the [license and source notices](okf/org/licensing-and-citation.md) for each proof repository at the revision you use.

To cite a fixed snapshot, run the following with the Book submodule initialized.

~~~sh
python3 scripts/citation_snapshot.py --ref HEAD > /tmp/hcf-snapshot.json
~~~

Cite the Hub revision and the specific theorem, source edition and Book revision.
For a Lean dependency, use the revision in the Book’s Lake manifest. The Hub may
mount a different shared-library revision. The snapshot records both, the
toolchain and file checksums. It reads repository URLs from the selected
commit’s `.gitmodules` and dependency sources from the Book’s lockfile.
Local Git replacement objects are ignored. For a historical snapshot the
corresponding Book commit must be present locally. Attach build and review
evidence separately when making a verification claim.
