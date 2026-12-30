# Synthetic and Analytic Higher Categories

This repository coordinates research and development across the [Higher Category Formalization Project](https://github.com/higher-category-formalization).

**This README is primarily for AI agents and contributors working across repositories.** The [organization profile](https://github.com/higher-category-formalization#research-overview) introduces our research on *Higher Topos Theory* in Lean and synthetic proof transfer.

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

**HTT ledger resolution** — **99.0%** · 1,713 / 1,730 items resolved

| Book | Lean proof coverage |
| --- | --- |
| [Higher Topos Theory](https://github.com/higher-category-formalization/higher-topos-theory/blob/5c0b910a58d3b959eb06fefd772c463f071b83e7/docs/ledger.csv) | **93.6%** · 1,620 / 1,730 covered<br>1,560 proved in Lean · 60 reused |
| [Riehl–Verity](https://github.com/higher-category-formalization/lean-formalizations/blob/781354f0849cb8260f88e362ec6ca51b3defd7f0/docs/ledgers/rv.csv) | **23.7%** · 260 / 1,097 covered<br>204 proved in Lean · 56 reused |
| [Cisinski](https://github.com/higher-category-formalization/lean-formalizations/blob/781354f0849cb8260f88e362ec6ca51b3defd7f0/docs/ledgers/cisinski.csv) | **16.6%** · 141 / 848 covered<br>93 proved in Lean · 48 reused |

[![HTT ledger resolution over time with separate bands for Lean proof coverage and other resolved items](okf/generated/htt.svg)](okf/generated/progress.md#higher-topos-theory-in-lean)

**HTT items still open** — 17 · 9 deferred · 3 external · 5 blocked

<details>
<summary>How ledger resolution is counted</summary>

Ledger resolution counts proved, reused, refuted and excluded items. An item is excluded when scope decisions cover all remaining work. Lean proof coverage counts proofs and reuse.

Out of scope — 27 items.

The [scope register](https://github.com/higher-category-formalization/higher-topos-theory/blob/5c0b910a58d3b959eb06fefd772c463f071b83e7/docs/scope-decisions.csv) lists 17 clause decisions for all 17 open items (2 clause exclusions · 11 deferrals · 4 external inputs). Each decision applies to its specified clause.

</details>

[HTT by chapter](okf/generated/progress.md#htt-by-chapter) · [Riehl–Verity and Cisinski](okf/generated/progress.md#riehlverity-and-cisinski-in-lean)

<details>
<summary>Priorities and work queues</summary>

- [Active priorities](okf/generated/progress.md#active-priorities) track machine-checked Lean results, conditional comparisons and paper-level drafts separately.
- Higher Algebra in Lean ([#29](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29)) is active. [New Rzk library work remains paused](okf/generated/progress.md#paused-tracks) ([#30](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/30)).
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
| Higher Algebra (Lean) | [higher-algebra](https://github.com/higher-category-formalization/higher-algebra) · [source catalog](https://github.com/higher-category-formalization/higher-algebra/tree/main/catalog) |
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

[Related formalizations](okf/references/lean-infty-prior-art.md) · [Mathematical sources](REFERENCES.bib) · [Open problems](okf/open-problems/index.md) · [HTT by chapter](okf/generated/progress.md#htt-by-chapter) · [Lean prerequisite searches](okf/references/lean-prerequisites.md)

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

- **[Higher Algebra](okf/blueprint/04-higher-algebra.md)** · Active in Lean

  The [book roadmap](okf/generated/progress.md#lurie--higher-algebra) records partial work on pointed and stable ∞-categories.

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

*Updated Dec 31, 2026, 08:31 JST*

**Higher Algebra / stable foundations and spectral sequences**

Ext groups, triangulation, cubical cofibers, truncation, the abelian heart and gapped objects advanced. [Skeletal realization and filtered spectral sequence proofs](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5894) cover 1.2.4.2 and five numbered results in §1.2.2; [localization and generator orthogonality](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5900) supports 1.2.1.16 and subsequent t-structure comparisons. The right-completion proof (1.2.1.20), truncation comparison (1.2.1.18–19) and monoidal truncation proofs (2.2.1.8 and 2.2.1.10) are now mounted.

**Contributors** — [Keima](https://github.com/Yonoha), [ochachacha](https://github.com/ochachacha)

**Higher Algebra / derived ∞-categories and Dold–Kan**

The derived t-structure and right t-exact connective restriction were mounted for 1.3.2.19 and 1.3.3.11. [Dold–Kan comparison proofs](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5904) establish 1.3.2.22–24; [derived left completeness and t-exactness](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5905) cover 1.3.3.6 and 1.3.3.16. Dependent drafts remain separate.

**Contributors** — [ochachacha](https://github.com/ochachacha)

**Higher Algebra / ∞-operads and tensor products**

Operadic slices, fibrant replacements, pointedness, tensor-product characterization and existence advanced. [Core and corrected arity-one unit criteria](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5939) are verified proofs. [Actual tuple fibers and the monoid cone criterion](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5949) are mounted with empty-tuple checks; the inert-transport coordinate comparison and remaining numbered proofs stay open.

**Contributors** — [Keima](https://github.com/Yonoha), [ochachacha](https://github.com/ochachacha)

**Higher Algebra / finite spaces, excision and spectra**

Finite spaces, compact-generation prerequisites and Warning 1.4.2.7 are mounted; its Wall proof remains deferred. [Free finite cocompletion of the point](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5965) proves 1.4.2.6; the functor-category spectrum comparison (1.4.2.9), reduced excisive finite limits (1.4.2.10), spectrum stability (1.4.2.17), shifted evaluation (1.4.2.20), pointed presheaves (1.4.2.26), and [spectrum presentability and the evaluation adjoint criterion](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5953) (1.4.4.4) are verified. The numbered 1.4.4.3 proof remains open.

**Contributors** — [Keima](https://github.com/Yonoha), [ochachacha](https://github.com/ochachacha)

**Higher Algebra / relative tensor products and twisted-arrow pairings**

[Cat∞ and relative tensor statements](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5952) cover 4.8.1.1 and five items in §4.8.4. [Twisted-arrow pairing statements](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5955) cover six items in §5.2.1. These remain statement reviews, not proofs.

**Contributors** — [ochachacha](https://github.com/ochachacha)

**Higher Algebra / relative adjunctions and tangent categories**

[Relative adjunction unit strictification and cotangent-complex statements](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5956) are mounted, including six reviewed statements from §7.3.1–2. The library comparison is verified; the numbered proofs remain open.

**Contributors** — [ochachacha](https://github.com/ochachacha)

**Higher Topos Theory / Book integration and ledger resolution**

The étale colimit chain, specified-band gerbe section criterion and Wall finiteness criterion were mounted. [The final 44 ledger dispositions](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5893) resolve 1,713/1,730 (99.0%) with 1,620 proved or reused (93.6%); five blocked rows retain their outstanding mathematical prerequisites. [The Kan core truncation comparison](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5922) consolidates the downstream level shift without changing the ledger.

**Contributors** — [ochachacha](https://github.com/ochachacha)

**Higher Topos Theory / refactoring and downstream compatibility**

[Binary product index](https://github.com/higher-category-formalization/higher-topos-theory/pull/2714), [basis-presheaf enrichment](https://github.com/higher-category-formalization/higher-topos-theory/pull/2720) and pointwise homotopy path drafts restore compatibility with actual downstream consumers. Scoped independent repeat and integration remain distinct.

**Contributors** — [Keima](https://github.com/Yonoha)

**Shared Lean / Cisinski**

[Augmented join formula](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4470) and subdivision of monomorphisms and anodyne maps were refreshed. [Fullness clause of 3.5.7](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5849) is mounted; the restricted transpose equivalence and full paragraph remain pending.

**Contributors** — [Keima](https://github.com/Yonoha)

**Shared Lean / Riehl–Verity**

[Cosmological preservation 1.3.2](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5843), [functor-space equivalences 1.4.8](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5847), Brown C.1.6/C.1.8/C.1.9 and fibrant slices were mounted. 260/1,097 covered.

**Contributors** — [Keima](https://github.com/Yonoha)

**Core / synthetic proof transfer**

[Nested Yoneda applications](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5844), chosen covariant lift contractions with supplied Reedy hypotheses and [based transport comparison](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5848) were mounted. The named source lift and dependent-sum comparison remain separate.

**Contributors** — [Keima](https://github.com/Yonoha)

**OKF / documentation and navigation**

[Restored GitHub previews and split the change log](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/commit/67b20bcbe31361cd0742ec9f79bc6c95b8808b97); narrow-screen formatting, PR templates and [ledger-reporting improvements](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5887) aligned the generated views with the mounted catalog and proof-versus-resolution distinctions.

**Contributors** — [Keima](https://github.com/Yonoha), [ochachacha](https://github.com/ochachacha)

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
