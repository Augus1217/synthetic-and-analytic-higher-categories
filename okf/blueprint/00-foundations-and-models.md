---
type: blueprint-topic
title: 00. Foundations & Models of (∞,1)-Categories
description: Core models of (∞,1)-categories (Quasicategories, Complete Segal Spaces, ∞-cosmoi, Synthetic sHoTT/RSTT) and comparison equivalences between them.
track: foundations
status: in-progress
tags:
  - foundations
  - quasicategories
  - complete-segal-spaces
  - infinity-cosmos
  - shott
updated: "2026-12-30"
refs_file: 00-foundations-and-models.refs.yml
---

# 00. Foundations & Models of $(\infty,1)$-Categories

[Scope](#mathematical-scope) · [Models](#bilingual-correspondence) · [Diagrams](#internal-diagrams-and-weak-arrow-objects-br-5a) · [Comma objects](#pullbacks-and-comma-objects-br-5a) · [Liftings](#absolute-liftings-and-cosmological-functors-br-5a) · [Related work](#downstream--external-prior-art) · [Declaration list](00-foundations-and-models.refs.yml)

## Mathematical Scope

Establishes the model-theoretic and synthetic foundations shared across HTT and HA:
1. **Quasicategories (Joyal / Lurie HTT Ch. 1–2)**: Simplicial sets with inner horn filling, homotopy categories, mapping spaces, functor quasicategories $B^A$ (already bootstrapped in Mathlib `Mathlib.AlgebraicTopology.Quasicategory.Basic`).
2. **Complete Segal Spaces / Bisimplicial Sets (Rezk 2001, RS17 Appendix A)**: $\mathsf{ssSet}_u = \mathrm{Fun}(\Delta^{\mathrm{op}} \times \Delta^{\mathrm{op}}, \mathrm{Type}_u)$ with Reedy fibrations, Segal condition, and completeness (Rezk condition). This is the direct semantic target of Rzk/RSTT.
3. **Model comparison.** The zero-row and coherent-nerve functors give cosmological biequivalences. Applying them to a synthetic theorem also requires the interpretation from Track 05 and transport of the relevant structure.
4. **$\infty$-Cosmoi (Riehl–Verity, *Elements of ∞-Category Theory*)**: Model-independent 2-categorical interface usable inside Lean to share proofs across Quasicategories and CSS.
5. **Synthetic Foundations (sHoTT / RSTT / Triangulated)**: Segal types, Rezk types, discrete types, and simpliciality localization (`simp-monad`).

For covariant Yoneda, the organizational sHoTT pin `76c5b0c` retains the `09-yoneda` module and manifest from `8c50995`. The reviewed comparison is **Source-faithful** to Riehl–Shulman v5 Theorem 9.1 for the synthetic statement and operations. Segalness supplies a contractible sum of a composite and its triangle. Covariance supplies a contractible sum of the target and the lift with specified starting value. Rezk completeness adds a separate equivalence from equality to isomorphism. The organizational assumptions and dependencies belong to this corpus. Carry separate import, assumption and universe records for the vendored sHoTT revision. [#1406 reviewed comparison](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1406#issuecomment-7688312072) · [Current organizational declaration](https://github.com/higher-category-formalization/rzk-shott/blob/76c5b0cbd3e708e7d65eddeaaaee31a09c0332ae/src/simplicial-hott/09-yoneda.rzk.md#L198-L209) · [#714](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/714)

## Bilingual Correspondence

<details>
<summary>Saturation, boundary factorization and the basic models</summary>

**Coproduct closure by switching one summand at a time (HTT A.1.2.2, CIS-2)**

- **Lean 4** — [Shared #874](https://github.com/higher-category-formalization/lean-formalizations/pull/874) `CoproductSwitch.stableOfShape`, `stableOfPrior`
- **Model** — A category with coproducts of the indicated shape
- **Hypotheses and notes** — Pushout stability and closure under continuous transfinite composition suffice, even for the empty family. Each successor is a pushout along the original injection. The version using colimits of earlier stages also takes identities. [Review](https://github.com/higher-category-formalization/lean-formalizations/pull/874#pullrequestreview-6513236473). Book adoption remains separate.

**Saturation with strict predecessor colimits (Cisinski 2.1.2, 2.1.4(f))**

- **Lean 4** — [Shared #959](https://github.com/higher-category-formalization/lean-formalizations/pull/959) `StrictPrefixSaturated.llp_of_isColimit`, `llp`
- **Model** — Small well-orders with bottom
- **Hypotheses and notes** — Extend lifts across the actual comparison at every noninitial stage, including limits. This gives lifting for a supplied total colimit and saturation in cocomplete categories. [Hub #4233](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4233) records why arbitrary categories need not supply the colimit. [Review](https://github.com/higher-category-formalization/lean-formalizations/pull/959#pullrequestreview-6513324392).

**$(\infty,1)$-category (Segal / Rezk type)**

- **Rzk / input** — `hom`, `is-iso-arrow` (`05-segal-types`, `10-rezk-types`)
- **Lean 4** — Mathlib `Quasicategory` and `CompleteSegalSpace` in `lean-formalizations`
- **Model** — Quasicategory & CSS
- **Hypotheses and notes** — The CSS model uses Reedy fibrancy, horizontal inner horns, and coherent-isomorphism restriction

**Boundary factorization of simplicial maps**

- **Lean 4** — `boundary_rlp_llp_eq_monomorphisms` and `hasFunctorialFactorization_monomorphisms_rlp`
- **Model** — `SSet`
- **Hypotheses and notes** — The small-object argument at $\aleph_0$ gives a functorial factorization into a monomorphism and a map with right lifting against all simplicial monomorphisms. This uses finite presentability of the boundaries.

**Categorical trivial fibrations (CIS-1)**

- **Lean 4** — **Proved**: `categoricalFibrations_inf_categoricalEquivalences`
- **Model** — `SSet`
- **Hypotheses and notes** — The categorical fibrations passing the categorical-equivalence test are exactly the maps with right lifting against every simplicial mono. The boundary factorization and arrow retract argument give the equality.

**Maps to the coherent interval (CIS-1)**

- **Lean 4** — **Constructed**: `coherentIso.homEquivVertices`
- **Model** — `SSet`
- **Hypotheses and notes** — Every function from the vertices to the objects of `WalkingIso` extends uniquely to a map of simplicial sets. This equivalence is natural under precomposition and gives the interval's terminal lifting theorem.

</details>

<details>
<summary>Reedy fibrancy, complete Segal spaces and weighted limits</summary>

**Reedy fibrancy**

- **Lean 4** — `IsReedyFibrant`, `IsReedyFibrant.kanComplex_objZero`
- **Model** — Simplicial spaces on Mathlib `SSet`
- **Hypotheses and notes** — Matching maps restrict horizontal simplex weights to their boundaries. The Kan fibration in degree zero gives a Kan object space. [Riehl–Verity E.2.1(i), Lean PR #21](https://github.com/higher-category-formalization/lean-formalizations/pull/21)

**Segal space and zero row**

- **Lean 4** — `IsSegalSpace`, `IsSegalSpace.quasicategory_rowZero`
- **Model** — Simplicial spaces on Mathlib `SSet`
- **Hypotheses and notes** — Reedy fibrancy and trivial Kan fibrations for horizontal inner-horn restrictions imply that the horizontal row of vertical vertices is a quasicategory. This is the object assignment for the zero-row model comparison. [Riehl–Verity E.2.1(ii), Lean PR #25](https://github.com/higher-category-formalization/lean-formalizations/pull/25)

**Complete Segal spaces**

- **Rzk / input** — Reedy-fibrant simplicial spaces with the horn Segal and completeness conditions
- **Lean 4** — `IsRezkComplete`, `IsCompleteSegalSpaceSpec`, `CompleteSegalSpace`, `isCompleteSegalSpaceSpec_constantDiscrete`
- **Model** — Simplicial spaces on Mathlib `SSet`
- **Hypotheses and notes** — Completeness is a trivial Kan fibration on restriction to the source of the coherent isomorphism. The full subcategory and the constant discrete model are defined and verified. [Riehl–Verity E.2.1, Lean PR #33](https://github.com/higher-category-formalization/lean-formalizations/pull/33)

**Products of complete Segal spaces**

- **Rzk / input** — Small product of complete Segal space factors, including the empty product
- **Lean 4** — `horizontalWeightedLimitFunctor_preservesLimitsOfShape`, `isCompleteSegalSpaceSpec_closedUnderProducts`
- **Model** — The public complete Segal space category
- **Hypotheses and notes** — Horizontal weighted limits preserve limits in the target. Componentwise lifts combine through the product cone for each matching, Segal horn and coherent-source restriction. The full-subcategory inclusion creates products. [Riehl–Verity E.1.3 and E.2.2, Lean PR #354](https://github.com/higher-category-formalization/lean-formalizations/pull/354)

**Products under the fibrant-model comparisons**

- **Rzk / input** — The coherent nerve and zero row preserve small products and the terminal object
- **Lean 4** — `coherentNerveOnQCat_preservesProducts`, `rowZeroOnCompleteSegalSpaces_preservesProducts`, `coherentNerveOnQCatCompRowZeroIso_prodComparison`
- **Model** — The actual full subcategories of quasicategories and complete Segal spaces
- **Hypotheses and notes** — The ambient right adjoints preserve limits, and the full-subcategory inclusions create products. The two canonical binary comparisons recover the original product through the zero-row natural isomorphism. [Riehl–Verity E.1.1 and E.2.2, Lean PR #356](https://github.com/higher-category-formalization/lean-formalizations/pull/356)

**Horizontal weighted limits of vertically discrete cotensors**

- **Rzk / input** — A simplicial space and two simplicial weights in one universe
- **Lean 4** — `horizontalWeightedLimitCotensorIso`, `horizontalWeightedLimitCotensorIso_restriction`
- **Model** — The actual ambient simplicial-space cotensor and horizontal weighted limit
- **Hypotheses and notes** — The horizontal limit of the cotensor by one weight is the limit of the original space weighted by the product. Restriction in the horizontal weight corresponds to restriction along its product with the cotensor weight. [Riehl–Verity E.1.3 and E.2.2, Lean PR #360](https://github.com/higher-category-formalization/lean-formalizations/pull/360)

**Transposing horizontal weighted lifting tests**

- **Rzk / input** — An arbitrary simplicial space and two simplicial weight maps in one universe
- **Lean 4** — `horizontalWeightedMapTranspose`, `horizontalRestriction_hasLiftingProperty_iff_transpose`
- **Model** — Actual horizontal restriction in the original and transposed simplicial spaces
- **Hypotheses and notes** — Exchanging simplex coordinates interchanges the two Hom weights. The resulting bijection transports the commutative square and both lift triangles. [Riehl–Verity C.5.5 and E.2.1, Lean PR #362](https://github.com/higher-category-formalization/lean-formalizations/pull/362)

**Reedy fibrancy of vertically discrete cotensors**

- **Rzk / input** — A Reedy-fibrant simplicial space, a monomorphism of weights, and an arbitrary simplicial cotensor weight
- **Lean 4** — `horizontalRestriction_fibration_of_isReedyFibrant`, `isReedyFibrant_verticallyDiscreteCotensor`
- **Model** — Actual horizontal restrictions and the simplicial-space internal hom
- **Hypotheses and notes** — Transposition and boundary generation show that each monomorphism restriction is a Kan fibration. The weighted cotensor formula identifies its matching maps with those restrictions along products with boundaries. [Riehl–Verity C.5.5 and E.1.3, Lean PR #366](https://github.com/higher-category-formalization/lean-formalizations/pull/366)

**Segal closure under vertically discrete cotensors**

- **Rzk / input** — A Segal space and an arbitrary simplicial cotensor weight in one universe
- **Lean 4** — `innerFibration_transposeHorizontalRestriction_of_isSegalSpace`, `horizontalRestriction_rlp_monomorphisms_of_innerAnodyne`, `isSegalSpace_verticallyDiscreteCotensor`
- **Model** — Actual transposed restrictions and the simplicial-space internal hom
- **Hypotheses and notes** — Transposed mono restrictions are inner fibrations. Restriction along any horizontal inner anodyne lifts all vertical monomorphisms, so the product-weight comparison carries every Segal horn test to the cotensor. [Riehl–Verity E.1.3 and E.2.1, Lean PR #369](https://github.com/higher-category-formalization/lean-formalizations/pull/369)

**Transposed Rezk completeness and isofibration tests**

- **Rzk / input** — An arbitrary simplicial space and monomorphisms of vertical weights in one universe
- **Lean 4** — `isRezkComplete_iff_transpose_coherentSource`, `isCompleteSegalSpaceSpec_iff_transpose_isofibrations`
- **Model** — Actual transposed weighted restrictions and the existing quasicategory isofibration property
- **Hypotheses and notes** — Rezk completeness is equivalent to coherent-source lifting of every transposed mono restriction. Together with the inner-lifting and Reedy criteria this characterizes the complete Segal condition. [Riehl–Verity E.2.1, Lean PR #371](https://github.com/higher-category-formalization/lean-formalizations/pull/371)

**Complete Segal closure under vertically discrete cotensors**

- **Rzk / input** — An arbitrary complete Segal space and any simplicial weight in one universe
- **Lean 4** — `quasicategory_transposeHorizontalWeightedLimit_of_isSegalSpace`, `isCompleteSegalSpaceSpec_verticallyDiscreteCotensor`
- **Model** — The actual ambient internal-hom cotensor
- **Hypotheses and notes** — Vertical weighted limits of a Segal space are quasicategories. The transposed isofibration tests, the existing Leibniz cotensor theorem, and the weighted-limit comparison yield the Rezk completeness of the cotensor. [Riehl–Verity E.1.3 and E.2.2, Lean PR #374](https://github.com/higher-category-formalization/lean-formalizations/pull/374)

**Zero rows of vertically discrete cotensors**

- **Rzk / input** — An arbitrary simplicial space, simplicial weight and test parameter in one universe
- **Lean 4** — `rowZeroVerticallyDiscreteCotensorIso`, `rowZeroVerticallyDiscreteCotensorIso_uncurry`
- **Model** — The actual zero-row functor, ambient cotensor, and simplicial exponential
- **Hypotheses and notes** — The zero row of the cotensor is the exponential of the zero row. Under the actual adjunction the uncurried component uses the vertically discrete product comparison. [Riehl–Verity A.4.6 and E.1.3, Lean PR #376](https://github.com/higher-category-formalization/lean-formalizations/pull/376)

**Simplicial cotensors of complete Segal spaces**

- **Rzk / input** — Arbitrary complete Segal source and target and a simplicial weight in one universe
- **Lean 4** — `completeSegalSpaceCotensorObj`, `completeSegalSpaceCotensorEval`, `completeSegalSpaceSimplicialCotensor`
- **Model** — Actual ambient cotensor, evaluation under the vertically discrete adjunction, and the zero-row enrichment
- **Hypotheses and notes** — The comparison induced by this evaluation is the composite of closed currying and the zero-row cotensor isomorphism. [Riehl–Verity A.4.6, E.1.3(i), and E.2.2, Lean PR #380](https://github.com/higher-category-formalization/lean-formalizations/pull/380)

**Enriched zero row on complete Segal spaces**

- **Rzk / input** — All complete Segal spaces in one universe
- **Lean 4** — `rowZeroSimplicialHomMap`, `rowZeroOnCompleteSegalSpacesEnrichedFunctor`, `rowZeroOnCompleteSegalSpacesEnrichedFunctor_map_vertex`
- **Model** — The actual zero-row functor and exponential comparison into quasicategories
- **Hypotheses and notes** — The exponential comparison preserves enriched identity and composition. On vertices it recovers the ordinary restricted zero-row functor. [Riehl–Verity E.2.2(i), Lean PR #384](https://github.com/higher-category-formalization/lean-formalizations/pull/384)

**Zero row preserves simplicial cotensors**

- **Rzk / input** — Arbitrary complete Segal target, simplicial weight and quasicategory source in one universe
- **Lean 4** — `rowZeroOnCompleteSegalSpacesCotensorIso`, `rowZeroOnCompleteSegalSpacesCotensorEval_eq`, `rowZeroOnCompleteSegalSpacesSimplicialCotensor`
- **Model** — The actual enriched zero-row functor and the canonical zero-row/exponential isomorphism
- **Hypotheses and notes** — The mapped evaluation is the exponential evaluation transported along the canonical isomorphism. Its universal comparison is invertible against every quasicategory source. [Riehl–Verity A.4.6 and E.2.2(i), Lean PR #388](https://github.com/higher-category-formalization/lean-formalizations/pull/388)

</details>

<details>
<summary>Relative lifting, pullbacks and towers of fibrations</summary>

**Relative weighted boundary restriction**

- **Rzk / input** — Arbitrary map of simplicial spaces and horizontal weight map
- **Lean 4** — `relativeHorizontalRestriction`, `relativeHorizontalRestrictionBoundaryArrowIso`, `isReedyFibration_iff_relativeHorizontalRestriction_boundary`
- **Model** — The actual pullback of weighted limits and simplicial Yoneda
- **Hypotheses and notes** — The two projections retain the restricted source family and the whole image family. Boundary restrictions identify with the relative matching maps and give the equivalent Kan fibration test. [Riehl–Verity C.5.5, E.1.3 and E.2.1, Lean PR #390](https://github.com/higher-category-formalization/lean-formalizations/pull/390)

**Transposed relative weighted lifting tests**

- **Rzk / input** — Arbitrary map of simplicial spaces and two weight maps in a common universe
- **Lean 4** — `horizontalWeightedMapTranspose_target`, `relativeHorizontalRestriction_hasLiftingProperty_iff_transpose`
- **Model** — The actual transpose of the map, weighted pullbacks and projected lifts
- **Hypotheses and notes** — Transposition exchanges the two weights in the right-lifting test. The two pullback projections give the compatibility conditions for the transposed filler. [Riehl–Verity C.4.15, C.5.5 and E.1.3, Lean PR #392](https://github.com/higher-category-formalization/lean-formalizations/pull/392)

**Relative Reedy lifting against all horizontal monomorphisms**

- **Rzk / input** — Arbitrary map of simplicial spaces and simplicial lifting class
- **Lean 4** — `relativeMatchingMap_rlp_iff_relativeHorizontalRestriction_mono`, `isReedyFibration_iff_relativeHorizontalRestriction_mono`, `isReedyTrivialFibration_iff_relativeHorizontalRestriction_mono`
- **Model** — Actual relative Reedy matching, weighted restriction and transposition
- **Hypotheses and notes** — A boundary right-lifting test is equivalent to the same test for every relative restriction along a horizontal monomorphism. This gives the Kan and trivial Reedy cases together. [Riehl–Verity C.5.5 and E.2.1, Lean PR #393](https://github.com/higher-category-formalization/lean-formalizations/pull/393)

**Relative Segal and Rezk lifting**

- **Rzk / input** — Reedy fibration and horizontal mono with trivial source and target restrictions
- **Lean 4** — `relativeHorizontalRestriction_rlp_monomorphisms_of_absolute`, `relativeHorizontalRestriction_innerHorn_rlp_monomorphisms`, `relativeHorizontalRestriction_coherentSource_rlp_monomorphisms`
- **Model** — The actual relative weighted restriction and base-change projection
- **Hypotheses and notes** — Cancellation gives right lifting against all simplicial monomorphisms. This yields the inner-horn test between Segal spaces and the coherent-source test between complete Segal spaces. [Riehl–Verity E.2.1, Lean PR #396](https://github.com/higher-category-formalization/lean-formalizations/pull/396)

**Base change of relative horizontal restriction**

- **Rzk / input** — Ambient pullback square of simplicial-space maps and any horizontal weight map
- **Lean 4** — `relativeHorizontalRestrictionTargetMap`, `isPullback_relativeHorizontalRestriction_of_isPullback`
- **Model** — The relative weighted restriction square with both actual target projections
- **Hypotheses and notes** — Pullback pasting and cancellation carry the ambient square to a pullback of simplicial sets. [Lean PR #398](https://github.com/higher-category-formalization/lean-formalizations/pull/398)

**Complete Segal pullbacks along Reedy fibrations**

- **Rzk / input** — An ambient pullback square whose cospan lies in complete Segal spaces, with one leg a Reedy fibration
- **Lean 4** — `isReedyFibration_of_isPullback`, `isReedyFibrant_of_isPullback`, `isSegalSpace_of_isPullback`, `isCompleteSegalSpaceSpec_of_isPullback`
- **Model** — The pullback object and its actual base-change projection
- **Hypotheses and notes** — The projection is Reedy and the pullback satisfies the Reedy, Segal, and Rezk conditions. [Riehl–Verity E.2.2, Lean PR #400](https://github.com/higher-category-formalization/lean-formalizations/pull/400)

**Conical pullbacks of complete Segal spaces**

- **Rzk / input** — A cospan in the complete Segal full subcategory with Reedy first leg
- **Lean 4** — `completeSegalSpace_eCoyonedaIso`, `createsPullbackOfReedyFibration`, `hasConicalPullbackOfReedyFibration`
- **Model** — The ambient pullback and its simplicial representable comparisons
- **Hypotheses and notes** — The full-subcategory inclusion creates the pullback, and all mapping spaces out of complete Segal spaces preserve it via the internal hom and zero row. [Riehl–Verity A.5.3 and E.2.2, Lean PR #402](https://github.com/higher-category-formalization/lean-formalizations/pull/402)

**Zero-row preservation of isofibrations**

- **Rzk / input** — A Reedy fibration between complete Segal spaces
- **Lean 4** — `rowZero_hasLiftingProperty_of_relativeHorizontalRestriction`, `rowZero_quasicategoryIsofibrations_of_isReedyFibration`, `rowZeroOnCompleteSegalSpaces_map_quasicategoryIsofibrations`
- **Model** — The actual zero-row map and the restricted functor on complete Segal spaces
- **Hypotheses and notes** — The vertical zero-boundary yields inner-horn lifts and coherent-source lifts in the zero row. [Riehl–Verity E.2.2(i), Lean PR #404](https://github.com/higher-category-formalization/lean-formalizations/pull/404)

**Preservation of selected pullbacks by zero row and coherent nerve**

- **Rzk / input** — Reedy first leg in complete Segal spaces or coherent isofibration first leg in quasicategories
- **Lean 4** — `rowZeroOnCompleteSegalSpaces_preservesPullbackOfReedyFibration`, `coherentNerveOnQCat_preservesPullbackOfIsofibration`, `coherentNerveOnQCatCompRowZeroIso_pullbackComparison`
- **Model** — The actual pullback comparison isomorphisms and their projections
- **Hypotheses and notes** — The two restricted functors preserve these pullbacks. Along their composite, comparison recovers the original quasicategory pullback by the natural zero-row recovery isomorphism. [Riehl–Verity E.2.2, Lean PR #406](https://github.com/higher-category-formalization/lean-formalizations/pull/406)

**Exterior pushout-product tests for Reedy fibrations**

- **Rzk / input** — Two simplicial weight maps and a map of simplicial spaces
- **Lean 4** — `simplicialSpaceExternalProductAdjunction`, `relativeHorizontalRestriction_hasLiftingProperty_iff_externalPushoutProduct`, `isReedyFibration_iff_reedyGeneratingTrivialCofibrations_rlp`
- **Model** — The actual exterior pushout product and weighted relative restriction
- **Hypotheses and notes** — The parametrized adjunction transfers lifts. Horizontal boundaries and vertical horns give the ambient right lifting test for Reedy fibrations. [Riehl–Verity C.4.15 and C.5.5, Lean PR #409](https://github.com/higher-category-formalization/lean-formalizations/pull/409)

**Ambient limits of countable Reedy towers**

- **Rzk / input** — A countable inverse tower and its actual ambient limiting cone, with Reedy-fibration successor maps
- **Lean 4** — `isReedyFibration_towerProjection`, `isCompleteSegalSpaceSpec_of_reedyTower`
- **Model** — The projection to stage zero and the ambient limit apex
- **Hypotheses and notes** — The projection is Reedy. If the stages are complete Segal spaces, the apex is complete Segal by the inherited Segal and Rezk lifting tests. [Riehl–Verity 1.2.1 and E.2.2, Lean PR #411](https://github.com/higher-category-formalization/lean-formalizations/pull/411)

**Conical limits of countable complete Segal towers**

- **Rzk / input** — A countable inverse tower of complete Segal spaces with Reedy successor maps
- **Lean 4** — `createsLimitReedyTower`, `isReedyFibration_limitπ_zero_of_reedyTower`, `hasConicalLimitReedyTower`
- **Model** — The created limit, its stage-zero projection, and the actual simplicial representables
- **Hypotheses and notes** — The inclusion creates the limit, the stage-zero projection is Reedy, and every zero-row simplicial representable preserves the limit. [Riehl–Verity 1.2.1 and E.2.2, Lean PR #414](https://github.com/higher-category-formalization/lean-formalizations/pull/414)

**Preservation of selected tower limits by zero row and coherent nerve**

- **Rzk / input** — A countable tower of complete Segal spaces with Reedy successor maps, or of quasicategories with coherent-isofibration successor maps
- **Lean 4** — `rowZeroOnCompleteSegalSpaces_preservesLimitReedyTower`, `coherentNerveOnQCat_preservesLimitIsofibrationTower`, `coherentNerveOnQCatCompRowZeroIso_towerComparison`
- **Model** — The actual tower-limit comparisons and projections to each stage
- **Hypotheses and notes** — Both restricted functors preserve the selected limits, and their composite comparisons agree with natural zero-row recovery on the original limit. [Riehl–Verity E.2.2, Lean PR #416](https://github.com/higher-category-formalization/lean-formalizations/pull/416)

**Conical products and products of Reedy fibrations**

- **Rzk / input** — A discrete diagram of complete Segal spaces, or a discrete family of Reedy fibrations
- **Lean 4** — `completeSegalSpace_hasConicalLimitsOfShapeDiscrete`, `isReedyFibration_piMap`, `completeSegalSpace_isReedyFibration_piMap`
- **Model** — Products in native simplicial mapping spaces and the actual ambient and full-subcategory product morphisms
- **Hypotheses and notes** — The inclusion-created products, including the terminal object, are conical, and the selected product morphism of a family of Reedy fibrations is Reedy. [Riehl–Verity 1.2.1, A.5.3, E.1.1, E.2.2, Lean PR #419](https://github.com/higher-category-formalization/lean-formalizations/pull/419)

</details>

<details>
<summary>Leibniz cotensors and bisimplicial cell attachments</summary>

**Reedy fibrations to the terminal object, composition, and isomorphisms**

- **Rzk / input** — An arbitrary map to a terminal simplicial space, a complete Segal space, or composable Reedy fibrations
- **Lean 4** — `isReedyFibration_iff_isReedyFibrant_of_isTerminal`, `completeSegalSpace_isReedyFibration_terminal_from`, `isReedyFibration_comp`, `isReedyFibration_of_isIso`
- **Model** — Actual relative boundary maps and the chosen complete Segal terminal projection
- **Hypotheses and notes** — The relative boundary test over a terminal target recovers source Reedy fibrancy. The chosen terminal projection is Reedy, as are isomorphisms and composites of Reedy fibrations. [Riehl–Verity 1.2.1 and E.2.2, Lean PR #420](https://github.com/higher-category-formalization/lean-formalizations/pull/420)

**Ambient Reedy Leibniz cotensors**

- **Rzk / input** — A Reedy fibration of simplicial spaces and a monomorphism of simplicial weights
- **Lean 4** — `isReedyFibration_verticallyDiscreteLeibnizCotensor`, `isReedyFibration_ihom_verticallyDiscrete_map`
- **Model** — The actual Leibniz pullback and the actual internal-hom map
- **Hypotheses and notes** — Exterior lifting and pushout-product associativity show that the vertically discrete Leibniz cotensor is Reedy. The initial weight case gives stability under ordinary cotensors. [Riehl–Verity 1.2.1, E.1.3(i), and E.2.2, Lean PR #422](https://github.com/higher-category-formalization/lean-formalizations/pull/422)

**Leibniz cotensors in the complete Segal model**

- **Rzk / input** — A Reedy fibration between complete Segal spaces and a monomorphism of simplicial weights
- **Lean 4** — `hasConicalPullback_completeSegalSpaceLeibnizCotensor`, `completeSegalSpaceLeibnizCotensorMap`, `isReedyFibration_completeSegalSpaceLeibnizCotensorMap`
- **Model** — The two native cotensor maps and their conical pullback
- **Hypotheses and notes** — The native Leibniz map is Reedy. The full inclusion creates the pullback, and the native simplicial representables preserve it. [Riehl–Verity 1.2.1 and E.2.2, Lean PR #425](https://github.com/higher-category-formalization/lean-formalizations/pull/425)

**Trivial Reedy Leibniz lifting for complete Segal spaces**

- **Rzk / input** — A Reedy fibration between complete Segal spaces and a simplicial weight with left lifting against quasicategory isofibrations
- **Lean 4** — `quasicategoryIsofibrations_relativeTransposeHorizontalRestriction`, `quasicategory_relativeTransposeHorizontalRestrictionTarget`, `isReedyTrivialFibration_verticallyDiscreteLeibnizCotensor_of_llp`
- **Model** — Actual transposed relative restrictions and the ambient Leibniz pullback
- **Hypotheses and notes** — The transposed restrictions are isofibrations of quasicategories, and the Leibniz map is a trivial Reedy fibration. [Riehl–Verity 1.2.1(ii) and E.2.2, Lean PR #427](https://github.com/higher-category-formalization/lean-formalizations/pull/427)

**Bisimplicial degeneracy decomposition**

- **Rzk / input** — A simplex of a bisimplicial set, or a monomorphism of bisimplicial sets
- **Lean 4** — `exists_biNondegenerate`, `BiDegeneracy.expand_bijective`, `isBiNondegenerate_iff_of_mono`
- **Model** — Actual horizontal and vertical degeneracy maps
- **Hypotheses and notes** — Each bisimplex comes uniquely from two degeneracies of a simplex nondegenerate in both directions. Monomorphisms preserve and reflect that nondegeneracy. [Lean PR #429](https://github.com/higher-category-formalization/lean-formalizations/pull/429)

**Total degree and boundaries of bisimplicial cells**

- **Rzk / input** — A bisimplex and the characteristic map of an exterior standard simplex
- **Lean 4** — `biSimplexDegree_restrict_le`, `biSimplexDegree_characteristic_lt_of_boundary`, `biSimplexDegree_characteristic_of_epi`
- **Model** — Actual simultaneous restrictions and exterior cell evaluations
- **Hypotheses and notes** — Restriction cannot increase total degree. The actual characteristic map sends the boundary to lower degree and double degeneracies of the generator to its original degree. [Lean PR #430](https://github.com/higher-category-formalization/lean-formalizations/pull/430)

**Relative bisimplicial cell attachments**

- **Rzk / input** — A subpresheaf of a bisimplicial set and each successive total-degree stage
- **Lean 4** — `relativeBisimplicialCellBoundary_iff`, `isPushout_relativeBisimplicialSkeletalStage`, `relativeBisimplicialCellBoundary_zero`
- **Model** — Actual pushouts in the bisimplicial presheaf category
- **Hypotheses and notes** — Each successor attaches the coproduct of the missing nondegenerate exterior cells along the coproduct of their boundaries. Degree-zero boundaries are empty. [Lean PR #434](https://github.com/higher-category-formalization/lean-formalizations/pull/434)

**Trivial Reedy lifting against bisimplicial monomorphisms**

- **Rzk / input** — An arbitrary map of bisimplicial sets
- **Lean 4** — `isColimit_relativeBisimplicialSkeletalCocone`, `relativeBisimplicialCellComplexOfMono`, `isReedyTrivialFibration_iff_rlp_monomorphisms`
- **Model** — Actual relative cell complexes and right lifting properties
- **Hypotheses and notes** — The skeletal diagram has colimit the ambient presheaf. A map is a trivial Reedy fibration exactly when it lifts against every bisimplicial monomorphism. [Lean PR #436](https://github.com/higher-category-formalization/lean-formalizations/pull/436)

</details>

<details>
<summary>The two ∞-cosmoi, the zero row and the coherent nerve</summary>

**Native complete Segal representables**

- **Rzk / input** — Every complete Segal space and every Reedy fibration between complete Segal spaces
- **Lean 4** — `quasicategoryIsofibrations_map_completeSegalSpace_eCoyoneda`, `quasicategory_completeSegalSpace_eHom`
- **Model** — Actual zero-row simplicial representables
- **Hypotheses and notes** — Each complete Segal functor space is a quasicategory, and postcomposition with a Reedy fibration is a quasicategory isofibration. [Lean PR #438](https://github.com/higher-category-formalization/lean-formalizations/pull/438)

**Universal maps of complete Segal cotensors**

- **Rzk / input** — A simplicial monomorphism and a Reedy fibration between complete Segal spaces
- **Lean 4** — `completeSegalSpaceSimplicialCotensor_restrict`, `completeSegalSpaceSimplicialCotensor_postcompose`, `completeSegalSpaceSimplicialCotensor_leibniz_isReedyFibration`
- **Model** — Actual native simplicial cotensors
- **Hypotheses and notes** — Evaluation identifies the canonical restriction and postcomposition with the native maps. Their conical Leibniz pullback gives a Reedy fibration. [Lean PR #441](https://github.com/higher-category-formalization/lean-formalizations/pull/441)

**Complete Segal ∞-cosmos**

- **Rzk / input** — Native complete Segal spaces and the Reedy fibrations
- **Lean 4** — `InfinityCosmos`, `completeSegalSpaceInfinityCosmos`, `completeSegalSpaceInfinityCosmos_isofibrations_iff`
- **Model** — Riehl–Verity Definition 1.2.1
- **Hypotheses and notes** — The native zero-row enrichment, conical limits, and simplicial cotensors satisfy the ∞-cosmos axioms. [Lean PR #444](https://github.com/higher-category-formalization/lean-formalizations/pull/444)

**Quasicategory ∞-cosmos**

- **Rzk / input** — Mathlib quasicategories and coherent isofibrations
- **Lean 4** — `quasicategoryInfinityCosmos`, `quasicategoryInfinityCosmos_isofibrations_iff`
- **Model** — Riehl–Verity Proposition 1.2.10
- **Hypotheses and notes** — The native simplicial enrichment, conical limits, and simplicial exponential cotensors satisfy the shared ∞-cosmos axioms. [Lean PR #446](https://github.com/higher-category-formalization/lean-formalizations/pull/446)

**Cosmological zero-row functor**

- **Rzk / input** — Complete Segal spaces and quasicategories in their native enrichments
- **Lean 4** — `CosmologicalFunctor`, `rowZeroEnrichedUnderlying_map`, `rowZeroCosmologicalFunctor`
- **Model** — Riehl–Verity Definition 1.3.1 and E.2.2(i)
- **Hypotheses and notes** — The canonical zero-row simplicial functor preserves the chosen isofibrations, terminal objects, small products, pullbacks of isofibrations, countable isofibration towers and all simplicial cotensors. [Lean PR #449](https://github.com/higher-category-formalization/lean-formalizations/pull/449)

**Cosmological coherent nerve**

- **Rzk / input** — Quasicategories and complete Segal spaces in their native enrichments
- **Lean 4** — `coherentNerveEnrichedUnderlying_map`, `coherentNerveCosmologicalFunctor`
- **Model** — Riehl–Verity Definition 1.3.1 and E.2.2(ii)
- **Hypotheses and notes** — The canonical simplicial coherent nerve preserves the chosen isofibrations, terminal objects, small products, pullbacks of isofibrations, countable isofibration towers and all simplicial cotensors. [Lean PR #452](https://github.com/higher-category-formalization/lean-formalizations/pull/452)

**Simplicial hom recovery after coherent nerve and zero row**

- **Rzk / input** — Quasicategories in their native simplicial enrichment
- **Lean 4** — `coherentNerveRowZero_native_hom_recovery`, `isIso_coherentNerveRowZero_native_hom`
- **Model** — Riehl–Verity Proposition E.2.2
- **Hypotheses and notes** — The composite recovers the entire simplicial hom via the canonical source and target comparisons. [Lean PR #456](https://github.com/higher-category-formalization/lean-formalizations/pull/456)

**Coherent nerve local-equivalence criterion**

- **Rzk / input** — Native quasicategories and their coherent nerve objects
- **Lean 4** — `coherentNerveCounit_categoricalEquivalence_iff_native_homs`, `coherentNerveNative_hom_categoricalEquivalence_iff_zeroRow`
- **Model** — Riehl–Verity Definition 1.3.8 and Proposition E.2.2
- **Hypotheses and notes** — The counit at a fixed quasicategory is a categorical equivalence exactly when every native nerve hom map out of it is. Zero row gives the same criterion on the corresponding nerve objects. [Lean PR #459](https://github.com/higher-category-formalization/lean-formalizations/pull/459)

**Coherent nerve of a poset**

- **Rzk / input** — The ordinary nerve of a partially ordered type and arbitrary native quasicategory targets
- **Lean 4** — `isIso_verticallyDiscreteCounit_poset_nerve`, `isIso_coherentNerveCounit_poset_nerve`, `coherentNerveNative_hom_categoricalEquivalence_of_poset`
- **Model** — Riehl–Verity E.2.2(ii)
- **Hypotheses and notes** — The actual vertical discreteness map and realization–nerve counit are isomorphisms at poset nerves, giving local categorical equivalences out of them. [Lean PR #461](https://github.com/higher-category-formalization/lean-formalizations/pull/461)

**Zero-row local-equivalence criterion**

- **Rzk / input** — Arbitrary simplicial spaces for the hom-map identity. Complete Segal spaces for the native categorical equivalence criteria. The realized test quantifies over coherent nerves of all quasicategories in the model universe.
- **Lean 4** — `rowZeroSimplicialHomMap_eq_preCounit`, `rowZeroNative_hom_categoricalEquivalence_iff_preCounit`, `realizedVerticallyDiscreteCounit_categoricalEquivalence_iff_native_homs`
- **Model** — Riehl–Verity Corollary E.1.2 and Proposition E.2.2(i)
- **Hypotheses and notes** — The actual zero-row hom map factors as restriction along the vertically discrete counit followed by the enriched adjoint comparison. On coherent nerve targets the family of local tests is equivalent to the categorical equivalence of the realized counit. [Lean PR #467](https://github.com/higher-category-formalization/lean-formalizations/pull/467)

**Monomorphisms under coherent realization**

- **Rzk / input** — Arbitrary bisimplicial maps for the preservation and counit claims. A complete Segal source for the native hom criterion.
- **Lean 4** — `coherentNerveRealization_preservesMonomorphisms`, `mono_realizedVerticallyDiscreteCounit`, `realizedVerticallyDiscreteCounit_categoricalAnodyne_iff_native_homs`
- **Model** — Cofibration part of the coherent realization comparison in Riehl–Verity E.2.2(ii)
- **Hypotheses and notes** — The actual coherent realization preserves monomorphisms. The degreewise constant-simplex map is monic, so its realization is monic. That realized counit is categorical anodyne exactly when the native zero-row hom maps into all coherent nerves are categorical equivalences. [Lean PR #470](https://github.com/higher-category-formalization/lean-formalizations/pull/470)

**Boundary lifting for the realized vertical counit**

- **Rzk / input** — Arbitrary simplicial monomorphisms for the core test. Arbitrary bisimplicial maps for the comparison square. A complete Segal source for the native hom criterion.
- **Lean 4** — `realizedVerticallyDiscreteCounit_categoricalEquivalence_iff_coreBoundaryLifting`, `rowZeroNative_homs_iff_coreBoundaryLifting`
- **Model** — Local-equivalence part of Riehl–Verity Definition 1.3.8 and E.2.2(i)
- **Hypotheses and notes** — Categorical equivalence of the actual realized counit is equivalent to boundary lifting, including the empty boundary, on the equivalence cores of actual restriction into all coherent nerves. The same test detects the native zero-row hom comparisons to those targets. [Lean PR #471](https://github.com/higher-category-formalization/lean-formalizations/pull/471)

**Coherent nerve homotopy from the zero row**

- **Rzk / input** — Arbitrary simplicial sets in one universe. For a prescribed underlying map the zero-row maps agree.
- **Lean 4** — `ordinalGroupoidInterpolation_natural`, `coherentNerveHomotopy_source`, `coherentNerveHomotopy_target`
- **Model** — Walking isomorphism in Riehl–Verity Definition 1.1.23 and coherent nerve in E.2.2(ii)
- **Hypotheses and notes** — Interpolation of two varying ordinal-groupoid vertices is natural in every ordinal operator. It gives an actual walking-isomorphism cylinder map between a map of coherent nerves and the nerve of its recovered zero-row map, with both endpoints computed. [Lean PR #474](https://github.com/higher-category-formalization/lean-formalizations/pull/474)

**Local equivalence of the coherent nerve**

- **Rzk / input** — Arbitrary simplicial sets for the actual counit and its section. Arbitrary native quasicategory pairs for the enriched hom maps.
- **Lean 4** — `coherentNerveCounit_categoricalEquivalence`, `coherentNerveNative_hom_categoricalEquivalence`, `rowZeroNative_hom_categoricalEquivalence_on_coherentNerves`
- **Model** — Riehl–Verity Definition 1.3.8(ii) and E.2.2(ii)
- **Hypotheses and notes** — Realizing the actual adjunction-unit cylinder gives a coherent deformation retraction, so the realization–nerve counit is always a categorical equivalence. The coherent nerve is locally a categorical equivalence on every pair of quasicategories. Zero row has local equivalences on all coherent nerve pairs. [Lean PR #480](https://github.com/higher-category-formalization/lean-formalizations/pull/480)

</details>

<details>
<summary>Reedy matching maps and local equivalences</summary>

**Horizontal columns of the vertically discrete counit**

- **Rzk / input** — A Reedy fibration and a vertical Kan-anodyne map for the relative restriction. A Reedy-fibrant simplicial space for the first-vertex and counit conclusions.
- **Lean 4** — `rlp_monomorphisms_relativeHorizontalRestriction_transpose`, `rlp_monomorphisms_horizontalColumn_firstVertex`, `categoricalAnodyneExtensions_horizontalColumn_verticallyDiscreteCounit`
- **Model** — Riehl–Verity C.5.5–6, E.2.2 and the counit of (E.2.3)
- **Hypotheses and notes** — The actual transposed restriction lifts against every horizontal monomorphism. First-vertex evaluation retracts the actual vertical counit in each horizontal column. That counit is columnwise categorical anodyne. [Lean PR #481](https://github.com/higher-category-formalization/lean-formalizations/pull/481)

**Categorical anodyne restrictions and coherent-nerve matching**

- **Rzk / input** — Simplicial monomorphisms and same-universe quasicategory targets. A categorical fibration for the relative Leibniz test.
- **Lean 4** — `categoricalAnodyneExtensions_pushoutObjObjι`, `categoricalEquivalences_iff_rlp_monomorphisms_pre`, `categoricalFibrations_matchingMap_transpose_coherentNerve`
- **Model** — Riehl–Verity C.2.8–11, C.5.5–6, D.5.2 and E.2.2
- **Hypotheses and notes** — A simplicial mono is a categorical equivalence exactly when its actual restriction into every quasicategory lifts against all monomorphisms. The transposed coherent nerve of a quasicategory has categorical fibrations as its actual matching maps. [Lean PR #484](https://github.com/higher-category-formalization/lean-formalizations/pull/484)

**Relative latching domains in the vertical index**

- **Rzk / input** — Columnwise categorical anodyne maps of simplicial spaces. Reedy fibrancy for the application to the counit.
- **Lean 4** — `relativeLatchingDomain_obj`, `categoricalAnodyneExtensions_relativeLatchingDomain_transpose`, `categoricalAnodyneExtensions_relativeLatchingDomain_verticallyDiscreteCounit`
- **Model** — Riehl–Verity C.5.4–6 and E.2.2
- **Hypotheses and notes** — The concrete relative latching domain consists of the source image and all vertical degeneracies. Attaching one degeneracy at a time gives a categorical anodyne inclusion in every degree. [Lean PR #486](https://github.com/higher-category-formalization/lean-formalizations/pull/486)

**Gluing on the relative latching domain**

- **Rzk / input** — Monicity of the source map in the current degree for the gluing criterion. The maps on the source and attached degeneracies satisfy the source and double-degeneracy equations.
- **Lean 4** — `relativeLatchingStage.existsUnique_iff`, `relativeLatchingStage.existsUnique_of_lower`
- **Model** — Riehl–Verity C.5.4(ii) and C.5.5–6
- **Hypotheses and notes** — Compatible maps extend uniquely to the actual relative latching domain. Lower-degree lift components supply these equations in the Reedy induction. [Lean PR #489](https://github.com/higher-category-formalization/lean-formalizations/pull/489)

**Matching maps from lower degrees**

- **Rzk / input** — Components natural below the current degree. The relative map also uses their equations over the given target map.
- **Lean 4** — `LowerDegreeMap.toMatching_evaluation_of_lt`, `LowerDegreeMap.toRelativeMatching`
- **Model** — Riehl–Verity C.5.4(ii) and C.5.5–6
- **Hypotheses and notes** — Evaluate each boundary simplex through its lower-dimensional image. The boundary and the given target simplex assemble in the actual relative matching object. [Lean PR #491](https://github.com/higher-category-formalization/lean-formalizations/pull/491)

**Reedy lifting in one degree**

- **Rzk / input** — A partial lift natural in lower degrees, a monic source component in the new degree, and lifting for the actual relative latching and matching arrows.
- **Lean 4** — `LowerDegreeMap.degreeSquare`, `LowerDegreeMap.degreeLift`
- **Model** — Riehl–Verity C.5.4(ii) and C.5.5–6
- **Hypotheses and notes** — The actual relative latching and matching maps form a commuting square. Its lift gives the new component with the two triangle equations and the prescribed boundary and degeneracy restrictions. [Lean PR #492](https://github.com/higher-category-formalization/lean-formalizations/pull/492)

**Reedy lifting in all degrees**

- **Rzk / input** — Component monicity and the lifting property of the actual relative latching and matching arrows in each degree. In particular, objectwise categorical anodyne maps lift against maps with categorical-fibration relative matching arrows.
- **Lean 4** — `hasLiftingProperty_of_relativeLatching_relativeMatching`, `hasLiftingProperty_of_categoricalAnodyneExtensions_relativeMatching`
- **Model** — Riehl–Verity C.5.4(ii) and C.5.5–6
- **Hypotheses and notes** — Extending and assembling the actual one-degree lifts gives a natural transformation satisfying both triangle equations. [Lean PR #495](https://github.com/higher-category-formalization/lean-formalizations/pull/495)

**Realized zero-row counit and local comparison into coherent nerves**

- **Rzk / input** — Reedy fibrancy for the source simplicial space. Complete Segal structure for the native hom comparison.
- **Lean 4** — `realizedVerticallyDiscreteCounit_categoricalEquivalence`, `rowZeroNative_hom_categoricalEquivalence_into_coherentNerve`
- **Model** — Riehl–Verity C.5.5–6 and E.2.2–3
- **Hypotheses and notes** — Vertical Reedy lifting gives unrestricted simplicial monomorphism lifting for restriction along the realized counit into any quasicategory. The realized counit and the native zero-row hom comparison into each coherent nerve are categorical equivalences. [Lean PR #498](https://github.com/higher-category-formalization/lean-formalizations/pull/498)

**Categorical fibrations between quasicategories**

- **Rzk / input** — The target is a quasicategory. An isofibration then makes the source a quasicategory.
- **Lean 4** — `categoricalFibrations_of_quasicategoryIsofibrations`, `categoricalFibrations_iff_quasicategoryIsofibrations`
- **Model** — Riehl–Verity D.5.2 and 1.1.25–27
- **Hypotheses and notes** — The actual Leibniz cotensor and its equivalence-core vertex lift give the categorical anodyne lifting property of an isofibration. [Lean PR #500](https://github.com/higher-category-formalization/lean-formalizations/pull/500)

**Local equivalence of zero row**

- **Rzk / input** — Any pair of complete Segal spaces with their native enrichments.
- **Lean 4** — `rlp_monomorphisms_rowZeroNative_hom`, `rowZeroNative_hom_categoricalEquivalence`
- **Model** — Riehl–Verity 1.3.8(ii), C.5.5–6 and E.2.2(i)
- **Hypotheses and notes** — The vertical matching maps of the target are categorical fibrations. Reedy lifting and the two adjunctions give unrestricted simplicial-monomorphism lifting for the native zero-row comparison, hence a categorical equivalence. [Lean PR #501](https://github.com/higher-category-formalization/lean-formalizations/pull/501)

**Cosmological biequivalences between CSS and quasicategories**

- **Rzk / input** — The native complete Segal space and quasicategory ∞-cosmoi.
- **Lean 4** — `rowZeroCosmologicalFunctor_isBiequivalence`, `coherentNerveCosmologicalFunctor_isBiequivalence`
- **Model** — Riehl–Verity 1.2.2, 1.3.8 and E.2.2(i)–(ii)
- **Hypotheses and notes** — Both actual functors are local categorical equivalences. The zero row of the coherent nerve recovers each quasicategory by a natural isomorphism. For any complete Segal space, the coherent nerve of its zero row admits an actual comparison inducing a categorical equivalence on every native representable. [Lean PR #505](https://github.com/higher-category-formalization/lean-formalizations/pull/505)

</details>

<details>
<summary>Cotensors, discrete types and the bisimplicial nerve</summary>

**Coherent nerve and zero row on the fibrant models**

- **Rzk / input** — Quasicategories and complete Segal spaces
- **Lean 4** — `coherentNerveOnQCat`, `rowZeroOnCompleteSegalSpaces`, `coherentNerveOnQCatCompRowZeroIso`, `rowZeroOnCompleteSegalSpaces_essSurj`
- **Model** — Mathlib quasicategories and the public complete Segal space category
- **Hypotheses and notes** — The original coherent nerve and zero row restrict to the full subcategories. Applying the zero row to the coherent nerve recovers the original quasicategory naturally, so the zero-row functor is essentially surjective. [Riehl–Verity E.2.2(i–ii), Lean PR #339](https://github.com/higher-category-formalization/lean-formalizations/pull/339)

**Coherent nerve cotensors on the fibrant models**

- **Rzk / input** — Quasicategory target and arbitrary simplicial weight
- **Lean 4** — `coherentNerveCotensorOnQCat`, `coherentNerveOnQCatCotensorIso`
- **Model** — Mathlib quasicategories and the public complete Segal space category
- **Hypotheses and notes** — Exponentiating a coherent nerve by the vertically discrete weight gives a complete Segal space. The lifted comparison with the coherent nerve of the quasicategory cotensor uses the original ambient components. [Riehl–Verity E.2.2(ii), Lean PR #342](https://github.com/higher-category-formalization/lean-formalizations/pull/342)

**Simplicial coherent nerve on the fibrant models**

- **Rzk / input** — Arbitrary quasicategories in the common universe
- **Lean 4** — `completeSegalSpace_enriched_hom`, `coherentNerveOnQCatEnrichedFunctor`, `coherentNerveOnQCatEnrichedFunctor_map_vertex`
- **Model** — Cartesian closed simplicial-set enrichment and zero rows of simplicial-space internal homs
- **Hypotheses and notes** — The actual coherent nerve restricts as a Mathlib enriched functor. Its hom maps are the canonical simplicial actions and its vertex maps are the ordinary restricted nerve. [Riehl–Verity E.2.2(ii), Lean PR #345](https://github.com/higher-category-formalization/lean-formalizations/pull/345)

**Simplicial cotensor universal property on coherent nerves**

- **Rzk / input** — Arbitrary quasicategory target, simplicial weight, and complete Segal space test source
- **Lean 4** — `coherentNerveOnQCatSimplicialCotensor`, `coherentNerveOnQCatCotensorComparison_commutes`
- **Model** — The public complete Segal space category with zero-row mapping spaces
- **Hypotheses and notes** — Applying the simplicial nerve to quasicategory cotensor evaluation gives the canonical cotensor comparison, proved invertible against every complete Segal space through the actual mapping-space isomorphism. [Riehl–Verity A.4.6 and E.2.2(ii), Lean PR #350](https://github.com/higher-category-formalization/lean-formalizations/pull/350)

**$\infty$-groupoid / discrete type**

- **Rzk / input** — `is-discrete` (`07-discrete.rzk.md`)
- **Lean 4** — Mathlib `KanComplex`; discrete CSS
- **Model** — Kan / CSS
- **Hypotheses and notes** — Local w.r.t. $\Delta^1 \to 1$

**Simpliciality reflection**

- **Rzk / input** — `is-simplicial`, `simp-monad` (`06-simpliciality.rzk.md`)
- **Lean 4** — Planned (`rzk-lean-core` / triangulated model)
- **Model** — Cubical-simplicial
- **Hypotheses and notes** — Uses `totality-shape` over cubical interval `𝕀`

**Vertical discreteness and zero row**

- **Lean 4** — `verticallyDiscreteAdjRowZero`
- **Model** — Simplicial sets and all simplicial spaces
- **Hypotheses and notes** — The constant vertical functor is left adjoint to restriction to vertical degree zero. The unit is invertible and the counit is induced by the maps to the terminal simplex. The left adjoint preserves small limits, including finite products. [Adjunction, Lean PR #53](https://github.com/higher-category-formalization/lean-formalizations/pull/53) · [Product preservation, Lean PR #57](https://github.com/higher-category-formalization/lean-formalizations/pull/57)

**Bisimplicial nerve with ordinal-groupoid weights**

- **Lean 4** — `coherentNerve` and `coherentNerveSimplexEquiv`
- **Model** — Simplicial sets and simplicial spaces
- **Hypotheses and notes** — The bidegree `(m,n)` at `A` is naturally the set of simplicial maps from the product of the standard `m`-simplex and the nerve of the codiscrete groupoid on `n+1` vertices into `A`. The formula respects both simplicial operators and maps of targets. [Riehl–Verity E.2.2(ii), Lean PR #80](https://github.com/higher-category-formalization/lean-formalizations/pull/80)

**Zero row of the bisimplicial nerve**

- **Lean 4** — `coherentNerveCompRowZeroIso`
- **Model** — Simplicial sets and simplicial spaces
- **Hypotheses and notes** — The ordinal-groupoid weight in degree zero is terminal. Removing it from the bidegree formula and applying simplicial Yoneda recovers each simplicial set by a natural isomorphism, with the same compatibility for its maps. [Riehl–Verity E.2.2(i)–(ii), Lean PR #83](https://github.com/higher-category-formalization/lean-formalizations/pull/83)

</details>

<details>
<summary>Coherent realization, external products and naturality</summary>

**Ambient coherent nerve adjunction**

- **Lean 4** — `coherentNerveAdjunction` and `coherentNerveRealizationRepresentableIso`
- **Model** — Simplicial sets and simplicial spaces
- **Hypotheses and notes** — The coherent nerve is right adjoint to the left Kan extension along Yoneda of the weights `Δ[m] × I[n]`. The realization sends each bisimplicial representable to its weight. The shared Yoneda construction also builds at the HTT Book Lean 4.36 pin. [Riehl–Verity E.2.2(ii), Lean PR #85](https://github.com/higher-category-formalization/lean-formalizations/pull/85)

**Realization of vertically discrete simplicial spaces**

- **Lean 4** — `verticallyDiscreteRealizationIso` and `verticallyDiscreteRealizationIso_hom_mate`
- **Model** — Simplicial sets and simplicial spaces
- **Hypotheses and notes** — Coherent realization of the vertically discrete input recovers the original simplicial set. Under the composite adjunction, this comparison has the inverse of the zero-row comparison as its mate. [Riehl–Verity E.2.2(ii), Lean PR #88](https://github.com/higher-category-formalization/lean-formalizations/pull/88)

**External product with a vertical standard simplex**

- **Lean 4** — `verticalSimplexAdjunction` and `externalStandardSimplexZeroIso`
- **Model** — Simplicial sets and simplicial spaces
- **Hypotheses and notes** — The external product with `Δ[n]` has bidegree `B_m × Δ[n]_d`. Its right adjoint takes vertical degree-`n` simplices in each horizontal level. In degree zero its left adjoint agrees with vertical discreteness. [Riehl–Verity E.2.2(ii), Lean PR #93](https://github.com/higher-category-formalization/lean-formalizations/pull/93)

**Coherent realization of external products with standard simplices**

- **Lean 4** — `coherentNerveHorizontalColumnIso` and `coherentNerveRealizationExternalStandardSimplexIso`
- **Model** — Simplicial sets and simplicial spaces
- **Hypotheses and notes** — The horizontal column of the coherent nerve in vertical degree `n` is naturally `A^{I[n]}`. Coherent realization of `B □ Δ[n]` is naturally `B × I[n]`. [Riehl–Verity E.2.2(ii), Lean PR #95](https://github.com/higher-category-formalization/lean-formalizations/pull/95)

**Simplicial mapping spaces into the coherent nerve**

- **Lean 4** — `coherentNerveMappingSpaceExternalStandardSimplexIso`
- **Model** — Simplicial sets and simplicial spaces
- **Hypotheses and notes** — Simplicial spaces carry the cartesian closed structure transported from bisimplicial presheaves. For an external product with a vertical standard simplex, the zero row of the internal hom into a coherent nerve is naturally the simplicial internal hom out of its realization. [Riehl–Verity E.2.2(ii), Lean PR #102](https://github.com/higher-category-formalization/lean-formalizations/pull/102)

**Vertical naturality of coherent nerve columns**

- **Lean 4** — `coherentNerveHorizontalColumnsIso`
- **Model** — Simplicial sets and simplicial spaces
- **Hypotheses and notes** — The column functors of the coherent nerve are naturally isomorphic to exponentiating by the ordinal groupoid nerves. A vertical map acts by precomposition with the corresponding groupoid nerve map, and each component is the existing column comparison. [Riehl–Verity E.2.2(ii), Lean PR #105](https://github.com/higher-category-formalization/lean-formalizations/pull/105)

**Mates of the vertical standard-simplex maps**

- **Lean 4** — `externalStandardSimplexFunctors_map_mate`
- **Model** — Simplicial sets and simplicial spaces
- **Hypotheses and notes** — External product and horizontal column evaluation vary functorially in the vertical ordinal. The external-product transformation has the actual column restriction as its right adjoint mate. [Riehl–Verity E.2.2(ii), Lean PR #109](https://github.com/higher-category-formalization/lean-formalizations/pull/109)

**Vertical naturality of coherent realization**

- **Lean 4** — `coherentNerveRealizationExternalStandardSimplexFunctorsIso`
- **Model** — Simplicial sets and simplicial spaces
- **Hypotheses and notes** — The formula `lan(B □ Δ[n]) ≅ B × I[n]` is natural in the vertical ordinal as well as the horizontal simplicial set. Its components are the existing external-product realization comparisons. [Riehl–Verity E.2.2(ii), Lean PR #117](https://github.com/higher-category-formalization/lean-formalizations/pull/117)

**Coherent realization projection formula and cotensors**

- **Lean 4** — `coherentNerveRealizationProjectionIso` and `coherentNerveCotensorIso`
- **Model** — Simplicial sets and simplicial spaces
- **Hypotheses and notes** — For each simplicial weight, coherent realization commutes with product by its vertical discretization on arbitrary inputs. By comparing right adjoints, the coherent nerve commutes with the corresponding cotensor, naturally in the target. [Riehl–Verity E.2.2(ii), Lean PR #119](https://github.com/higher-category-formalization/lean-formalizations/pull/119)

**Weight naturality of the coherent realization projection**

- **Rzk / input** — Arbitrary simplicial weight map and simplicial space
- **Lean 4** — `coherentNerveRealizationProjectionIso_natural_weight`
- **Model** — Simplicial sets and simplicial spaces
- **Hypotheses and notes** — The existing projection comparison commutes with changes of the horizontal weight, providing compatibility between test degrees for enriched mapping comparisons. [Riehl–Verity E.2.2(ii), Lean PR #260](https://github.com/higher-category-formalization/lean-formalizations/pull/260)

**Canonical projections of coherent realization**

- **Rzk / input** — Arbitrary horizontal weight and simplicial space
- **Lean 4** — `coherentNerveRealizationProjectionIso_hom_app_fst`, `coherentNerveRealizationProjectionIso_hom_app_snd`
- **Model** — Simplicial spaces and simplicial sets
- **Hypotheses and notes** — The original comparison has the two realized Cartesian projections, using vertically discrete recovery on the first. [Riehl–Verity A.4.6–7 and E.2.2(ii), Lean PR #280](https://github.com/higher-category-formalization/lean-formalizations/pull/280)

</details>

<details>
<summary>Enrichment of the realization–nerve adjunction</summary>

**Evaluation of the coherent nerve cotensor comparison**

- **Rzk / input** — Arbitrary simplicial weight and target
- **Lean 4** — `coherentNerveCotensorEvaluation`, `coherentNerveCotensorIso_inv_app_uncurry`
- **Model** — Simplicial spaces and simplicial sets
- **Hypotheses and notes** — Uncurrying the inverse of the original cotensor comparison gives canonical evaluation via the Cartesian product comparison of coherent nerve. [Riehl–Verity A.4.6–7 and E.2.2(ii), Lean PR #286](https://github.com/higher-category-formalization/lean-formalizations/pull/286)

**Exponential comparison and cotensor weight restriction**

- **Rzk / input** — Arbitrary simplicial weight map and target
- **Lean 4** — `coherentNerveCotensorIso_inv_app_eq_expComparison`, `coherentNerveCotensorIso_inv_app_natural_weight`
- **Model** — Simplicial spaces and simplicial sets
- **Hypotheses and notes** — The inverse cotensor comparison factors through the standard exponential comparison and commutes with internal-hom restriction of the weight. [Riehl–Verity A.4.6(ii) and E.2.2(ii), Lean PR #292](https://github.com/higher-category-formalization/lean-formalizations/pull/292)

**Coherent nerve action on simplicial mapping spaces**

- **Rzk / input** — Arbitrary simplicial sets and parameter
- **Lean 4** — `coherentNerveSimplicialHomMap`, `coherentNerveSimplicialHomMap_parameter`, `coherentNerveSimplicialHomMap_comp`, `coherentNerveSimplicialHomMap_curry'`
- **Model** — Simplicial spaces and simplicial sets
- **Hypotheses and notes** — The action applies the nerve to parameterized maps, preserves actual internal-hom composition and identities, and recovers the ordinary action on vertices. [Riehl–Verity A.4.6(ii) and E.2.2(ii), Lean PR #296](https://github.com/higher-category-formalization/lean-formalizations/pull/296)

**Natural section of the coherent realization–nerve counit**

- **Rzk / input** — Arbitrary simplicial set
- **Lean 4** — `coherentNerveCounitSection`, `coherentNerveCounitSection_comp_counit`
- **Model** — Simplicial sets
- **Hypotheses and notes** — The actual counit retracts the natural map obtained by inverse vertically discrete recovery and realization of its adjunct. [Riehl–Verity E.2.2(ii), Lean PR #302](https://github.com/higher-category-formalization/lean-formalizations/pull/302)

**Action of the coherent nerve mapping-space comparison on a family**

- **Rzk / input** — Arbitrary simplicial space, simplicial parameter and target
- **Lean 4** — `coherentNerveMappingSpaceIso_hom_app_uncurry`
- **Model** — Simplicial spaces and simplicial sets
- **Hypotheses and notes** — Uncurrying the original comparison applies the inverse realization tensor comparison, realizes the adjoint family, and composes with the actual counit. [Riehl–Verity A.4.6 and E.2.2(ii), Lean PR #306](https://github.com/higher-category-formalization/lean-formalizations/pull/306)

**Retraction of the coherent nerve hom action**

- **Rzk / input** — Arbitrary source and target simplicial sets
- **Lean 4** — `coherentNerveSimplicialHomMap_comp_mappingSpaceIso`, `coherentNerveSimplicialHomRetraction`, `coherentNerveSimplicialHomMap_comp_retraction`
- **Model** — Simplicial spaces and simplicial sets
- **Hypotheses and notes** — Under the original mapping-space isomorphism the hom action is restriction along the actual counit. Restricting along its natural section recovers the input hom object. [Riehl–Verity A.4.6 and E.2.2(ii), Lean PR #311](https://github.com/higher-category-formalization/lean-formalizations/pull/311)

**Coherent realization action on simplicial mapping spaces**

- **Rzk / input** — Arbitrary simplicial spaces and simplicial parameter
- **Lean 4** — `coherentRealizationSimplicialHomMap`, `coherentRealizationSimplicialHomMap_parameter`
- **Model** — Simplicial spaces and simplicial sets
- **Hypotheses and notes** — The actual unit and mapping-space isomorphism induce the action. Its uncurried image realizes the family through the inverse realization tensor comparison. [Riehl–Verity A.4.6 and E.2.2(ii), Lean PR #319](https://github.com/higher-category-formalization/lean-formalizations/pull/319)

**Composition and ordinary maps for the coherent realization action**

- **Rzk / input** — Arbitrary simplicial spaces and simplicial parameter
- **Lean 4** — `coherentRealizationSimplicialHomMap_comp`, `coherentRealizationSimplicialHomMap_curry'`
- **Model** — Simplicial spaces and simplicial sets
- **Hypotheses and notes** — The realization action preserves composition with one common parameter and agrees with ordinary realization on vertices, including internal-hom identities. [Riehl–Verity A.4.6(i) and E.2.2(ii), Lean PR #326](https://github.com/higher-category-formalization/lean-formalizations/pull/326)

**Simplicial transposes of the realization–nerve adjunction**

- **Rzk / input** — Arbitrary simplicial-space source and simplicial-set target
- **Lean 4** — `coherentRealizationSimplicialHomMap_comp_counit`, `coherentNerveMappingSpaceIso_inv_app_eq_unit`
- **Model** — Simplicial spaces and simplicial sets
- **Hypotheses and notes** — The original mapping-space comparison and its inverse are the canonical left and right hom actions followed by the actual counit and unit operations. [Riehl–Verity A.4.6, (A.4.7) and E.2.2(ii), Lean PR #322](https://github.com/higher-category-formalization/lean-formalizations/pull/322)

**Enriched naturality of the realization–nerve mapping comparison**

- **Rzk / input** — Arbitrary simplicial-space sources and simplicial-set targets with a common simplicial parameter
- **Lean 4** — `coherentNerveMappingSpaceIso_enriched_natural_source`, `coherentNerveMappingSpaceIso_inv_enriched_natural_target`
- **Model** — Simplicial spaces and simplicial sets
- **Hypotheses and notes** — The forward comparison commutes with parameterized precomposition via realization, and its inverse commutes with parameterized postcomposition via the nerve. [Riehl–Verity A.4.6–7 and E.2.2(ii), Lean PR #332](https://github.com/higher-category-formalization/lean-formalizations/pull/332)

**Simplicially enriched realization and nerve**

- **Rzk / input** — Arbitrary simplicial spaces and simplicial sets in the common universe
- **Lean 4** — `coherentRealizationEnrichedFunctor`, `coherentNerveEnrichedFunctor`
- **Model** — Cartesian closed simplicial-set enrichment and zero rows of simplicial-space internal homs
- **Hypotheses and notes** — The Mathlib enriched functors use the canonical hom actions and recover the ordinary maps on vertices. [Riehl–Verity A.4.6 and E.2.2(ii), Lean PR #335](https://github.com/higher-category-formalization/lean-formalizations/pull/335)

**Mapping space comparison for arbitrary sources**

- **Rzk / input** — Simplicial-space source and simplicial-set target
- **Lean 4** — `coherentNerveMappingSpaceIso`
- **Model** — Simplicial sets and simplicial spaces
- **Hypotheses and notes** — The zero row of the internal hom into the coherent nerve is the internal hom out of the realization, naturally in the target. [Riehl–Verity A.4.1 and E.2.2(ii), Lean PR #263](https://github.com/higher-category-formalization/lean-formalizations/pull/263)

**Source naturality of the coherent nerve mapping space comparison**

- **Rzk / input** — Arbitrary map of simplicial-space sources and simplicial-set target
- **Lean 4** — `coherentNerveMappingSpaceIso_natural_source`
- **Model** — Simplicial sets and simplicial spaces
- **Hypotheses and notes** — The existing mapping space comparison commutes with precomposition, giving naturality in both variables. [Riehl–Verity A.4.1 and E.2.2(ii), Lean PR #267](https://github.com/higher-category-formalization/lean-formalizations/pull/267)

</details>

<details>
<summary>Ordinal groupoids and Reedy fibrations</summary>

**Ordinal-groupoid horn inclusions**

- **Lean 4** — `ordinalGroupoidHorn_eq_iSup_faces` and `categoricalAnodyneExtensions_ordinalGroupoidHorn`
- **Model** — Ordinal-groupoid nerve weights
- **Hypotheses and notes** — The horn is the union of the coface images other than the chosen face. It and the full weight contract coherently to the chosen vertex, so the inclusion is categorical anodyne in positive dimension. [Riehl–Verity E.2.2(ii), Lean PR #120](https://github.com/higher-category-formalization/lean-formalizations/pull/120)

**Vertical ordinal-groupoid adjunction**

- **Lean 4** — `ordinalGroupoidAdjunction`, `ordinalGroupoidRealizationStdSimplexIso`, and `coherentNerve_eq_ordinalGroupoidSingular`
- **Model** — Simplicial sets and simplicial spaces
- **Hypotheses and notes** — The vertical realization extends the ordinal-groupoid weights along simplicial Yoneda. Its right adjoint takes maps from those weights. Applying that right adjoint to the horizontal exponentials recovers the coherent nerve. [Riehl–Verity E.2.2(ii), Lean PR #125](https://github.com/higher-category-formalization/lean-formalizations/pull/125)

**Realization of simplex faces over the ordinal-groupoid weights**

- **Lean 4** — `ordinalGroupoidRealizationFaceIso` and its inclusion identities
- **Model** — Simplicial sets
- **Hypotheses and notes** — Vertical realization sends a simplex face to the subcomplex of the groupoid weight on the same vertex set. The comparison respects inclusion into the full weight and all inclusions of faces, including the empty face. [Riehl–Verity E.2.2(ii), Lean PR #130](https://github.com/higher-category-formalization/lean-formalizations/pull/130)

**Vertical realization of ordinary horns and Kan lifting**

- **Lean 4** — `ordinalGroupoidRealizationHornIso`, `ordinalGroupoidRealization_horn_categoricalAnodyne`, and `ordinalGroupoidSingular_fibration`
- **Model** — Simplicial sets
- **Hypotheses and notes** — The realization of an ordinary horn inclusion is the ordinal-groupoid horn inclusion, by gluing the cofaces and their intersections. This inclusion is categorical anodyne. The vertical singular functor therefore sends categorical fibrations to Kan fibrations. [Riehl–Verity E.2.2(ii), Lean PR #132](https://github.com/higher-category-formalization/lean-formalizations/pull/132)

**Reedy matching maps of the coherent nerve**

- **Rzk / input** — Categorical-fibration boundary restrictions for the sufficient implication
- **Lean 4** — `coherentNerveWeightedLimitIso`, `coherentNerveMatchingArrowIso`, and `coherentNerve_isReedyFibrant_iff`
- **Model** — Simplicial sets and simplicial spaces
- **Hypotheses and notes** — Weighted limits are singularizations of simplicial exponentials. The matching maps are the singularizations of the actual boundary restrictions. Their Kan lifting conditions are equivalent to Reedy fibrancy. [Riehl–Verity E.2.1(i) and E.2.2(ii), Lean PR #135](https://github.com/higher-category-formalization/lean-formalizations/pull/135)

**Naturality of coherent nerve weighted limits**

- **Rzk / input** — Simplicial target map, arbitrary horizontal weight
- **Lean 4** — `coherentNerveWeightedLimitIso_natural_target`
- **Model** — Simplicial sets
- **Hypotheses and notes** — Weighted postcomposition agrees with singularization of the actual internal-hom map, giving the target-side square for relative matching comparisons. [Riehl–Verity E.2.1 and E.2.2, Lean PR #246](https://github.com/higher-category-formalization/lean-formalizations/pull/246)

**Relative Reedy matching maps of the coherent nerve**

- **Rzk / input** — Arbitrary simplicial map
- **Lean 4** — `coherentNerveRelativeMatchingArrowIso`
- **Model** — Simplicial sets and simplicial spaces
- **Hypotheses and notes** — The relative matching arrow is the singularization of the boundary Leibniz cotensor. The comparison identifies both pullback legs. [Riehl–Verity C.4.15 and E.2.2(ii), Lean PR #251](https://github.com/higher-category-formalization/lean-formalizations/pull/251)

**Reedy fibrations of coherent nerves**

- **Rzk / input** — Coherent isofibration with quasicategory target
- **Lean 4** — `coherentNerve_isReedyFibration_of_quasicategoryIsofibrations`
- **Model** — Simplicial sets and simplicial spaces
- **Hypotheses and notes** — The coherent nerve sends the map to a Reedy fibration, with Kan lifting on every actual relative matching map. [Riehl–Verity C.5.5, D.5.2 and E.2.2(ii), Lean PR #255](https://github.com/higher-category-formalization/lean-formalizations/pull/255)

**Trivial Reedy fibrations of coherent nerves**

- **Rzk / input** — Simplicial map with right lifting against all monomorphisms
- **Lean 4** — `coherentNerve_isReedyTrivialFibration_of_rlp_monomorphisms`
- **Model** — Simplicial sets and simplicial spaces
- **Hypotheses and notes** — Every actual relative matching map of the coherent nerve has right lifting against all simplicial monomorphisms. [Riehl–Verity C.5.5 and E.2.2(ii), Lean PR #270](https://github.com/higher-category-formalization/lean-formalizations/pull/270)

**Trivial simplicial fibrations of zero rows**

- **Rzk / input** — Trivial Reedy fibration of simplicial spaces
- **Lean 4** — `rowZero_rlp_monomorphisms_of_isReedyTrivialFibration`
- **Model** — Simplicial sets and simplicial spaces
- **Hypotheses and notes** — Lifting a vertical vertex of the relative matching pullback produces the horizontal boundary filler in the zero row. [Riehl–Verity C.4.15, C.5.5 and E.2.2(i), Lean PR #273](https://github.com/higher-category-formalization/lean-formalizations/pull/273)

**Detection of trivial Reedy fibrations by coherent nerve**

- **Rzk / input** — Arbitrary simplicial map
- **Lean 4** — `coherentNerve_isReedyTrivialFibration_iff_rlp_monomorphisms`
- **Model** — Simplicial sets and simplicial spaces
- **Hypotheses and notes** — The nerve map is a trivial Reedy fibration precisely when the original map lifts against all simplicial monomorphisms, using the actual natural zero-row recovery in the reflection direction. [Riehl–Verity C.5.5 and E.2.2(ii), Lean PR #314](https://github.com/higher-category-formalization/lean-formalizations/pull/314)

</details>

<details>
<summary>Segal lifting, outer horns and the equivalence core</summary>

**Vertical realization of standard boundaries and trivial fibrations**

- **Lean 4** — `ordinalGroupoidRealizationBoundaryIso`, `ordinalGroupoidRealization_boundary_mono`, and `ordinalGroupoidSingular_rlp_monomorphisms`
- **Model** — Simplicial sets
- **Hypotheses and notes** — Realization identifies the ordinary boundary inclusion with the union of the ordinal-groupoid coface inclusions, including the empty degree-zero case. The resulting monomorphisms give preservation of simplicial trivial fibrations by the vertical singular functor. [Riehl–Verity E.2.1(ii) and E.2.2(ii), Lean PR #138](https://github.com/higher-category-formalization/lean-formalizations/pull/138)

**Inner-horn Segal lifting for the coherent nerve**

- **Rzk / input** — Quasicategory target
- **Lean 4** — `coherentNerve_horizontalHornRestriction_rlp_monomorphisms` and `coherentNerve_isSegalSpace_iff_isReedyFibrant`
- **Model** — Simplicial sets and simplicial spaces
- **Hypotheses and notes** — Every horizontal inner-horn restriction in the coherent nerve lifts against vertical monomorphisms. The Segal-space condition for this nerve is equivalent to its Reedy fibrancy. [Riehl–Verity E.2.1(ii) and E.2.2(ii), Lean PR #142](https://github.com/higher-category-formalization/lean-formalizations/pull/142)

**Ordinal-groupoid horn pushout-products**

- **Rzk / input** — Horizontal simplicial monomorphism
- **Lean 4** — `categoricalAnodyneExtensions_pushoutProduct_of_coherentContraction` and `categoricalAnodyneExtensions_ordinalGroupoidHorn_pushoutProduct`
- **Model** — Simplicial sets
- **Hypotheses and notes** — The pushout-product with any positive-dimensional ordinal-groupoid horn inclusion is categorical anodyne. A coherent contraction of the weight that preserves the horn gives the contraction on the actual pushout union. [Riehl–Verity E.2.1(i) and E.2.2(ii), Lean PR #145](https://github.com/higher-category-formalization/lean-formalizations/pull/145)

**Reedy, Segal, and completeness conditions for the coherent nerve**

- **Rzk / input** — Categorical fibration of the terminal projection `terminal.from A`
- **Lean 4** — `coherentNerve_isReedyFibrant_of_categoricalFibrant`, `coherentNerve_isSegalSpace_of_categoricalFibrant`, and `coherentNerve_coherentSourceRestriction_rlp_monomorphisms`
- **Model** — Simplicial sets and simplicial spaces
- **Hypotheses and notes** — The coherent nerve of such a target is Reedy fibrant and Segal, and restriction along the walking isomorphism source lifts against every simplicial monomorphism. The general quasicategory case remains part of BR-5b. [Riehl–Verity E.2.1(i)–(iii) and E.2.2(ii), Lean PR #147](https://github.com/higher-category-formalization/lean-formalizations/pull/147)

**Equivalence core and vertical singularization**

- **Lean 4** — `equivalenceCoreFunctor`, `ordinalGroupoidNerve_range_le_equivalenceCore`, and `equivalenceCoreSingularIso`
- **Model** — Simplicial sets
- **Hypotheses and notes** — The core contains the simplices with inverse triangles for every edge. Every map from an ordinal-groupoid nerve factors uniquely through its inclusion, which gives a natural isomorphism after vertical singularization. [Riehl–Verity E.2.2(ii), Lean PR #150](https://github.com/higher-category-formalization/lean-formalizations/pull/150)

**Inner horn lifting and inverse edges in the equivalence core**

- **Rzk / input** — Quasicategory
- **Lean 4** — `mem_equivalenceCore_of_horn`, `quasicategory_equivalenceCore`, and `edge_invStruct_equivalenceCore`
- **Model** — Simplicial sets
- **Hypotheses and notes** — Any given simplex of dimension at least two lies in the core if its horn does. Inner horn lifting therefore makes the core a quasicategory, and each of its edges has both inverse triangles within the core. [Riehl–Verity Definition 1.1.13 and D.4.14, Lean PR #153](https://github.com/higher-category-formalization/lean-formalizations/pull/153)

**Ordinary Kan fibrations under ordinal-groupoid singularization**

- **Rzk / input** — Ordinary Kan fibration for the input map
- **Lean 4** — `anodyneExtensions_ordinalGroupoidHorn`, `ordinalGroupoidRealization_horn_anodyne`, and `ordinalGroupoidSingular_fibration_of_fibration`
- **Model** — Simplicial sets
- **Hypotheses and notes** — The realized horn is an arrow retract of a pushout-product with the initial endpoint of the standard interval. Its ordinary Kan lifting property transfers across the vertical adjunction. [Riehl–Verity E.2.2(ii), Lean PR #156](https://github.com/higher-category-formalization/lean-formalizations/pull/156)

**Inverse edges and right fibrations**

- **Rzk / input** — Right fibration, with a quasicategory source for reflection
- **Lean 4** — `rightFibrations_lift_invEdge`, `rightFibrations_reflect_edgeInvStruct`, and `rightFibrations_hasLift_hornOneZero_of_edgeInvStruct`
- **Model** — Simplicial sets
- **Hypotheses and notes** — A base edge with both inverse triangles lifts from a prescribed source, giving the source outer one-horn lift. When the source is a quasicategory, an edge with invertible image has both inverse triangles in the source. [Riehl–Verity Definition 1.1.13, Lean PR #162](https://github.com/higher-category-formalization/lean-formalizations/pull/162)

**Standard-boundary restriction of overcategories**

- **Rzk / input** — Quasicategory target
- **Lean 4** — `rightFibrations_leftJoinExtensionsRestrict_boundary`
- **Model** — Simplicial sets
- **Hypotheses and notes** — Restricting from a simplex diagram to its boundary gives a right fibration in every dimension. Join reversal transports both pushout legs, including for the empty boundary in degree zero. [HTT Proposition 1.2.4.3 and Lemma 2.1.2.3, Lean PR #164](https://github.com/higher-category-formalization/lean-formalizations/pull/164)

**First outer horn filling**

- **Rzk / input** — Quasicategory target, dimension at least two, initial edge with both inverse triangles
- **Lean 4** — `exists_firstOuterHornExtension_of_invStruct`
- **Model** — Simplicial sets
- **Hypotheses and notes** — The actual edge from vertex zero to vertex one is invertible, and the filler restricts to the given map on the whole horn. [Riehl–Verity Proposition D.4.6, Lean PR #170](https://github.com/higher-category-formalization/lean-formalizations/pull/170)

**Last outer horn filling**

- **Rzk / input** — Quasicategory target, dimension at least two, final edge with both inverse triangles
- **Lean 4** — `exists_lastOuterHornExtension_of_invStruct`
- **Model** — Simplicial sets
- **Hypotheses and notes** — Ordinal reversal exchanges the two inverse triangles and sends the final edge to the first edge. Applying the first outer filler gives a simplex extending the entire last horn. [Riehl–Verity Proposition D.4.6, Lean PR #173](https://github.com/higher-category-formalization/lean-formalizations/pull/173)

**Kan fibrancy of the equivalence core**

- **Rzk / input** — Quasicategory target
- **Lean 4** — `kanComplex_equivalenceCore`
- **Model** — Simplicial sets
- **Hypotheses and notes** — Inverse triangles in the actual core give both outer fillers. Degenerate edges handle dimension one and the core's quasicategory property handles the inner horns. [Riehl–Verity Corollaries 1.1.15–1.1.16, Lean PR #179](https://github.com/higher-category-formalization/lean-formalizations/pull/179)

</details>

<details>
<summary>Completeness and relative lifting for the coherent nerve</summary>

**Standard simplex in the ordinal-groupoid weight**

- **Rzk / input** — Every dimension
- **Lean 4** — `anodyneExtensions_simplexToOrdinalGroupoid`
- **Model** — Simplicial sets
- **Hypotheses and notes** — The natural inclusion retains each vertex and is ordinary anodyne by compatible contractions along the standard interval. In degree one it supplies the Kan extension used in Riehl–Verity Corollary 1.1.16. [Lean PR #183](https://github.com/higher-category-formalization/lean-formalizations/pull/183)

**Extension to a coherent isomorphism**

- **Rzk / input** — Quasicategory target
- **Lean 4** — `nonempty_invStruct_iff_exists_coherentIso_extension`
- **Model** — Simplicial sets
- **Hypotheses and notes** — A prescribed edge has a common inverse and both inverse triangles exactly when it extends over the walking coherent isomorphism. The degree-one ordinal-groupoid comparison identifies its actual forward edge. [Riehl–Verity Corollaries 1.1.16 and D.4.16, Lean PR #189](https://github.com/higher-category-formalization/lean-formalizations/pull/189)

**Universal property of the equivalence core**

- **Rzk / input** — Kan source for factorization, quasicategory target for maximality
- **Lean 4** — `equivalenceCoreLiftEquiv` and `isGreatest_kanSubcomplex_equivalenceCore`
- **Model** — Simplicial sets
- **Hypotheses and notes** — Every map from a Kan complex factors uniquely through the core inclusion. The equivalence core is the greatest Kan subcomplex of a quasicategory. [Riehl–Verity Corollaries 1.1.15–1.1.16, Lean PR #194](https://github.com/higher-category-formalization/lean-formalizations/pull/194)

**Vertical Kan levels of the coherent nerve**

- **Rzk / input** — Quasicategory target, arbitrary simplicial weight
- **Lean 4** — `coherentNerve_weightedLimit_kanComplex` and `coherentNerve_level_kanComplex`
- **Model** — Simplicial sets
- **Hypotheses and notes** — Ordinary singular lifting and the Kan equivalence core make all horizontal weighted limits and levels vertically Kan. [Riehl–Verity E.2.2(ii), Lean PR #197](https://github.com/higher-category-formalization/lean-formalizations/pull/197)

**Reedy and Segal coherent nerves**

- **Rzk / input** — Quasicategory target
- **Lean 4** — `coherentNerve_isReedyFibrant_of_quasicategory` and `coherentNerve_isSegalSpace_of_quasicategory`
- **Model** — Simplicial sets
- **Hypotheses and notes** — Singularized boundary cotensors give Kan lifting for the actual matching maps. The inner-horn comparison then gives the Segal condition. [Riehl–Verity E.2.1 and E.2.2, Lean PR #238](https://github.com/higher-category-formalization/lean-formalizations/pull/238)

**Rezk completeness of coherent nerves**

- **Rzk / input** — Quasicategory target
- **Lean 4** — `coherentNerve_completeSegal_conditions_of_quasicategory`
- **Model** — Simplicial sets
- **Hypotheses and notes** — The coherent-source restriction is a vertical trivial fibration. This combines with the Reedy and Segal results to give the complete Segal-space conditions. [Riehl–Verity E.2.1 and E.2.2, Lean PR #240](https://github.com/higher-category-formalization/lean-formalizations/pull/240)

**Right lifting for relative overcategories**

- **Rzk / input** — Diagram monomorphism and ambient inner fibration
- **Lean 4** — `rightFibrations_leftJoinExtensionsRelativeComparison`
- **Model** — Simplicial sets
- **Hypotheses and notes** — The joined pushout with a right horn is inner anodyne. Transposing its lift gives a right fibration of the relative overcategory pullback. [HTT Lemma 2.1.2.3, Lean PR #200](https://github.com/higher-category-formalization/lean-formalizations/pull/200)

**Relative first outer horn filling**

- **Rzk / input** — Inner fibration with quasicategory base, dimension at least two, initial edge with both inverse triangles
- **Lean 4** — `hasLift_firstOuterHorn_of_invStruct`
- **Model** — Simplicial sets
- **Hypotheses and notes** — An actual outer horn extends over the prescribed base simplex. The right fibration on relative overcategories gives both lift equations. [Riehl–Verity D.4.6, Lean PR #207](https://github.com/higher-category-formalization/lean-formalizations/pull/207)

**Relative first outer horn prisms**

- **Rzk / input** — Inner fibration with quasicategory base, positive-dimensional boundary, invertible corner edge
- **Lean 4** — `hasLift_firstOuterHornPrism_of_invStruct`
- **Model** — Simplicial sets
- **Hypotheses and notes** — A regular prism pairing extends the specified union over the given base map. First outer attachments inherit inverse data on the original corner. [Riehl–Verity D.5.2, Lean PR #228](https://github.com/higher-category-formalization/lean-formalizations/pull/228)

**Coherent-source left lifting**

- **Rzk / input** — Left fibration
- **Lean 4** — `leftAnodyneExtensions_coherentSource`
- **Model** — Simplicial sets
- **Hypotheses and notes** — The coherent source inclusion is ordinary anodyne with Kan codomain. Pulling back to that codomain turns the left fibration into a Kan fibration. [Riehl–Verity D.5.2, Lean PR #232](https://github.com/higher-category-formalization/lean-formalizations/pull/232)

**Relative last outer horn filling**

- **Rzk / input** — Inner fibration with quasicategory base, dimension at least two, final edge with both inverse triangles
- **Lean 4** — `hasLift_lastOuterHorn_of_invStruct`
- **Model** — Simplicial sets
- **Hypotheses and notes** — Ordinal reversal transports the relative first horn lift and preserves both lift equations. [Riehl–Verity D.4.6, Lean PR #211](https://github.com/higher-category-formalization/lean-formalizations/pull/211)

**Equivalence-core Kan fibration**

- **Rzk / input** — Isofibration with quasicategory base
- **Lean 4** — `fibration_equivalenceCoreMap_of_quasicategoryIsofibrations`
- **Model** — Simplicial sets
- **Hypotheses and notes** — Relative horn lifting restricts to the cores. Coherent isomorphism lifting handles both one-horn indices. [Riehl–Verity 1.1.18 and D.5.1, Lean PR #214](https://github.com/higher-category-formalization/lean-formalizations/pull/214)

**Singularization of isofibrations**

- **Rzk / input** — Isofibration with quasicategory base
- **Lean 4** — `ordinalGroupoidSingular_fibration_of_quasicategoryIsofibrations`
- **Model** — Simplicial sets
- **Hypotheses and notes** — The natural core comparison carries the Kan lifting property to the vertical singular map. [Riehl–Verity E.2.1–E.2.2, Lean PR #217](https://github.com/higher-category-formalization/lean-formalizations/pull/217)

</details>

<details>
<summary>Model structures and the homotopy 2-category</summary>

**Joyal–Tierney model structures**

- **Lean 4** — Compare the cosmological biequivalences above ([#881](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/881))
- **Model** — [Theorems 4.11–4.12](https://arxiv.org/pdf/math/0607820#page=25)
- **Hypotheses and notes** — **Unverified** as Quillen equivalences of model categories. The verified Riehl–Verity E.2.2 result concerns the two ∞-cosmoi. It supplies no interpretation of Rzk judgments.

**Homotopy 2-category**

- **Lean 4** — `HomotopyTwoCategory` and `HomotopyTwoCategory.exists_edge`
- **Model** — Simplicially enriched ordinary categories
- **Hypotheses and notes** — The strict bicategory keeps the original objects and 1-cells and applies the homotopy category functor to each simplicial hom. A quasicategorical hom has a representative edge for each 2-cell with the given endpoints. [Riehl–Verity §1.4, Lean PR #17](https://github.com/higher-category-formalization/lean-formalizations/pull/17)

**Homotopy categories of small products**

- **Rzk / input** — A small family of quasicategories and any limiting fan in simplicial sets.
- **Lean 4** — `HomotopyCategoryProducts.projectionFunctor_obj_bijective`, `HomotopyCategoryProducts.projectionFunctor_map_bijective`
- **Model** — Riehl–Verity 1.4.5(i), first step
- **Hypotheses and notes** — The projections determine each object and each arrow of the homotopy category uniquely. Every compatible choice of components occurs, including for empty and infinite products. [Lean PR #579](https://github.com/higher-category-formalization/lean-formalizations/pull/579)

**Products in the homotopy 2-category**

- **Rzk / input** — Any ∞-cosmos, a small limiting fan and a parameter object X.
- **Lean 4** — `HomotopyTwoCategory.productProjectionFunctor_obj_bijective`, `HomotopyTwoCategory.productProjectionFunctor_map_bijective`, `HomotopyTwoCategory.terminalTwoCellUnique`
- **Model** — Riehl–Verity 1.4.5(i)
- **Hypotheses and notes** — Composing with the projections recovers a unique 1-cell for each family. Right whiskering recovers a unique 2-cell for each family between the projected endpoints. The empty product is 2-terminal. [Lean PR #580](https://github.com/higher-category-formalization/lean-formalizations/pull/580)

**Simplicial action of binary products**

- **Rzk / input** — Any ∞-cosmos, with conical binary products obtained from its small products.
- **Lean 4** — `SimplicialBinaryProduct.mapHom`, `SimplicialBinaryProduct.mapHom_comp_app`, `SimplicialBinaryProduct.vertex_mapHom`
- **Model** — Riehl–Verity 1.2.23, prerequisite
- **Hypotheses and notes** — Both projections determine the action in every simplicial degree. It preserves identities and simultaneous composition, recovers the ordinary product map and gives an enriched functor in each variable. [Lean PR #582](https://github.com/higher-category-formalization/lean-formalizations/pull/582)

**Transposition for an internal exponential**

- **Rzk / input** — Objects B, C in an ∞-cosmos and an evaluation E × B → C inducing an isomorphism of functor spaces for every X.
- **Lean 4** — `SimplicialExponential.homIso`, `SimplicialExponential.homIsoLeft`, `SimplicialExponential.homEquiv_apply`
- **Model** — Riehl–Verity 1.2.23, prerequisite
- **Hypotheses and notes** — Maps X → E correspond to maps X × B → C and B × X → C by evaluation. The comparison is natural in the simplicial parameter X. A terminal exponent gives an example in every ∞-cosmos. [Lean PR #583](https://github.com/higher-category-formalization/lean-formalizations/pull/583)

**Joint action on internal exponentials**

- **Rzk / input** — The specified internal exponentials in an ∞-cosmos.
- **Lean 4** — `SimplicialExponential.actionHom`, `SimplicialExponential.actionHom_naturality_app`, `SimplicialExponential.actionHom_comp_app`
- **Model** — Riehl–Verity 1.2.23, prerequisite
- **Hypotheses and notes** — Transposing evaluation gives a simplicial action, contravariant in the exponent and covariant in the target. It preserves identities and composition and recovers ordinary precomposition and postcomposition. [Lean PR #585](https://github.com/higher-category-formalization/lean-formalizations/pull/585)

**Representable equivalences in the homotopy 2-category**

- **Rzk / input** — An ∞-cosmos and a map inducing a categorical equivalence on each simplicial representable.
- **Lean 4** — `HomotopyTwoCategory.equivalenceOfRepresentableEquivalence`, `HomotopyTwoCategory.equivalenceOfRepresentableEquivalence_hom`
- **Model** — Riehl–Verity 1.4.7(i) ⇒ (ii)
- **Hypotheses and notes** — The homotopy categories of the native representables give an actual inverse and invertible unit and counit. The resulting adjoint equivalence retains the original 1-cell. [Lean PR #508](https://github.com/higher-category-formalization/lean-formalizations/pull/508)

**Cosmological biequivalences on homotopy 2-categories**

- **Rzk / input** — A cosmological biequivalence between two ∞-cosmoi.
- **Lean 4** — `CosmologicalFunctor.homotopyTwoFunctor`, `CosmologicalFunctor.IsBiequivalence.toHomotopyTwoCategory`
- **Model** — Riehl–Verity 10.3.1
- **Hypotheses and notes** — The induced strict 2-functor uses the given ordinary action and the homotopy category of each actual simplicial hom map. It is locally an equivalence of categories and essentially surjective up to adjoint equivalence. Both native CSS–quasicategory functors instantiate the result. [Lean PR #513](https://github.com/higher-category-formalization/lean-formalizations/pull/513)

</details>

<details>
<summary>Transport of adjunctions and comparison of slices</summary>

**Transport of adjunctions between given 1-cells**

- **Rzk / input** — A cosmological biequivalence and a fixed pair of opposite 1-cells in its source.
- **Lean 4** — `CosmologicalFunctor.IsBiequivalence.adjunctionEquiv`, `mapAdjunction_reflectAdjunction`
- **Model** — Riehl–Verity 10.3.6(iii), preservation and fixed-pair reflection
- **Hypotheses and notes** — Local full faithfulness lifts the target unit and counit and reflects both triangle identities. The lift and the induced strict 2-functor give inverse maps on adjunction data. This applies to zero row and coherent nerve. [Lean PR #516](https://github.com/higher-category-formalization/lean-formalizations/pull/516)

**Creation of left and right adjoints**

- **Rzk / input** — A cosmological biequivalence, a fixed source 1-cell, and a specified target adjunction involving its image.
- **Lean 4** — `CosmologicalFunctor.IsBiequivalence.createRightAdjoint`, `CosmologicalFunctor.IsBiequivalence.createLeftAdjoint`
- **Model** — Riehl–Verity 10.3.6(iii), creation of adjoints
- **Hypotheses and notes** — Local essential surjectivity supplies the second source 1-cell and its image 2-isomorphism. Transport along that isomorphism and fixed-pair reflection lift the adjunction. The two recovery theorems give the specified target adjunction back, including both cells. [Lean PR #518](https://github.com/higher-category-formalization/lean-formalizations/pull/518)

**Transport of right-inverse adjunctions**

- **Rzk / input** — A cosmological biequivalence and a fixed source 1-cell.
- **Lean 4** — `hasRightAdjointRightInverse_iff`, `hasLeftAdjointRightInverse_iff`, `createRightAdjointRightInverse`, `createLeftAdjointRightInverse`
- **Model** — Riehl–Verity 10.3.6(iii) and B.4.1
- **Hypotheses and notes** — The actual local equivalences preserve and reflect invertibility of the counit of a right adjoint, and of the unit of a left adjoint. The creation results retain the specified comparison isomorphism and adjunction data, including for zero row and coherent nerve. [Lean PR #521](https://github.com/higher-category-formalization/lean-formalizations/pull/521)

**Exact lifting of invertible 2-cells**

- **Rzk / input** — An isofibration in an ∞-cosmos and an invertible 2-cell whose source has a specified lift.
- **Lean 4** — `quasicategoryIsofibrations.exists_liftIso`, `HomotopyTwoCategory.exists_liftIso_of_isofibration`
- **Model** — Riehl–Verity B.4.4
- **Hypotheses and notes** — Realize the specified arrow by the coherent interval, lift along its source inclusion, and use native representable postcomposition. The lifted 2-isomorphism right-whiskers to the original after the equality identifying its target. [Lean PR #523](https://github.com/higher-category-formalization/lean-formalizations/pull/523)

**Strict section from a right adjoint right inverse**

- **Rzk / input** — An isofibration in an ∞-cosmos with a specified right adjoint and invertible counit.
- **Lean 4** — `exists_strictRightAdjointRightInverse`, `StrictRightAdjointRightInverse.unit_whiskerRight`
- **Model** — Riehl–Verity B.4.5 and 3.6.9, strict section and projected-unit equations
- **Hypotheses and notes** — Lift the actual counit and transport the adjunction to the new section. The counit and the projection of the unit are identities after identifying their endpoints. [Lean PR #526](https://github.com/higher-category-formalization/lean-formalizations/pull/526)

**Adjunction in the strict slice over the base**

- **Rzk / input** — An isofibration in an ∞-cosmos with a specified right adjoint and invertible counit.
- **Lean 4** — `StrictSlice`, `exists_strictSliceAdjunction`
- **Model** — Riehl–Verity B.4.5
- **Hypotheses and notes** — The slice uses the actual commuting 1-cell triangles and 2-cells projecting to the identity. The strict section is right adjoint to the canonical projection in this slice. The actual forgetful 2-functor recovers the transported adjunction. [Lean PR #528](https://github.com/higher-category-formalization/lean-formalizations/pull/528)

**Exact representatives over an inner fibration**

- **Rzk / input** — A quasicategory target and a prescribed edge representing the projected arrow.
- **Lean 4** — `exists_edge_representative_of_innerFibration`
- **Model** — Riehl–Verity 3.1.5, fullness step
- **Hypotheses and notes** — An inner 2-horn lift changes the source representative while preserving its endpoints and homotopy class. The resulting edge projects exactly to the chosen edge. [Lean PR #530](https://github.com/higher-category-formalization/lean-formalizations/pull/530)

**Lifting compatible arrows in a simplicial pullback**

- **Rzk / input** — A pullback of quasicategories along an inner fibration. The two arrows agree in the base homotopy category after transport along the endpoint equalities.
- **Lean 4** — `exists_edge_of_homotopyCategory_hom`, `exists_hom_of_isPullback_of_innerFibration`
- **Model** — Riehl–Verity 3.1.5, fullness
- **Hypotheses and notes** — The lifted arrow between the given vertices recovers both prescribed arrows under the two projection functors. This supplies the fullness step used in 3.6.2. [Lean PR #533](https://github.com/higher-category-formalization/lean-formalizations/pull/533)

**Detecting isomorphisms in a pullback**

- **Rzk / input** — A simplicial pullback along a quasicategory isofibration with quasicategory base and opposite source.
- **Lean 4** — `edge_mem_equivalenceCore_iff_isIso_homMk`, `isIso_iff_of_isPullback_of_quasicategoryIsofibrations`
- **Model** — Riehl–Verity 3.1.5, conservativity step
- **Hypotheses and notes** — An arrow of the homotopy category is invertible exactly when both projections are. The proof uses the pullback on equivalence cores. [Lean PR #536](https://github.com/higher-category-formalization/lean-formalizations/pull/536)

**Smothering comparison for homotopy categories**

- **Rzk / input** — A pullback of quasicategories along an isofibration.
- **Lean 4** — `IsSmothering`, `HomotopyPullback.comparison_isSmothering`, `pullbackComparison_hoFunctor_isSmothering`
- **Model** — Riehl–Verity 3.1.2 and 3.1.5
- **Hypotheses and notes** — The canonical functor from the homotopy category of the pullback to the strict pullback in Cat is bijective on objects, full and conservative. The version for a supplied square applies to the strict fibers in 3.6.2. [Lean PR #538](https://github.com/higher-category-formalization/lean-formalizations/pull/538)

**Functor spaces over a fixed base**

- **Rzk / input** — Isofibrations p and q to B in an ∞-cosmos K.
- **Lean 4** — `Slice.isPullback`, `Slice.functorSpaceQuasicategory`, `Slice.comparison_isSmothering`
- **Model** — Riehl–Verity 1.2.22(i)–(ii) and 3.6.2
- **Hypotheses and notes** — The simplicial hom between p and q is the strict fiber of postcomposition by q at p. It is a quasicategory, and the comparison from its homotopy category to the pullback in Cat is bijective on objects, full and conservative. [Lean PR #541](https://github.com/higher-category-formalization/lean-formalizations/pull/541)

**Smothering slice comparison**

- **Rzk / input** — An ∞-cosmos K and a base B in K.
- **Lean 4** — `IsSmotheringTwoFunctor`, `Slice.comparisonTwoFunctor`, `Slice.comparisonTwoFunctor_isSmothering`
- **Model** — Riehl–Verity 3.6.1–2
- **Hypotheses and notes** — The comparison h(K/B) → (hK)/B is bijective on objects and 1-cells. Every 2-cell over B lifts between the specified parallel maps, and a lift is invertible whenever its image is. [Lean PR #544](https://github.com/higher-category-formalization/lean-formalizations/pull/544)

**Lifting equivalences over a base**

- **Rzk / input** — A smothering 2-functor between strict 2-categories, applied to h(K/B) → (hK)/B.
- **Lean 4** — `IsSmotheringTwoFunctor.reflectsEquivalence`, `IsSmotheringTwoFunctor.createsEquivalence`, `Slice.exists_fiberedEquivalence`
- **Model** — Riehl–Verity 3.6.3 and 3.6.4(i)
- **Hypotheses and notes** — An adjoint equivalence lifts with its specified image, even with the forward arrow fixed. For two strict triangles over B, the supplied invertible 2-cells lift on those same arrows without assuming the triangle identities. [Lean PR #547](https://github.com/higher-category-formalization/lean-formalizations/pull/547)

**Correcting an ambient inverse over B**

- **Rzk / input** — A strict triangle between isofibrations over B, with any ambient equivalence inverse in hK.
- **Lean 4** — `Slice.FiberedInverse`, `Slice.exists_fiberedInverse_of_adjunction`, `Slice.reflectsEquivalence`
- **Model** — Riehl–Verity 3.6.4(ii) and Exercise 3.6.i
- **Hypotheses and notes** — The inverse can be replaced by an isomorphic map strictly over B. With the original forward arrow, the new inverse gives an equivalence in h(K/B) whose image is the constructed equivalence in (hK)/B. [Lean PR #548](https://github.com/higher-category-formalization/lean-formalizations/pull/548)

</details>

<details>
<summary>Adjunction data, absolute liftings and limits</summary>

**Minimal adjunction data**

- **Rzk / input** — Opposing 1-cells in a bicategory.
- **Lean 4** — `MinimalAdjunction.correctedCounit`, `MinimalAdjunction.exists_adjunction_with_unit_iff`, `MinimalAdjunction.nonempty_adjunction_iff`
- **Model** — Riehl–Verity 2.1.11
- **Hypotheses and notes** — A proposed unit extends to an adjunction exactly when some candidate counit makes both triangle composites invertible. Correcting the counit preserves the unit, as needed for 3.6.7. [Lean PR #549](https://github.com/higher-category-formalization/lean-formalizations/pull/549)

**Prescribed counit**

- **Rzk / input** — Opposing 1-cells in a bicategory.
- **Lean 4** — `MinimalAdjunction.exists_adjunction_with_counit_iff`, `MinimalAdjunction.adjointEquivalenceWithCounit`
- **Model** — [Riehl–Verity 2.1.iii](https://raw.githubusercontent.com/emilyriehl/emilyriehl.github.io/6465dc10f67e79a6025fd2508d0a6a3b32c830a2/files/elements.pdf#page=61)
- **Hypotheses and notes** — A fixed counit extends to an adjunction exactly when some unit makes both triangle composites invertible. When both supplied cells are invertible, correcting only the unit gives an adjoint equivalence with the original counit. [Shared #1124](https://github.com/higher-category-formalization/lean-formalizations/pull/1124)

**Lifting adjunctions**

- **Rzk / input** — Smothering strict 2-functors, including the comparison h(K/B) → (hK)/B.
- **Lean 4** — `IsSmotheringTwoFunctor.liftAdjunctionWithUnit`, `IsSmotheringTwoFunctor.liftAdjunctionWithCounit`, `IsSmotheringTwoFunctor.createsAdjunction`, `Slice.exists_fiberedAdjunction`
- **Model** — Riehl–Verity 3.6.7, Exercise 3.6.iii
- **Hypotheses and notes** — Any target adjunction lifts. For fixed lifts of the arrows, either the unit or the counit may be prescribed. In particular, a slice adjunction lifts to a fibered adjunction on the same triangles. [Lean PR #552](https://github.com/higher-category-formalization/lean-formalizations/pull/552)

**Terminal elements over a base**

- **Rzk / input** — An isofibration p in an ∞-cosmos, in particular a Reedy fibration of complete Segal spaces or a quasicategory isofibration.
- **Lean 4** — `Slice.exists_fiberedTerminal`, `Slice.hasFiberedTerminal_iff`, `rowZero_hasFiberedTerminal_iff`, `coherentNerve_hasFiberedTerminal_iff`
- **Model** — Riehl–Verity 3.6.8–9
- **Hypotheses and notes** — A terminal element over the base exists exactly when p has a right adjoint with invertible counit. Zero row and coherent nerve preserve and reflect existence. [Lean PR #554](https://github.com/higher-category-formalization/lean-formalizations/pull/554)

**Adjunctions as absolute liftings**

- **Rzk / input** — Opposing 1-cells in a bicategory, with a specified unit or counit.
- **Lean 4** — `AbsoluteLiftingAdjunction.unit_iff_isAbsoluteLeftLift`, `AbsoluteLiftingAdjunction.counit_iff_isAbsoluteRightLift`
- **Model** — Riehl–Verity 2.3.7
- **Hypotheses and notes** — The specified cell extends to an adjunction exactly when it presents the corresponding absolute lifting of the identity. The universal property ranges over every parameter object and arrow. [Lean PR #555](https://github.com/higher-category-formalization/lean-formalizations/pull/555)

**Restriction of absolute liftings**

- **Rzk / input** — A left or right lifting diagram in a bicategory and any arrow into its parameter object.
- **Lean 4** — `AbsoluteLifting.isAbsKan_iff_bijective_leftFactor`, `AbsoluteLifting.isAbsKan_iff_bijective_rightFactor`, `AbsoluteLifting.restrictLeft`, `AbsoluteLifting.restrictRight`
- **Model** — Riehl–Verity 2.3.5–6
- **Hypotheses and notes** — Bijectivity of the factorization maps for every test object and pair of arrows characterizes absolute liftings. Both kinds remain absolute under restriction. [Lean PR #558](https://github.com/higher-category-formalization/lean-formalizations/pull/558)

**Composition and cancellation of absolute liftings**

- **Rzk / input** — Composable lifting diagrams in a bicategory. The outer diagram is absolute.
- **Lean 4** — `AbsoluteLifting.pasteRight`, `AbsoluteLifting.isAbsKan_iff_pasteRight`, `AbsoluteLifting.pasteLeft`, `AbsoluteLifting.isAbsKan_iff_pasteLeft`
- **Model** — Riehl–Verity 2.4.1 and its left dual
- **Hypotheses and notes** — The inner lifting diagram is absolute exactly when the pasted one is absolute. This is the cancellation step in preservation of limits and colimits by adjoints. [Lean PR #560](https://github.com/higher-category-formalization/lean-formalizations/pull/560)

**Cotensoring adjunctions**

- **Rzk / input** — A simplicial category with chosen cotensors by a fixed simplicial set.
- **Lean 4** — `SimplicialCotensor.adjunction`, `SimplicialCotensor.diagonal_map₂`
- **Model** — Riehl–Verity 2.1.7(iii) and the comparison used in (2.4.3)
- **Hypotheses and notes** — Cotensoring carries the given unit and counit to those of the induced adjunction. The constant diagram maps commute with the action on 1-cells and 2-cells. [Lean PR #562](https://github.com/higher-category-formalization/lean-formalizations/pull/562)

**Limits and colimits of diagram families**

- **Rzk / input** — An ∞-cosmos, simplicial set J and family d with arbitrary parameter object.
- **Lean 4** — `DiagramLimits.isLimit_of_adjunction`, `DiagramLimits.isColimit_of_adjunction`, `DiagramLimits.hasLimitsOfShape_iff`, `DiagramLimits.hasColimitsOfShape_iff`
- **Model** — Riehl–Verity 2.3.1–2, 2.3.8–9
- **Hypotheses and notes** — The right and left adjoints to the diagonal compute limits and colimits of every family. The identity family detects the corresponding adjunction. [Lean PR #564](https://github.com/higher-category-formalization/lean-formalizations/pull/564)

**Preservation of individual limits and colimits**

- **Rzk / input** — An adjunction in the homotopy 2-category of an ∞-cosmos, a simplicial set J and a specified universal cone or cocone for a family with arbitrary domain.
- **Lean 4** — `DiagramLimits.IsLimit.mapRightAdjoint`, `DiagramLimits.IsColimit.mapLeftAdjoint`
- **Model** — Riehl–Verity 2.4.2 and (2.4.3)
- **Hypotheses and notes** — The right adjoint takes the given limit cone to a limit cone. Dually, the left adjoint preserves the given colimit cocone. No completeness hypothesis is required. [Lean PR #566](https://github.com/higher-category-formalization/lean-formalizations/pull/566)

**Invariance of absolute lifting diagrams**

- **Rzk / input** — A bicategory with isomorphisms of all three sides of a lifting diagram. For diagram families, an ∞-cosmos and isomorphisms of the family and summit.
- **Lean 4** — `AbsoluteLifting.isAbsKan_transportRight_iff`, `AbsoluteLifting.isAbsKan_transportLeft_iff`, `DiagramLimits.isLimit_transport_iff`, `DiagramLimits.isColimit_transport_iff`
- **Model** — Riehl–Verity Exercise 2.3.vi and its dual
- **Hypotheses and notes** — The pasted cell is an absolute lifting precisely when the original cell is. In particular, limits and colimits are invariant under isomorphism. [Lean PR #567](https://github.com/higher-category-formalization/lean-formalizations/pull/567)

**Equivalences and limits of families**

- **Rzk / input** — An equivalence in the homotopy 2-category of an ∞-cosmos, a simplicial set J and a diagram family with arbitrary parameter object.
- **Lean 4** — `DiagramLimits.isLimit_mapCone_iff`, `DiagramLimits.isColimit_mapCocone_iff`, `DiagramLimits.createLimit`, `DiagramLimits.createColimit`
- **Model** — Riehl–Verity 2.4.4
- **Hypotheses and notes** — An equivalence preserves, reflects and creates limits and colimits. Applying the equivalence to a created cone or cocone recovers the supplied one up to an isomorphism respecting its cell. [Lean PR #569](https://github.com/higher-category-formalization/lean-formalizations/pull/569)

</details>

<details>
<summary>Changes of diagram shape and quasicategory cotensors</summary>

**Initial and final maps of shapes**

- **Rzk / input** — Maps k ∶ I → J and ℓ ∶ J → L of simplicial sets in the indexing theory of a fixed ∞-cosmos. Families have arbitrary parameters.
- **Lean 4** — `DiagramLimits.IsInitial.of_comp`, `DiagramLimits.IsFinal.of_comp`
- **Model** — Riehl–Verity 2.4.5 and Exercise 2.4.v
- **Hypotheses and notes** — Restriction along k tests the given limit cone for initial k and the given colimit cocone for final k. Both classes contain identities and are closed under composition. Membership of k and ℓ ∘ k implies membership of ℓ. Comparison with the section-space criterion remains open. [Lean PR #571](https://github.com/higher-category-formalization/lean-formalizations/pull/571)

**Cotensor action in the indexing shape**

- **Rzk / input** — A simplicial category with chosen cotensors of a fixed object A by every simplicial set.
- **Lean 4** — `SimplicialCotensor.weightEnriched`, `SimplicialCotensor.weightAction`, `SimplicialCotensor.weightAction_map₂_edge`
- **Model** — Riehl–Verity 2.4.6, prerequisite
- **Hypotheses and notes** — The enriched opposite acts by restriction. On the homotopy 2-category the action reverses the order of the indexing maps and preserves the direction of 2-cells. [Lean PR #573](https://github.com/higher-category-formalization/lean-formalizations/pull/573)

**Adjunctions in the enriched opposite**

- **Rzk / input** — A simplicial category C and an adjunction k ⊣ r in its homotopy 2-category.
- **Lean 4** — `HomotopyTwoCategory.opTwoCell`, `HomotopyTwoCategory.opAdjunction`, `HomotopyTwoCategory.opAdjunction_counit`
- **Model** — Riehl–Verity 1.4.1–2 and 2.4.6, prerequisite
- **Hypotheses and notes** — In h(Cᵒᵖ) the adjunction is rᵒᵖ ⊣ kᵒᵖ. The unit and counit retain their direction, and whiskerings exchange sides. This supplies the input for the cotensor action on shapes. [Lean PR #574](https://github.com/higher-category-formalization/lean-formalizations/pull/574)

**Restriction adjunction on diagrams**

- **Rzk / input** — Simplicial maps k and r with k ⊣ r in h(SSet), any object A of an ∞-cosmos.
- **Lean 4** — `DiagramLimits.restrictionAdjunction`, `DiagramLimits.constant_restrictionAdjunction_unit`, `DiagramLimits.constant_restrictionAdjunction_counit`
- **Model** — Riehl–Verity 2.4.6, prerequisite
- **Hypotheses and notes** — Restriction gives Aʳ ⊣ Aᵏ. On the respective constant diagrams its unit and counit are identities after identifying the endpoints. [Lean PR #575](https://github.com/higher-category-formalization/lean-formalizations/pull/575)

**Initial and final adjoints of simplicial shapes**

- **Rzk / input** — Any ∞-cosmos and an adjunction k ⊣ r in h(SSet).
- **Lean 4** — `DiagramLimits.isInitial_of_leftAdjoint`, `DiagramLimits.isFinal_of_rightAdjoint`
- **Model** — Riehl–Verity 2.4.6, simplicial indexing shapes
- **Hypotheses and notes** — Restriction along k preserves and reflects the limit property of each cone. Restriction along r preserves and reflects the colimit property of each cocone. Both hold for arbitrary parameters. The internal case for a cartesian closed ∞-cosmos remains open. [Lean PR #577](https://github.com/higher-category-formalization/lean-formalizations/pull/577)

**Simplicial cotensor**

- **Lean 4** — `SimplicialCotensor` and `SimplicialCotensor.unit`
- **Model** — Simplicially enriched ordinary categories
- **Hypotheses and notes** — The transpose of composition with evaluation gives the hom comparison. The enriched identity realizes the cotensor by the simplicial unit. [Riehl–Verity A.4.1, Lean PR #37](https://github.com/higher-category-formalization/lean-formalizations/pull/37)

**Quasicategory cotensor**

- **Lean 4** — `SimplicialCotensor.quasicategory`
- **Model** — Mathlib quasicategories
- **Hypotheses and notes** — Every simplicial weight has a cotensor realized by the exponential. The canonical map from enriched composition with evaluation is an isomorphism. [Riehl–Verity 1.2.10, Lean PR #43](https://github.com/higher-category-formalization/lean-formalizations/pull/43)

**Leibniz cotensor of a trivial fibration**

- **Lean 4** — `rlp_monomorphisms_leibnizCotensor`
- **Model** — Simplicial sets
- **Hypotheses and notes** — The pushout-product of two monomorphisms is mono. The two-variable lifting adjunction then gives the trivial fibration property for the Leibniz cotensor along a mono. [Riehl–Verity 1.1.29, Lean PR #46](https://github.com/higher-category-formalization/lean-formalizations/pull/46)

**Coherent deformation retraction**

- **Lean 4** — `categoricalEquivalences_of_coherentDeformationRetraction`
- **Model** — Simplicial sets
- **Hypotheses and notes** — A split retraction with a homotopy along the walking isomorphism between the reverse composite and the identity gives categorical equivalences in both directions. [Riehl–Verity 1.1.23, Lean PR #49](https://github.com/higher-category-formalization/lean-formalizations/pull/49)

**Coherent endpoint pushout-product**

- **Lean 4** — `categoricalAnodyneExtensions_coherentSource_pushoutProduct`
- **Model** — Simplicial sets
- **Hypotheses and notes** — The pushout-product of a simplicial mono with the coherent source inclusion is categorically anodyne. Restricting the interval contraction to the union gives the categorical-equivalence test. [Lean PR #55](https://github.com/higher-category-formalization/lean-formalizations/pull/55)

**Coherent lifting for Leibniz cotensors**

- **Lean 4** — `quasicategoryIsofibrations_leibnizCotensor_of_categoricalFibration`
- **Model** — Simplicial sets
- **Hypotheses and notes** — A categorical fibration gives the coherent-isofibration criterion after Leibniz cotensoring by a mono. At the coherent source inclusion the comparison is a trivial fibration. [Riehl–Verity D.5.2, Lean PR #59](https://github.com/higher-category-formalization/lean-formalizations/pull/59)

**Boundary tests for Leibniz cotensors**

- **Rzk / input** — Isofibration and coherent-source lift on every positive simplex boundary
- **Lean 4** — `quasicategoryIsofibrations_leibnizCotensor_of_positive_boundary`
- **Model** — Simplicial sets
- **Hypotheses and notes** — The zero boundary follows from the original coherent-source lift. The adjunction and boundary generators then give isofibration of the cotensor along any mono. [Riehl–Verity D.5.2, Lean PR #221](https://github.com/higher-category-formalization/lean-formalizations/pull/221)

**Leibniz cotensors of quasicategory isofibrations**

- **Rzk / input** — Isofibration with quasicategory base, simplicial mono weight
- **Lean 4** — `quasicategoryIsofibrations_leibnizCotensor`
- **Model** — Simplicial sets
- **Hypotheses and notes** — Relative prism lifting gives the coherent-source lift for every positive boundary. The boundary reduction identifies the full isofibration criterion. [Riehl–Verity D.5.2, Lean PR #235](https://github.com/higher-category-formalization/lean-formalizations/pull/235)

</details>

<details>
<summary>Conical limits and representable equivalences of quasicategories</summary>

**Small products of quasicategories**

- **Lean 4** — `quasicategory_closedUnderProducts` and `quasicategoryIsofibrations_stableUnderProducts`
- **Model** — Mathlib quasicategories
- **Hypotheses and notes** — The inclusion into simplicial sets creates small products, including the terminal object. Both lifting conditions of coherent isofibrations are stable under products. [Riehl–Verity 1.2.1 and 1.2.10, Lean PR #63](https://github.com/higher-category-formalization/lean-formalizations/pull/63)

**Pullbacks along coherent isofibrations**

- **Lean 4** — `QCat.createsPullbackOfIsofibration`
- **Model** — Mathlib quasicategories
- **Hypotheses and notes** — Pulling back along a map from a quasicategory gives a quasicategory at the apex and retains both lifting properties on the pulled-back leg. The inclusion creates the ordinary pullback. [Lean PR #65](https://github.com/higher-category-formalization/lean-formalizations/pull/65)

**Countable coherent-isofibration towers**

- **Lean 4** — `quasicategoryIsofibrations_towerProjection` and `QCat.createsLimitIsofibrationTower`
- **Model** — Mathlib quasicategories
- **Hypotheses and notes** — The canonical projection to stage zero satisfies both lifting conditions. The inclusion into simplicial sets creates the ordinary tower limit. [Riehl–Verity 1.2.1 and 1.2.10, Lean PR #68](https://github.com/higher-category-formalization/lean-formalizations/pull/68)

**Conical limit comparison for quasicategories**

- **Lean 4** — `QCat.preservesLimit_sHomFunctor`
- **Model** — Mathlib quasicategories
- **Hypotheses and notes** — Each native simplicial representable is the internal hom after inclusion. It preserves the limits preserved by the inclusion, including the ambient-created small products, isofibration pullbacks and countable towers. [Riehl–Verity A.5.3, Lean PR #71](https://github.com/higher-category-formalization/lean-formalizations/pull/71)

**Conical limits of quasicategories**

- **Lean 4** — `QCat.hasConicalLimitOfCreated`, `QCat.hasConicalPullbackOfIsofibration`, `QCat.hasConicalLimitIsofibrationTower`
- **Model** — Mathlib quasicategories
- **Hypotheses and notes** — Ambient-created limits are conical in the native simplicial enrichment. Small products include the conical terminal object. The pullback leg and each successive tower transition use the coherent-isofibration lifting criterion. [Riehl–Verity 1.2.1(i), Lean PR #74](https://github.com/higher-category-formalization/lean-formalizations/pull/74)

**Representable equivalences of quasicategories**

- **Lean 4** — `QCat.categoricalEquivalences_iff_representable`
- **Model** — Mathlib quasicategories
- **Hypotheses and notes** — A map passes the project's categorical-equivalence test exactly when each native simplicial representable sends it to a categorical equivalence. Internal currying gives preservation for all simplicial sources, and the point detects equivalences. [Riehl–Verity 1.2.2 and 1.2.10, Lean PR #77](https://github.com/higher-category-formalization/lean-formalizations/pull/77)

</details>

For vertically discrete models, `SSet.fibration_of_const` proves that maps between constant simplicial sets are Kan fibrations. Horn evaluation at the vertex shared by the included faces supplies the lifts. This applies to matching maps between discrete levels. [Lean PR #30](https://github.com/higher-category-formalization/lean-formalizations/pull/30)

### Internal diagrams and weak arrow objects (BR-5a)

<details>
<summary>Internal exponentials and the arrow object</summary>

For a cartesian closed ∞-cosmos, enriched transposition descends to the homotopy 2-category with simultaneous 2-naturality. Quasicategories realize the exponentials by cotensors and preserve coherent isofibrations at fixed exponent. For internally indexed diagrams, fully faithful functors reflect limits and colimits via absolute liftings ([Elements 2.4.7](https://github.com/higher-category-formalization/lean-formalizations/pull/615)).

The interval cotensor represents arrows in the weak sense of Elements 3.2.5. The generic arrow induces a smothering pasting functor, so each transformation admits a representative and prescribed squares lift ([Lean #627](https://github.com/higher-category-formalization/lean-formalizations/pull/627)). Transformations correspond to fiberwise isomorphism classes of representatives. When both ordered endpoint projections are isofibrations and both pasting functors are smothering at every test object, the weak arrow objects are equivalent in the homotopy 2-category of the enriched slice over the endpoint product ([Elements 3.2.10 converse and Exercise 3.2.ii](https://github.com/higher-category-formalization/lean-formalizations/pull/635)). The comparison with complete Segal spaces and transfer of Rzk proofs remain separate goals.

For parallel edges of a quasicategory, [Lean #717](https://github.com/higher-category-formalization/lean-formalizations/pull/717) identifies equality of homotopy classes with isomorphism of the arrow objects over both endpoint identities. The same criterion detects a single edge and equality of components in the strict cylinder mapping fiber. Evaluation gives the component equivalence, natural for every simplicial map of quasicategories. In the one-object order-two group, the identity and transposition are isomorphic as arrow objects but lie in distinct fixed-endpoint components. This is **Source-faithful** for *Elements* Exercise 3.2.i(i). [Exact child review](https://github.com/higher-category-formalization/lean-formalizations/pull/717#issuecomment-7765364407)

For any ∞-cosmos, [Lean #718](https://github.com/higher-category-formalization/lean-formalizations/pull/718) encodes a representative edge as a map to the actual interval cotensor, computes both endpoint evaluations, and identifies the generic-arrow pasting with its native 2-cell after endpoint transport. Two parallel representatives give the same 2-cell exactly when the encoded maps are fiberwise isomorphic over the two endpoint identities. The strict fixed-endpoint components also correspond to the native 2-cells. The walking parallel pair tests both nonidentity representatives at distinct endpoints. This is **Source-faithful** for *Elements* Exercise 3.2.i(ii)–(iii). [Exact child review](https://github.com/higher-category-formalization/lean-formalizations/pull/718#issuecomment-7765746126)

For a quasicategory the actual simultaneous endpoint evaluation is an isofibration. Under a categorical equivalence the induced map of strict fixed-endpoint cylinder mapping fibers admits a simplicial homotopy inverse over any ordered pair and its image. The projection from the walking isomorphism gives a comparison with coincident image endpoints. This is **Source-faithful** for the ambient fixed-endpoint comparison in DTT IV.8. [Endpoint isofibration](https://github.com/higher-category-formalization/lean-formalizations/blob/7aa8e2784d919947ce9acf3e4c7135e02303dc6b/LeanFormalizations/Quasicategories/CylinderEndpointInnerFibration.lean#L168) · [Lean #720](https://github.com/higher-category-formalization/lean-formalizations/pull/720)

Fixed-endpoint postcomposition restricts to the full subcomplexes determined by parallel morphism-class predicates that it preserves. If it also reflects the predicates, the inclusion square is a pullback and a categorical equivalence induces a simplicial homotopy equivalence on the selected fibers. This is **Source-faithful** for the generic component restriction in DTT IV.8. [Lean #721](https://github.com/higher-category-formalization/lean-formalizations/pull/721) · [Independent review](https://github.com/higher-category-formalization/lean-formalizations/pull/721#issuecomment-7766915768)

</details>

<details>
<summary>Adjunction witnesses and families of units and counits</summary>

For fixed arrows in opposite directions, [Shared #905](https://github.com/higher-category-formalization/lean-formalizations/pull/905) compares the spaces of representatives that can occur as a unit or as a counit of some adjunction. A simplicially enriched functor inducing categorical equivalences on the four hom-quasicategories gives a simplicial homotopy equivalence on each space. This holds even for empty spaces. Under the coherent nerve from quasicategories to complete Segal spaces, the walking-arrow projection and its initial section still have a counit candidate and no eligible counit. Comparing simultaneous coherent choices remains open. [Mounted declarations](https://github.com/higher-category-formalization/lean-formalizations/blob/1dc76dd6c453237f5e974de9aa86f648c1973ada/LeanFormalizations/InfinityCosmos/EligibleAdjunctionComparison.lean#L108-L253) · [Independent review](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4268#issuecomment-8082511157)

[Shared #907](https://github.com/higher-category-formalization/lean-formalizations/pull/907) selects the pairs whose two classes belong to one adjunction. This gives a Kan subcomplex of the product. Its components correspond bijectively to adjunctions on the fixed arrows in the homotopy 2-category. Under the same four local equivalences the comparison restricts to a simplicial homotopy equivalence on these pairs, including for the coherent nerve. An ordinary category with automorphism group of order two shows that individual eligibility does not ensure joint eligibility. The construction does not choose triangle fillers. [Mounted declarations](https://github.com/higher-category-formalization/lean-formalizations/blob/3b50f6edd39864a2b2b7a9e9c74ca208e909af3f/LeanFormalizations/InfinityCosmos/JointAdjunctionRepresentatives.lean#L71-L269) · [Independent review](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4283#issuecomment-8082879063)

[Shared #908](https://github.com/higher-category-formalization/lean-formalizations/pull/908) realizes both triangle equations of *Elements* Definition 2.1.1 on the prescribed edges. For opposite arrows f and g, the two classes define one adjunction exactly when each whiskered spine bounds a 2-simplex with degenerate long edge at f or g respectively. Only the two cross homs need be quasicategories. On the individual eligible spaces above, the coherent nerve preserves and reflects simultaneous existence. [Mounted declarations](https://github.com/higher-category-formalization/lean-formalizations/blob/7b0e8debac28c1cbc9166ac61636b84e7664a6fe/LeanFormalizations/InfinityCosmos/PrescribedAdjunctionFillers.lean#L117-L225) · [Independent review](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4292#issuecomment-8083266621)

[Shared #910](https://github.com/higher-category-formalization/lean-formalizations/pull/910) fixes the unit and counit edges and compares the spaces of choices of the two triangles. Each space is a Kan fiber of boundary restriction on the cores of diagram categories. Its vertices are exactly the prescribed 2-simplices. An enriched functor inducing categorical equivalences on the two cross homs gives simplicial homotopy equivalences on these spaces and their product. This includes the coherent nerve from quasicategories to complete Segal spaces. [Mounted declarations](https://github.com/higher-category-formalization/lean-formalizations/blob/cb938d4eec6b93948add3c814fcb505b30c26367/LeanFormalizations/InfinityCosmos/AdjunctionTriangleSpaces.lean#L36-L217) · [Independent review](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4301#issuecomment-8083631356)

[Shared #1038](https://github.com/higher-category-formalization/lean-formalizations/pull/1038) varies the eligible unit over its entire Kan subcomplex U. In a simplicial category with the four relevant homs quasicategories, the projection from units, counits and right triangles to U lifts against every monomorphism. The construction allows all counits at first. The fixed-unit fibers imply that each counit is eligible. One can extend a prescribed choice at one point to a section over U. Both projections are now known to lift against all monomorphisms.

[Shared #1046](https://github.com/higher-category-formalization/lean-formalizations/pull/1046) compares the entire space of eligible units, counits and right triangles under an enriched functor inducing categorical equivalences on the four local homs. The induced simplicial map is a homotopy equivalence. For CSS → qCat by row zero it also lifts against all monomorphisms. The coherent nerve direction gives the homotopy equivalence.

[Shared #1055](https://github.com/higher-category-formalization/lean-formalizations/pull/1055) takes any section over U and projects its chosen triples to the eligible counits. On connected components this is a bijection independent of the section. Its graph consists exactly of the pairs of classes that form an adjunction. The proof compares the chosen triple with a witness to eligibility in the same contractible fiber over the unit.

At fixed counit, [Shared #1050](https://github.com/higher-category-formalization/lean-formalizations/pull/1050) and [Shared #1052](https://github.com/higher-category-formalization/lean-formalizations/pull/1052) compare all unit representatives with the space of endomorphisms of g. The right triangle gives the round trip on endomorphisms. The left triangle recovers any family of units, even with composition choices made only over that family. When both triangles are given, the same two transpose maps serve in both homotopies.

[Shared #1057](https://github.com/higher-category-formalization/lean-formalizations/pull/1057) fixes an eligible counit ε. The space of all units η with a triangle on ηg and gε and identity diagonal at g is contractible. The terminal map lifts against all monomorphisms, so families extend relative to any subcomplex. Every resulting unit is eligible.

[Shared #1061](https://github.com/higher-category-formalization/lean-formalizations/pull/1061) identifies this space with the strict fiber of the projection to eligible counits. The identification preserves the unit and the whole right triangle. This projection is a Kan fibration with contractible fibers. Thus the same space of triples maps by trivial fibrations to both spaces of eligible representatives.

[Shared #1063](https://github.com/higher-category-formalization/lean-formalizations/pull/1063) shows that the space of lifts of any family of eligible units to triples is contractible. In particular one may choose sections independently in two models. Under the four local equivalences of #1046, selecting a counit before or after changing model gives homotopic maps. The homotopy takes place in the triples and keeps the image unit fixed. This applies in both the coherent nerve and row zero directions.

[Shared #1086](https://github.com/higher-category-formalization/lean-formalizations/pull/1086) gives a strict choice along CSS → qCat. Fix any section of the target projection to eligible units. There is a source section whose image is exactly that section evaluated at the image unit, including its counit and whole right triangle. The resulting equivalences from eligible units to eligible counits commute strictly with row zero. The proof extends partial lifts along arbitrary monomorphisms while keeping the source unit fixed. Strict agreement requires choosing the source section this way.

[Shared #1066](https://github.com/higher-category-formalization/lean-formalizations/pull/1066) chooses a section over units and a section over counits independently. Projecting each section to the other space gives maps that are inverse up to simplicial homotopy. The unit section maps the graph of the selected counit map to the triples, commuting strictly with projection to the pair. This is a homotopy equivalence. Its deformation fixes the unit, while the counit may vary.

[Shared #1068](https://github.com/higher-category-formalization/lean-formalizations/pull/1068) fixes one such equivalence t from eligible units to eligible counits. For each eligible unit x and eligible counit y, the space of left triangles and the space of right triangles are each simplicially homotopy equivalent to the space W of paths from t(x) to y inside the eligible counits. Their independent product is equivalent to W × W. The endpoints are the specified vertices, even when W is empty. The comparison with the diagonal in these coordinates remains open.

</details>

<details>
<summary>Tetrahedra, higher paths and transposition</summary>

[Shared #913](https://github.com/higher-category-formalization/lean-formalizations/pull/913) treats the first two tetrahedra after fixing both triangles. In the endomorphism quasicategory on the counit side, each of the two prescribed horns has a contractible space of fillers. Restriction to the remaining face is a Kan fibration into the same space of triangles with fixed boundary. The two horns admit fillers with a literally shared face exactly when the individual free faces lie in the same component. Postcomposition by a categorical equivalence preserves the homotopy type of this joint space. The result leaves the common face variable. [Criterion](https://github.com/higher-category-formalization/lean-formalizations/blob/ae18239f489fd184d10520bd67fd8d5b6fd11f3e/LeanFormalizations/InfinityCosmos/AdjunctionTetrahedra.lean#L211-L265) · [Comparison](https://github.com/higher-category-formalization/lean-formalizations/blob/ae18239f489fd184d10520bd67fd8d5b6fd11f3e/LeanFormalizations/InfinityCosmos/JointTetrahedronSpaces.lean#L290-L348) · [Identity case](https://github.com/higher-category-formalization/lean-formalizations/blob/ae18239f489fd184d10520bd67fd8d5b6fd11f3e/LeanFormalizations/InfinityCosmos/IdentityAdjunctionTetrahedra.lean#L132-L158) · [Review](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4311#issuecomment-8084095744)

[Shared #917](https://github.com/higher-category-formalization/lean-formalizations/pull/917) computes the whole space of joint choices. Choose any filler for each horn separately. The space of pairs sharing a face is simplicially homotopy equivalent to the space of paths between their two free faces relative to the common boundary. To compare them, lift paths starting at the first filler and ending over the free face of the second. Evaluation at the endpoint gives a joint pair. Projection gives a path of triangles. Both maps have simplicial homotopy inverses, even when the spaces are empty. [Path comparison](https://github.com/higher-category-formalization/lean-formalizations/blob/4151d442d34d9e4c0d56c4752bb2db05bbdc1241/LeanFormalizations/InfinityCosmos/AdjunctionTrianglePaths.lean#L38-L118) · [Actual triangles](https://github.com/higher-category-formalization/lean-formalizations/blob/4151d442d34d9e4c0d56c4752bb2db05bbdc1241/LeanFormalizations/InfinityCosmos/AdjunctionTrianglePaths.lean#L131-L176) · [Tests](https://github.com/higher-category-formalization/lean-formalizations/blob/4151d442d34d9e4c0d56c4752bb2db05bbdc1241/LeanFormalizations/InfinityCosmos/AdjunctionTrianglePathsTests.lean#L41-L120) · [Review](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4322#issuecomment-8084529367)

[Shared #921](https://github.com/higher-category-formalization/lean-formalizations/pull/921) identifies these joint choices on every simplicial parameter K. Each family is uniquely determined by two ordinary diagrams Δ[3] × K → Q with the given horns and a common face 013. Every such pair occurs. The reason is that restriction to either horn sees all four vertices. An extension of a family in the equivalence core then automatically belongs to that core. The same argument applies to the space of triangles over the prescribed rim. [Restriction square](https://github.com/higher-category-formalization/lean-formalizations/blob/a3de28b69b5a5d465aeb7344277c3bd71deee2ba/LeanFormalizations/InfinityCosmos/PrescribedExtensionFamilies.lean#L48-L123) · [Families](https://github.com/higher-category-formalization/lean-formalizations/blob/a3de28b69b5a5d465aeb7344277c3bd71deee2ba/LeanFormalizations/InfinityCosmos/JointTetrahedronFamilies.lean#L82-L187) · [Controls](https://github.com/higher-category-formalization/lean-formalizations/blob/a3de28b69b5a5d465aeb7344277c3bd71deee2ba/LeanFormalizations/InfinityCosmos/JointTetrahedronFamiliesTests.lean#L41-L106) · [Review](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4335#issuecomment-8084840577)

[Shared #924](https://github.com/higher-category-formalization/lean-formalizations/pull/924) computes two fibers for a specified common face μ. The map taking a joint pair to its common face is a Kan fibration. Its strict fiber at μ is a product of two fibers. Each has the homotopy type of paths from the free face of an individual horn filler to μ. The inclusion of that strict fiber into the joint space has a different homotopy fiber over a given completion z. It has the homotopy type of paths from the common face of z to μ. These formulas allow empty spaces. [Two fibers](https://github.com/higher-category-formalization/lean-formalizations/blob/afacbe23d0af9acf8d218c15d4300f6e76489827/LeanFormalizations/InfinityCosmos/FixedAdjunctionFace.lean#L81-L182) · [Inhabitation tests](https://github.com/higher-category-formalization/lean-formalizations/blob/afacbe23d0af9acf8d218c15d4300f6e76489827/LeanFormalizations/InfinityCosmos/FixedAdjunctionFace.lean#L210-L241) · [Postcomposition](https://github.com/higher-category-formalization/lean-formalizations/blob/afacbe23d0af9acf8d218c15d4300f6e76489827/LeanFormalizations/InfinityCosmos/FixedAdjunctionFace.lean#L248-L296) · [Review](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4340#issuecomment-8085167535)

[Shared #928](https://github.com/higher-category-formalization/lean-formalizations/pull/928) identifies the inclusion of that strict fiber in the joint space. In the path coordinates above, follow the first path to μ and the second backwards. The comparison uses a triangle on the space of faces. Its 01 edge is the trace, 12 is the second path and 02 is the first. A forward homotopy in the joint space connects the lifted endpoint to the prescribed pair. The lifted triangle extends relative to any subparameter. [Relative lifting](https://github.com/higher-category-formalization/lean-formalizations/blob/0579959ef568c02b28e38f56d3c39719475aeba9/LeanFormalizations/Quasicategories/PathDivision.lean#L63-L99) · [Map of spans](https://github.com/higher-category-formalization/lean-formalizations/blob/0579959ef568c02b28e38f56d3c39719475aeba9/LeanFormalizations/InfinityCosmos/ForgetFaceTrace.lean#L55-L105) · [Transport and application](https://github.com/higher-category-formalization/lean-formalizations/blob/0579959ef568c02b28e38f56d3c39719475aeba9/LeanFormalizations/InfinityCosmos/ForgetFaceTrace.lean#L176-L240) · [Order test](https://github.com/higher-category-formalization/lean-formalizations/blob/0579959ef568c02b28e38f56d3c39719475aeba9/LeanFormalizations/InfinityCosmos/ForgetFaceTraceTests.lean#L81-L111) · [Review](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4347#issuecomment-8085581688)

[Shared #933](https://github.com/higher-category-formalization/lean-formalizations/pull/933) identifies the strict interchange of tetrahedra with reversal of the trace. Dividing the constant path at the τ face by the original trace produces a triangle whose 01 and 12 edges are the reversed and original paths and whose 02 edge is constant. The resulting transformation on connecting spaces is a homotopy equivalence. Reversing twice gives the identity up to simplicial homotopy even with independent choices. [Reversal](https://github.com/higher-category-formalization/lean-formalizations/blob/f868df34aa09054eef3c8d6d68707813273c69a2/LeanFormalizations/InfinityCosmos/ReverseAdjunctionTrace.lean#L88-L112) · [Path spaces](https://github.com/higher-category-formalization/lean-formalizations/blob/f868df34aa09054eef3c8d6d68707813273c69a2/LeanFormalizations/InfinityCosmos/ReverseAdjunctionTrace.lean#L177-L221) · [Both composites](https://github.com/higher-category-formalization/lean-formalizations/blob/f868df34aa09054eef3c8d6d68707813273c69a2/LeanFormalizations/InfinityCosmos/ReverseAdjunctionTrace.lean#L267-L323) · [Tests](https://github.com/higher-category-formalization/lean-formalizations/blob/f868df34aa09054eef3c8d6d68707813273c69a2/LeanFormalizations/InfinityCosmos/ReverseAdjunctionTraceTests.lean#L36-L107) · [Review](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4355#issuecomment-8085902799)

[Shared #937](https://github.com/higher-category-formalization/lean-formalizations/pull/937) compares the two spaces of higher paths for supplied simplicial transpose data. The endpoint pair moves along (ψφr,r). Two given triangles form the 012 and 123 faces of a tetrahedron. Its 023 and 013 faces glue to a square that carries ψρ(ℓ) to the specified composite of ψα and r. Evaluation at either end induces a homotopy equivalence on paths between the lifted sections. [Cancellation](https://github.com/higher-category-formalization/lean-formalizations/blob/0511815518ec6be7d24a55689362a412b0fd4043/LeanFormalizations/Quasicategories/TransposePathTransport.lean#L47-L78) · [Evaluation](https://github.com/higher-category-formalization/lean-formalizations/blob/0511815518ec6be7d24a55689362a412b0fd4043/LeanFormalizations/Quasicategories/TransposePathTransport.lean#L82-L111) · [Transport](https://github.com/higher-category-formalization/lean-formalizations/blob/0511815518ec6be7d24a55689362a412b0fd4043/LeanFormalizations/Quasicategories/TransposePathTransport.lean#L146-L214) · [Tests](https://github.com/higher-category-formalization/lean-formalizations/blob/0511815518ec6be7d24a55689362a412b0fd4043/LeanFormalizations/Quasicategories/TransposePathTransportTests.lean#L53-L94) · [Review](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4359#issuecomment-8086259182)

[Shared #940](https://github.com/higher-category-formalization/lean-formalizations/pull/940) constructs both transpose maps at the counit in the enriched homs. The long edges of the two triangle families give the maps. For every choice of these families, the specified α and the source degeneracy of ε give prisms with fixed spines. Their diagonals supply the path from φ(ε) to the identity and the right-unit path from ψ(1) to ε. [Triangle families](https://github.com/higher-category-formalization/lean-formalizations/blob/b37ae1de31c5a538f99f45097ee752dfaa4a84d7/LeanFormalizations/InfinityCosmos/AdjunctionTransposePaths.lean#L84-L119) · [Transposes and prisms](https://github.com/higher-category-formalization/lean-formalizations/blob/b37ae1de31c5a538f99f45097ee752dfaa4a84d7/LeanFormalizations/InfinityCosmos/AdjunctionTransposePaths.lean#L257-L327) · [Composites and transport](https://github.com/higher-category-formalization/lean-formalizations/blob/b37ae1de31c5a538f99f45097ee752dfaa4a84d7/LeanFormalizations/InfinityCosmos/AdjunctionTransposePaths.lean#L336-L383) · [Tests](https://github.com/higher-category-formalization/lean-formalizations/blob/b37ae1de31c5a538f99f45097ee752dfaa4a84d7/LeanFormalizations/InfinityCosmos/AdjunctionTransposePathsTests.lean#L27-L76) · [Review](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4366#issuecomment-8086607214)

[Shared #946](https://github.com/higher-category-formalization/lean-formalizations/pull/946) constructs a simplicial homotopy from ψφ to the identity on the entire mapping fiber K. For variable k, the two halves of the enriched square of k with ε give two tetrahedra after filling inner horns. One uses the chosen composition triangles and the other uses β whiskered by u and the source degeneracy of k. Compare their 013 faces with the two consecutive edges fixed and take the diagonal. At ε the second tetrahedron extends precisely the horn τ. [Relative comparison](https://github.com/higher-category-formalization/lean-formalizations/blob/2df8b9c1e720a6f98002a8c368d814f255242b48/LeanFormalizations/InfinityCosmos/AdjunctionTransposeHomotopy.lean#L70-L191) · [Pasting and homotopy](https://github.com/higher-category-formalization/lean-formalizations/blob/2df8b9c1e720a6f98002a8c368d814f255242b48/LeanFormalizations/InfinityCosmos/AdjunctionTransposeHomotopy.lean#L291-L369) · [Evaluation](https://github.com/higher-category-formalization/lean-formalizations/blob/2df8b9c1e720a6f98002a8c368d814f255242b48/LeanFormalizations/InfinityCosmos/AdjunctionTransposeHomotopy.lean#L403-L427) · [Tests](https://github.com/higher-category-formalization/lean-formalizations/blob/2df8b9c1e720a6f98002a8c368d814f255242b48/LeanFormalizations/InfinityCosmos/AdjunctionTransposeHomotopyTests.lean#L26-L60) · [Review](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4376#issuecomment-8086985001)

[Shared #950](https://github.com/higher-category-formalization/lean-formalizations/pull/950) proves that the two transposes are simplicial homotopy inverses at the fixed pair. At the identity in L, the path from φψ to the identity first follows the image of the right-unit path r under φ, then the path p from α. Two tetrahedra over L retain this prescription. The comparison at ε uses the opposite order of operations, first applying ψ to p and then following r. Both endpoint evaluations give homotopy equivalences on the full path spaces. [Prescribed tetrahedra](https://github.com/higher-category-formalization/lean-formalizations/blob/8e4c66503e3eec2bb57228b9837e97eeff5f4a64/LeanFormalizations/InfinityCosmos/PrescribedTransposeHomotopy.lean#L425-L550) · [Homotopies and comparison](https://github.com/higher-category-formalization/lean-formalizations/blob/8e4c66503e3eec2bb57228b9837e97eeff5f4a64/LeanFormalizations/InfinityCosmos/PrescribedTransposeHomotopy.lean#L553-L630) · [Tests](https://github.com/higher-category-formalization/lean-formalizations/blob/8e4c66503e3eec2bb57228b9837e97eeff5f4a64/LeanFormalizations/InfinityCosmos/PrescribedTransposeHomotopyTests.lean#L28-L76) · [Review](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4384#issuecomment-8087361500)

</details>

<details>
<summary>The γ and δ prisms</summary>

[Shared #954](https://github.com/higher-category-formalization/lean-formalizations/pull/954) connects this endpoint calculation to the actual tetrahedra. Start at the triangle with long edge ψφ(ε) and fix the short edges 01 and 13. The path σ(ε) is the diagonal of a prism ending on the missing face of τ. Following the α prism and then the right-unit prism gives a second prism ending on the missing face of ω. Its diagonal is the composite used in the same endpoint comparison. [Prisms and starting triangle](https://github.com/higher-category-formalization/lean-formalizations/blob/b780c043fe6698d32358b8342832bd481adf4305/LeanFormalizations/InfinityCosmos/TransposeFacePrisms.lean#L81-L213) · [Relative extension and comparison](https://github.com/higher-category-formalization/lean-formalizations/blob/b780c043fe6698d32358b8342832bd481adf4305/LeanFormalizations/InfinityCosmos/TransposeFacePrisms.lean#L228-L361) · [Tests](https://github.com/higher-category-formalization/lean-formalizations/blob/b780c043fe6698d32358b8342832bd481adf4305/LeanFormalizations/InfinityCosmos/TransposeFacePrismsTests.lean#L28-L79) · [Review](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4392#issuecomment-8087677032)

[Shared #955](https://github.com/higher-category-formalization/lean-formalizations/pull/955) proves the triangle comparison of A2 §2 for any quasicategory. Fix two composable edges and choose a triangle on them. The long edge projects the contractible Kan space of all such triangles to the mapping space by a Kan fibration. For any prescribed long edge, the strict fiber is the existing space of prescribed triangles. It has the homotopy type of paths from the chosen composite to that edge. The comparison also works on paths between two lifts. [Boundary and total space](https://github.com/higher-category-formalization/lean-formalizations/blob/293c2855d7d397af82e7ee0d6292486d3b6663c5/LeanFormalizations/InfinityCosmos/PrescribedTrianglePaths.lean#L93-L222) · [Fiber and path comparisons](https://github.com/higher-category-formalization/lean-formalizations/blob/293c2855d7d397af82e7ee0d6292486d3b6663c5/LeanFormalizations/InfinityCosmos/PrescribedTrianglePaths.lean#L231-L343) · [Tests](https://github.com/higher-category-formalization/lean-formalizations/blob/293c2855d7d397af82e7ee0d6292486d3b6663c5/LeanFormalizations/InfinityCosmos/PrescribedTrianglePathsTests.lean#L28-L55) · [Review](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4402#issuecomment-8087967305)

[Shared #957](https://github.com/higher-category-formalization/lean-formalizations/pull/957) applies that comparison to both prisms. At the fixed pair, the space of tetrahedron pairs with common 013 face is homotopy equivalent to the space of paths between the two sections over the right-unit path r. The same map followed by evaluation at either endpoint remains a homotopy equivalence. In particular the comparison keeps the actual witnesses at ψ(1) and at ε, even when a joint solution need not exist. [Lifts and projections](https://github.com/higher-category-formalization/lean-formalizations/blob/97cde64c005bd5c1a86feea86ee3368e17f1412e/LeanFormalizations/InfinityCosmos/TransposeHigherPaths.lean#L78-L169) · [Higher paths and both evaluations](https://github.com/higher-category-formalization/lean-formalizations/blob/97cde64c005bd5c1a86feea86ee3368e17f1412e/LeanFormalizations/InfinityCosmos/TransposeHigherPaths.lean#L188-L382) · [Tests](https://github.com/higher-category-formalization/lean-formalizations/blob/97cde64c005bd5c1a86feea86ee3368e17f1412e/LeanFormalizations/InfinityCosmos/TransposeHigherPathsTests.lean#L30-L73) · [Review](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4409#issuecomment-8088290991)

[Shared #962](https://github.com/higher-category-formalization/lean-formalizations/pull/962) compares these joint spaces across models. The images of the two chosen triangles under the maps of #910 determine the target horns exactly. Postcomposing both tetrahedra gives a simplicial homotopy equivalence if the enriched functor induces a categorical equivalence on the counit endomorphisms. For the coherent nerve qCat → CSS, the two joint spaces now connect the higher path comparisons of #957. Each model may choose its own transposes. [Image triangles and horns](https://github.com/higher-category-formalization/lean-formalizations/blob/280c56415cc06f9b948d5c8f2708604fd7249d79/LeanFormalizations/InfinityCosmos/ImageAdjunctionTetrahedra.lean#L48-L116) · [Comparison](https://github.com/higher-category-formalization/lean-formalizations/blob/280c56415cc06f9b948d5c8f2708604fd7249d79/LeanFormalizations/InfinityCosmos/ImageAdjunctionTetrahedra.lean#L118-L169) · [Coherent nerve tests](https://github.com/higher-category-formalization/lean-formalizations/blob/280c56415cc06f9b948d5c8f2708604fd7249d79/LeanFormalizations/InfinityCosmos/ImageAdjunctionTetrahedraTests.lean#L54-L114) · [Review](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4414#issuecomment-8088563829)

[Shared #964](https://github.com/higher-category-formalization/lean-formalizations/pull/964) identifies the normalized δ prism of A2 §3 with the joint diagrams above. The three tetrahedra glue along 023 and then 013. Once the first is fixed to the double degeneracy of the counit, the exterior triangles specify the two remaining horns. The resulting bijection holds for every simplicial parameter and commutes with parameter change and passage to the image data of #962. [Three cells and their faces](https://github.com/higher-category-formalization/lean-formalizations/blob/d4c6b6218880b35dfbfd52f09d3b866a1b988feb/LeanFormalizations/Quasicategories/TrianglePrismGluing.lean#L31-L217) · [Normalized diagrams](https://github.com/higher-category-formalization/lean-formalizations/blob/d4c6b6218880b35dfbfd52f09d3b866a1b988feb/LeanFormalizations/InfinityCosmos/NormalizedAdjunctionPrism.lean#L43-L140) · [Assembly](https://github.com/higher-category-formalization/lean-formalizations/blob/d4c6b6218880b35dfbfd52f09d3b866a1b988feb/LeanFormalizations/InfinityCosmos/NormalizedAdjunctionPrism.lean#L143-L189) · [Tests](https://github.com/higher-category-formalization/lean-formalizations/blob/d4c6b6218880b35dfbfd52f09d3b866a1b988feb/LeanFormalizations/InfinityCosmos/NormalizedAdjunctionPrismTests.lean#L49-L75) · [Review](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4418#issuecomment-8088878615)

[Shared #966](https://github.com/higher-category-formalization/lean-formalizations/pull/966) constructs the chosen γ in A2 §3. With the top, bottom and short sides fixed, γ ranges over a contractible Kan complex. After whiskering by f the free side of the chosen γ agrees with the entire 01 square of the normalized δ, including arbitrary parameters. [Chosen γ](https://github.com/higher-category-formalization/lean-formalizations/blob/db0362c8d784171687d002908a7c294395e0777c/LeanFormalizations/InfinityCosmos/AdjunctionGammaPrism.lean#L38-L92) · [Space of choices](https://github.com/higher-category-formalization/lean-formalizations/blob/db0362c8d784171687d002908a7c294395e0777c/LeanFormalizations/InfinityCosmos/AdjunctionGammaPrism.lean#L95-L173) · [Whiskered square](https://github.com/higher-category-formalization/lean-formalizations/blob/db0362c8d784171687d002908a7c294395e0777c/LeanFormalizations/InfinityCosmos/AdjunctionGammaPrism.lean#L183-L230) · [Tests](https://github.com/higher-category-formalization/lean-formalizations/blob/db0362c8d784171687d002908a7c294395e0777c/LeanFormalizations/InfinityCosmos/AdjunctionGammaPrismTests.lean#L22-L64) · [Review](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4421#issuecomment-8089148732)

[Shared #968](https://github.com/higher-category-formalization/lean-formalizations/pull/968) constructs the space of γ prisms together with the first tetrahedron of δ. The 012 face varies with γ. Restriction to the three prescribed faces gives a trivial fibration over the γ choices. The total space is contractible Kan. [Variable horn](https://github.com/higher-category-formalization/lean-formalizations/blob/d8a1aaa0c01c2ce5115d7d07063b499c884fd5f0/LeanFormalizations/InfinityCosmos/FirstDeltaCell.lean#L31-L154) · [Pairs and projection](https://github.com/higher-category-formalization/lean-formalizations/blob/d8a1aaa0c01c2ce5115d7d07063b499c884fd5f0/LeanFormalizations/InfinityCosmos/FirstDeltaCell.lean#L156-L218) · [Center](https://github.com/higher-category-formalization/lean-formalizations/blob/d8a1aaa0c01c2ce5115d7d07063b499c884fd5f0/LeanFormalizations/InfinityCosmos/FirstDeltaCell.lean#L219-L240) · [Tests](https://github.com/higher-category-formalization/lean-formalizations/blob/d8a1aaa0c01c2ce5115d7d07063b499c884fd5f0/LeanFormalizations/InfinityCosmos/FirstDeltaCellTests.lean#L30-L61) · [Review](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4427#issuecomment-8089418325)

[Shared #971](https://github.com/higher-category-formalization/lean-formalizations/pull/971) allows both γ and the first δ tetrahedron to vary in the calculation of the middle tetrahedron. The inclusion of the fixed ω extensions into this space is a simplicial homotopy equivalence that preserves the entire 013 triangle. [Varying horn](https://github.com/higher-category-formalization/lean-formalizations/blob/8392e8ce39e4639f2da6ddfab5f64861f78b8ce1/LeanFormalizations/InfinityCosmos/MiddleDeltaCell.lean#L65-L167) · [Families and rim](https://github.com/higher-category-formalization/lean-formalizations/blob/8392e8ce39e4639f2da6ddfab5f64861f78b8ce1/LeanFormalizations/InfinityCosmos/MiddleDeltaCell.lean#L169-L316) · [Inclusion](https://github.com/higher-category-formalization/lean-formalizations/blob/8392e8ce39e4639f2da6ddfab5f64861f78b8ce1/LeanFormalizations/InfinityCosmos/MiddleDeltaCell.lean#L318-L370) · [Tests](https://github.com/higher-category-formalization/lean-formalizations/blob/8392e8ce39e4639f2da6ddfab5f64861f78b8ce1/LeanFormalizations/InfinityCosmos/MiddleDeltaCellTests.lean#L32-L56) · [Review](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4433#issuecomment-8089711336)

</details>

#### Common triangles and the finite restriction

Fix the arrows and actual unit and counit edges of *Elements* Definition 2.1.1. The calculations below concern simplicial families in the indicated hom quasicategories. They implement steps in [A2 §§1–3](https://github.com/higher-category-formalization/directed-type-theory/blob/f003b1d560874d6623759042babd2cec0be2ade6/okf/phase2/06-adjunction/adjunction.md).

- With both triangles prescribed, [Shared #974](https://github.com/higher-category-formalization/lean-formalizations/pull/974) completes the pullback against τ left open after #971. The inclusion of the normalized joint space into the space of γ and δ prism diagrams is a simplicial homotopy equivalence. [Shared #1014](https://github.com/higher-category-formalization/lean-formalizations/pull/1014) transports both prisms along the comparison and respects normalization under the stated local equivalence.
- At the counit, [Shared #1024](https://github.com/higher-category-formalization/lean-formalizations/pull/1024) sends the right triangle α to the transpose pair with γ = α and δ the source degeneracy of ε. If both triangle identities have witnesses, this map has a two-sided simplicial homotopy inverse. [Shared #1027](https://github.com/higher-category-formalization/lean-formalizations/pull/1027) compares the entire pair space to triangles μ on the common rim. Keep a tetrahedron with 012 = fγ, 123 the first counit square triangle, 023 = δ and 013 = μ. The projections onto the pair and onto μ lift against every monomorphism, even without chosen witnesses. [Projection and 013](https://github.com/higher-category-formalization/lean-formalizations/blob/d4fde70a2f05e80be04eddcb905d4fb3a6495766/LeanFormalizations/InfinityCosmos/TransposeCommonFace.lean#L217-L243) · [Relative lifting](https://github.com/higher-category-formalization/lean-formalizations/blob/d4fde70a2f05e80be04eddcb905d4fb3a6495766/LeanFormalizations/InfinityCosmos/TransposeCommonFace.lean#L310-L362) · [Review #4494](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4494#issuecomment-8094422161)
- With both triangles free, [Shared #1028](https://github.com/higher-category-formalization/lean-formalizations/pull/1028) identifies the finite stage with the pullback of (α, ω) and (β, τ) over μ. Each leg is a Kan fibration when its triangle hom and the counit hom are quasicategories. Reassembly requires equality of the whole 013 triangles. Matching rims alone is insufficient. [Fibrations](https://github.com/higher-category-formalization/lean-formalizations/blob/d4fde70a2f05e80be04eddcb905d4fb3a6495766/LeanFormalizations/InfinityCosmos/FiniteCommonPullback.lean#L61-L118) · [Pullback](https://github.com/higher-category-formalization/lean-formalizations/blob/d4fde70a2f05e80be04eddcb905d4fb3a6495766/LeanFormalizations/InfinityCosmos/FiniteCommonPullback.lean#L153-L199) · [Review #4496](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4496#issuecomment-8094552650)

- [Shared #1031](https://github.com/higher-category-formalization/lean-formalizations/pull/1031) exchanges (α, ω) with (β, τ) in the enriched opposite and preserves the common face for arbitrary parameters.
- Suppose both triangle identities have witnesses. These need not extend together. [Shared #1033](https://github.com/higher-category-formalization/lean-formalizations/pull/1033) pulls the transpose calculation back along α. Given a family of μ, one can extend (α, ω) relative to any simplicial subfamily. Hence the finite restriction to the left triangle β is a trivial fibration (`trivial_leftProjection`). Here α may vary.
- [Shared #1035](https://github.com/higher-category-formalization/lean-formalizations/pull/1035) fixes β and projects to α. Its fiber is the joint tetrahedron space with both diagrams intact. From any starting lift over β, projecting paths that end over a prescribed α to paths of right triangles lifts against all monomorphisms.
- [Shared #1043](https://github.com/higher-category-formalization/lean-formalizations/pull/1043) gives the [finite path test](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1600). Fix β and assume a right triangle exists. The space of extensions with the right triangle free is contractible. Choose any extension with right triangle α₀. Extensions at a prescribed α exist exactly when there is a path from α₀ to α relative to the triangle boundary. The joint tetrahedron space and this path space receive trivial fibrations from the same space of paths of extensions. The two maps also compare higher paths.
- [Shared #1047](https://github.com/higher-category-formalization/lean-formalizations/pull/1047) compares the finite restriction to the pair of triangle spaces with the diagonal on the loop space of eligible counits at ε. Fix compatible representatives. A section over the left triangle determines both coordinates and makes the comparison squares commute strictly.
- [Shared #1049](https://github.com/higher-category-formalization/lean-formalizations/pull/1049) gives the path test in the direction from the prescribed α to α₀. A coherent interval interchanges endpoints. Its use over the previous trace gives trivial fibrations to the simultaneous extension space and to this path space, including when both are empty.

For CSS → qCat, [Shared #1018](https://github.com/higher-category-formalization/lean-formalizations/pull/1018) and [Shared #1020](https://github.com/higher-category-formalization/lean-formalizations/pull/1020) lift the two triangles and both tetrahedra along row zero relative to an arbitrary subfamily, with fixed unit and counit. The full walking-adjunction restriction in [#1767](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1767) and interpreted Rzk proof transfer remain open.

For eligible unit and counit representatives, let W be the space of paths from the selected counit to the given one. [Shared #1070](https://github.com/higher-category-formalization/lean-formalizations/pull/1070) compares the finite restriction to the diagonal W → W × W, allowing W to be empty. The right coordinate can be chosen freely among equivalences. The left coordinate is induced. For prescribed triangles [Shared #1071](https://github.com/higher-category-formalization/lean-formalizations/pull/1071) identifies the space of extensions with a path space between the resulting two points of W up to simplicial homotopy equivalence. [Shared #1073](https://github.com/higher-category-formalization/lean-formalizations/pull/1073) compares W across models even for independently chosen sections. The coherent nerve gives equivalences and row zero gives lifts against all monomorphisms.

#### Comparing fixed unit and counit representatives

For a fixed pair of opposing arrows, take the space of compatible pairs of unit and counit representatives. [Both projections](https://github.com/higher-category-formalization/lean-formalizations/pull/1228) to the eligible spaces are Kan fibrations and give bijections on connected components. Fix a unit. The strict fiber is the entire matching component of the counit space. Fixing a counit gives the dual statement. Both the zero-row and coherent-nerve comparisons on these fibers admit simplicial homotopy inverses. Contractibility of the individual fibers remains a separate question.

[Changing the two arrows by isomorphisms](https://github.com/higher-category-formalization/lean-formalizations/pull/1205) gives transport on the joint space. Once source transport is given, the [space of choices](https://github.com/higher-category-formalization/lean-formalizations/pull/1209) of target transport **together with** a comparison homotopy is contractible. A [coherent adjunction family restricts](https://github.com/higher-category-formalization/lean-formalizations/pull/1146) to compatible pairs. The extension problem for prescribed pairs remains open. All these results are in Lean. They supply no additional interpretation of Rzk proofs.

#### Toward the walking adjunction

For fixed object labels, [Shared #1074](https://github.com/higher-category-formalization/lean-formalizations/pull/1074) gives the comparison for attaching a single enriched cell while the source family and target diagram both vary. [Shared #1076](https://github.com/higher-category-formalization/lean-formalizations/pull/1076) treats simultaneous attachments, including repeated labels. [Shared #1078](https://github.com/higher-category-formalization/lean-formalizations/pull/1078) extends a prescribed bottom lift through continuous well-ordered compositions when every successor admits the required lifts.

[Shared #1088](https://github.com/higher-category-formalization/lean-formalizations/pull/1088) combines these steps for a supplied relative cell complex of walking hom attachments along monomorphisms. At each fixed object assignment the full comparison is a Joyal fibration for local isofibrations with quasicategory homs between the target images. Under local lifting against all monomorphisms the same lifting holds globally without fibrancy assumptions. The object-varying comparison in Lemma 4.4.2 and the actual filtration of the walking adjunction remain open.

For [Riehl–Verity, §§3.1.7–8](https://raw.githubusercontent.com/emilyriehl/emilyriehl.github.io/6465dc10f67e79a6025fd2508d0a6a3b32c830a2/files/adjunctions.pdf#page=18), [Shared #1081](https://github.com/higher-category-formalization/lean-formalizations/pull/1081) proves that the interval representation is faithful and hits exactly the maps preserving the two endpoints. [Shared #1082](https://github.com/higher-category-formalization/lean-formalizations/pull/1082) proves that deleting adjacent equal letters terminates at a unique word. Successive substitutions and reductions agree with a single composite substitution followed by reduction. [Shared #1084](https://github.com/higher-category-formalization/lean-formalizations/pull/1084) constructs the category in each degree. A string starts at its codomain and ends at its domain. The alternating inequalities determine the direction at the final letter. Composition writes the second arrow first and counts the shared endpoint once. [Shared #1091](https://github.com/higher-category-formalization/lean-formalizations/pull/1091) proves that pulling back levels and canceling matched pairs gives a nonempty strictly undulating arrow with the same signed endpoints. This action satisfies the simplicial identities. Inserting the common endpoint between two full words allows the two factors to reduce independently and proves compatibility with composition.

[Shared #1094](https://github.com/higher-category-formalization/lean-formalizations/pull/1094) constructs the walking adjunction as a small simplicial category in any common universe. Its four homs consist degreewise of exactly the strict words with the specified endpoints. The two faces of the unit word give the identity at + and the composite uf. The counit word goes from fu to the identity at −, in agreement with [equation (3.3.3), p. 827](https://raw.githubusercontent.com/emilyriehl/emilyriehl.github.io/6465dc10f67e79a6025fd2508d0a6a3b32c830a2/files/adjunctions.pdf#page=26). [Source note #4591](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4591) records the reversed subscripts in Example 3.1.11. [Shared #1104](https://github.com/higher-category-formalization/lean-formalizations/pull/1104) proves that Adj is a simplicial computad in the explicit sense of [Observation 2.1.5 and Proposition 3.1.10](https://raw.githubusercontent.com/emilyriehl/emilyriehl.github.io/6465dc10f67e79a6025fd2508d0a6a3b32c830a2/files/adjunctions.pdf#page=20). In every degree, composition gives a bijection from paths of atomic arrows to arrows with the given endpoints. The empty path represents an identity. Restriction along any epimorphism in the simplex category preserves atomicity. The relative filtration and the calculation of coherent witness fibers remain open.

[Shared #1107](https://github.com/higher-category-formalization/lean-formalizations/pull/1107) constructs the restriction of an enriched functor from Adj to the two arrows and the unit and counit edges. The four endpoints are given by the actual identities and composites in the target. The construction respects postcomposition. For any simplicial parameter and fixed object labels, including coincident labels, the corresponding family in the powered target restricts naturally along every parameter map. Evaluating either edge at any parameter simplex gives the original image of the corresponding generator. This defines the restriction used in [#1767](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1767). Its image and homotopy fibers remain open.

[Shared #1109](https://github.com/higher-category-formalization/lean-formalizations/pull/1109) gives a necessary condition for a family of boundaries to lie in the image. The two marked 2-arrows in [Example 3.1.11](https://raw.githubusercontent.com/emilyriehl/emilyriehl.github.io/6465dc10f67e79a6025fd2508d0a6a3b32c830a2/files/adjunctions.pdf#page=22) give two chosen triangle fillers over the original arrows, unit and counit. All six faces are checked, including the degenerate long edges. The choices are preserved under postcomposition and arbitrary changes of parameter. The converse and the calculation of the homotopy fibers remain open.

[Shared #1113](https://github.com/higher-category-formalization/lean-formalizations/pull/1113) identifies the two walking triangle fillers with the prescribed fillers of [#4292](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4292). In either direction the same two 2-simplices are retained. In any simplicially enriched ordinary category with quasicategorical homs between the two labels in both directions, these triangles exist exactly when the given arrows admit an adjunction with the prescribed unit and counit classes in the homotopy 2-category. In particular every enriched functor out of the walking adjunction induces such an adjunction, even when the two labels have the same image. Constructing a coherent extension still requires higher data.

[Shared #1116](https://github.com/higher-category-formalization/lean-formalizations/pull/1116) extracts the next compatibility from any coherent family. In [the last diagram on p. 823](https://raw.githubusercontent.com/emilyriehl/emilyriehl.github.io/6465dc10f67e79a6025fd2508d0a6a3b32c830a2/files/adjunctions.pdf#page=22), the two tetrahedra ω and τ have exactly the same second face μ. Their other faces recover the two whiskered triangles, the degenerate counit and the two halves of the counit square. All choices are retained under arbitrary changes of parameter. Thus a prescribed pair of triangle fillers in the image must admit tetrahedra with a common face. The converse and the homotopy fibers remain open.

[Shared #903](https://github.com/higher-category-formalization/lean-formalizations/pull/903) moved the RV-specific modules to the optional `RiehlVerity` target. Import `RiehlVerity` to access the combined library. Declaration namespaces are unchanged.

[Shared #1118](https://github.com/higher-category-formalization/lean-formalizations/pull/1118) identifies compatible marked tetrahedra over two fixed triangle fillers with the vertices of [the joint extension space](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4311). The two full projections recover ω and τ, and the projection to the common face recovers μ. This bijection requires no fibrancy assumption. When the endomorphism hom carrying the counit is a quasicategory, the two horns admit compatible fillers exactly when the missing faces of any separate fillings lie in the same connected component of the space of triangles with fixed boundary. A coherent extension with the given triangles therefore forces this component test to pass. This comparison concerns vertices.

[Shared #1096](https://github.com/higher-category-formalization/lean-formalizations/pull/1096) identifies the cuts of a walking arrow at internal signs and gives the unique factors at each cut. [Shared #1098](https://github.com/higher-category-formalization/lean-formalizations/pull/1098) recovers the unique preimage of a degeneracy from the omitted level. [Shared #1099](https://github.com/higher-category-formalization/lean-formalizations/pull/1099) computes each vertex by counting crossings. For consecutive subintervals, [Shared #1100](https://github.com/higher-category-formalization/lean-formalizations/pull/1100) proves that clipping the levels and keeping one copy of each run computes the actual simplicial restriction. [Shared #1102](https://github.com/higher-category-formalization/lean-formalizations/pull/1102) reconstructs a unique normal word from two compressed views exactly when their binary traces agree. To deduce the Segal comparison one still needs to relate the views to the interval cuts and check strict alternation and endpoints of the reconstructed word.

### Pullbacks and comma objects (BR-5a)

<details>
<summary>Interval cotensors and comma constructions</summary>

The weak arrow property transports along fibered equivalences. Pullbacks along isofibrations have the weak universal property. Inverses in the homotopy 2-category detect representable equivalences. Together with right properness, the [pullback comparison](https://github.com/higher-category-formalization/lean-formalizations/pull/642) establishes invariance under objectwise equivalences of commuting cospans with corresponding isofibration legs.

Pulling the interval cotensor back along the ordered pair of functors constructs the [comma object](https://github.com/higher-category-formalization/lean-formalizations/pull/643). Its projection is an isofibration. Maps from a parameter object classify pairs of maps with an actual interval arrow between their composites.

In any ∞-cosmos, the identity cospan recovers the arrow object. The induced comma map is an equivalence, isofibration or trivial fibration when the three vertical maps of a strictly commuting cospan comparison have that property ([Elements 3.4.4–5](https://github.com/higher-category-formalization/lean-formalizations/pull/648)). The weak universal property [classifies span maps](https://github.com/higher-category-formalization/lean-formalizations/pull/651) up to isomorphism over both legs by their pasted 2-cells. The comma object of two elements is [discrete](https://github.com/higher-category-formalization/lean-formalizations/pull/656) in the sense that all its representables are Kan. For isofibrations over C × B, the weak comma property gives [uniqueness up to fibered equivalence](https://github.com/higher-category-formalization/lean-formalizations/pull/657) and [transports along such equivalences](https://github.com/higher-category-formalization/lean-formalizations/pull/659).

[Brown factorization](https://github.com/higher-category-formalization/lean-formalizations/pull/664) (Elements 1.2.19) uses the walking isomorphism and stability of trivial fibrations under arbitrary pullback. Every functor factors as an equivalence followed by an isofibration, which is trivial exactly when the original functor is an equivalence. This [rectifies pseudo-commuting cospans](https://github.com/higher-category-formalization/lean-formalizations/pull/670). Oplax comma maps compose up to fibered isomorphism. With three vertical equivalences and invertible comparison cells, every realization of the prescribed paste is an equivalence. The chosen comparison lies over r × q in projection order (p₁,p₀) ([Exercises 3.4.ii–iv](https://github.com/higher-category-formalization/lean-formalizations/pull/672)).

[The sliced ∞-cosmos](https://github.com/higher-category-formalization/lean-formalizations/pull/1206) of isofibrations over an arbitrary base satisfies the full cosmos axioms. [Elements 3.5.8 and 4.1.1–2](https://github.com/higher-category-formalization/lean-formalizations/pull/1181) classify maps out of a right representation up to fibered isomorphism. A prescribed pair admits an adjunction exactly when the left and right comma representations are equivalent over their common base. The counit comparison acts by taking mates. The [components of the unit and counit](https://github.com/higher-category-formalization/lean-formalizations/pull/1213) are respectively initial and terminal in the corresponding comma objects. [Direct transposition](https://github.com/higher-category-formalization/lean-formalizations/pull/1145) proves preservation of limits by right adjoints and colimits by left adjoints, including internal shapes in a cartesian closed cosmos.

For [Elements 4.3.1](https://github.com/higher-category-formalization/lean-formalizations/pull/1239), a prescribed functor from the parameter object D to A gives a limit exactly when it right represents the category of cones over D × A. The [colimit criterion](https://github.com/higher-category-formalization/lean-formalizations/pull/1191) uses left representation of cocones over A × D. Both hold for simplicial shapes and, in a cartesian closed cosmos, internal shapes. Precomposing the family and its representing functor along any map into D preserves representability.

By [Elements 3.5.12 and 3.6.10](https://github.com/higher-category-formalization/lean-formalizations/pull/1241), a comma category for B → A ← C is right representable exactly when its projection to C admits a right adjoint with invertible counit. Equivalently it has a terminal element over C. The other projection of the section gives the representing functor C → B, and the restricted comma cell exhibits the absolute right lifting.

For [Elements 4.3.2–3](https://github.com/higher-category-formalization/lean-formalizations/pull/1242), a diagram has a limit precisely when its category of cones has a terminal element. A colimit corresponds to an initial element in the category of cocones. Each selected point supplies its own universal cell. For a family, terminality and initiality are taken in the enriched slice over the parameter object. These criteria cover simplicial and internal diagram shapes.

[Elements 3.6.14 and 4.1.3, 4.1.4 and 4.1.6](https://github.com/higher-category-formalization/lean-formalizations/pull/1253) connect these criteria to adjunctions. A functor f from B to A admits a right adjoint exactly when f ↓ A has a terminal element over A. Dually, an initial element of A ↓ f over A gives a left adjoint and conversely. An adjunction induces equivalences of comma objects over every pair of generalized elements. Specializing to points gives the forward comparison of internal mapping spaces. Detection from points alone remains open here.

</details>

<details>
<summary>Universal properties and comparisons of comma objects</summary>

An absolute right lifting through f can be named as a lifting through the codomain projection of f ↓ A with identity comparison. Conversely, the comparison of any such lifting is invertible, and projection to B recovers an absolute lifting through f. For the diagonal this applies to the comma model of cones. Identifying the projection with restriction from a simplicial join is a separate step.

[Elements 2.2.4, 2.2.i, 4.1.i and 4.3.13](https://github.com/higher-category-formalization/lean-formalizations/pull/1256) give two tests for initiality in an arbitrary ∞-cosmos. A point a of A is initial precisely when the constant at a is initial in Fun(X,A) for every X. The reverse implication evaluates at the simplicial unit to recover the unique 2-cell to each generalized element. Equivalently, the codomain projection a ↓ A → A is a trivial fibration. For terminality the corresponding test uses the domain projection A ↓ a → A. The comparison with the ordinary join slice is given by 4.3.14.

[Elements Exercises 3.6.iv and 4.3.i](https://github.com/higher-category-formalization/lean-formalizations/pull/1274) provide two ingredients of Theorem 4.4.12. Passing between a lift and its comma description preserves and reflects the condition that a square preserves that lift. A parameterized limit in A gives a pointwise limit in a diagram object of A. The cone is the powered cone followed by interchange. Both the diagram index and the limit shape may be simplicial or internal, with cartesian closure for internal powers. Theorem 4.4.12 remains open.

[Elements 4.3.7, 4.4.1 and 4.4.2](https://github.com/higher-category-formalization/lean-formalizations/pull/1276) supply the diagrams for loops and suspension. For a terminal element t of A, the identity of t is zero in the comma object t ↓ A. If t is already zero, the codomain projection to A is a trivial fibration. In a pointed object the chosen point and copoint cells admit representatives in the arrow cotensor. The outer horns glue two such arrows with a common domain for a span or a common codomain for a cospan. The corresponding family colimit and limit are additional hypotheses in 4.4.3.

[Elements Exercises 4.3.vii and 2.3.i](https://github.com/higher-category-formalization/lean-formalizations/pull/1281) construct nonempty finite products. In an ∞-cosmos, adjoining a terminal apex to a pair is right adjoint to keeping the two sources of a cospan. If A admits pullbacks, the composite with the cospan limit functor computes binary products. Binary products alone then give products indexed by any nonempty finite type. Both bracketings of a ternary product are right adjoint to the ternary diagonal and hence naturally isomorphic.

[Elements Definition 4.4.3](https://github.com/higher-category-formalization/lean-formalizations/pull/1283) uses a common zero object and chosen representatives of the point and copoint. Loops take the pullback of 0 → a ← 0 and suspension takes the pushout of 0 ← a → 0 when the corresponding family limit or colimit exists. The universal properties are equivalent to the slice criteria and restrict along every probe with the specified cells. The suspension–loops adjunction in 4.4.4 remains open.

[Elements Definition 4.3.6 and Exercise 4.3.iii](https://github.com/higher-category-formalization/lean-formalizations/pull/1285) give the adjunction between tensoring and cotensoring by a simplicial weight. At elements, each operation separately identifies the relevant mapping space up to equivalence with the power of the original mapping space. Successive tensors by I and J compute the tensor by I × J, and likewise for cotensors. Both orders compare to the same chosen product solution. In particular, the composite tensor functor is left adjoint to the composite cotensor functor in the same order.

[Elements Lemma 4.3.9](https://github.com/higher-category-formalization/lean-formalizations/pull/1287) realizes postcomposition by a family b ⇒ a as the composites of all sections of the left leg of a span over X × A. The left leg is a trivial fibration. The right leg is an isofibration and is trivial exactly for invertible cells. The fibered isomorphism class in the sliced cosmos agrees with the classification using both comma projections. This proof uses sliced Brown factorization. Identifying the apex with the specific triangle model in the printed proof remains separate.

[Elements Exercise 3.3.ii](https://github.com/higher-category-formalization/lean-formalizations/pull/1288) gives the weak universal property of a countable tower of isofibrations in any ∞-cosmos. From any probe, compatible maps to the stages factor uniquely through the limit. Compatible 2-cells between the projections of two given maps lift to a 2-cell between those maps. It is invertible exactly when all its projections are invertible. The result makes no uniqueness claim for the lifted 2-cell.

[Elements Exercise 3.3.iii](https://github.com/higher-category-formalization/lean-formalizations/pull/1289) shows that a natural transformation between towers of isofibrations that is an equivalence at each stage induces an equivalence between their limits. At each new stage one lifts a correction isomorphism along the bonding isofibration. This makes the chosen inverse images strictly compatible and allows the preceding lifting and detection results to supply both inverse constraints. The conclusion applies to the induced map for any choice of limiting cones.

[Elements Exercise 4.3.iv](https://github.com/higher-category-formalization/lean-formalizations/pull/1290) shows that the mapping space from any element a to a terminal element t is contractible. For any family of sources the corresponding projection is a trivial fibration. Every chosen center supports a coherent contraction. Under a cosmological functor, the center and the path are transported by the comma and cotensor comparisons. The zero-row and coherent-nerve tests check both equations in the CSS and qCat models. This gives no strict round-trip identity.

</details>

<details>
<summary>Pasting, slices and lifting properties</summary>

[Elements Definition 1.3.10](https://github.com/higher-category-formalization/lean-formalizations/pull/1291) tests whether an ∞-cosmos models (∞,1)-categories by asking whether the underlying quasicategory functor is a cosmological biequivalence. For any probe X, Fun(X,−) is cosmological. When X is terminal, replacing it by another terminal object preserves and reflects both local equivalence and essential surjectivity. The quasicategory cosmos satisfies both. Proposition 1.3.4 still requires both constructions on slices.

[Elements Exercise 4.1.ii](https://github.com/higher-category-formalization/lean-formalizations/pull/1292) compares two specified adjunctions f ⊣ u and f′ ⊣ u′. Given α from f′ to f, precomposing by α and transposing with the second unit is naturally isomorphic over A × B to transposing with the first unit and postcomposing by the mate from u to u′. Both vertical maps are equivalences. This works even for noninvertible α and for arbitrary representatives in the prescribed classes.

[Elements Exercise 4.2.ii](https://github.com/higher-category-formalization/lean-formalizations/pull/1293) computes the strict fiber of cone restriction in qCat. For each simplicial parameter T its families are extensions on the product of the cone with T, fixed along the whole base. In a quasicategory with freely assigned Boolean edge labels, the strict fiber over a point has 64 edges and Joyal’s slice has 32. This rules out a general simplicial isomorphism and leaves categorical equivalence open here.

[Elements Exercise 4.3.vi](https://github.com/higher-category-formalization/lean-formalizations/pull/1294) proves that swapping the two coordinates of a square preserves and reflects the pullback property in every ∞-cosmos. For a family of squares the swap exchanges the legs of its restricted cospan. The two involutions preserve every factorization test for the absolute right lifting in Definition 4.3.8. This requires no general existence of pullbacks.

[Elements Exercise 3.5.iii](https://github.com/higher-category-formalization/lean-formalizations/pull/1295) uses the specified comma comparisons in 3.5.3 and 3.5.6(iv) to reflect limits and colimits along fully faithful functors. This works for simplicially indexed families and, in a cartesian closed ∞-cosmos, internally indexed families. Preservation would require testing objects outside the image. In qCat a point includes fully faithfully into a discrete pair, but its image is neither terminal nor initial. The same inclusion fails both preservation tests for every empty simplicial shape.

[Elements Exercise 4.2.i](https://github.com/higher-category-formalization/lean-formalizations/pull/1296) computes the ordered join of Δ[m] and Δ[n] as Δ[m+n+1]. In the fat join each mixed k-simplex retains two full ordinal maps and a surjection from [k] to [1]. Restriction keeps both labels until the time map becomes constant, then selects the corresponding endpoint. Retractions onto the two ordinal blocks and the join color give a section of the comparison that respects both ends. A section alone does not establish categorical equivalence.

[Elements Exercise 4.3.v](https://github.com/higher-category-formalization/lean-formalizations/pull/1297) detects pullbacks by the unit of the adjunction between cospan restriction and right extension. A family d of squares is a pullback family exactly when the unit at d is invertible. Transposition turns the absolute lifting tests into postcomposition with components of the unit. The identity parameter detects invertibility by Yoneda. Given pullbacks for every family of cospans in the square formulation of 4.3.8, the identity family supplies the right adjoint.

[Elements Example 3.6.15](https://github.com/higher-category-formalization/lean-formalizations/pull/1298) represents the left comma object of cotensor restriction by the cotensor with the mapping cylinder. Attaching the codomain to the source end gives the displayed pushout and the dual pullback. A single parameterized diagram encodes the given absolute right lift and its natural transformation. Projection recovers an absolute lift with that diagram’s own cell.

[Elements Exercise 4.3.ii](https://github.com/higher-category-formalization/lean-formalizations/pull/1299) treats diagrams indexed by an internal ∞-category in a cartesian closed ∞-cosmos. A family admits a limit exactly when it lifts absolutely through the projection from cones. Every lifting cell is invertible and the lift can be made strict up to isomorphism of lifts. All limits and colimits of this shape correspond to fibered right and left adjoints over the internal diagram object.

[Elements Definition 4.3.8](https://github.com/higher-category-formalization/lean-formalizations/pull/1300) identifies both joins with the product square, including the two horn restrictions and both apices. Starting with adjoints to the diagonal, the construction gives pushout and pullback squares over arbitrary families. Invertibility of the counit detects pushout squares and invertibility of the unit detects pullback squares. For the needed cone comparisons one join factor is a point.

[Elements Corollary 4.3.5](https://github.com/higher-category-formalization/lean-formalizations/pull/1301) characterizes the existence of all limits of a given shape by a right adjoint to ordinary cone restriction in the enriched slice over the diagram object. The corresponding left adjoint for cocones characterizes all colimits. The equivalences with the two comma objects in that slice transport adjunctions in both directions.

[Elements Proposition 4.3.4](https://github.com/higher-category-formalization/lean-formalizations/pull/1303) tests a family of diagrams for a limit by lifting the family absolutely on the right through ordinary cone restriction. The comparison cell is always invertible. Lifting that isomorphism along restriction gives a strict representative over the same family and an isomorphism recovering the original cell.

[Elements Notation 4.2.6](https://github.com/higher-category-formalization/lean-formalizations/pull/1304) distinguishes the left vertex of a cone and the right vertex of a cocone. For either ordinary join, a single equivalence to the corresponding comma model preserves both diagram restriction and evaluation at that vertex. This supplies the two projection equations needed in Corollary 4.2.8.

</details>

<details>
<summary>Further comparisons and applications</summary>

[Elements Corollary 4.2.8](https://github.com/higher-category-formalization/lean-formalizations/pull/1306) gives comma squares for both ordinary joins with a point. The diagram and vertex projections together form an isofibration. Pulling back the same comparison along any family of diagrams gives an equivalence over the parameter and the vertex, ordered D × A for cones and A × D for cocones.

[Elements Corollary D.6.6](https://github.com/higher-category-formalization/lean-formalizations/pull/1308) identifies the point slices of a quasicategory X up to categorical equivalence over X. The map from X/x to the comma object for (id,x) preserves the free source strictly. The map from x/X to the comma object for (x,id) preserves the free target strictly. The first comparison follows from the second by reversing the interval and transporting the point and the pullbacks through opposites. The general diagram comparison in D.6.4 remains separate.

[Elements Exercise D.6.i](https://github.com/higher-category-formalization/lean-formalizations/pull/1310) compares the two mapping spaces of HTT §1.2.2 with the comma object of the same pair of points. For x and y in a quasicategory X, the fiber of X/y at x and the fiber of x/X at y are Kan complexes. Their maps to the common comma object admit simplicial homotopy inverses and preserve the underlying arrows.

[Elements Digression 4.3.14](https://github.com/higher-category-formalization/lean-formalizations/pull/1312) identifies terminal elements of a quasicategory A with final vertices in the sense of Joyal. The map selecting t is right adjoint to the unique map to the point precisely when the slice projection A/t → A lifts against all monomorphisms. Equivalently every positive-dimensional boundary ending at t has a filler. The proof compares the ordinary slice to the chosen enriched comma over A by keeping the free source.

[Elements Proposition F.1.1](https://github.com/higher-category-formalization/lean-formalizations/pull/1314) gives six equivalent tests at a fixed vertex t of a quasicategory A. The right adjunction to the unique functor is equivalent to existence of a unit invertible at t, triviality of the comma domain projection, contractibility of every internal mapping space into t, triviality of A/t → A, and filling all positive-dimensional boundaries ending at t. The unit can be kept unchanged. The underlying internal mapping space is isomorphic to the cylinder fiber with both endpoints fixed.

[Elements Lemma F.1.2](https://github.com/higher-category-formalization/lean-formalizations/pull/1315) reuses the relative boundary lift from #4739. In a pullback of quasicategories, compatible terminal points give a terminal point when one leg is a terminal-preserving isofibration. Fill the second component first, then prescribe its image exactly for the lift along the first leg. In particular a terminal point is terminal in the strict fiber over its image.

[Elements Exercise F.1.ii](https://github.com/higher-category-formalization/lean-formalizations/pull/1317) gives six equivalent criteria for an initial vertex t of any quasicategory A. The point is left adjoint to the unique functor precisely when there is a counit invertible at t, the native comma target projection is trivial, every internal mapping space out of t is contractible, the join undercategory t/A → A is a trivial fibration, or every positive-dimensional boundary starting at t has a filler. The comparison from the undercategory to the native comma preserves the target.

[Elements Exercise F.3.i](https://github.com/higher-category-formalization/lean-formalizations/pull/1319) treats the last step in the construction of a right adjoint section. Given a section u of p : B → A and a cylinder from the identity to up over p, two applications of the dimension-two lifting condition in (F.3.2) give both inverse triangles for the edge at ua. The inverse is the degenerate edge in B. The component projects to the degenerate edge at a in A. By D.4.19 the restricted cylinder represents an automorphism of u. The construction of u and the cylinder remain separate.

</details>

### Absolute liftings and cosmological functors (BR-5a)

Comma representations are invariant under equivalence in the enriched slice over the fixed base ([Elements 3.5.1–2](https://github.com/higher-category-formalization/lean-formalizations/pull/673)). The lifting is absolute exactly when the comparison realizing the prescribed pasting is the **forward arrow** of an equivalence in the homotopy 2-category of the enriched slice. This holds for [absolute right liftings over C × B](https://github.com/higher-category-formalization/lean-formalizations/pull/677) and [absolute left liftings over B × C](https://github.com/higher-category-formalization/lean-formalizations/pull/687) (Theorem 3.5.3 and its dual). Each converse recovers unique factorization at every test object. For the identity liftings, either variance is equivalent to full faithfulness on every representable homotopy category and to the [specified interval-to-comma equivalence](https://github.com/higher-category-formalization/lean-formalizations/pull/679) over A × A.

A cosmological functor transports the generic arrow, both comma legs and the classifying cell. The [transported comparison](https://github.com/higher-category-formalization/lean-formalizations/pull/683) realizes the image pasting. Thus it [preserves absolute right liftings](https://github.com/higher-category-formalization/lean-formalizations/pull/684) at all test objects of the target cosmos (Corollary 3.5.7, right case). Preservation of absolute left liftings and the general model comparison in [BR-5](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) remain open.

## Downstream & External Prior Art

- [01. Basic (∞,1)-Categories, Limits, Cofinality & Kan Extensions](01-infty-categories-basics.md)
- [02. Fibrations, Yoneda, Straightening/Unstraightening & Directed Univalence](02-fibrations-and-straightening.md)
- [05. Synthetic mathematics and proof transfer](synthetic-proof-transfer.md)
- **Optional external Lean prior art**: [External Lean 4 (∞,1)-Category & HTT Prior Art](../references/lean-infty-prior-art.md) (Mathlib4 $X^K$, `TauCeti` coherent nerve, `atoms-formal` Joyal model structure, `infinity-cosmos`).
