---
type: index
title: Bilingual Blueprint Index (HTT / HA / Synthetic–Analytic Bridge)
description: Mathematical-first dependency graph spanning Foundations & Models, Basic (∞,1)-Categories, Fibrations & Straightening, Higher Topos Theory (HTT), Higher Algebra (HA), and Stratified Rzk Core / CCTT Semantics.
tags:
  - blueprint
  - higher-topos-theory
  - higher-algebra
  - index
updated: "2026-12-31"
---

# Bilingual Blueprint (HTT / HA / Bridge)

[Tracks](#mathematical-tracks) · [Source applicability](#source-applicability) · [Related work](#cross-cutting-links)

The tracks follow the mathematical dependencies across repositories. Keep each blueprint focused on **capstone theorems, milestones and comparisons of models and hypotheses**. For the full list of files and declarations, use the [generated inventory](../generated/index.md) (`okf/generated/inventory.json`, built by `python scripts/sync_inventory.py`).

## Mathematical Tracks

Use the [current queues](../generated/progress.md#work-queues) for assignments. The [HA report](../generated/progress.md#higher-algebra-in-lean) tracks statement reviews and verified Lean proofs. The [HTT report](../generated/progress.md#higher-topos-theory-in-lean) tracks ledger resolution and Lean proof coverage. A checked result in one model still needs a comparison before it can be used in another.

**00** · **[Foundations & Models of (∞,1)-Categories](00-foundations-and-models.md)**

- **Synthetic (Rzk)** — `sHoTT` / RSTT / `simpliciality` (seeded)
- **Analytic (Lean 4)** — Quasicategories and CSS defined. Compare the two models and their diagram limits (#31).

**01** · **[Basic (∞,1)-Categories, Limits, Cofinality & Kan Extensions](01-infty-categories-basics.md)**

- **Synthetic (Rzk)** — Adjunctions and fixed-shape limits. Conditional Kan, Quillen A, base change and Fubini results.
- **Analytic (Lean 4)** — Proved `isFinal_constFunctor`, [Quillen’s Theorem A and its dual](https://github.com/higher-category-formalization/lean-formalizations/pull/509), and the corresponding colimit and limit restriction laws

**02** · **[Fibrations, Yoneda, Straightening/Unstraightening & Directed Univalence](02-fibrations-and-straightening.md)**

- **Synthetic (Rzk)** — Covariant Yoneda, composition and exponentiability. Quillen B assumes reflection data. The modal model for `S-is-rezk-II` remains open.
- **Analytic (Lean 4)** — Left and right fibrations. Compare coherent Homs with point fibers (#725).

**03** · **[Presentability & Higher Topos Theory (HTT)](03-presentability-and-htt.md)**

- **Synthetic (Rzk)** — Descent, gluing, localization and diagonal calculations. Source comparisons remain open.
- **Analytic (Lean 4)** — Cardinal bounds and simplicial presentability. General presentability remains open.

**04** · **[Stable ∞-Categories, ∞-Operads & Higher Algebra (HA)](04-higher-algebra.md)**

- **Synthetic (Rzk)** — Pointed structures and suspension–loop adjunction with chosen data
- **Analytic (Lean 4)** — Pointed quasicategories and fiber sequences. See [#29](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29) for active Lean work.

**05** · **[Synthetic mathematics](synthetic-proof-transfer.md)**

- **Synthetic (Rzk)** — Internal constructions
- **Analytic (Lean 4)** — Mathematical hypotheses and scope

## Source applicability

Read a local proof with its stated inputs. **Source-faithful** requires [independent evidence](../automation/workflows/adversarial-review.md#two-independent-judgments) that the cited hypotheses give those inputs and the result gives the requested conclusion. **Conditional** identifies an extra premise or a variant. **Unverified** means that comparison is missing, including for unaudited legacy results. Neither classification establishes an error. A successful typecheck or replay leaves the model and the source comparison to be checked separately.

**Synthetic Yoneda**

- **Current scope** — **Unverified** against the current foundation definitions. The [earlier review](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/11#issuecomment-7594635525) distinguished evaluation from transport
- **Next comparison** — [#1406](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1406), [#706](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/706)

**Kan and Quillen A**

- **Current scope** — **Conditional**. [Ordinary families and internal section tests](01-infty-categories-basics.md#kan-extensions-and-quillen-a-in-the-synthetic-model) still need comparison with flat data and completion
- **Next comparison** — [GWB §§4–5](https://arxiv.org/pdf/2501.13229v4#page=24) · [#1391](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1391#issuecomment-7699104900), [#1392](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1392#issuecomment-7699094520)

**Base change, Fubini and counits**

- **Current scope** — **Conditional** on the supplied operations. Derive the required choices, preservation and localization at the stated size
- **Next comparison** — [#1393](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1393#issuecomment-7699256929), [#1394](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1394#issuecomment-7699419659), [#1400](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1400#issuecomment-7700221623)

**Quillen B**

- **Current scope** — **Conditional** on coherent reflections or a small classifier
- **Next comparison** — [CCW 13.4.5](https://animarium.org/synthetic-category-theory/section/kan-extensions-categorical-colimits-and-descent/descent-and-quillen-s-theorem-b/index.html) · [#1397](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1397#issuecomment-7701933659)

**Diagonals, gluing and descent**

- **Current scope** — **Unverified** as general source results. Local calculations retain their explicit choices and tests
- **Next comparison** — [#1395](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1395#issuecomment-7699602049), [#1398](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1398#issuecomment-7702217919), [#1399](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1399#issuecomment-7701083048)

**Stability from mere existence**

- **Current scope** — **Conditional** on chosen structure. Rzk library work remains paused
- **Next comparison** — [#104](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/104)

**Frozen C1 algorithms and transfer candidates**

- **Current scope** — **Paper scope**. Certified conversion and extraction, promotion of subterminal universal-solution families, and matched marked comparison in the specified model. The Kan, cofinality, classified Yoneda and stability applications have separate model and hypothesis checks.
- **Next comparison** — [#1883](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1883) · [obsolete C1 implementation gates](directed-type-theory/implementation-roadmap.md#candidate-algorithms-and-implementation-gates)

**Bounded soundness and directed univalence**

- **Current scope** — **Conditional** on distinct interpretation data. The walking-arrow test isolates the selected restriction comparison. The tiny-interval audit isolates the crisp mapping-space, ambient colimit and mode comparisons. Joint model validity remains **Unverified**.
- **Next comparison** — [#1402 reviewed audit](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1402#issuecomment-7688134094), [#1403 reviewed audit](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1403#issuecomment-7688696801), [#703](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/703), [#709](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/709)

See the [pinned Rzk index](https://github.com/higher-category-formalization/rzk-formalizations/blob/086b01d72e67686d3f582d55c7b1e2ebf345595a/FORMALIZATIONS.md) and [#1387](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1387) for the audit and affected users. These judgments do not extend to independent Lean proofs of related statements.

## Cross-Cutting Links

- [Organization & Repository Topology](../org/repository-topology.md)
- [Open Mathematical & Metatheoretic Problems](../open-problems/index.md)
