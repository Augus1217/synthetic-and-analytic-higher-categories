---
type: reference
title: Proposed scope decisions for Higher Topos Theory
description: Proposed exclusions, deferrals and external premises for specific clauses in the April 2017 edition.
status: proposed
tags: [higher-topos-theory, scope]
---

# Proposed scope decisions for Higher Topos Theory

This proposal consolidates [Hub #5290](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5290) and its [updated list of 46 decisions](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5290#issuecomment-8176675959). The opening post lists the first 32. The update adds four exclusions, seven deferrals and three external inputs.

Until maintainers decide, follow the [Book scope policy](../automation/workflows/work.md#book-scope), current register and live Hub instructions. Preserve existing contributions and their hypotheses. A proposed exclusion removes a proof obligation only if approved. A deferral leaves the development open. An external premise must stay visible in every result that uses it.

The proposal covers **31 exclusions, 11 deferrals and 4 external inputs**. Each decision applies only to the identified clause. Sections A and A2 cover 30 exclusions, and A3 covers one forward reference. Section B lists the deferrals and Section C the external inputs.

The [April 2017 edition’s ledger at 1842cbbd](https://github.com/higher-category-formalization/higher-topos-theory/blob/1842cbbd2fc6f5f384a1ab5028e1d525112a1858/docs/ledger.csv) has 70 planned rows. This proposal concerns aspects of 46 of them. The [scope register](https://github.com/higher-category-formalization/higher-topos-theory/blob/1842cbbd2fc6f5f384a1ab5028e1d525112a1858/docs/scope-decisions.csv) was empty at that revision. Under the [Book scope policy](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/automation/workflows/work.md#book-scope), everything remains in scope until explicitly decided. No change to proof status, errata, claims or review verdicts is requested.

## A. Proposed `excluded` for 29 passages

Exclude the specified conventions, references, explanatory prose and additional obligations described below. Preserve existing formal results and independently stated mathematical claims. An exclusion gives no proof credit and supplies no axiom.

| Passage | HTT references | Aspect to omit |
|---|---|---|
| Conventions and terminology | 1.1.1.5, 1.1.2.7, 1.1.4.3, 1.1.5.6, 1.1.5.16, 1.2.15.1, 4.1.2.12 | Naming, typography, informal interpretations and foundational conventions. Preserve the proved separation examples. |
| Motivation and reading guidance | 1.1.1.7, 2.1.4.1, 2.4.7.1 | Explanations of model choices, assumed background and reading order. |
| References and attribution | 1.2.6.2, 2.2.5.10, 4.2.4.2, 4.2.4.6, 5.5.1.5, 5.5.8.9, 6.5.2.15, 7.1.6.4, 7.1.6.7, 7.1.6.9, 7.2.2.21, 7.2.2.31 | Bibliography, vocabulary and pointers to other treatments. |
| Analogies and forward references | 5.5.8.5, 6.1.0.3, 6.1.1.3, 6.3.4.8, 6.3.6.5, 7.2.4.10 | Informal analogies, previews and the unspecified extension in 6.3.6.5. |
| Unused converse | 6.3.5.26 | The converse of Lemma 6.3.5.25, explicitly set aside by the author. |

### Clarifications of scope

- [1.2.15.1](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=69) belongs under **Conventions and terminology**. Exclude the metatheoretic discussion of ZFC, inaccessible cardinals and book-wide universe conventions. Preserve the checked Lean universe results.
- [1.2.6.2](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=56) belongs under **References and attribution**. Treat the straightening discussion as a pointer to Proposition 4.2.4.4 and Corollary 4.2.4.7. Exclude a separate obligation to prove unrestricted same-target strictification for arbitrary simplicial model categories. Preserve the cited results under their own hypotheses and the existing comparisons. This resolves the [scope question in #4314](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4314#issuecomment-8172396671) if accepted.
- [2.2.5.10](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=113) belongs under **References and attribution**. Exclude reconstruction of the cited Toën axiomatization and comparison. Retain ordinary simplex density and the Joyal model-structure comparison.
- [6.3.5.26](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=648) — Exclude the obligation to prove the converse, which Lurie explicitly says he will not need. Retain the forward lemma, its applications and the existing partial converse.
- [6.5.2.15](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=689) — Exclude a separate obligation to develop the generalization of Jardine’s construction to simplicial categories cited from [79]. Keep Proposition 6.5.2.14. [Book #2665](https://github.com/higher-category-formalization/higher-topos-theory/pull/2665) proposes the full extension. Preserve it for independent review and omit this exception if the result lands in full.
- [7.1.6.9](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=733) belongs under **References and attribution**. Lurie describes three differences from Artin–Mazur’s étale homotopy type. Exclude the additional demand for an equivalence in pro-spaces via a specified comparison map. Preserve the existing hypercover refinements and the comparison of shapes on truncated tests. The exclusion supplies no such equivalence.
- [7.2.2.31](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=754) belongs under **References and attribution**. Exclude reconstructing the cited Sullivan-type theorem. Preserve the [existing reduction](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3905#issuecomment-8124174491) and [Book #2618](https://github.com/higher-category-formalization/higher-topos-theory/pull/2618). Any use of an unproved input remains conditional. The exclusion does not prove the coefficient, site, descent, connectivity or non-equivalence claims.

For the original 22 passages, following the [independent source review](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5290#issuecomment-8168824532), the exclusions concern only the remaining exposition. Retain the accessible-localization and combinatorial-model-category comparisons around 5.5.1.5, universal colimit base change in 6.1.1.3, and the paragraph on limits and cotensors following 6.3.4.8. Keep all separately stated gerbe obligations.

6.1.0.7 remains outside this group because [Book #2628](https://github.com/higher-category-formalization/higher-topos-theory/pull/2628) identifies a mathematical reading that needs review.

## A2. Proposed `excluded` for one open research question

[Remark 6.3.6.9](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=656) (printed p. 638). Exclude only the obligation to answer the final question for **k = 2**. Lurie asks whether Proposition 6.3.6.6 remains valid when the inverse image is assumed essentially surjective only on discrete objects. He leaves both a proof and a counterexample open.

Retain the asserted algebraicity of the canonical morphism from an n-localic ∞-topos to the 2-localic ∞-topos associated to its 1-truncation, and retain the k = 1 contrast. The [review of Book #2410](https://github.com/higher-category-formalization/higher-topos-theory/pull/2410#pullrequestreview-6539619804) distinguishes the finite n result from the strict groupoid example. The latter does not settle the question for ∞-topoi. This question is separate from the 26 passages in Section A.

## A3. Proposed `excluded` for one forward reference

[6.5.4.3](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=701) — Exclude only the reference to weaker descent in [51]. Retain the unbounded counterexample and the derived functor comparison.

## B. Proposed `deferred` for eleven developments

1. [1.1.1.4](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=21) — Defer the informal construction of the fundamental weak n-category for finite n ≥ 2. The ledger records concrete low-dimensional results and the singular infinity-groupoid. The missing step requires a precise model of weak n-categories. Resume if maintainers select a model and the comparison that would count as the printed construction.
2. [7.3.6.7](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=801) — Defer only the arbitrary-base reverse implication, including its equivalent formulation using a generating family. [The generator reduction](https://github.com/higher-category-formalization/higher-topos-theory/blob/dbf484f3b7e2e59a0aecf748013faff68c8c58c2/HigherToposTheory/Chapter7/CellLikeSliceShapeEquivalence.lean#L1606-L1618) already proves that testing the slices on a generating family is equivalent to testing all slices. Preserve the general forward implication and all narrower biconditionals. Extending the preceding topological proof requires a comparison on arbitrary objects. Resume if a suitable presentation and unit comparison are available or a separate development is approved. See [the work unit](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4620) and [Book #2619](https://github.com/higher-category-formalization/higher-topos-theory/pull/2619).
3. [5.5.3.9](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=487) — Defer to Higher Algebra only the coherent symmetric monoidal structure on Prᴸ in all arities, including its closed structure at that level. Keep the binary universal tensor product, separate colimit preservation, internal Hom comparison, symmetry and units. Resume when HA provides coherent substitution, including the nullary case, and a comparison with the [existing tensor product](https://github.com/higher-category-formalization/higher-topos-theory/blob/06c75c530c952581ec92eb159b01cd36d044fd9d/HigherToposTheory/Chapter5/PresentableTensorProduct.lean#L1332-L1345). See [the remaining construction](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4881#issuecomment-8164501810).
4. [7.3.1.5](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=770) — Defer only the converse that preservation of colimits indexed by filtered Y-stacks over every object of Y implies properness. HTT explicitly leaves the relative theory undeveloped. Resume when the indexed formulation and comparison with HTT properness are available or a separate development is authorized. Preserve [the forward implication](https://github.com/higher-category-formalization/higher-topos-theory/pull/2627) and [the independent geometric argument in 7.3.4.13](https://github.com/higher-category-formalization/higher-topos-theory/pull/2659). Ordinary filtered colimits do not suffice for the converse, as [the counterexample explains](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3903#issuecomment-8028920734).

5. [5.5.8.21](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=530) — Defer only the final comparison with projectivity of the constant object in the derived ∞-category. Identifying derived mapping spaces and proving preservation of coherent geometric realizations remain open. Retain the ordinary projectivity criterion, strict bar results and Ext tests. See [#4077](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4077).
6. [7.2.2.19](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=748) — Defer the comparison with Giraud’s nonabelian coefficients up to inner automorphism. Keep the gerbe-section criteria in degrees zero and one.
7. [7.3.1.19](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=774) — Defer construction of the derived coefficient model and the full embedding of the bounded-below derived category into the homotopy category of coefficient sheaves. Retain base change under these hypotheses.
8. [7.3.4.13](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=795) — Defer only the alternative deduction of 7.3.4.11 from 7.3.4.12 using the deferred converse of 7.3.1.5. Keep the independent geometric proof and the proper base change theorem.
9. [7.3.6.13](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=804) — Defer extension to arbitrary non-affinoid rigid spaces. Retain the affinoid results.
10. [4.4.5.1](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=321) — Defer the remaining comparison for the bounded finite-free chain-complex example, including the stably-free criterion. Preserve work on [#4341](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4341). The general theory of idempotents and retracts remains in scope.
11. [7.1.6.14](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=734) — Defer the identification of the 1-localic ∞-topos and the informal homotopy fixed-point description for profinite groups. Retain the [ordinary continuous G-set comparison](https://github.com/higher-category-formalization/higher-topos-theory/pull/2624).

## C. Proposed `external` inputs for four items

[Warning 7.3.6.2, p. 781](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=799) — Treat only the existence of the [compact metric example](https://github.com/higher-category-formalization/higher-topos-theory/blob/06c75c530c952581ec92eb159b01cd36d044fd9d/HigherToposTheory/Chapter7/CellLikeWarningBridge.lean#L934-L955) as an outside premise. It consists of a continuous map from a compact metric space X to a contractible compact metric space Y. Every map from any point fibre into the realization of any Kan complex is null-homotopic, yet X admits a non-null-homotopic map into such a realization.

Lurie states the distinction without constructing an example. [Yonoha’s account of Sakai’s construction](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3912#issuecomment-8020028869) explains the inverse limit and the non-null projection. Formalizing those topological inputs would require a separate development. The [existing Lean argument](https://github.com/higher-category-formalization/higher-topos-theory/blob/06c75c530c952581ec92eb159b01cd36d044fd9d/HigherToposTheory/Chapter7/CellLikeWarningBridge.lean#L1024-L1039) already derives trivial shape of the fibres and failure of the induced geometric morphism to be cell-like from that premise. Keep this implication conditional. Preserve the [unconditional comparison for proper maps of locally compact absolute neighborhood retracts](https://github.com/higher-category-formalization/higher-topos-theory/blob/06c75c530c952581ec92eb159b01cd36d044fd9d/HigherToposTheory/Chapter7/CellLikeWarningBridge.lean#L325-L338) and stability under composition. The designation gives no proof credit for the example.

[6.5.4.6](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=702) — Treat the positive Nisnevich compact-generation theorem referred to [51] as an external input. Keep the étale counterexample separate.

[7.3.6.10](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=802) — Treat only the analytic comparison of the full affinoid spaces with the calibrated valuation model as external, including rational compactness, rank-one realization and the dimension bound. Keep the proposition for the calibrated map. No exception applies to 7.3.6.11.

[7.3.6.12](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=804) — Treat only identification with classical overconvergence as external. Keep the calibrated comparison. Preserve ongoing work on [#5382](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5382).

## Terminology outside the scope count

[6.4.3.3](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=663) — Read the equivalence for internal equivalence relations whose finite chains are representable. This holds automatically in categories with pullbacks. The broader convention need not satisfy the comparison. Keep this qualification explicit in [the criterion](https://github.com/higher-category-formalization/higher-topos-theory/pull/2623). No exception or unrestricted proof credit is requested.

## Related erratum outside the scope count

[7.2.2.22 and the following discussion](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=749) — We recognize the error in the second ordinary Grothendieck fibration assertion for `Band(X) → hX` under the Book convention, following [Yonoha’s obstruction](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3855#issuecomment-8173348581). The first projection and its use in the fixed-band pullback stand. This is a [source correction](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3855#issuecomment-8173246988), outside the 46 scope decisions. Keep the current Lean status pending a direct formal check of the actual projection and independent review.

## Recording the outcome

Record decisions on [#5290](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5290) or the reviewing PR by group or individual aspect. Recheck intervening contributions before recording exceptions. Remove any exception whose entire obligation has been discharged. Only approved exceptions should enter the Book register with a permalink to the decision. Deferred work stays open. Unaffected clauses and independent work continue under their existing ownership.
