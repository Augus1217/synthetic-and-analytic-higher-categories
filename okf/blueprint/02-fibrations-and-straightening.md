---
type: blueprint-topic
title: 02. Fibrations, Yoneda, Straightening/Unstraightening & Directed Univalence
description: Covariant, contravariant, cartesian, and cocartesian fibrations; (∞,1)-Yoneda lemma; Straightening/Unstraightening (HTT Ch. 2–3); and synthetic Directed Univalence via amazing covariance and modalities.
track: fibrations
status: rzk-seeded
tags:
  - fibrations
  - yoneda
  - straightening-unstraightening
  - directed-univalence
  - amazing-covariance
updated: "2026-12-30"
refs_file: 02-fibrations-and-straightening.refs.yml
---

# 02. Fibrations, Yoneda, Straightening/Unstraightening & Directed Univalence

[Scope](#mathematical-scope) · [Models](#bilingual-correspondence) · [Cartesian wrappers](#htt-book-cartesian-wrappers) · [Slices](#relative-slice-comparisons-htt-proposition-2121) · [Mapping spaces](#from-coherent-homs-to-the-strict-point-fiber-source-audit-777) · [Dependencies](#dependencies--related) · [Declaration list](02-fibrations-and-straightening.refs.yml)

## Mathematical Scope

This is the central engine of both Lurie's *Higher Topos Theory* (Ch. 2–3) and synthetic $(\infty,1)$-category theory (RS17, GWB):
1. **Left/Right (Covariant/Contravariant) Fibrations** and closure properties (pullback, $\Sigma$, $\Pi$, shape extensions).
2. **Inner, Cartesian, and Cocartesian Fibrations** (Grothendieck fibrations of $\infty$-categories, base change, fiberwise equivalence criteria).
3. **$(\infty,1)$-Yoneda Lemma** and representable presheaves.
4. **Straightening / Unstraightening**:
   - Analytic (HTT Ch. 2–3): $\mathrm{LFib}(B) \simeq \mathrm{Fun}(B, \mathcal{S})$ and $`\mathrm{CoCart}(B) \simeq \mathrm{Fun}(B, \mathrm{Cat}_\infty)`$.
   - Synthetic (GWB). The fork packages directed univalence in `dua`, with `dirglue` as its forward map. The separate theorem `S-is-rezk-II` proves Rezk completeness of the internal universe of spaces. The [modal model](../open-problems/triangulated-modalities-and-directed-univalence.md) must interpret the tiny interval, `rar` and the modal rules together.

## Bilingual Correspondence

Each entry identifies the model and hypotheses for the Lean 4 target. Where available, the Rzk entry links the comparison to work in `rzk-shott` or `rzk-formalizations`.

<details>
<summary>Left fibrations, equivalences and relative slices</summary>

**Covariant / left fibrations & closures**

- **Rzk** — `is-covariant` (`08-covariant.rzk.md`), `is-covariant-ext` (`03-cub-covariant.rzk.md`)
- **Lean 4** — `leftFibrations`, `rightFibrations`, and both anodyne classes (HTT Def. 2.0.0.3)
- **Model** — Quasicategory / CSS
- **Hypotheses and notes** — Lean: arbitrary simplicial-set maps, with composition and base change for left/right fibrations. Rzk: `fix/covariant-closures` proves orthogonality and closure results.

**Nerves of functors cofibered in groupoids (HTT Proposition 2.1.1.3)**

- **Lean 4** — `cofiberedInGroupoids_iff_isLeftFibration_nerveMap`
- **Model** — Ordinary categories and simplicial sets
- **Hypotheses and notes** — The nerve map of an arbitrary ordinary functor is a left fibration exactly when there are lifts of base arrows from prescribed sources and the hom-set comparison is bijective.

**Reflection of equivalences (HTT Proposition 2.1.1.5)**

- **Lean 4** — `isIso_homMk_of_isLeftFibration`, `isIso_homMk_of_isRightFibration`
- **Model** — Quasicategories
- **Hypotheses and notes** — If the image of an edge under a left or right fibration is invertible in the target homotopy category, the edge is invertible in the source homotopy category. The right-fibration proof transports both inverse triangles through simplicial reversal.

**Lifting equivalences at a prescribed vertex (HTT Proposition 2.1.1.6)**

- **Lean 4** — `exists_equivalence_lift_at_target_of_isLeftFibration`, `exists_equivalence_lift_at_source_of_isRightFibration`
- **Model** — Quasicategories
- **Hypotheses and notes** — A base equivalence lifts to a prescribed target for a left fibration and from a prescribed source for a right fibration. Each lift is an equivalence and maps to the given edge after identifying the other vertex.

**Initial-endpoint prisms (HTT Proposition 2.1.2.6)**

- **Lean 4** — `isLeftFibration_iff_initialPrism`, `isLeftFibration_iff_initialEndpoint_pushoutProduct`
- **Model** — Simplicial sets
- **Hypotheses and notes** — Left horn inclusions, initial-endpoint prisms, and pushout-products of all monomorphisms with the initial endpoint have the same right lifting tests for arbitrary maps.

**Book comparison from the joined pushout (HTT Lemma 2.1.2.3)**

- **Lean 4** — **Proved**: `simplicialJoin_range_inf`, `simplicialJoin_isPushout`, `mono_of_isPushout_join`
- **Model** — Book `SSet`
- **Hypotheses and notes** — The joined ranges intersect in the image of the join of both maps. For monomorphisms their union realizes the pushout and the comparison into the ambient join is monic.

**Book join of a right horn and a standard boundary (HTT Lemma 2.1.2.3)**

- **Lean 4** — **Proved**: `standardHornBoundaryJoin_range_sup`, `standardHornBoundaryJoin_innerAnodyne`
- **Model** — Book `SSet`
- **Hypotheses and notes** — A right horn and any standard boundary give the joined horn with the same omitted index. The comparison is inner anodyne, including for the boundary of a vertex.

**Book anodyne joined pushouts (HTT Lemmas 2.1.2.3 and 2.1.2.4)**

- **Lean 4** — **Proved** `innerAnodyneExtensions_of_isPushout_rightAnodyne_join`, `innerAnodyneExtensions_of_isPushout_join_leftAnodyne`, `isLeftAnodyne_of_isPushout_leftAnodyne_join`
- **Model** — Book `SSet`
- **Hypotheses and notes** — With the other factor monic, the actual joined pushout arrow is inner anodyne for a right-anodyne first factor or a left-anodyne second factor, and left anodyne for a left-anodyne first factor. The existing right-horn theorem is a specialization.

**Book right lifting for relative overcategories (dual of the first assertion of HTT Proposition 2.1.2.1)**

- **Lean 4** — **Proved**: `isRightFibration_simplicialOvercategoryRelativeComparison`, `isRightFibration_simplicialOvercategoryRestrict`, `isRightFibration_simplicialOvercategoryFiberRestrict`
- **Model** — Book `SSet`
- **Hypotheses and notes** — For any diagram monomorphism over an inner fibration, the actual relative overcategory comparison is a right fibration. Restricting overcategories in a quasicategory and their strict fibers over a fixed vertex also gives right fibrations.

</details>

<details>
<summary>Undercategory fibers and homotopy invariance</summary>

**Book strict undercategory fibers and diagram restriction (HTT Lemma 2.4.5.1)**

- **Lean 4** — **Proved** `kanComplex_simplicialUndercategoryFiber`, `fibration_simplicialUndercategoryFiberRestrict`, `trivialKanFibrations_simplicialUndercategoryFiberRestrict_finalVertex`
- **Model** — Book `SSet`
- **Hypotheses and notes** — The actual strict vertex fibers are Kan for any diagram in a quasicategory. Same-ambient restriction along a monomorphism is a Kan fibration and restriction to the final vertex of any standard simplex is a trivial Kan fibration. The homotopy-equivalence conclusion for a fully faithful ambient change remains planned. [HCF #725](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/725)

**Book empty and standard-simplex cases of strict fiber change (HTT Lemma 2.4.5.1)**

- **Lean 4** — **Proved** `isIso_simplicialUndercategoryFiberPostcomp_of_isInitial`, `hasSimplicialHomotopyInverse_simplicialUndercategoryFiberPostcomp_iff_finalVertex`
- **Model** — Book `SSet`
- **Hypotheses and notes** — For an empty shape the actual comparison is an isomorphism. For a standard simplex in a quasicategory the actual comparison for any ambient map to a quasicategory is homotopy invertible exactly when its final-vertex comparison is. The point mapping-space implication from full faithfulness remains planned.

**Book point undercategory fibers and left mapping spaces (HTT Lemma 2.4.5.1)**

- **Lean 4** — **Proved** `simplicialUndercategoryPointFiberIsoLeftMappingSpace_postcomp`, `simplicialUndercategoryPointFiberChange_hasSimplicialHomotopyInverse_iff_leftMappingSpace`
- **Model** — Book `SSet`
- **Hypotheses and notes** — The actual point fibers identify with the shared left mapping spaces, and the comparison commutes with arbitrary ambient maps on both strict legs. In quasicategories it preserves and reflects homotopy invertibility. The coherent mapping-space comparison needed for full faithfulness remains planned.

**Homotopy invariance of Kan pullbacks (successor step of HTT Lemma 2.4.5.1)**

- **Lean 4** — **Proved** `hasSimplicialHomotopyInverse_pullbackMap_of_kanCospans`
- **Model** — Shared `SSet`
- **Hypotheses and notes** — A commuting map of Kan cospans that is a homotopy equivalence on all three objects induces a homotopy equivalence on the actual pullbacks if one corresponding leg in each cospan is a Kan fibration. The narrow module preserves the earlier common-base theorem and both projection lemmas. The actual Book application is proved in [HCF #745](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/745).

**Book fixed-vertex fibers over diagram pushouts (successor-step calculation in HTT Lemma 2.4.5.1 and its dual)**

- **Lean 4** — **Proved** `isPullback_simplicialUndercategoryFiberRestrictTo_of_isPushout`, `isPullback_simplicialOvercategoryFiberRestrict_of_isPushout`
- **Model** — Book `SSet`
- **Hypotheses and notes** — Actual same-ambient restriction sends any shape pushout to a strict pullback at a fixed vertex. The undercategory comparison is over the ambient simplicial set and preserves both strict legs. The fully faithful homotopy-equivalence conclusion remains planned.

**Book homotopy invariance over diagram pushouts (HTT Lemma 2.4.5.1)**

- **Lean 4** — **Proved** `hasSimplicialHomotopyInverse_simplicialUndercategoryFiberPostcomp_of_isPushout`
- **Model** — Book `SSet`
- **Hypotheses and notes** — Over an actual shape pushout, homotopy inverses on the two parts and their overlap give a homotopy inverse on the whole strict-fiber comparison when one overlap leg is monic. Both ambients are quasicategories. The source full-faithfulness implication and inverse-limit homotopy argument remain planned.

**Book strict fibers over diagram colimits (limit step of HTT Lemma 2.4.5.1)**

- **Lean 4** — **Proved** `isLimit_simplicialUndercategoryStrictFiberFunctor_of_isColimit`, `simplicialUndercategoryStrictFiberFunctorPostcomp_cocone_leg`
- **Model** — Book `SSet`
- **Hypotheses and notes** — The actual fixed-vertex fiber over the colimit of a small diagram in the ambient slice is the limit of its restrictions. Ambient change commutes with all cone legs. Homotopy invariance for countable Kan towers is proved in [HCF #752](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/752).

**Homotopy invariance of countable inverse limits (limit step of HTT Lemma 2.4.5.1)**

- **Lean 4** — **Proved** `hasSimplicialHomotopyInverse_limMap_of_kanTowers`
- **Model** — Shared `SSet`
- **Hypotheses and notes** — A levelwise simplicial homotopy equivalence between two countable towers of Kan complexes with Kan fibration transitions induces a homotopy equivalence on their actual inverse limits. The Book application by countable skeletal stages remains in [HCF #725](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/725).

**Book homotopy invariance over sequential colimits and coproducts (HTT Lemma 2.4.5.1)**

- **Lean 4** — **Proved** `hasSimplicialHomotopyInverse_simplicialUndercategoryFiberPostcomp_of_natColimit`, `hasSimplicialHomotopyInverse_simplicialUndercategoryFiberPostcomp_of_discreteColimit`
- **Model** — Book `SSet`
- **Hypotheses and notes** — Homotopy equivalences on the actual fixed-vertex fibers give a homotopy equivalence on the colimit diagram for a sequence of monomorphisms in quasicategories or for any small coproduct. Both comparisons use the actual ambient maps. Arbitrary shape induction is tracked in [HCF #759](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/759).

**Book reduction of strict-fiber homotopy equivalences to points (HTT Lemma 2.4.5.1)**

- **Lean 4** — **Proved** `hasSimplicialHomotopyInverse_simplicialUndercategoryFiberPostcomp_of_points`
- **Model** — Book `SSet`
- **Hypotheses and notes** — For a map of quasicategories and a fixed vertex, a homotopy inverse on each actual point-fiber comparison gives a homotopy inverse on the actual comparison for every small simplicial diagram. The coherent enrichment needed to deduce the point comparisons from HTT full faithfulness remains open in [HCF #725](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/725).

</details>

<details>
<summary>Sections, one-sided fibrations and Kan lifting</summary>

**Homotopy extension lifting (HTT Corollary 2.1.2.10)**

- **Lean 4** — `isLeftFibration_iff_initialEndpointComparison`
- **Model** — Simplicial sets
- **Hypotheses and notes** — A map is a left fibration exactly when its initial-endpoint pullback-hom comparison has the right lifting property against every boundary inclusion.

**Fiberwise homotopy of a section (HTT Proposition 2.1.2.11)**

- **Lean 4** — `isLeftAnodyne_of_section_fixedHomotopy`, `exists_fiberwiseHomotopy_section_not_leftAnodyne`
- **Model** — Book `SSet`
- **Hypotheses and notes** — The left-anodyne conclusion holds when the homotopy fixes the section throughout the interval. The literal statement is refuted over the standard point by the nerve of the multiplicative monoid of natural numbers. [HCF #355](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/355)

**Left–right duality (HTT Remark 2.0.0.7)**

- **Lean 4** — The Book uses the shared `leftFibrations_iff_op_rightFibrations` and `leftAnodyneExtensions_iff_op_rightAnodyneExtensions` through its `isLeftFibration_iff_leftFibrations` and companion predicate equivalences.
- **Model** — `SSet`
- **Hypotheses and notes** — Simplicial opposition reverses the horn index and exchanges the corresponding fibration and anodyne classes for arbitrary maps. The Book retains its public statements and both actual legs of the horn arrow isomorphism.

**Trivial Kan fibrations (HTT Example 2.0.0.2)**

- **Lean 4** — `trivialKanFibrations_llp_eq_monomorphisms`
- **Model** — `SSet`
- **Hypotheses and notes** — All boundary inclusions test trivial Kan fibrations, and their left orthogonal is exactly the monomorphisms.

**Simplicial factorizations (HTT Remark 2.0.0.6)**

- **Lean 4** — `hasSimplicialFunctorialFactorizations` (Book), `hasFunctorialFactorization_leftAnodyne_leftFibration` and `hasFunctorialFactorization_rightAnodyne_rightFibration` (Lean library)
- **Model** — `SSet`
- **Hypotheses and notes** — The Book gives all five functorial factorizations of arbitrary simplicial maps using the small-object argument.

**Kan and one-sided fibrations (HTT Example 2.0.0.1 and Definition 2.0.0.3)**

- **Lean 4** — `kanFibrations_eq_left_inf_right` (Lean library), `fibration_iff_isLeftFibration_and_isRightFibration` (Book)
- **Model** — `SSet`
- **Hypotheses and notes** — The Kan class is the intersection of the left and right classes. Both one-sided anodyne classes lie in the ordinary anodyne class.

**Detecting one-sided fibrations on simplices (CIS-2, Cisinski 5.2.7)**

- **Lean 4** — [Shared #927](https://github.com/higher-category-formalization/lean-formalizations/pull/927) `rightFibrations_iff_forall_simplexPullback`, `leftFibrations_iff_forall_simplexPullback`
- **Model** — Any map of simplicial sets
- **Hypotheses and notes** — A map is a right (respectively left) fibration exactly when every pullback projection to a standard simplex is one. The diagonal over the simplex solves both original lifting equations. [Independent review](https://github.com/higher-category-formalization/lean-formalizations/pull/927#pullrequestreview-6512585434).

**Ordinary anodyne generation and products (HTT Remark 2.1.2.8)**

- **Lean 4** — `anodyneExtensions_eq_saturation_oneSidedAnodyne`, `anodyneExtensions_pushoutProduct`
- **Model** — `SSet`
- **Hypotheses and notes** — The union of the two one-sided anodyne classes generates the ordinary anodyne class by weak saturation. Its actual Cartesian pushout-products with monomorphisms are ordinary anodyne.

**One-sided fibrations over Kan bases (HTT Lem. 2.1.3.3, CIS-2)**

- **Lean 4** — **Proved**: `fibration_of_leftFibrations_of_kanComplex`, `fibration_of_rightFibrations_of_kanComplex`
- **Model** — `SSet`
- **Hypotheses and notes** — Either one-sided lifting property gives Kan lifting over a Kan target. The proof fills the missing outer horns, including dimension one.

**Book Kan lifting over Kan bases (HTT Lemma 2.1.3.3)**

- **Lean 4** — **Proved**: `fibration_of_isLeftFibration_of_kanComplex`, `fibration_of_isRightFibration_of_kanComplex`
- **Model** — Book `SSet`
- **Hypotheses and notes** — A left fibration into a Kan complex is an ordinary Kan fibration on the original map. The proof lifts a single edge in the pullback-hom over a constant base edge and recovers both equations by adjunction. The right form follows by simplicial reversal.

</details>

<details>
<summary>Right mapping spaces and function-space comparisons</summary>

**Induced right mapping-space fibrations (HTT Lem. 2.4.4.1)**

- **Lean 4** — **Proved**: `rightFibrations_rightMappingSpaceMap`, `fibration_rightMappingSpaceMap`
- **Model** — `SSet`
- **Hypotheses and notes** — An ambient inner fibration induces a right fibration on the actual right mapping simplicial sets. For a quasicategory base, it is a Kan fibration. The enlarged inner lift preserves both fixed endpoints and the prescribed simplex in the base.

**Pullbacks of right mapping simplicial sets (HTT §2.4.4)**

- **Lean 4** — **Proved**: `rightMappingSpaceMapTo`, `isPullback_rightMappingSpaceMap`
- **Model** — `SSet`
- **Hypotheses and notes** — At the images of two specified vertices, an ambient simplicial pullback gives a pullback on actual right mapping simplicial sets. The ambient square identifies the base endpoints, and the two strict projections are induced by the ambient projections.

**Right mapping simplicial sets of standard simplices (HTT §1.2.2 and Proposition 2.4.4.2 proof)**

- **Lean 4** — **Proved**: `subsingleton_rightMappingSpace_stdSimplex`, `nonempty_rightMappingSpace_stdSimplex_vertices_iff`, `isTerminal_rightMappingSpace_stdSimplex`
- **Model** — `SSet`
- **Hypotheses and notes** — The fixed prefix and last point determine every joined ordinal map. A vertex exists exactly when the endpoints are ordered. In that case the actual right mapping simplicial set is terminal, including for the endpoints of the walking arrow.

**The cosimplicial collapsed cone for right mapping spaces (HTT §2.2.2, CIS-2)**

- **Lean 4** — **Proved** `rightMappingWeight`, `rightMappingSpaceSimplexEquiv`, `rightMappingSpaceSimplexEquiv_naturality`, `rightMappingSpaceSimplexEquiv_map`
- **Model** — `SSet`
- **Hypotheses and notes** — In Jⁿ the first block of the join collapses to the source and the final vertex marks the target. For any simplicial set, marked maps from Jⁿ present its right mapping simplices naturally in all simplex operators and ambient maps. This supplies the marked simplices used to construct the Q-realization comparison below.

**Natural comparison from Q-realization of right mapping spaces (HTT §2.2.4, CIS-2)**

- **Lean 4** — **Proved** `rightMappingCoherentWeight`, `rightMappingComparison`, `rightMappingComparison_generator`, `rightMappingComparison_naturality`
- **Model** — Simplicial realization with objects naturally identified with vertices
- **Hypotheses and notes** — Q takes the enriched Homs between the two realized marks of J. The comparison to the realized Hom applies the realization to each marked simplex and commutes with every ambient map. Its weak equivalence for quasicategories remains open.

**Transfer of induced mapping-space equivalences (HTT §1.2.2 and Corollary 4.2.1.8, CIS-2)**

- **Lean 4** — **Proved** `leftMappingSpaceToCylinderFiber_naturality`, `rightLeftMappingIso`, `rightLeftMappingIso_naturality`, `hasSimplicialHomotopyInverse_leftMappingSpaceMap_iff_rightMappingSpaceMap`
- **Model** — Ambient simplicial map between quasicategories and ordered vertices x, y
- **Hypotheses and notes** — Both comparisons with the same cylinder fiber are natural for all simplicial maps, with x at 0 and y at 1. For quasicategories the resulting isomorphism in the Kan homotopy category identifies the tests for simplicial homotopy invertibility of the two induced maps.

**Restriction of a right mapping-space fiber to an edge (HTT Proposition 2.4.4.2 proof)**

- **Lean 4** — **Proved**: `rightMappingSpaceEdgePoint_edge`, `isPullback_rightMappingSpaceMap_of_edge`
- **Model** — `SSet`
- **Hypotheses and notes** — Take the actual pullback along a specified edge and choose vertices above its endpoints. Their right mapping space gives the strict fiber over that same edge, with the original induced projection and the unique map to the point. The vertex equivalence recovers the specified edge.

**Kan fibers of one-sided fibrations (HTT §2.1.3, CIS-2)**

- **Lean 4** — **Proved**: `kanComplex_pullback_of_leftFibrations`, `kanComplex_pullback_of_rightFibrations`
- **Model** — `SSet`
- **Hypotheses and notes** — Pulling back a left or right fibration along any map from a Kan complex gives a Kan total space. A point as the test complex gives the actual Kan fiber over a vertex.

**Cartesian pushout-products of left-anodyne maps (HTT Cor. 2.1.2.7, CIS-2)**

- **Lean 4** — `leftAnodyneExtensions_cartesianPushoutProduct` (Lean library), `isLeftAnodyne_pushoutProduct` (Book)
- **Model** — `SSet`
- **Hypotheses and notes** — The actual Cartesian pushout-product of a monomorphism and a left-anodyne map is left anodyne. The regular pairing includes index-zero horns.

**Function-space comparisons of left fibrations (HTT Cor. 2.1.2.9, CIS-2)**

- **Lean 4** — `leftFibrations_internalHomComparison` and `rlp_monomorphisms_internalHomComparison_of_leftAnodyne` (Lean library), `isLeftFibration_pullbackHom` and `trivialKanFibrations_pullbackHom` (Book)
- **Model** — `SSet`
- **Hypotheses and notes** — For a monomorphic restriction the actual cotensor comparison is a left fibration. For a left-anodyne restriction it is a trivial Kan fibration and lifts against every simplicial monomorphism.

**Cartesian pushout-products of right-anodyne maps (dual of HTT Cor. 2.1.2.7, CIS-2)**

- **Lean 4** — **Proved**: `rightAnodyneExtensions_cartesianPushoutProduct`
- **Model** — `SSet`
- **Hypotheses and notes** — Reversing the actual Cartesian pushout and its two arms gives right anodyneness for a monomorphism paired with a right-anodyne map.

**Function-space comparisons of right fibrations (dual of HTT Cor. 2.1.2.9, CIS-2)**

- **Lean 4** — **Proved**: `rightFibrations_internalHomComparison`, `rlp_monomorphisms_internalHomComparison_of_rightAnodyne`
- **Model** — `SSet`
- **Hypotheses and notes** — For a monomorphic restriction the actual cotensor comparison is a right fibration. For a right-anodyne restriction it lifts against every simplicial monomorphism.

</details>

<details>
<summary>Cylinder lifting, vertex fibers and endpoint evaluation</summary>

**Standard-simplex cylinder collapse (HTT Lem. 2.1.3.4 proof, CIS-2)**

- **Lean 4** — **Constructed**: `standardSimplexCylinderCollapse`. **Proved**: `standardSimplexCylinderCollapse_endpoints`, `standardSimplexCylinderCollapse_initialEdge`
- **Model** — `SSet`
- **Hypotheses and notes** — The actual cylinder map is constant at the initial vertex on its lower endpoint and the identity on its upper endpoint. It sends the vertical edge over the initial vertex to the constant edge.

**Boundary-cylinder lifting over right fibrations (HTT Lem. 2.1.3.4 proof, CIS-2)**

- **Lean 4** — **Proved**: `rightAnodyneExtensions_terminalCylinderEndpoint`, `exists_cylinderLift_of_rightFibrations`, `exists_boundaryCylinderLift_of_rightFibrations`
- **Model** — `SSet`
- **Hypotheses and notes** — A prescribed upper lift extends over the actual collapsing boundary cylinder. The lower endpoint factors through the pullback over the initial vertex with both coordinates determined.

**Initial prism from a trivial vertex fiber (HTT Lem. 2.1.3.4 proof, CIS-2)**

- **Lean 4** — **Constructed**: `standardCylinderInitialPrism`. **Proved**: `exists_initialPrismLift_of_rightFibrations`, `hasLiftingProperty_boundaryZero_of_nonempty_fibers`
- **Model** — `SSet`
- **Hypotheses and notes** — A filler in the initial vertex fiber glues to the lifted boundary cylinder along its actual lower boundary. The lift covers the prescribed collapse on both arms. Nonempty vertex fibers handle the empty boundary of a vertex.

**Trivial vertex-fiber criterion for one-sided fibrations (HTT Lem. 2.1.3.4, CIS-2)**

- **Lean 4** — **Proved**: `hasLift_positiveBoundary_of_trivial_initialFiber`, `rlp_monomorphisms_of_rightFibrations_of_trivial_vertexFibers`, `rlp_monomorphisms_of_leftFibrations_of_trivial_vertexFibers`
- **Model** — `SSet`
- **Hypotheses and notes** — A positive-dimensional boundary lifts over a right fibration when the initial vertex fiber is trivial Kan. A left or right fibration with trivial Kan vertex fibers lifts against all simplicial monomorphisms.

**Contractible vertex fibers (HTT Lem. 2.1.3.4)**

- **Lean 4** — **Reused**: the Book proves `trivialKanFibrations_of_isLeftFibration_of_contractibleFibers` and its right-fibration dual from the shared vertex-fiber criterion.
- **Model** — `SSet`
- **Hypotheses and notes** — **Source-faithful**. Each strict vertex fiber is Kan. Its terminal map has a simplicial homotopy inverse exactly when it is a trivial Kan fibration. The regression covers a non-isomorphism left fibration with contractible fibers. [Book #197](https://github.com/higher-category-formalization/higher-topos-theory/pull/197) · [IAS HTT p. 66](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=84)

**Relative section spaces and shape restriction (HTT Prop. 2.1.3.1 proof, CIS-2)**

- **Lean 4** — **Constructed**: `sectionSpaceHomEquiv`, `sectionSpaceRestriction`. **Proved**: `isPullback_sectionSpaceRestriction`
- **Model** — `SSet`
- **Hypotheses and notes** — Maps into the strict fiber at a base diagram classify families of lifts. Shape restriction is a pullback of the actual cotensor comparison with both projections specified.

**Endpoint evaluation over a fixed edge (HTT Prop. 2.1.3.1 proof, CIS-2)**

- **Lean 4** — **Constructed**: `pointSectionSpaceIso`. **Proved**: `rlp_monomorphisms_edgeSectionEvaluation_source`, `fibration_edgeSectionEvaluation_target`
- **Model** — `SSet`
- **Hypotheses and notes** — Evaluations take values in the actual vertex pullback fibers. For a left fibration, source evaluation is trivial Kan and target evaluation is Kan.

**Source evaluation on cocartesian edge sections (HTT Lemma 5.4.7.15, proof step)**

- **Lean 4** — **Proved** `rlp_monomorphisms_cocartesianEdgeSectionSource`
- **Model** — A cocartesian fibration and a fixed base edge
- **Hypotheses and notes** — The full subcomplex of cocartesian sections evaluates at the source in the actual vertex fiber. The evaluation lifts against every simplicial monomorphism, including the empty boundary. The homotopy-pullback conclusion remains open. [Lean #722](https://github.com/higher-category-formalization/lean-formalizations/pull/722)

**Coherent homotopies between parallel lifts (CIS-2 edge transport)**

- **Lean 4** — **Proved**: `SSet.exists_coherentHomotopy_over_of_rlp_monomorphisms`
- **Model** — `SSet`
- **Hypotheses and notes** — Two lifts of a common base map through a trivial Kan fibration are coherently homotopic over the base. The existing coherent-section theorem specializes this result.

</details>

<details>
<summary>Edge transport and criteria for trivial fibrations</summary>

**Transport along an edge and independence of choices (HTT Prop. 2.1.3.1 proof, CIS-2)**

- **Lean 4** — **Proved**: `edgeSectionEvaluation_fst_eq_family`, `exists_section_edgeSectionEvaluation_source`, `exists_edgeTransport_coherentHomotopy_of_sections`
- **Model** — `SSet`
- **Hypotheses and notes** — Evaluating a section family agrees with endpoint restriction. A section of source evaluation defines the map to the target fiber. Any two choices give coherently homotopic maps.

**Coherent inverses of transport along an edge of a Kan fibration (HTT Prop. 2.1.3.1 forward, CIS-2)**

- **Lean 4** — **Proved**: `rlp_monomorphisms_edgeSectionEvaluation_target_of_rightFibrations`, `fibration_edgeSectionEvaluation_source_of_rightFibrations`, `exists_edgeTransport_coherentInverse_of_fibration`
- **Model** — `SSet`
- **Hypotheses and notes** — For a right fibration, target evaluation is trivial Kan and source evaluation is Kan. For a Kan fibration, a section of target evaluation gives a coherent homotopy inverse to any chosen source transport.

**Right homotopy extension criterion (dual of HTT Cor. 2.1.2.10, CIS-2)**

- **Lean 4** — **Proved**: `rightHornPrismClamp_lower`, `rightHorn_retract_terminalPrism`, `rightFibrations_iff_terminalEndpointComparison`
- **Model** — `SSet`
- **Hypotheses and notes** — Every right horn is a retract of its actual terminal-endpoint prism. Right fibrations are exactly the maps whose terminal-endpoint cotensor comparison lifts against all monomorphisms.

**Fixed-edge target evaluation criterion for Kan fibrations (HTT Prop. 2.1.3.1, CIS-2)**

- **Lean 4** — **Proved**: `rlp_monomorphisms_internalHomComparison_iff_sectionSpaceRestriction`, `rlp_monomorphisms_terminalEndpointComparison_iff_edgeSectionEvaluation`, `fibration_iff_rlp_monomorphisms_edgeSectionEvaluation_target`
- **Model** — `SSet`
- **Hypotheses and notes** — Actual pullback pasting reduces triviality of the cotensor comparison to restrictions over fixed diagrams. A left fibration is Kan exactly when all fixed-edge target evaluations lift against every simplicial monomorphism.

**Trivial Kan lifting from a simplicial homotopy inverse (HTT Prop. 2.1.3.1, CIS-2)**

- **Lean 4** — **Proved**: `exists_edge_in_fiber_of_parallel_image_edges`, `exists_fiberwiseHomotopy_of_section_of_fibration`, `rlp_monomorphisms_of_fibration_of_homotopyInverse`
- **Model** — `SSet`
- **Hypotheses and notes** — A Kan fibration with Kan domain and a simplicial homotopy inverse admits a strict section and a deformation over the base. Lifting the initial-endpoint prism solves every monomorphism lifting square.

**Edge transport characterization of Kan fibrations (HTT Prop. 2.1.3.1, CIS-2)**

- **Lean 4** — **Proved**: `rlp_monomorphisms_edgeSectionEvaluation_target_of_transport_inverse`, `hasSimplicialHomotopyInverse_edgeTransport_of_fibration`, `fibration_iff_edgeTransport_homotopyInverse`
- **Model** — `SSet`
- **Hypotheses and notes** — A left fibration is Kan exactly when every base edge admits a transport choice with a two-sided ordinary simplicial homotopy inverse. The converse makes each actual target evaluation trivial Kan.

**Homotopy-category transport criterion (HTT Prop. 2.1.3.1, CIS-2)**

- **Lean 4** — **Proved**: `KanHomotopyCategory.classOf_eq_iff_homotopy`, `KanHomotopyCategory.isIso_classOf_iff_hasSimplicialHomotopyInverse`, `KanHomotopyCategory.fibration_iff_isIso_edgeTransportClass`
- **Model** — `SSet`
- **Hypotheses and notes** — The category of Kan complexes has simplicial homotopy classes as its morphisms. A left fibration is Kan exactly when the choice-independent transport class over each edge is an isomorphism between the actual vertex fibers.

</details>

<details>
<summary>Gluing sections, cofinality and functorial transport</summary>

**Gluing of section families across the inner two-horn (HTT transport, CIS-2)**

- **Lean 4** — **Proved**: `sectionSpaceHomEquiv_comp_parameter`, `sectionSpaceHomEquiv_comp_restriction`, `exists_triangleFamily_of_leftFibrations`
- **Model** — `SSet`
- **Hypotheses and notes** — Compatible consecutive-edge families over any parameter extend across the whole base triangle in a left fibration. Family restriction computes by actual precomposition in the corresponding factor.

**Endpoint evaluations of a diagonal section family (HTT transport, CIS-2)**

- **Lean 4** — **Proved**: `edgeSectionEvaluationToTotal_comp`, `exists_diagonalEdgeSection_of_leftFibrations`
- **Model** — `SSet`
- **Hypotheses and notes** — Two compatible consecutive section families over a fixed base triangle give a diagonal family with both specified outer endpoint maps into the total space.

**Identity and composition of edge transport classes (HTT transport, CIS-2)**

- **Lean 4** — **Proved**: `KanHomotopyCategory.transportOnEdge_eq_of_sourceSection`, `KanHomotopyCategory.transportOnEdge_id`, `KanHomotopyCategory.transportOnEdge_comp`
- **Model** — `SSet`
- **Hypotheses and notes** — Transport between the actual Kan vertex fibers is independent of the source section. Degenerate edges give identity morphisms, and a base triangle gives the composition equation for its three edge classes.

**Transport functor on the homotopy category of the base (HTT transport, CIS-2)**

- **Lean 4** — **Proved**: `KanHomotopyCategory.leftFibrationTransportFunctor`, `KanHomotopyCategory.leftFibrationTransportFunctor_obj_mk`, `KanHomotopyCategory.leftFibrationTransportFunctor_map_homMk`
- **Model** — `SSet`
- **Hypotheses and notes** — Any left fibration gives a functor from the actual homotopy category of its base to the homotopy category of Kan complexes. It sends a vertex to its strict pullback fiber and an edge to its choice-independent transport class.

**Maps of section spaces over a fixed base (HTT transport, CIS-2)**

- **Lean 4** — **Proved**: `vertexFiberMap_comp`, `sectionSpaceHomEquiv_comp_postcompose`, `sectionSpacePostcompose_edgeSectionEvaluation`
- **Model** — `SSet`
- **Hypotheses and notes** — Maps over a common base induce maps of actual vertex fibers and fixed-diagram section spaces. Postcomposition computes on the actual uncurried families and commutes with both endpoint evaluations.

**Sections over simplices and colimits of shapes (CIS-2)**

- **Lean 4** — [Lean #714](https://github.com/higher-category-formalization/lean-formalizations/pull/714#pullrequestreview-6367319398) `rightAnodyneExtensions_stdSimplex_lastVertex`, `hasSimplicialHomotopyInverse_sectionSpacePostcompose_of_lastVertex` · [Lean #715](https://github.com/higher-category-formalization/lean-formalizations/pull/715#pullrequestreview-6367484361) `isLimit_sectionSpaceFunctor`
- **Model** — Simplicial sets over an arbitrary base
- **Hypotheses and notes** — [Cisinski 4.1.15–16](https://cisinski.app.uni-regensburg.de/CatLR.pdf#page=158). The last vertex is right anodyne in every dimension. For a map of right fibrations, a homotopy inverse on the last fiber suffices for one on sections over that simplex. For any target over the base, restriction sends slice colimits to limits, naturally in the target. The comparison with the exact section-space equivalences on arbitrary shapes remains open. The contravariant model is constructed below.

**Section-space gluing for cofinality (HTT §4.1, Book #1940 route G)**

- **Lean 4** — **Proved** `fibration_sectionSpaceRestriction` and `isLimitSectionSpaceCone`
- **Model** — Section spaces over fixed diagrams. The Kan restriction theorem assumes a right fibration and a monomorphism of shapes.
- **Hypotheses and notes** — Slice colimits give limits of the actual section-space restrictions, with pushout, coproduct and sequential cases. These are inputs to the skeletal cofinality argument used in HTT 4.2.3.14. [Book #272](https://github.com/higher-category-formalization/higher-topos-theory/pull/272)

**Cofinal nerve of the simplex category (HTT 4.2.3.14)**

- **Lean 4** — **Proved** `exists_isCofinal_nerve`
- **Model** — Any simplicial set $K$. The indexing category is small in the universe of $K$.
- **Hypotheses and notes** — The last-vertex map $N(\Delta/K)\to K$ is cofinal. Cofinality on standard simplices extends by skeletal induction and section-space gluing. The retraction through $`K_F`$ in 4.2.3.13 remains open. [Book #274](https://github.com/higher-category-formalization/higher-topos-theory/pull/274) · [Book #276](https://github.com/higher-category-formalization/higher-topos-theory/pull/276)

**Naturality of edge transport under maps of left fibrations (HTT transport, CIS-2)**

- **Lean 4** — **Proved**: `KanHomotopyCategory.sectionSpacePostcompose_edgeSourceEvaluation`, `KanHomotopyCategory.sectionSpacePostcompose_edgeTargetEvaluation`, `KanHomotopyCategory.transportOnEdge_natural`
- **Model** — `SSet`
- **Hypotheses and notes** — A map over a common base induces the actual maps between the named vertex fibers. Its strict endpoint squares give the naturality equation for transport in the homotopy category.

**Natural transformations of transport functors (HTT transport, CIS-2)**

- **Lean 4** — **Proved**: `KanHomotopyCategory.leftFibrationTransportNatTrans`, `KanHomotopyCategory.leftFibrationTransportNatTrans_app_mk`, `KanHomotopyCategory.leftFibrationTransportNatTrans_comp`
- **Model** — `SSet`
- **Hypotheses and notes** — Maps over a common base induce natural transformations of the actual transport functors. Their components are classes of strict fiber maps, and they preserve identity and vertical composition.

**Functoriality of transport on the slice of left fibrations (CIS-2)**

- **Lean 4** — **Proved**: `KanHomotopyCategory.leftFibrationsOverTransport`, `KanHomotopyCategory.leftFibrationsOverTransport_obj`, `KanHomotopyCategory.leftFibrationsOverTransport_map_app_mk`
- **Model** — `Over Y`, `SSet`
- **Hypotheses and notes** — The full subcategory of left fibrations over a fixed base maps to the functor category of transport diagrams. The construction computes objects and strict vertex-fiber components.

</details>

<details>
<summary>Cartesian and cocartesian edges, opposites and horn criteria</summary>

**Cocartesian edges and the left-fibration implication (HTT §2.4.2, CIS-2)**

- **Lean 4** — **Proved**: `cocartesianFibrations`, `isCocartesianEdge_of_leftFibrations`, `cocartesianFibrations_of_leftFibrations`
- **Model** — `SSet`
- **Hypotheses and notes** — The actual relative undercategory comparison defines the cocartesian edge condition. Each edge of a left fibration is cocartesian, and each base edge has a cocartesian lift with prescribed source.

**All-edge cocartesian criterion for left fibrations (dual of HTT Prop. 2.4.2.4, CIS-2)**

- **Lean 4** — **Proved**: `hasLiftingProperty_firstOuterHorn_of_relativeComparisons`, `hasLiftingProperty_leftOneHorn_iff_initialEndpoint`, `leftFibrations_iff_cocartesianFibrations_and_all_edges`
- **Model** — `SSet`
- **Hypotheses and notes** — A cocartesian fibration with every edge cocartesian is a left fibration, and conversely. The actual first outer horn pushout supplies all higher index-zero lifts, and lifting a prescribed source supplies the one-horn.

**Marked first outer horn criterion for a cocartesian edge (HTT §2.4.1, CIS-2)**

- **Lean 4** — **Proved**: `rlp_monomorphisms_relativeEndpointComparison_iff_hasLift_firstOuterHorn`, `isCocartesianEdge_iff_hasLift_firstOuterHorn`
- **Model** — `SSet`
- **Hypotheses and notes** — An edge is cocartesian exactly when each first outer horn marked on that edge lifts over the prescribed base simplex. Both lift equations and the empty boundary in dimension two are included.

**Invertible and degenerate cocartesian edges (HTT §2.4.1, CIS-2)**

- **Lean 4** — **Proved**: `isCocartesianEdge_of_invStruct`, `isCocartesianEdge_const`, `cocartesianFibrations_of_isTerminal`
- **Model** — `SSet`
- **Hypotheses and notes** — Along an inner fibration over a quasicategory, the two inverse triangles make an edge cocartesian. The degenerate edge supplies each prescribed-source lift over a terminal target.

**Base change of cocartesian edges and fibrations (HTT §2.4, CIS-2)**

- **Lean 4** — **Proved**: `isCocartesianEdge_of_isPullback`, `cocartesianFibrations_of_isPullback`
- **Model** — `SSet`
- **Hypotheses and notes** — Actual pullbacks preserve cocartesian edges and produce cocartesian outgoing lifts from each prescribed source over the new base. The morphism property is stable under base change.

**Composition of cocartesian edges and fibrations (HTT §2.4, CIS-2)**

- **Lean 4** — **Proved**: `isCocartesianEdge_comp`, `cocartesianFibrations_comp`, `cocartesianFibrations_of_isIso`
- **Model** — `SSet`
- **Hypotheses and notes** — Cocartesian edges for successive maps induce a cocartesian edge for the composite. Cocartesian fibrations compose, and all simplicial isomorphisms are cocartesian fibrations.

**Opposite duality of relative slice comparisons (HTT Prop. 2.1.2.1 and §2.4, CIS-2)**

- **Lean 4** — **Proved**: `joinExtensionsOpIso_postcomp`, `joinExtensionsRelativeComparisonOpIso`, `rlp_monomorphisms_relativeComparison_op_iff`
- **Model** — `SSet`
- **Hypotheses and notes** — Opposite exchanges the actual undercategory and overcategory relative comparisons by an arrow isomorphism. Both pullback projections commute, and all-monomorphism lifting transfers in both directions.

**Normalized cartesian edges (HTT Def. 2.4.1.1 and §2.4.1, CIS-2)**

- **Lean 4** — **Proved**: `leftJoinExtensionsRelativeComparisonIsoOfReindex`, `op_initialEndpoint_hom_eq_terminalEndpoint`, `isCocartesianEdge_iff_isCartesianEdge_op`
- **Model** — `SSet`
- **Hypotheses and notes** — Reindexing preserves both relative overcategory pullback projections. Standard-simplex reversal carries the initial coface to the terminal coface and transfers the cocartesian edge predicate to the actual cartesian predicate.

**Cartesian fibrations and right fibrations (HTT §2.4.2, CIS-2)**

- **Lean 4** — **Proved**: `cartesianFibrations`, `isCartesianEdge_of_rightFibrations`, `cartesianFibrations_of_rightFibrations`
- **Model** — `SSet`
- **Hypotheses and notes** — Cartesian fibrations lift each base edge with prescribed target. Every edge of a right fibration is cartesian, and the terminal one-horn gives the incoming lift with both strict equations.

**Opposite duality of cartesian and cocartesian fibrations (HTT Def. 2.4.2.1, CIS-2)**

- **Lean 4** — **Proved**: `opEdgeMap_endpoint`, `cocartesianFibrations_iff_op_cartesianFibrations`
- **Model** — `SSet`
- **Hypotheses and notes** — Reversal exchanges both represented endpoints, matching prescribed-source and prescribed-target lifts with their exact base edges. A simplicial map is cocartesian exactly when its opposite is cartesian.

**Ambient transport of cartesian edges (HTT Def. 2.4.1.1 and §2.4.1, CIS-2)**

- **Lean 4** — **Proved**: `leftJoinExtensionsRelativeComparisonIsoOfAmbient`, `opEdgeMap_opEdgeMap_hom`, `isCartesianEdge_iff_isCocartesianEdge_op`
- **Model** — `SSet`
- **Hypotheses and notes** — An ambient isomorphism transports the actual relative overcategory comparison and both pullback projections. Canonical double reversal identifies cartesianness with cocartesianness of the represented opposite edge.

**Marked last outer horn criterion (HTT §2.4.1, CIS-2)**

- **Lean 4** — **Proved**: `firstOuterHornInitialEdge_opHornIso_inv_left`, `op_firstOuterHorn_iff_hasLift_lastOuterHorn`, `isCartesianEdge_iff_hasLift_lastOuterHorn`
- **Model** — `SSet`
- **Hypotheses and notes** — An edge is cartesian exactly when each last outer horn marked on its actual final edge lifts over the prescribed base simplex. Reversal transfers the specific square in both directions.

**Inverse edges and the Cartesian mark (HTT Prop. 2.4.1.5 and Cor. 2.4.1.6, CIS-2)**

- **Lean 4** — **Proved**: `invStruct_iff_isCartesianEdge_and_invStruct_map`, `isCartesianEdge_iff_invStruct_of_isTerminal`
- **Model** — `SSet`
- **Hypotheses and notes** — An edge along an inner fibration over a quasicategory admits inverse triangles exactly when it is Cartesian and its image admits inverse triangles. For the terminal projection the Cartesian mark detects the inverse triangles.

</details>

<details>
<summary>Cartesian triangles, cancellation and relative overcategories</summary>

**Cartesian triangle cancellation over arbitrary simplicial bases (HTT Prop. 2.4.1.7, CIS-2)**

- **Lean 4** — **Proved counterexample**: `exists_innerFibration_cartesian_triangle_cancellation_counterexample`
- **Model** — `SSet`
- **Hypotheses and notes** — A monomorphic inner fibration between two subcomplexes of `Δ[3]` has a triangle whose second and composite edges are Cartesian. Its first edge fails a marked last outer two-horn.

**Cone extension over a triangle in a quasicategory (HTT Prop. 2.4.1.7 proof, CIS-2)**

- **Lean 4** — **Proved**: `surjective_vertices_triangle_overcategory_restrict_long`, `surjective_vertices_triangle_overcategory_restrict_first`
- **Model** — `SSet`
- **Hypotheses and notes** — Each actual cone vertex over the first or long edge extends to a cone vertex over the full triangle. Both comparisons are the actual join restrictions at vertices.

**Trivial Kan lifting reflected by vertex-surjective base change (HTT Prop. 2.4.1.7 proof, CIS-2)**

- **Lean 4** — **Proved**: `rlp_monomorphisms_of_rightFibrations_of_surjective_vertex_base_change`
- **Model** — `SSet`
- **Hypotheses and notes** — A right fibration lifts against all monomorphisms if its actual pullback along a map surjective on vertices has that property. The proof compares the strict fibers at a vertex and a chosen lift.

**Relative overcategory restriction over a fixed ambient diagram (HTT Prop. 2.4.1.7 proof, CIS-2)**

- **Lean 4** — **Proved**: `isPullback_leftJoinExtensionsRelativeComparison_baseChange`, `leftJoinExtensionsRestrictTo_comp`
- **Model** — `SSet`
- **Hypotheses and notes** — The restriction of the actual relative overcategories over the fixed diagram is a pullback of the relative comparison. Successive join-extension restrictions agree with restriction along their composite.

**Gluing relative overcategories over a fixed parameter (HTT Prop. 2.4.1.7 proof, CIS-2)**

- **Lean 4** — **Proved**: `isPullback_relativeOvercategoryRestrictions_of_isPushout`
- **Model** — `SSet`
- **Hypotheses and notes** — A pushout of diagram shapes gives a pullback of the actual relative overcategory restrictions over the fixed parameter. Both projections keep the specified diagrams and parameter maps.

**Cancellation of trivial Kan lifting along right fibrations (HTT Prop. 2.4.1.7 proof, CIS-2)**

- **Lean 4** — **Proved**: `rlp_monomorphisms_of_rightFibrations_of_rlp_comp`, `rlp_monomorphisms_of_rlp_precomp`
- **Model** — `SSet`
- **Hypotheses and notes** — Cancel a trailing all-monomorphism lifting map when the leading map is a right fibration. Cancel a leading all-monomorphism lifting map by first lifting the boundary.

**Long-edge inclusion of a standard triangle (HTT Prop. 2.4.1.7 proof, CIS-2)**

- **Lean 4** — **Proved**: `leftAnodyneExtensions_longEdgeTwoSimplex`, `rlp_monomorphisms_leftJoinExtensionsRelativeComparison_longEdge`
- **Model** — `SSet`
- **Hypotheses and notes** — The coface omitting vertex 1 is left anodyne. Relative overcategory restriction along this coface over an inner fibration lifts against all simplicial monomorphisms.

**Base change of relative overcategory restrictions over a fixed parameter (HTT Prop. 2.4.1.7 proof, CIS-2)**

- **Lean 4** — **Proved**: `isPullback_relativeOvercategoryRestrictionWithParameter`, `isPullback_relativeOvercategoryParameterMap`, `rlp_monomorphisms_relativeOvercategoryRestrictionWithParameter_iff`
- **Model** — `SSet`
- **Hypotheses and notes** — Two actual pullback squares identify the normalized restriction and the map to its comparison target. A vertex-surjective parameter preserves and reflects all-monomorphism lifting for monomorphic diagram restrictions over an inner fibration.

**Cartesian triangle cancellation over a quasicategory (corrected HTT Prop. 2.4.1.7, CIS-2)**

- **Lean 4** — **Proved**: `isCartesianEdge_first_iff_long_of_isCartesianEdge_last`
- **Model** — `SSet`
- **Hypotheses and notes** — Over a quasicategory base, an inner fibration with Cartesian last edge has Cartesian first edge exactly when its long edge is Cartesian. The base hypothesis gives the two cone-vertex extensions required by the relative comparison. The unrestricted source statement has a checked counterexample in #625.

**Cocartesian triangle cancellation over a quasicategory (dual of corrected HTT Prop. 2.4.1.7, CIS-2)**

- **Lean 4** — **Proved**: `isCocartesianEdge_last_iff_long_of_isCocartesianEdge_first`
- **Model** — `SSet`
- **Hypotheses and notes** — Over a quasicategory base, an inner fibration with cocartesian first edge has cocartesian last edge exactly when its long edge is cocartesian. The actual opposite triangle reverses the two short cofaces.

</details>

<details>
<summary>Smooth maps, presheaves and cellular attachments</summary>

**Smooth maps (HTT §4.1.2, CIS-2)**

- **Lean 4** — **Proved**: `smoothMaps`, `smoothMaps_comp`, `smoothMaps_of_isPullback`
- **Model** — `SSet`
- **Hypotheses and notes** — The actual slice pullback functor along a smooth map preserves right-anodyne arrows. Smoothness contains isomorphisms and is stable under composition and arbitrary base change.

**Smooth product projections (HTT §4.1.2, CIS-2)**

- **Lean 4** — **Proved**: `smoothMaps_terminal_from`, `smoothMaps_prod_fst`, `smoothMaps_prod_snd`
- **Model** — `SSet`
- **Hypotheses and notes** — Products with a fixed simplicial set preserve right-anodyne maps. Every terminal map and both binary product projections are smooth.

**Smoothness of the simplicial opposite (HTT §4.1.2 and Remark 2.0.0.7, CIS-2)**

- **Lean 4** — **Proved**: `opSlicePullbackIso`, `smoothMaps_op_iff_preserves_leftAnodyne`
- **Model** — `SSet`
- **Hypotheses and notes** — Simplicial reversal commutes with the actual slice pullback. The opposite is smooth exactly when pullback along the original map preserves left-anodyne arrows.

**Right adjoint to presheaf slice pullback (HTT §4.1.2 prerequisite, CIS-2)**

- **Lean 4** — **Proved**: `presheafSlicePullbackIso`, `presheafSlicePullback_isLeftAdjoint`
- **Model** — Type-valued presheaves on a small site in the same universe
- **Hypotheses and notes** — Pullback corresponds to restriction along postcomposition on categories of representables. Right Kan extension gives a right adjoint.

**Exact cylinder endpoint unions (Cisinski Rem. 2.4.9, CIS-2)**

- **Lean 4** — **Proved** by `mono_union_of_isPullback`, `isPullback_coprod_desc` and `mono_cylinderBoundaryUnion`.
- **Model** — Type-valued presheaves
- **Hypotheses and notes** — The two endpoint pullbacks give the actual joint boundary pullback. The actual single-endpoint and joint pushout comparisons are monomorphisms. This supplies the boundary inclusions for the relative cylinder in 5.1.4. [Shared #1060](https://github.com/higher-category-formalization/lean-formalizations/pull/1060)

**Fixed-boundary homotopy (Cisinski Prop. 5.1.4, CIS-2)**

- **Lean 4** — **Proved** by `boundaryHomotopic_equivalence` and `boundaryHomotopic_iff_of_cylinder`.
- **Model** — Presheaves with mono cofibrations
- **Hypotheses and notes** — The actual collapse of the cylinder on the boundary gives a good cylinder in the induced model under the boundary. It identifies the original witnesses with left homotopies there and proves independence of the chosen exact cylinder. [Shared #1067](https://github.com/higher-category-formalization/lean-formalizations/pull/1067)

**Skeleta of Eilenberg–Zilber presheaves (Cisinski Def. 1.3.5, CIS-2)**

- **Lean 4** — **Proved** by `isGreatest_skeletonLT`, `existsUnique_skeletonLTMap` and `boundaryIsoSkeletonLT_hom_ι`.
- **Model** — Presheaves on an Eilenberg–Zilber category
- **Hypotheses and notes** — The actual skeleton is the largest subpresheaf whose sections at or above the strict degree bound are internally degenerate. Its map is uniquely determined by the inclusions, and the representable boundary comparison commutes with the actual inclusions. [Shared #1087](https://github.com/higher-category-formalization/lean-formalizations/pull/1087)

**Representable boundaries and degenerate sections (Cisinski 1.3.7 and Lem. 5.1.6, CIS-2)**

- **Lean 4** — **Proved** by `boundary_isGreatest_proper` and `eq_of_degenerate_of_boundaryHomotopic`.
- **Model** — Presheaves on an Eilenberg–Zilber category
- **Hypotheses and notes** — The actual boundary is the greatest proper sieve of a representable and has the prescribed smaller-degree arrows. Two boundary-homotopic degenerate sections are equal. [Shared #1075](https://github.com/higher-category-formalization/lean-formalizations/pull/1075)

**Relative cellular attachments (Cisinski Thm. 1.3.8, CIS-2)**

- **Lean 4** — **Proved** by `isPushout_relativeCellAttach` and `isPullback_relativeCellAttach`.
- **Model** — Presheaves on an Eilenberg–Zilber category
- **Hypotheses and notes** — The actual coproduct of the missing nondegenerate representables attaches along the coproduct of their boundaries. The same square is a pullback, an input to the minimal model argument. [Shared #1093](https://github.com/higher-category-formalization/lean-formalizations/pull/1093)

</details>

<details>
<summary>Minimal models, dependent products and smoothness</summary>

**Maximal thin subpresheaves (Cisinski Thm. 5.1.7, first Zorn argument, CIS-2)**

- **Lean 4** — **Proved** for the first Zorn argument by `exists_maximalThin_with_boundaryRepresentatives`.
- **Model** — Fibrant presheaves on an Eilenberg–Zilber category with an exact cylinder
- **Hypotheses and notes** — Every section whose actual boundary factors through the maximal thin subpresheaf has a representative there in its ambient boundary homotopy class. [Shared #1097](https://github.com/higher-category-formalization/lean-formalizations/pull/1097)

**Minimal models of Eilenberg–Zilber presheaves (Cisinski Thm. 5.1.7, CIS-2)**

- **Lean 4** — **Proved** by `exists_minimalModel` and `exists_minimalModel_with_relativeDeformationRetraction`.
- **Model** — Fibrant presheaves with the source exact cylinder
- **Hypotheses and notes** — The actual minimal subpresheaf is fibrant and its inclusion is a trivial cofibration. The deformation homotopy is fixed on the subpresheaf and the cell extension keeps the specified moving boundary. [Shared #1105](https://github.com/higher-category-formalization/lean-formalizations/pull/1105) · [Source correction #4278](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4278)

**Retractions onto minimal models (Cisinski Prop. 5.1.8, CIS-2)**

- **Lean 4** — **Proved** by `trivialFibration_of_minimalModel_retraction` and `exists_trivialFibration_retraction_of_minimalModel`.
- **Model** — Fibrant Eilenberg–Zilber presheaves with the source model and exact cylinder
- **Hypotheses and notes** — Every retraction of the minimal-model inclusion is a trivial fibration. Actual boundary lifts imply lifts against every monomorphism. [Shared #1108](https://github.com/higher-category-formalization/lean-formalizations/pull/1108)

**Rigidity of minimal presheaves under identity homotopy (Cisinski Lem. 5.1.9, CIS-2)**

- **Lean 4** — **Proved** by `isIso_of_homotopy_from_id_of_minimal`.
- **Model** — Minimal Eilenberg–Zilber presheaves with the source model and exact cylinder
- **Hypotheses and notes** — An endomorphism homotopic to the identity is an isomorphism. Degree induction and the actual boundaries give injectivity and surjectivity with the two specified stages of the cylinder. [Shared #1111](https://github.com/higher-category-formalization/lean-formalizations/pull/1111)

**Weak equivalences between minimal presheaves (Cisinski Prop. 5.1.10, CIS-2)**

- **Lean 4** — **Proved** by `isIso_of_weakEquivalence_between_minimal`.
- **Model** — Minimal Eilenberg–Zilber presheaves with the source model and exact cylinder
- **Hypotheses and notes** — A weak equivalence between minimal complexes is an isomorphism. A homotopy inverse gives two invertible composites by the rigidity lemma. [Shared #1114](https://github.com/higher-category-formalization/lean-formalizations/pull/1114)

**Equivalent criteria for minimal presheaves (Cisinski Thm. 5.1.11, CIS-2)**

- **Lean 4** — **Proved** by `minimality_tfae`.
- **Model** — Fibrant Eilenberg–Zilber presheaf with the source model and exact cylinder
- **Hypotheses and notes** — Minimality is equivalent to the isomorphism criteria for trivial fibrations out of the presheaf, trivial cofibrations from fibrant objects into it, and weak equivalences in either direction with a minimal complex. [Shared #1117](https://github.com/higher-category-formalization/lean-formalizations/pull/1117)

**Eilenberg–Zilber structure on categories of elements (Cisinski Ex. 1.3.3, CIS-2)**

- **Lean 4** — **Proved** by `EilenbergZilber.costructuredArrow` and `EilenbergZilber.mem_boundary_costructuredArrow_iff`.
- **Model** — Presheaves on Eilenberg–Zilber categories
- **Hypotheses and notes** — The actual category of elements inherits the two classes and degree under projection. Its representable boundary is detected by the underlying arrow. This supplies the shape and boundary for the slice definition of minimal fibrations. [Shared #1120](https://github.com/higher-category-formalization/lean-formalizations/pull/1120)

**Admissible fibrant classes and weak equivalences (Cisinski 5.1.12–13, CIS-2)**

- **Lean 4** — **Proved** by `IsAdmissibleFibrantClass`, `IsAdmissibleFibrantClass.mem_iff_of_presheafWeakEquivalence` and `fibrationClass_mem_iff_of_weakEquivalence_over`.
- **Model** — Presheaves on a small site with mono cofibrations
- **Hypotheses and notes** — A weak equivalence preserves and reflects membership of fibrant objects in an admissible class. The actual slice model supplies the fixed-base step of 5.1.21. [Shared #1054](https://github.com/higher-category-formalization/lean-formalizations/pull/1054)

**Trivial fibrations extend along cofibrations (Cisinski Lem. 5.1.20, CIS-2)**

- **Lean 4** — **Proved** by `exists_presheaf_trivialFibrations_extension_of_mono`.
- **Model** — Presheaves on a small site with monomorphisms as cofibrations
- **Hypotheses and notes** — The actual right adjoint to slice pullback extends the given trivial fibration. The pullback square has the given fibration and cofibration as its original sides. The construction supplies the extension step used in 5.1.21 and 5.2.10. [Shared #889](https://github.com/higher-category-formalization/lean-formalizations/pull/889)

**Simplicial dependent product (HTT §4.1.2 prerequisite, CIS-2)**

- **Lean 4** — **Proved**: `simplicialSlicePullback_isLeftAdjoint`
- **Model** — Simplicial sets in an arbitrary universe
- **Hypotheses and notes** — Actual slice pullback has a right adjoint by transport of the presheaf adjunction across the universe-lifted simplex category.

**Right-horn test for smoothness (HTT §4.1.2, CIS-2)**

- **Lean 4** — **Proved**: `smoothMaps_iff_rightHornPullbacks`
- **Model** — `SSet`
- **Hypotheses and notes** — Smoothness holds exactly when pullback preserves each right horn over the base. The reverse implication uses the simplicial dependent product to transfer slice lifting.

</details>

<details>
<summary>Covariant mapping simplices and their vertex fibers</summary>

**Covariant mapping simplex (HTT §3.2.2 and §4.1.2, CIS-2)**

- **Lean 4** — **Proved**: `covariantMappingSimplex`, `covariantMappingSimplexProjection`
- **Model** — `SSet`
- **Hypotheses and notes** — A simplex over a monotone base simplex takes its fiber value at the first vertex. Restriction applies the diagram arrow from the old first vertex to the new one.

**Base change of the covariant mapping simplex (HTT §3.2.2, CIS-2)**

- **Lean 4** — **Proved**: `covariantMappingSimplexMap`, `isPullback_covariantMappingSimplexMap`
- **Model** — `SSet`
- **Hypotheses and notes** — Restriction of the covariant diagram along any simplex operator gives the actual pullback of the original mapping simplex.

**Smoothness of the covariant mapping simplex projection (HTT §4.1.2, CIS-2)**

- **Lean 4** — **Proved**: `rightAnodyneExtensions_covariantMappingSimplex_horn`, `smoothMaps_covariantMappingSimplexProjection`
- **Model** — `SSet`
- **Hypotheses and notes** — A right horn pulls back to a right-anodyne map by the pushout from the starting fiber. Arbitrary simplex base change gives the right-horn criterion for the projection.

**Strict vertex fibers of the covariant mapping simplex (HTT §3.2.2, CIS-2)**

- **Lean 4** — **Proved**: `covariantMappingSimplexZeroIso`, `covariantMappingSimplexVertexFiberIso`, `covariantMappingSimplexVertexFiberIso_inv_fst`
- **Model** — `SSet`
- **Hypotheses and notes** — The actual pullback over vertex `i` is isomorphic to the diagram value at `i`. The inverse inserts simplices constantly over `i` and preserves their fiber coordinates in the total space.

**First-face gluing of the covariant mapping simplex (HTT §3.2.2, CIS-2)**

- **Lean 4** — **Proved**: `covariantMappingSimplexInitialProductMap`, `isPushout_covariantMappingSimplex_of_face_zero_le_range`, `isPushout_covariantMappingSimplex_firstCoface`
- **Model** — `SSet`
- **Hypotheses and notes** — The product with the initial fiber glues by an actual pushout along any monic base whose range contains the face opposite zero. On the first coface the right arm is the inclusion of the tail mapping simplex.

**Functoriality of the covariant mapping simplex in diagrams (HTT §3.2.2, CIS-2)**

- **Lean 4** — **Proved**: `covariantMappingSimplexDiagramMap`, `covariantMappingSimplexMap_diagramMap`, `covariantMappingSimplexInitialProductMap_diagramMap`
- **Model** — `SSet`
- **Hypotheses and notes** — A natural transformation acts in the fiber coordinate at the first vertex. The map is over the standard simplex, respects identity and composition, and commutes with base change and the initial product map.

**Categorical equivalences of covariant mapping simplices (HTT §3.2.2, CIS-2)**

- **Lean 4** — **Proved**: `categoricalEquivalences_covariantMappingSimplexDiagramMap`
- **Model** — `SSet`
- **Hypotheses and notes** — A natural transformation with categorical-equivalence components induces a categorical equivalence of mapping simplices. The proof compares the actual first-coface pushouts and uses product stability and induction on the tails.

**Marked edges of the covariant mapping simplex (HTT §3.2.2, CIS-2)**

- **Lean 4** — **Proved**: `covariantMappingSimplexMarkedEdges`, `covariantMappingSimplexMap_mem_markedEdges_iff`, `covariantMappingSimplexDiagramMap_mem_markedEdges`
- **Model** — `SSet`
- **Hypotheses and notes** — An edge is marked when its fiber coordinate at its first vertex is degenerate. All degenerate total edges are marked. Base change preserves and reflects this marking, and maps induced by diagram transformations preserve it.

**Quasi-equivalence of a covariant mapping simplex over a point (HTT §3.2.2, CIS-2)**

- **Lean 4** — **Proved**: `covariantMappingSimplexFiberComparison`, `IsCovariantMappingSimplexQuasiEquivalence`, `categoricalEquivalences_covariantMappingSimplexFiberComparison_zero_iff`
- **Model** — `SSet`
- **Hypotheses and notes** — The comparison to a cocartesian fibration sends marked edges to cocartesian edges and induces categorical equivalences of actual strict fibers. Over the point, the fiber condition is equivalent to categorical equivalence of the comparison.

</details>

<details>
<summary>Restriction, gluing and initial cylinders</summary>

**Restriction of a covariant mapping simplex comparison (HTT §3.2.2, CIS-2)**

- **Lean 4** — **Proved**: `covariantMappingSimplexComparisonRestriction`, `covariantMappingSimplexComparisonRestriction_carriesMarked`, `IsCovariantMappingSimplexQuasiEquivalence.restriction_cocartesian`
- **Model** — `SSet`
- **Hypotheses and notes** — Each simplex operator defines an actual comparison to the strict pullback, with formulas on both projections. The new target projection is a cocartesian fibration and the comparison carries marked edges to cocartesian edges.

**Restriction of a covariant mapping simplex quasi-equivalence (HTT §3.2.2, CIS-2)**

- **Lean 4** — **Proved**: `covariantMappingSimplexRestrictionVertexFiberIso`, `covariantMappingSimplexFiberComparison_restriction`, `IsCovariantMappingSimplexQuasiEquivalence.restriction`
- **Model** — `SSet`
- **Hypotheses and notes** — The strict fiber comparison at each restricted vertex agrees with the original comparison at its image via the canonical pullback isomorphism. Thus all quasi-equivalence conditions persist under every simplex operator.

**Pushout gluing for simplicial pullback comparisons (HTT §3.2.2, CIS-2)**

- **Lean 4** — **Proved**: `simplicialPullbackComparisonNatTrans`, `categoricalEquivalences_simplicialPullbackComparison_of_isPushout`
- **Model** — `SSet`
- **Hypotheses and notes** — For a commuting triangle over a simplicial base, the actual pullback comparison is natural in the base test and preserves categorical equivalence across pushouts over the base with one monic attaching leg.

**Colimits of simplicial pullback comparisons (HTT §3.2.2, CIS-2)**

- **Lean 4** — **Proved**: `categoricalEquivalences_simplicialPullbackComparison_of_isCofan`, `categoricalEquivalences_simplicialPullbackComparison_of_isColimit_sequence`
- **Model** — `SSet`
- **Hypotheses and notes** — Categorical equivalences of the actual pullback comparisons for input tests give categorical equivalences at their coproduct, including the empty coproduct, and at sequential colimits of tests with arbitrary transition maps.

**Simplex tests for simplicial pullback comparisons (HTT Prop. 3.2.2.8, CIS-2)**

- **Lean 4** — **Proved**: `categoricalEquivalences_simplicialPullbackComparison_iff_simplex_tests`
- **Model** — `SSet`
- **Hypotheses and notes** — The actual pullback comparisons of a commuting triangle are categorical equivalences over every test of the base if and only if they are so over all standard simplices mapping to it.

**Detecting covariant mapping simplex base-change equivalences (HTT §3.2.2, CIS-2)**

- **Lean 4** — **Proved**: `covariantMappingSimplexComparisonRestriction_arrowIso`, `categoricalEquivalences_covariantMappingSimplexComparison_iff_restrictions`, `IsCovariantMappingSimplexQuasiEquivalence.categoricalEquivalence_pointPullback`
- **Model** — `SSet`
- **Hypotheses and notes** — The reindexed mapping simplex comparisons detect categorical equivalence after arbitrary base change. A quasi-equivalence induces a categorical equivalence on each actual point pullback.

**Coordinates of covariant mapping simplex marked edges (HTT §3.2.2, CIS-2)**

- **Lean 4** — **Proved**: `covariantMappingSimplexMarkedEdgeEquiv`, `covariantMappingSimplexMarkedEdgeEquiv_source`, `covariantMappingSimplexMarkedEdgeEquiv_target`
- **Model** — `SSet`
- **Hypotheses and notes** — The actual marked edges over each base edge correspond to vertices of its initial diagram value. Their sources are those vertices and their targets are the images under the diagram transition.

**Initial-edge and opposite-face gluing (HTT §3.2.2, CIS-2)**

- **Lean 4** — **Proved**: `initialEdgeFaceComparison`, `innerAnodyneExtensions_initialEdgeFaceComparison`
- **Model** — `SSet`
- **Hypotheses and notes** — The pushout of the initial edge and the face opposite vertex zero along their common vertex maps to the full standard simplex by an inner-anodyne map.

**Initial-edge approximation of a covariant mapping simplex (HTT §3.2.2, CIS-2)**

- **Lean 4** — **Proved**: `covariantMappingSimplexInitialEdgeApproximation`, `covariantMappingSimplexInitialEdgeComparison`, `innerAnodyneExtensions_covariantMappingSimplexInitialEdgeComparison`
- **Model** — `SSet`
- **Hypotheses and notes** — Replacing the initial product arm by the product with the edge-and-face pushout preserves the actual tail arm and compares to the full mapping simplex by an inner-anodyne map.

**Initial cylinder attachment of a covariant mapping simplex (HTT §3.2.2, CIS-2)**

- **Lean 4** — **Proved**: `covariantMappingSimplexTailAttachment_eq_initialTransition`, `isPushout_covariantMappingSimplexInitialEdgeCylinder`, `covariantMappingSimplexInitialCylinderMap_comparison`
- **Model** — `SSet`
- **Hypotheses and notes** — The approximation attaches the initial edge cylinder to the tail mapping simplex along its final endpoint via the first diagram transition. The comparison sends the cylinder to the full mapping simplex over the actual initial edge.

**Monomorphic first transition for a covariant mapping simplex (HTT §3.2.2, CIS-2)**

- **Lean 4** — **Proved**: `exists_mono_firstTransition_covariantMappingSimplex`
- **Model** — `SSet`
- **Hypotheses and notes** — Every positive-dimensional diagram admits a replacement with monic first transition. The comparison lifts against all simplicial monomorphisms at every vertex, is an isomorphism outside vertex one, and induces a categorical equivalence of the actual mapping simplices.

**Initial cylinder boundary of a covariant mapping simplex (HTT §3.2.2, CIS-2)**

- **Lean 4** — **Proved**: `mono_covariantMappingSimplexInitialCylinderMap`, `mono_covariantMappingSimplexInitialCylinderBoundary`
- **Model** — `SSet`
- **Hypotheses and notes** — A monic first transition makes the actual cylinder and the product of the initial diagram value with the two-endpoint boundary embed in the approximation. The final endpoint attaches through the initial strict vertex fiber of the tail.

</details>

<details>
<summary>Simplicial enriched collages</summary>

**Simplicial enriched collage (HTT §3.2.2, CIS-2)**

- **Lean 4** — **Constructed**: `SimplicialEnrichedCollage`, `mixedEdge`, `mixedEdge_precomp`
- **Model** — `EnrichedCategory SSet`
- **Hypotheses and notes** — The forward mixed hom is the target hom out of the image of the source object. The reverse mixed hom is initial. Precomposition with the mixed edge acts as the identity on homs into the target block.

**Enriched collage endpoint square (HTT §3.2.2, CIS-2)**

- **Lean 4** — **Constructed**: `identityCollageMap`, `targetInclusion_comp_identityCollageMap`, `mixedEdge_identityCollageMap`
- **Model** — `EnrichedCategory SSet`
- **Hypotheses and notes** — The identity collage maps to the collage of the functor, fixing the source block and applying the functor to the target block. The target endpoint square commutes, and the map preserves the distinguished mixed edge.

**Enriched collage bridge naturality (HTT §3.2.2, CIS-2)**

- **Lean 4** — **Proved**: `mixedEdge_postcomp`, `mixedEdge_precomp_map`, `mixedEdge_postcomp_map`
- **Model** — `EnrichedCategory SSet`
- **Hypotheses and notes** — Postcomposition by the bridge gives the functor on source homs. Both bridge equations persist under any outgoing enriched functor, giving naturality on full simplicial homs in the identity case.

**Enriched collage descent (HTT §3.2.2, CIS-2)**

- **Lean 4** — **Constructed**: `desc`, `sourceInclusion_comp_desc`, `targetInclusion_comp_desc`, `mixedEdge_desc`
- **Model** — `EnrichedCategory SSet`
- **Hypotheses and notes** — A unit-graded transformation from the source functor to the target functor composed with the attaching map gives an enriched functor on the collage. It restricts to both functors and sends each mixed edge to the given component.

**Enriched collage functor classification (HTT §3.2.2, CIS-2)**

- **Lean 4** — **Proved**: `bridgeTransform`, `desc_bridgeTransform`, `collageFunctorEquiv`
- **Model** — `EnrichedCategory SSet`
- **Hypotheses and notes** — Restriction to the two blocks and evaluation on the bridges give a bijection with pairs of enriched functors and a unit-graded transformation from the first to the composite of the attaching map with the second. The inverse is enriched descent.

**Strict enriched collage endpoint pushout (HTT §3.2.2, CIS-2)**

- **Lean 4** — **Proved**: `identityCollageMap_comp_desc`, `existsUnique_endpointPushout`
- **Model** — `EnrichedCategory SSet`
- **Hypotheses and notes** — Compatible enriched functors from the identity collage and the target category to an arbitrary enriched category extend uniquely to the collage of the attaching functor. Both restrictions are strict equalities.

**Enriched identity collage as an interval product (HTT §3.2.2, CIS-2)**

- **Lean 4** — **Proved**: `identityCollageFst`, `identityCollageSnd`, `mixedEdge_identityCollageProjections`, `existsUnique_identityCollageProduct`
- **Model** — `EnrichedCategory SSet`
- **Hypotheses and notes** — The projections exhibit the identity collage of any simplicial category as its strict product with the thickening of the two-element ordinal. The bridge projects to the identity and the forward interval arrow.

</details>

<details>
<summary>Cartesian base change, factoring and fiber comparisons</summary>

**All-edge cartesian criterion for right fibrations (HTT Prop. 2.4.2.4 (1)–(2), CIS-2)**

- **Lean 4** — **Proved**: `rightFibrations_iff_cartesianFibrations_and_all_edges`
- **Model** — `SSet`
- **Hypotheses and notes** — A cartesian fibration with every edge cartesian is right, and conversely. The terminal one-horn supplies prescribed-target lifting and the local final-edge criterion fills higher last horns.

**Ambient transport of cartesian fibrations (HTT Def. 2.4.2.1, CIS-2)**

- **Lean 4** — **Proved**: `cartesianFibrations_iff_ambient_iso`, `cartesianFibrations_iff_op_cocartesianFibrations`
- **Model** — `SSet`
- **Hypotheses and notes** — Ambient isomorphisms preserve and reflect prescribed-target cartesian lifts. A simplicial map is cartesian exactly when its actual opposite is cocartesian.

**Cartesian base change (HTT Prop. 2.4.1.3 (2) and Prop. 2.4.2.3 (2), CIS-2)**

- **Lean 4** — **Proved**: `isCartesianEdge_of_isPullback`, `cartesianFibrations_of_isPullback`
- **Model** — `SSet`
- **Hypotheses and notes** — An actual pullback preserves the cartesian marking of an edge from its image and preserves cartesian fibrations. The existing morphism property is stable under base change.

**Cartesian composition and cancellation (HTT Prop. 2.4.1.3 (3) and Prop. 2.4.2.3 (1), (3), CIS-2)**

- **Lean 4** — **Proved**: `isCartesianEdge_comp`, `isCartesianEdge_of_isCartesianEdge_comp`, `isCartesianEdge_comp_iff`, `cartesianFibrations_comp`, `cartesianFibrations_of_isIso`
- **Model** — `SSet` (inner fibration `p` and arbitrary `q` for cancellation/iff)
- **Hypotheses and notes** — A cartesian edge with cartesian image is cartesian for the composite, and conversely when `p` is an inner fibration ([Lean #690](https://github.com/higher-category-formalization/lean-formalizations/pull/690)). Cartesian fibrations compose and include isomorphisms.

**Strict fibers of relative overcategories (HTT Prop. 2.4.2.4, CIS-2)**

- **Lean 4** — **Proved**: `rightFibrations_leftJoinExtensionsRelativeProjection`, `isPullback_leftJoinExtensionsRelativeFiberProjection`, `kanComplex_leftJoinExtensionsRelativeFiber`
- **Model** — `SSet`
- **Hypotheses and notes** — The actual relative projection over an inner fibration is right. Its strict slice fiber is Kan whenever the corresponding ambient pullback fiber is Kan, over any simplicial base.

**Cartesian edge comparison at a slice vertex (HTT Def. 2.4.1.1 and Prop. 2.4.2.4, CIS-2)**

- **Lean 4** — **Proved**: `iteratedOvercategoryIso_hom_postcomp`, `iteratedRelativeProjectionIso`, `isCartesianEdge_iff_rlp_iteratedRelativeProjection`
- **Model** — `SSet`
- **Hypotheses and notes** — The actual iterated overcategory isomorphism intertwines postcomposition and both relative pullback projections. For a point diagram, the relative projection at its cone vertex detects the Cartesian mark on the represented edge.

**Strict vertex-fiber comparison for Cartesian edges (HTT Prop. 2.4.4.3, reduced form)**

- **Lean 4** — **Proved**: `isPCartesianEdge_iff_hasSimplicialHomotopyInverse_cartesianEdgeFiberComparison`. The lemma `trivialKanFibrations_cartesianEdgeFiberComparison` gives the forward implication for arbitrary simplicial maps.
- **Model** — `SSet` with an inner fibration into a quasicategory for the equivalence
- **Hypotheses and notes** — **Source-faithful** for the reduced form reached in the proof. For each vertex of the source quasicategory, the map on strict fibers is over that vertex, using the projection of the relative comparison target through the target-vertex overcategory. [Book #197](https://github.com/higher-category-formalization/higher-topos-theory/pull/197) · [IAS HTT pp. 131–132](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=149)

**Homotopy Cartesian square for Cartesian edges (HTT Prop. 2.4.4.3)**

- **Lean 4** — **Proved**: `isPCartesianEdge_iff_isHomotopyCartesian_cartesianEdgeFiberSquare`.
- **Model** — An inner fibration into a quasicategory
- **Hypotheses and notes** — **Source-faithful** for HTT's precise square of strict Kan fibers. The horizontal maps restrict the edge to its target and the vertical maps act by the inner fibration. Lemma 2.4.4.1 supplies the right Kan fibration. The Book identifies the strict pullback with the target of the reduced comparison by an isomorphism that intertwines the gap map. [Book #199 exact review](https://github.com/higher-category-formalization/higher-topos-theory/pull/199#issuecomment-7733888614) · [IAS HTT pp. 131–132](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=149)

</details>

<details>
<summary>Local Cartesian fibrations, triangles and bifibrations</summary>

**Locally Cartesian edges and base change (HTT Def. 2.4.1.11 and Rem. 2.4.1.12)**

- **Lean 4** — **Proved**: `IsLocallyPCartesianEdge` and `isLocallyCartesianEdge_iff_of_isPullback`.
- **Model** — `SSet`. The Book defines local Cartesianness by base change along the image edge and uses inner fibrancy for the source's convention.
- **Hypotheses and notes** — **Source-faithful**. The comparison over the same interval is an isomorphism carrying the chosen lift of the edge. The regression distinguishes a locally Cartesian edge from a Cartesian edge of the same inner fibration. [Book #201](https://github.com/higher-category-formalization/higher-topos-theory/pull/201) · [IAS HTT p. 120](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=138)

**Cartesian-edge subcomplex (HTT Cor. 2.4.2.5)**

- **Lean 4** — **Proved**: `cartesianEdgeSubcomplex` and `IsCartesianFibration.isRightFibration_cartesianEdgeSubcomplex`.
- **Model** — A Cartesian fibration over an arbitrary simplicial base
- **Hypotheses and notes** — **Source-faithful**. The subcomplex tests all edges, including degenerate ones. The restriction is a right fibration. Detection over standard simplices supplies the base-change step for the two-dimensional inner horn. The map from the standard edge to the point gives a proper subcomplex in the regression. [Book #203 review](https://github.com/higher-category-formalization/higher-topos-theory/pull/203#issuecomment-7735711567) · [IAS HTT p. 122](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=140)

**Locally Cartesian fibrations and their lifts (HTT Def. 2.4.2.6)**

- **Lean 4** — **Proved**: `IsLocallyCartesianFibration` and `isLocallyCartesianFibration_iff`.
- **Model** — Inner fibrations of simplicial sets for the lift reformulation
- **Hypotheses and notes** — **Source-faithful**. Cartesian fibrancy is tested on the actual pullback along each edge of the base. The equivalent lift property asks for a locally Cartesian edge over each given edge with the specified target vertex. The target is restriction along `δ 0`. [Book #203 review](https://github.com/higher-category-formalization/higher-topos-theory/pull/203#issuecomment-7735711567) · [IAS HTT p. 123](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=141)

**Triangle criterion for a Cartesian edge (HTT Lem. 2.4.2.7)**

- **Lean 4** — **Proved** by `IsLocallyCartesianFibration.isCartesianEdge_tfae`.
- **Model** — A locally Cartesian fibration over any simplicial base
- **Hypotheses and notes** — **Source-faithful**. An edge is Cartesian exactly when every triangle with that last edge and locally Cartesian first edge has locally Cartesian long edge.

**Composition criterion (HTT Prop. 2.4.2.8)**

- **Lean 4** — **Proved** by `IsLocallyCartesianFibration.isCartesianFibration_tfae`.
- **Model** — A locally Cartesian fibration over any simplicial base
- **Hypotheses and notes** — **Source-faithful**. Closure of locally Cartesian edges under composition is equivalent both to Cartesian fibrancy and to every locally Cartesian edge being Cartesian.

**Detecting Cartesian fibrations (HTT 2.4.2.10–11, 13–14)**

- **Lean 4** — **Proved**, including `isCartesianFibration_iff_forall_stdSimplex`.
- **Model** — For 2.4.2.10 the map is an inner fibration
- **Hypotheses and notes** — Pullbacks along simplices of dimension at most two suffice. The Book records the fiberwise and edge criteria with the corrections in [#1785](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1785) and [#1786](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1786).

**Overcategories (HTT 2.4.3.1–2)**

- **Lean 4** — **Proved** for Cartesian and coCartesian fibrations.
- **Model** — Any diagram in the total simplicial set
- **Hypotheses and notes** — Postcomposition on overcategories preserves the respective fibration property. Projection to the total simplicial set detects and preserves the respective edges.

**Bifibrations (HTT 2.4.7.2, 2.4.7.5)**

- **Lean 4** — **Proved** by the Book definition and `IsBifibration.isCartesianFibration_snd` with its edge criterion.
- **Model** — A bifibration over S × T with S a quasicategory and T arbitrary
- **Hypotheses and notes** — The projection to T is Cartesian. Its Cartesian edges project to equivalences in S and conversely. See [#1789](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1789) for the factor labels. The converses in 2.4.7.4 still require the other factor to be a quasicategory.

</details>

<details>
<summary>Cones, nerves of fibrations and marked simplicial sets</summary>

**Left-fibration edge transport, Kan criterion, and contractible-fiber deduction (HTT 2.1.1.4, 2.1.3.1, 2.1.3.2, 2.1.3.5)**

- **Lean 4** — **Reused / Proved**: `leftFibrationTransport`, `fibration_iff_isIso_leftFibrationTransport_map`, `surjective_of_isLeftFibration_of_isIso_toKanHomotopyCategory_map`, `fibration_of_isLeftFibration_of_isGroupoid`, and `trivialKanFibrations_of_isLeftFibration_of_contractibleFibers_of_transportCriterion` / `_viaTransport`.
- **Model** — Left fibration over any simplicial set (Kan complexes for 2.1.3.2 source form)
- **Hypotheses and notes** — **Source-faithful** for 2.1.1.4 (reused), 2.1.3.1 (reused), 2.1.3.2 (proved), and 2.1.3.5 (proved; the deduction of 2.1.3.4 from 2.1.3.1 is independent relative to the statement of 2.1.3.1). [Book #212](https://github.com/higher-category-formalization/higher-topos-theory/pull/212) · [Book #215](https://github.com/higher-category-formalization/higher-topos-theory/pull/215) · [IAS HTT pp. 75–76, 84–86](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=76)

**Relative cones and covariant model classes (HTT 2.1.4.2–2.1.4.6)**

- **Lean 4** — **Proved / Partial**: `simplicialRelativeLeftCone`, `simplicialRelativeRightCone`, `existsUnique_notMem_range_simplicialRelativeLeftConeBase`, `covariantCofibrations`, `covariantEquivalences`, `covariantFibrations`, `covariantEquivalences_of_isLeftAnodyne`.
- **Model** — Maps in `Over S` for arbitrary `S : SSet.{u}`
- **Hypotheses and notes** — **Source-faithful** for 2.1.4.2–2.1.4.4 (`proved`); 2.1.4.5–2.1.4.6 remain `planned` because `covariantEquivalences` uses shared `SSet.categoricalEquivalences` pending comparison with Def. 1.1.5.14 (`1.2.9.3`). [Book #218](https://github.com/higher-category-formalization/higher-topos-theory/pull/218) · [IAS HTT pp. 86–90](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=86)

**Inner fibrations over nerves and Joyal's inner-anodyne generators (HTT 2.3.1.5, 2.3.2.1–2.3.2.5)**

- **Lean 4** — **Proved / Reused**: `innerFibration_nerve_iff_quasicategory`, `innerFibration_iff_quasicategory_of_iso_nerve`, `innerAnodyneExtensions_eq_saturation_innerPrismInclusions`, `innerAnodyneExtensions_eq_saturation_relativeInnerPrismInclusions`, `quasicategory_iff_trivialKanFibrations_pre_horn`, `innerAnodyneExtensions_pushoutProduct`, `innerFibration_pullbackHom`, `quasicategory_ihom`.
- **Model** — Arbitrary simplicial sets and ordinary categories (`C : Type u`, `[Category.{v} C]` for 2.3.1.5)
- **Hypotheses and notes** — **Source-faithful** for 2.3.1.5, 2.3.2.1, 2.3.2.2 (`proved`) and 2.3.2.4, 2.3.2.5 (`reused`). [Book #220](https://github.com/higher-category-formalization/higher-topos-theory/pull/220) · [IAS HTT pp. 115–120](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=115)

**Book coCartesian edges and prism lifting criterion (HTT Prop. 2.4.1.8)**

- **Lean 4** — **Proved**: `IsCocartesianEdge`, `IsPCocartesianEdge`, `isCocartesianEdge_iff_hasLift_firstOuterHorn`, `isPCocartesianEdge_iff_hasLift_initialPrism`.
- **Model** — Inner fibration `p : Y ⟶ S` for 2.4.1.8; arbitrary `p` for the dual definition and first-outer-horn criterion
- **Hypotheses and notes** — **Source-faithful** for 2.4.1.8 (`proved`); 2.4.1.9 remains `planned`. Source proof misprints recorded in [#1805](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1805). [Book #214](https://github.com/higher-category-formalization/higher-topos-theory/pull/214) · [IAS HTT pp. 134–138](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=136)

**Nerves of Grothendieck fibrations (HTT Remark 2.4.2.2)**

- **Lean 4** — **Proved**: `isCartesianEdge_nerveMap_iff_isStronglyCartesian`, `isCartesianFibration_nerveMap_iff_isFibered`, `isCartesianFibration_nerveMap`.
- **Model** — Functor `F : C ⥤ D` between ordinary categories `C D : Type u` with `Category.{v}`
- **Hypotheses and notes** — **Source-faithful** for 2.4.2.2 (`proved`): `nerveMap F` is a Cartesian fibration iff `F.IsFibered` in Mathlib, with Cartesian edges matching strongly Cartesian morphisms. [Book #221](https://github.com/higher-category-formalization/higher-topos-theory/pull/221) · [IAS HTT p. 121](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=139)

**Minimal inner fibrations and self-equivalences (HTT 2.3.3.1, 2.3.3.3–2.3.3.7)**

- **Lean 4** — **Proved / Partial**: `IsHomotopicRelOver`, `IsMinimalInnerFibration`, `IsMinimalQuasicategory`, pullback stability and simplex-pullback criterion, and self-equivalence lemmas.
- **Model** — Inner fibrations of simplicial sets and quasicategories
- **Hypotheses and notes** — **Source-faithful** for 2.3.3.1 and 2.3.3.3–2.3.3.6 (`proved`); 2.3.3.7 remains `planned`. [Book #224](https://github.com/higher-category-formalization/higher-topos-theory/pull/224) · [IAS HTT pp. 101–103](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=119)

**n-categories, low-dimensional nerves, and uniqueness of boundary extensions (HTT 2.3.4.1–2.3.4.5)**

- **Lean 4** — **Proved**: `NCategories.lean`
- **Model** — Simplicial sets / quasicategories
- **Hypotheses and notes** — Low-dimensional nerve descriptions and boundary-extension uniqueness. The definition uses relative cylinder homotopy; see the mounted ledger note for the remaining comparison with the fiber-of-restriction formulation. [Book #226](https://github.com/higher-category-formalization/higher-topos-theory/pull/226) · [Ledger](https://github.com/higher-category-formalization/higher-topos-theory/blob/937790821e8f0b22ef070743f3eaa8abfab7d1d9/docs/ledger.csv#L214-L218)

**Noninvariance under categorical equivalence (HTT Remark 2.3.4.6)**

- **Lean 4** — **Proved**: `NCategoryNoninvariance.lean`, `NCategories.lean`, `CategoricalEquivalenceApplications.lean`, with the final characterization in `NCategoryTruncation.lean`
- **Model** — All-index counterexample via the point; ordinary nerve of a category with at least two objects and exactly one morphism between each ordered pair
- **Hypotheses and notes** — Noninvariance holds for every integer n with the Book's convention (in particular the printed range), and the ordinary example is not a (−1)-category. The final cross-reference, Proposition 2.3.4.18 for n ≥ −1, is proved using actual right mapping spaces and minimal models. [Book #286](https://github.com/higher-category-formalization/higher-topos-theory/pull/286) · [Book #287](https://github.com/higher-category-formalization/higher-topos-theory/pull/287) · [Book #429](https://github.com/higher-category-formalization/higher-topos-theory/pull/429) · [Ledger](https://github.com/higher-category-formalization/higher-topos-theory/blob/937790821e8f0b22ef070743f3eaa8abfab7d1d9/docs/ledger.csv#L219)

**Marked simplicial sets, marked anodyne maps, Cartesian characterization, and limits/colimits (HTT 3.1.0.1–3.1.1.9, 3.1.2.2)**

- **Lean 4** — **Proved / Partial**: `MarkedSimplicialSets.lean`, `MarkedAnodyne.lean`, `MarkedCartesianFibrations.lean`, `MarkedLimits.lean`, `MarkedCofibrations.lean`
- **Model** — Marked simplicial sets over arbitrary base `S`
- **Hypotheses and notes** — **Source-faithful** for HTT 3.1.0.1–3.1.1.9 and 3.1.2.2 cofibrations/cocompleteness. [Book #228](https://github.com/higher-category-formalization/higher-topos-theory/pull/228) · [Book #232](https://github.com/higher-category-formalization/higher-topos-theory/pull/232)

</details>

<details>
<summary>Fiber sequences and Cartesian and cocartesian Kan criteria</summary>

**Base-change naturality of relative right cones, reverse right-fibration edge transport, and proper left-cofinal base change**

- **Lean 4** — **Proved**: `RelativeRightConeBaseChange.lean` ([Book #230](https://github.com/higher-category-formalization/higher-topos-theory/pull/230)); `RightFibrationEdgeFiberTransport.lean`, `RightFibrationTransportClass.lean`, `CofinalProperBaseChange.lean` ([Lean #694](https://github.com/higher-category-formalization/lean-formalizations/pull/694), [#695](https://github.com/higher-category-formalization/lean-formalizations/pull/695), [#699](https://github.com/higher-category-formalization/lean-formalizations/pull/699))
- **Model** — Simplicial sets / right fibrations / proper maps
- **Hypotheses and notes** — **Source-faithful** for the scoped base-change, reverse-transport, and proper left-cofinal base-change results.

**Fiber sequence for a locally Cartesian edge (HTT Prop. 2.4.4.2)**

- **Lean 4** — **Proved**: `exists_trivialKanFibrations_of_isLocallyPCartesianEdge` and `exists_isHomotopyCartesian_of_isLocallyPCartesianEdge`.
- **Model** — An inner fibration into a quasicategory and a locally Cartesian edge with the written endpoints over the base
- **Hypotheses and notes** — **Source-faithful** with the right mapping spaces used in the proof. The actual restriction maps from the common Kan complex are trivial Kan fibrations to the strict fiber over the specified base edge and to the mapping space in the fiber category. A section of the second projection gives the first map of the fiber sequence and the homotopy Cartesian square over that point. The Book uses the corrected source degeneracy in the proof. [Book #201](https://github.com/higher-category-formalization/higher-topos-theory/pull/201) · [Reviewed IAS proof correction](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1730#issuecomment-7733739474) · [IAS HTT pp. 130–131](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=148)

**Replacement independence for homotopy Cartesian squares (HTT Remark A.2.4.5, Kan complex case)**

- **Lean 4** — **Partial evidence**: `isHomotopyCartesian_iff_of_kanCospan` and `isHomotopyCartesian_iff_forall`.
- **Model** — Kan complexes in the Kan–Quillen model
- **Hypotheses and notes** — The gap map after replacing the right leg by a Kan fibration tests the homotopy Cartesian condition independently of the replacement. The criterion also applies to a cospan of Kan complexes reached by simplicial homotopy equivalences when one leg is a Kan fibration. The general model-category statement and the dual pushout construction remain open. [IAS HTT p. 816](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=834)

**Trivial relative projections along left-anodyne restrictions (dual of HTT Prop. 2.1.2.5, CIS-2)**

- **Lean 4** — **Proved**: `rlp_monomorphisms_leftJoinExtensionsRelativeComparison_of_leftAnodyne`, `rlp_monomorphisms_iff_of_split_baseChange`, `rlp_monomorphisms_leftJoinExtensionsRelativeProjection_iff_of_retract`
- **Model** — `SSet`
- **Hypotheses and notes** — A left-anodyne restriction gives trivial relative lifting. If it has a retraction and the image diagram factors through it, the relative projection lifts against all monomorphisms exactly when the restricted projection does.

**Cartesian factoring triangle as a strict slice edge (HTT Prop. 2.4.2.4, CIS-2)**

- **Lean 4** — **Proved**: `cartesianFibrations_factors_edge`, `exists_edgeInOvercategory_of_fixedBaseTriangle`
- **Model** — `SSet`
- **Hypotheses and notes** — The actual factoring triangle over the source degeneracy records both edges into the target as vertices of the point overcategory. Its image in the base overcategory is the degenerate edge at the prescribed arrow.

**Cartesian marks along coherent strict slice paths (HTT Prop. 2.4.2.4, CIS-2)**

- **Lean 4** — **Proved**: `rlp_monomorphisms_relativeProjection_coherentEndpoints_iff`, `isCartesianEdge_iff_coherentPath_in_strictSliceFiber`
- **Model** — `SSet`
- **Hypotheses and notes** — The two endpoints of a coherent path in the actual strict slice fiber represent edges over the same base arrow. They have the same Cartesian mark.

**Cartesian Kan-fiber criterion (HTT Prop. 2.4.2.4, CIS-2)**

- **Lean 4** — **Proved**: `rightFibrations_of_cartesianFibrations_of_kanFibers`, `rightFibrations_iff_cartesianFibrations_and_kanFibers`
- **Model** — `SSet`
- **Hypotheses and notes** — A map of simplicial sets is a right fibration exactly when it is Cartesian and every actual strict vertex fiber is Kan. The factoring triangle gives a coherent path in the strict slice fiber and hence transfers the Cartesian mark.

**Cocartesian Kan-fiber criterion (dual of HTT Prop. 2.4.2.4, CIS-2)**

- **Lean 4** — **Proved**: `leftFibrations_iff_cocartesianFibrations_and_kanFibers`
- **Model** — `SSet`
- **Hypotheses and notes** — A map of simplicial sets is a left fibration exactly when it is cocartesian and every actual strict vertex fiber is Kan. The strict opposite fiber isomorphism transfers the Kan hypothesis.

</details>

<details>
<summary>Final objects and Yoneda evaluation</summary>

**Pointed contraction at a final vertex (HTT §1.2.12, CIS-2)**

- **Lean 4** — **Proved**: `IsFinal.exists_pointedContraction`
- **Model** — `SSet`
- **Hypotheses and notes** — The walking-arrow homotopy joins the identity to the constant map at a final vertex and is constant on the whole cylinder of that vertex.

**Right anodyne inclusion of a final vertex (HTT §4.1.2, CIS-2)**

- **Lean 4** — **Proved**: `rightAnodyneExtensions_of_pointedContraction`, `IsFinal.rightAnodyneExtensions_point`
- **Model** — `SSet`
- **Hypotheses and notes** — The inclusion of a final vertex lifts on the left against all right fibrations. The proof fixes both the prescribed point and base map by lifting a relative cylinder.

**Final-object criteria (Cisinski Thm. 4.3.11, CIS-2)**

- **Lean 4** — **Proved** by `finalObjectCriteria_tfae`.
- **Model** — Quasicategory / `SSet`
- **Hypotheses and notes** — The point is right anodyne exactly when each actual cylinder mapping fiber into it is weakly contractible. The equivalent projection tests use the actual point overcategory. The section sends the prescribed vertex to its identity, and the boundary test fixes the last vertex. [Shared #1036](https://github.com/higher-category-formalization/lean-formalizations/pull/1036)

**Terminal object of the homotopy category (Cisinski Cor. 4.3.12, CIS-2)**

- **Lean 4** — **Proved** by `isTerminal_homotopyCategory_mk_of_rightAnodyne` and `IsFinal.isTerminal_homotopyCategory_mk`.
- **Model** — Quasicategory / `SSet`
- **Hypotheses and notes** — The prescribed final vertex represents the terminal object. Each strict cylinder mapping fiber into it has one component and gives the corresponding unique morphism. [Shared #1045](https://github.com/higher-category-formalization/lean-formalizations/pull/1045)

**Full space of final vertices (Cisinski Cor. 4.3.13, CIS-2)**

- **Lean 4** — **Proved** by `mem_finalVertices_iff_isFinalInContravariantModels` and `finalVertices_kanComplex_and_eq_bot_or_categoricalEquivalence_point`.
- **Model** — Quasicategory / `SSet`
- **Hypotheses and notes** — The existing HTT 1.2.12.9 subcomplex tests finality at each actual vertex. It is Kan and either empty or categorically equivalent to the standard point by its terminal map. [Shared #1048](https://github.com/higher-category-formalization/lean-formalizations/pull/1048)

**Point-slice Yoneda comparison (Cisinski Cor. 4.2.10 and Thm. 4.3.9, CIS-2)**

- **Lean 4** — **Proved** by `pointOvercategoryIdentity_isContravariantFibrantReplacement` and `hasSimplicialHomotopyInverse_representableRightMapToCylinderFiber`.
- **Model** — Quasicategory / `SSet`
- **Hypotheses and notes** — The point enters the actual fibrant overcategory at its identity. Evaluation there followed by the canonical point-cylinder map gives a simplicial homotopy equivalence to the strict mapping fiber. [Shared #1034](https://github.com/higher-category-formalization/lean-formalizations/pull/1034)

**Right-fibration Yoneda evaluation (Cisinski Ch. 5 and HTT §4.1.1, CIS-2)**

- **Lean 4** — **Proved**: `pointOvercategorySectionEvaluation`, `pointOvercategorySectionEvaluation_fst_eq_family`, `rlp_monomorphisms_pointOvercategorySectionEvaluation`
- **Model** — `SSet`
- **Hypotheses and notes** — Evaluation of the actual point-overcategory section space at its identity takes values in the strict vertex fiber, restricts actual families at that point, and lifts against all simplicial monomorphisms.

**Left anodyne inclusion of an initial vertex (dual of HTT §4.1.2, CIS-2)**

- **Lean 4** — **Proved**: `IsInitial.leftAnodyneExtensions_point`
- **Model** — `SSet`
- **Hypotheses and notes** — The actual inclusion of an initial vertex lifts against every left fibration, by transferring the opposite final-vertex inclusion.

**Initial identity of a point undercategory (HTT §1.2.12, CIS-2)**

- **Lean 4** — **Proved**: `oppositePointUndercategoryIso_app_identity`, `isInitial_pointUndercategoryIdentity`
- **Model** — `SSet`
- **Hypotheses and notes** — The actual opposite point-slice isomorphism sends the identity in the undercategory to the identity in the overcategory, which gives initiality of the original vertex.

**Left-fibration Yoneda evaluation (Cisinski Ch. 5 and dual of HTT §4.1.1, CIS-2)**

- **Lean 4** — **Proved**: `pointUndercategorySectionEvaluation`, `pointUndercategorySectionEvaluation_fst_eq_family`, `rlp_monomorphisms_pointUndercategorySectionEvaluation`
- **Model** — `SSet`
- **Hypotheses and notes** — Evaluation of the actual point-undercategory section space at its identity restricts families at that point and lifts against all simplicial monomorphisms into the strict vertex fiber.

**Naturality of point-slice Yoneda evaluation (CIS-2)**

- **Lean 4** — **Proved**: `sectionSpacePostcompose_pointOvercategorySectionEvaluation`, `sectionSpacePostcompose_pointUndercategorySectionEvaluation`
- **Model** — `SSet`
- **Hypotheses and notes** — A map of total spaces over the common base commutes strictly with evaluation at the identity in both point slices.

</details>

<details>
<summary>Representable mapping spaces and straightening</summary>

**Mapping spaces of strict representable fibrations (Cisinski Ch. 5, CIS-2)**

- **Lean 4** — **Proved**: `isIso_representableRightMapEvaluation_classOf`, `isIso_representableLeftMapEvaluation_classOf`
- **Model** — `SSet`
- **Hypotheses and notes** — Evaluation of maps between the actual point-slice representable fibrations gives the corresponding left and right mapping spaces by trivial Kan fibrations. Both evaluations induce isomorphisms in the Kan homotopy category.

**Relative cone factorization at the source (HTT 2.2.3.15 and 2.2.4.1, CIS-2 and CIS-4)**

- **Lean 4** — **Proved** `Straightening.realization_isPushout`, `Straightening.fiberLift_marked`, `Straightening.fiberToStraightening_generator`, `Straightening.fiberLift_project`, `Straightening.fromStraightening`, `rightMappingComparison_factor`
- **Model** — A realization R with its natural vertex identification. Any map T → S and vertex x. The enriched pushout uses a right adjoint for R
- **Hypotheses and notes** — The Q-realization of the strict fiber maps to the realized Hom from the image of x to the cone apex. For the slice at y, projection of this Hom supplies the second factor of the right mapping comparison, with intermediate evaluation at x as on p. 88. [Book #161](https://github.com/higher-category-formalization/higher-topos-theory/pull/161) proves the relative simplicial deformation retraction onto the actual first-vertex fiber of any simplex restriction of a right fibration, and geometric weak equivalence of the original Q-realized inclusion. This is the corrected inclusion of [IAS p. 83](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=101), as in [#1306](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1306). The ordinal evaluation below computes this marked value over a discrete ordinal. The first factor is now a geometric weak equivalence for right slices of quasicategories. The comparison for general right fibrations in 2.2.3.15 remains open.

**Identity-point triangle for straightening (HTT 2.2.4.1, CIS-2 and CIS-4)**

- **Lean 4** — **Proved** `Straightening.relativeRightConeMap_comp`, `Straightening.straighteningValueMap_comp`, `Straightening.identityInclusion_rightAnodyne`, `Straightening.identityInclusion_evaluate`, `Straightening.identityInclusion_project`, `Straightening.straighteningTriangle`
- **Model** — Any S, x and y with a realization R identifying objects naturally with vertices. Only right anodyneness requires a quasicategory
- **Hypotheses and notes** — Maps over S act functorially on relative cones and straightening values at x. Inserting the identity of y into its slice and then projecting gives the same Hom map as collapsing the attached point cone to y.

**Homs into a category attached at its initial point (HTT 2.2.4.1, CIS-2 and CIS-4)**

- **Lean 4** — **Proved** `Straightening.InitialPushout.bijective`, `Straightening.pointConeCollapse_bijective`
- **Model** — Pushout in Cat along a strict point sent to an initial object of the attached category. The retraction is the identity on the base and constant on the attachment
- **Hypotheses and notes** — The retraction acts bijectively on Homs from any base object to any attached object. Applied to the point-cone collapse, the realization in a given degree must preserve this pushout, take the point to a strict point and attach the interval at its initial object.

**Straightening a point gives the realized Hom (HTT 2.2.4.1, CIS-2 and CIS-4)**

- **Lean 4** — **Proved** `Straightening.pointJoinInitial`, `Straightening.pointToRealizedHom_bijective`, `Straightening.isIso_pointToRealizedHom`, `Straightening.pointToRealizedHomIso`, `Straightening.isIso_map_fromStraightening_iff`, `Straightening.isIso_map_rightMappingComparison_iff`
- **Model** — A realization identifying objects naturally with vertices, agreeing with ordinal thickening on standard simplices and preserving the specified point-cone pushout in each degree
- **Hypotheses and notes** — The collapse induces an isomorphism h from the straightening value of the point y at x to the realized Hom from x to y. A functor inverts the second comparison factor exactly when it inverts g from the identity point of the slice. The same holds for the full comparison once the first factor is inverted. Book #273 proves the first-factor equivalence for the right slice of any quasicategory. [#725](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/725) still needs the natural comparison with the left mapping-space model.

**Straightening over the terminal simplex ([IAS HTT p. 76](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=94))**

- **Lean 4** — [Book #162](https://github.com/higher-category-formalization/higher-topos-theory/pull/162) proves `pointBaseStraighteningFunctorIso`, `pointBaseMarkedFunctorEquiv` and `pointBaseStraighteningComparison_generator`
- **Model** — Arbitrary total simplicial set in one universe, with the original collapsed-base and appended-apex marks
- **Hypotheses and notes** — The actual Q-realization is naturally isomorphic to the actual coherent Hom of the marked point-base cone. The forward map is the original comparison on every generator. The ordinal evaluation uses this point-base comparison. The comparison for general right fibrations in 2.2.3.15 remains open.

**Straightening over a discrete ordinal (HTT 2.2.3.1 and 2.2.3.7, evaluation steps)**

- **Lean 4** — [Book #163](https://github.com/higher-category-formalization/higher-topos-theory/pull/163) proves `ordinalStraighteningEvaluationIso`, its naturality, and the exact first-fiber comparison.
- **Model** — Any map `X → Δ[n]` in one universe and any original label `r`. The geometric weak equivalence of the first-fiber map requires a right fibration.
- **Hypotheses and notes** — The actual forward Hom from label `r` to the appended point is naturally isomorphic to Q of the literal final-face pullback to `{r,…,n}`. In the opposite indexing the label is `i = n − r`. The original marked comparison is the Q-realized first-fiber inclusion followed by this isomorphism. The general straightening equivalence and arbitrary-base first factor remain open. [IAS pp. 79–80](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=97) · [IAS p. 83](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=101)

**Coherent unstraightening over a specified correspondence (HTT §2.2.1 and Remark 2.2.2.11)**

- **Lean 4** — [Book #164](https://github.com/higher-category-formalization/higher-topos-theory/pull/164) proves `coherentUnstraighteningHomEquiv`, its probe naturality, `coherentUnstraighteningFiberIso`, and `coherentUnstraighteningFiberComparison_homotopyInverse`.
- **Model** — An arbitrary simplicial base, a specified enriched old-base map and an apex in a common universe. Kan is required only for the homotopy inverse of the canonical map, on the indicated forward Hom.
- **Hypotheses and notes** — The actual pulled-back coherent nerve slice represents maps from the actual relative cone fixed on the old base and apex. Both strict-fiber projections give the Q-singular identification with the forward Hom. The mate of the actual Q maximum projection gives the canonical map to the strict fiber. **Local correctness** — PASS for this supplied correspondence. **Source applicability** — Conditional for the full source claim. The actual enriched diagram correspondence is available in the next row. The general adjoint identification is proved in the new row below. The projective comparison and arbitrary-base first factor remain open. [IAS pp. 73–74](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=91) · [IAS p. 77](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=95)

**One-apex correspondence of a simplicial presheaf (HTT §2.2.1)**

- **Lean 4** — [Book #165](https://github.com/higher-category-formalization/higher-topos-theory/pull/165) constructs the original four Hom blocks, proves the mixed action and enriched naturality, and specializes the strict-fiber comparison.
- **Model** — An arbitrary simplicial functor from the enriched opposite of a small simplicial category to cartesian closed simplicial sets, in the common Book universe. The forward value needs Kan only for the homotopy inverse of the canonical map.
- **Hypotheses and notes** — **Local correctness** — PASS for the actual correspondence and its action on enriched transformations. **Source applicability** — Source-faithful for this correspondence step. The coherent-slice representer has the specified Q-singular fiber. The full formula was Conditional on the [actual straightening adjunction](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1422) at this reviewed head. The new row below records its verification. [IAS pp. 73–74](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=91) · [IAS p. 77](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=95)

**Actual straightening adjunction and strict fiber (HTT §2.2.1 and Remark 2.2.2.11)**

- **Lean 4** — [Book #166](https://github.com/higher-category-formalization/higher-topos-theory/pull/166) proves `coherentStraighteningAdjunction` and the canonical strict fiber and comparison in the printed opposite orientation.
- **Model** — An arbitrary base and simplicial labeling functor in the common Book universe. The Kan hypothesis is on the selected original diagram value for the homotopy inverse.
- **Hypotheses and notes** — **Local correctness** — PASS for the adjunction with naturality in the original slice probe and the enriched diagram, the strict Q-singular fiber, and the canonical map. **Source applicability** — Source-faithful for the ordinary adjunction and both assertions of Remark 2.2.2.11. The forward Homs are the ones in the original relative enriched pushout. The canonical map is the mate of the Q maximum projection. The projective and contravariant Quillen comparison and the arbitrary-base geometric first factor remain open. [Exact independent review](https://github.com/higher-category-formalization/higher-topos-theory/pull/166#pullrequestreview-6325580483) · [IAS pp. 73–74](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=91) · [IAS p. 77](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=95) · [IAS p. 87](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=105)

</details>

<details>
<summary>First fibers, cubical lifting and pointwise equivalences</summary>

**Actual ordinal first-fiber comparison and Q mate (HTT 2.2.3.7, geometric step)**

- **Lean 4** — [Book #172](https://github.com/higher-category-formalization/higher-topos-theory/pull/172) `coherentFirstFiberComparison_ordinal`, `ordinalAdjoint_firstFiber_geometricWeakEquivalence`, `ordinalAdjoint_pointwiseEquivalence_of_components_isIso_kanClass`
- **Model** — Original ordinal augmentation, right fibration, pointwise Kan diagram and original diagram transformation. The geometric conclusion uses the original geometric hypothesis on the components. The inverse-homotopy conclusion uses invertibility of the components in the ordinary Kan homotopy category.
- **Hypotheses and notes** — **Local correctness** — PASS for the actual marked comparison, Q mates and strict-fiber conclusions. **Source applicability** — Source-faithful for the geometric fiber comparison. Book #172's pointwise equivalence uses Kan invertibility. [Book #190](https://github.com/higher-category-formalization/higher-topos-theory/pull/190) supplies it from the source hypothesis on the components, so the combined results give Lemma 2.2.3.7. [Book #191](https://github.com/higher-category-formalization/higher-topos-theory/pull/191) states the resulting lemma directly. [Exact independent review](https://github.com/higher-category-formalization/higher-topos-theory/pull/172#pullrequestreview-6328456249) · [IAS p. 83](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=101)

**Pointwise equivalence under the geometric hypothesis (HTT 2.2.3.7)**

- **Lean 4** — [Book #191](https://github.com/higher-category-formalization/higher-topos-theory/pull/191) proves `ordinalAdjoint_pointwiseEquivalence_of_components_weakEquivalence`.
- **Model** — The original ordinal augmentation, a right fibration over Δ[n], an objectwise Kan target diagram and a transformation from the actual straightening whose components are geometric weak equivalences.
- **Hypotheses and notes** — **Local correctness** — PASS for the checked homotopy inverse on each strict fiber of the actual adjoint. **Source applicability** — Source-faithful for Lemma 2.2.3.7 in the original ordinal scope. Geometric weak equivalences give the required inverses in the Kan homotopy category componentwise. The comparison for general right fibrations in 2.2.3.15 remains open. [Independent source review](https://github.com/higher-category-formalization/higher-topos-theory/pull/191#issuecomment-7724775930) · [IAS p. 83](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=101)

**Simultaneous grid approximation (prerequisite for HTT 2.2.3.7)**

- **Lean 4** — [Book #179](https://github.com/higher-category-formalization/higher-topos-theory/pull/179) `exists_gridPrism`
- **Model** — A square from a Boolean cube boundary inclusion to a geometric weak equivalence of arbitrary simplicial sets. Includes the zero-dimensional cube.
- **Hypotheses and notes** — **Local correctness** — PASS. Four simplicial maps on one incidence grid agree on the two ends, the sides and both corners. The lower corner agrees before applying the given map. The top comparison preserves each coordinate face. **Source applicability** — Source-faithful for this prerequisite and Conditional for the numbered lemma. [Book #185](https://github.com/higher-category-formalization/higher-topos-theory/pull/185) lifts the prism and [Book #184](https://github.com/higher-category-formalization/higher-topos-theory/pull/184) inverts the comparison of pairs. Book #190 uses both to descend the lift. [Independent review](https://github.com/higher-category-formalization/higher-topos-theory/pull/179#pullrequestreview-6334644605) · [IAS p. 83](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=101)

**Labeled cubical prism (prerequisite for HTT 2.2.3.7)**

- **Lean 4** — [Book #178](https://github.com/higher-category-formalization/higher-topos-theory/pull/178) `exists_labeledCubicalPrism`
- **Model** — Any geometric weak equivalence of simplicial sets and a square against a Boolean cube boundary inclusion, including dimension zero.
- **Hypotheses and notes** — **Local correctness** — PASS. The labeled lift extends the given boundary and its image is the bottom of a prism with the prescribed top and stationary sides. The label sections recover the given maps strictly. **Source applicability** — Source-faithful for this prerequisite and Conditional for the numbered lemma. [Book #179](https://github.com/higher-category-formalization/higher-topos-theory/pull/179) gives the simultaneous approximation. Book #190 combines the later Kan lift and comparison of pairs to descend to the original simplicial pair. [Independent review](https://github.com/higher-category-formalization/higher-topos-theory/pull/178#pullrequestreview-6334073595) · [IAS p. 83](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=101)

**Relative cubical lifting in spaces (prerequisite for HTT 2.2.3.7)**

- **Lean 4** — [Book #177](https://github.com/higher-category-formalization/higher-topos-theory/pull/177) `IsWeakHomotopyEquivalence.lift_cube`
- **Model** — A weak homotopy equivalence of ordinary spaces, a map on the entire real cube boundary and a compatible target cube. Includes dimension zero.
- **Hypotheses and notes** — **Local correctness** — PASS. A single continuous lift extends the prescribed boundary exactly and its composite is homotopic to the target relative to that boundary. **Source applicability** — Source-faithful for this topological prerequisite and Conditional for the numbered lemma. [Book #178](https://github.com/higher-category-formalization/higher-topos-theory/pull/178) uses this result on the labeled map. Book #190 uses the later Kan lift and comparison of simplicial pairs to obtain the original cubical lift. [Independent review](https://github.com/higher-category-formalization/higher-topos-theory/pull/177#pullrequestreview-6333128687) · [IAS p. 83](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=101)

**Cubical boundary lifting criterion (prerequisite for HTT 2.2.3.7)**

- **Lean 4** — [Book #174](https://github.com/higher-category-formalization/higher-topos-theory/pull/174) `simplicialCubeBoundaryToSimplexBoundary_isIso_kanClass`, `hasLift_of_kanClass_pair`, `cubicalBoundary_lifting_iff_rlp_monomorphisms`
- **Model** — Kan fibration between Kan complexes in a common universe. The individual-square comparison inverts both maps of the simplicial pairs and assumes a lift of the precomposed square.
- **Hypotheses and notes** — **Local correctness** — PASS for the actual Boolean cube and standard simplex pairs, the single-square descent and the all-monomorphism criterion. **Source applicability** — Source-faithful for this simplicial prerequisite and Conditional for the full numbered lemma. Book #190 supplies the actual cubical lifts for geometric weak equivalences between Kan complexes that are Kan fibrations. [Exact independent review](https://github.com/higher-category-formalization/higher-topos-theory/pull/174#pullrequestreview-6329442391) · [IAS p. 83](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=101)

**Actual first-fiber map and Q-adjunct (HTT 2.2.3.15 and 2.2.4.1, comparison steps)**

- **Lean 4** — [Book #167](https://github.com/higher-category-formalization/higher-topos-theory/pull/167) proves the actual first-fiber comparison, its Q-adjunct equation, and the original marked Q generator formula.
- **Model** — An arbitrary map over a simplicial base with its original enriched labeling functor, vertex and diagram in the common Book universe. The first-factor equation uses identity labeling and the original right slice.
- **Hypotheses and notes** — **Local correctness** — PASS for the original map and mate on the actual strict fiber. **Source applicability** — Source-faithful for the map and Q-adjunct in the proof on p. 87 and the first-factor identification on p. 88. The Book proves geometric weak equivalence for the right slice of a quasicategory. The comparison for general right fibrations in 2.2.3.15 remains open. [Exact independent review](https://github.com/higher-category-formalization/higher-topos-theory/pull/167#pullrequestreview-6326032516) · [IAS p. 87](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=105) · [IAS p. 88](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=106)

**Pointwise Kan unstraightening is a right fibration (HTT §2.2.1)**

- **Lean 4** — [Book #168](https://github.com/higher-category-formalization/higher-topos-theory/pull/168) proves the projection theorem for the actual right adjoint in both orientations.
- **Model** — An arbitrary simplicial base and enriched labeling functor, with Kan on each original diagram value in the common Book universe.
- **Hypotheses and notes** — **Local correctness** — PASS for the original projection, via the actual map to the terminal correspondence and the relative overcategory pullback. **Source applicability** — Source-faithful for the unnumbered right-fibration statement on printed p. 73. The strict fiber and canonical comparison are those of Remark 2.2.2.11. The projective and contravariant Quillen comparison and the arbitrary-base geometric first factor remain open. [Exact independent review](https://github.com/higher-category-formalization/higher-topos-theory/pull/168#pullrequestreview-6326605528) · [IAS p. 73](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=91)

**Pointwise Kan replacement of actual straightening (HTT 2.2.3.15 proof)**

- **Lean 4** — [Book #169](https://github.com/higher-category-formalization/higher-topos-theory/pull/169) constructs the actual enriched compactly generated realization–singular replacement.
- **Model** — Any simplicial diagram in the original common-universe model, with arbitrary original values.
- **Hypotheses and notes** — **Local correctness** — PASS for the action, genuine CG-unit transformation and pointwise weak equivalence. **Source applicability** — Source-faithful for the choice of a pointwise Kan enriched diagram on printed p. 87. The actual unstraightening of the replacement is a right fibration. The contravariant equivalence of the derived adjoint and the arbitrary-base first-factor equivalence remain open. [Exact independent review](https://github.com/higher-category-formalization/higher-topos-theory/pull/169#pullrequestreview-6327045585) · [IAS p. 87](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=105)

**Kan lifting for simplicial slice restriction (HTT 2.2.3.4)**

- **Lean 4** — **Proved** [Book #171](https://github.com/higher-category-formalization/higher-topos-theory/pull/171) `sectionSpaceSliceRestriction_fibration`
- **Model** — Monomorphism of bases, arbitrary source map into the original base and right-fibration target. The codomain uses the two original pullbacks to the smaller base.
- **Hypotheses and notes** — **Local correctness** — PASS for Kan lifting and the map on the actual parametrized families. **Source applicability** — Source-faithful for Lemma 2.2.3.4 in the common Book universe. [Exact independent review](https://github.com/higher-category-formalization/higher-topos-theory/pull/171#pullrequestreview-6327880578) · [IAS pp. 80–81](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=98)

**Pointwise and slice equivalences of right fibrations (HTT 2.2.3.6)**

- **Lean 4** — **Proved** [Book #170](https://github.com/higher-category-formalization/higher-topos-theory/pull/170) `rightFibrationPointwiseEquivalence_tfae`
- **Model** — Arbitrary simplicial base, two right fibrations over that base, and any map between them in the slice.
- **Hypotheses and notes** — **Local correctness** — PASS for the actual strict vertex fibers, both relative inverse homotopies and Kan mapping spaces for all slice probes. **Source applicability** — Source-faithful for all three conditions of Lemma 2.2.3.6 in the common Book universe. The contravariant comparison remains a separate model-structure step. [Exact independent review](https://github.com/higher-category-formalization/higher-topos-theory/pull/170#pullrequestreview-6327509387) · [IAS p. 82](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=100)

</details>

<details>
<summary>Localization of right fibrations and derived base change</summary>

**Ordinary localization of right fibrations (CIS-2, HTT 2.2.3.6(a,b))**

- **Lean 4** — [Shared #904](https://github.com/higher-category-formalization/lean-formalizations/pull/904) `projection_isLocalization`, `pointwiseEquivalences_iff_isIso_projection_map`, `pullbackComponents_map_projection`
- **Model** — Right fibrations and strict triangles over any simplicial set
- **Hypotheses and notes** — The projection to the component category inverts exactly the homotopy equivalences on every strict vertex fiber. It exhibits the ordinary localization at these maps. Base change sends a projected triangle to the projection of its pullback. [Independent review](https://github.com/higher-category-formalization/lean-formalizations/pull/904#pullrequestreview-6511834395) passed for this scope. The comparison with contravariant model weak equivalences remains open for the Shared Cisinski applications.

**Smooth pullback on ordinary RFib localizations (CIS-2, step toward Cisinski 4.4.8)**

- **Lean 4** — [Shared #906](https://github.com/higher-category-formalization/lean-formalizations/pull/906) `depProd_map_pointwise`, `pullbackComponentsAdjunction`, `pullbackComponentsAdjunction_homEquiv`
- **Model** — Smooth map of arbitrary simplicial sets, with any choice of right adjoint to slice pullback
- **Hypotheses and notes** — Dependent product preserves pointwise equivalences of right fibrations and descends to a right adjoint to component pullback. Its transpose on projected triangles is the projection of the given slice transpose. [Independent review](https://github.com/higher-category-formalization/lean-formalizations/pull/906#pullrequestreview-6511956925) passed for this ordinary adjunction. The full model comparison and the dependent-product base-change transformation remain open in Shared.

**Restriction of right-fibrant replacements (CIS-2, step toward Cisinski 4.4.8.5)**

- **Lean 4** — [Shared #909](https://github.com/higher-category-formalization/lean-formalizations/pull/909) `properRightReplacementComparison`, `exists_properPostcompositionComparison`
- **Model** — Any restriction of a proper object, meaning pullback along the structure map preserves left anodynes
- **Hypotheses and notes** — Every strict comparison extending the restricted unit is a pointwise equivalence and becomes invertible on components. This applies to a right fibration postcomposed with a proper map. The terminal endpoint example rules out substituting HTT smoothness. [Independent review](https://github.com/higher-category-formalization/lean-formalizations/pull/909#pullrequestreview-6512064412) covers the objectwise statement. The component mate is identified below. The [source convention for 4.4.26](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4284) remains open.

**Left adjoint to pullback on RFib components (CIS-2, step toward Cisinski 4.4.8)**

- **Lean 4** — [Shared #911](https://github.com/higher-category-formalization/lean-formalizations/pull/911) `pushforwardComponentsAdjunction`, `pushforwardComponentsAdjunction_homEquiv`, `pushforwardComponentsAdjunction_homEquiv_symm`
- **Model** — Any simplicial map between bases in one universe
- **Hypotheses and notes** — Postcompose and take a right-anodyne replacement to obtain the left adjoint. Transpose a representative by first restricting it along the replacement unit and then applying the slice adjunction. Every strict extension in the reverse direction gives the same component. [Independent review](https://github.com/higher-category-formalization/lean-formalizations/pull/911#pullrequestreview-6512140919) covers this ordinary adjunction. Its base-change mate is computed below. Comparison with the contravariant model remains open.

**Proper base change on RFib components (CIS-2, toward Cisinski 4.4.8.5)**

- **Lean 4** — [Shared #912](https://github.com/higher-category-formalization/lean-formalizations/pull/912) `pushforwardBaseChange_app`, `pointwise_pushforwardComparison`, `isIso_pushforwardBaseChange`
- **Model** — Pullback square of simplicial sets. Pullback along the postcomposition leg preserves left anodynes. Arbitrary restriction leg.
- **Hypotheses and notes** — Every strict extension of the restricted replacement unit represents the corresponding component of the inverse mate. Under the stated properness hypothesis the mate is a natural isomorphism. Replacing properness with HTT smoothness on the same leg fails at the terminal endpoint. [Independent review](https://github.com/higher-category-formalization/lean-formalizations/pull/912#pullrequestreview-6512233829) covers the Shared component categories. The full model comparison and [source convention](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4284) remain open.

**Ordinary localization of the entire slice (CIS-2, toward Cisinski 4.1.16 and 4.4.8)**

- **Lean 4** — [Shared #916](https://github.com/higher-category-formalization/lean-formalizations/pull/916) `sliceComponents_isLocalization`, `projectionIsoSliceComponents`, `iff_pointwise_rightReplacement_map`
- **Model** — Any simplicial base and arbitrary objects of the slice
- **Hypotheses and notes** — Right-anodyne replacement followed by projection to components localizes the slice at right anodynes. Its restriction to right fibrations is identified with the projection by the actual units. For any two-out-of-three class containing right anodynes and agreeing with pointwise equivalences on right fibrations, testing strict fibers after replacement detects membership and gives the same localization. [Independent review](https://github.com/higher-category-formalization/lean-formalizations/pull/916#pullrequestreview-6512318275) covers these results. Applying them to the Book model under a compatible lock and comparing the derived mate remain open.

**Right derived slice pullback (CIS-2, toward Cisinski 4.4.8)**

- **Lean 4** — [Shared #920](https://github.com/higher-category-formalization/lean-formalizations/pull/920) `pullbackComparison_app`, `isIso_pullbackComparison_app_of_proper`, `pullbackComponents_isRightDerivedFunctor`
- **Model** — Any simplicial map between bases in one universe
- **Hypotheses and notes** — Restriction on right-fibration components is the total right derived functor of strict pullback followed by localization. The left Kan extension is preserved by arbitrary postcomposition. Every strict extension of the pulled-back replacement unit represents the comparison. It is invertible at proper objects, including all right fibrations. The terminal endpoint shows that HTT smoothness of the object does not suffice. [Independent review](https://github.com/higher-category-formalization/lean-formalizations/pull/920#pullrequestreview-6512391761) covers the Shared localization. Comparison to the Book model and its derived mate remains open.

**Derived postcomposition and slice adjunction (CIS-2, toward Cisinski 4.4.8)**

- **Lean 4** — [Shared #923](https://github.com/higher-category-formalization/lean-formalizations/pull/923) `pushforwardComparison_app`, `isIso_pushforwardComparison`, `derivedSliceAdjunction_eq`
- **Model** — Any simplicial map between bases in one universe, all slice objects
- **Hypotheses and notes** — The inverse mate of the derived pullback comparison is invertible everywhere. Its components are represented by strict extensions along the composite replacement unit. Component pushforward is the absolute left derived functor of postcomposition followed by localization. Mathlib's derived adjunction equals the component adjunction, including unit and counit. [Independent review](https://github.com/higher-category-formalization/lean-formalizations/pull/923#pullrequestreview-6512493542) covers the Shared comparison. The following comparison uses this adjunction.

**Base change by descent and conjugation (CIS-2, toward Cisinski 4.4.8.5)**

- **Lean 4** — [Shared #931](https://github.com/higher-category-formalization/lean-formalizations/pull/931) `conjugate_pushforwardComponentsSquare`, `derivedComponentBaseChange_eq`, `isIso_derivedComponentBaseChange`
- **Model** — Any commuting square of simplicial sets in one universe
- **Hypotheses and notes** — On right-fibration components the conjugate of descended postcomposition is the actual restriction square. Its inverse mate transposes to the pullback of the unit. The mate is invertible for pullback squares with HTT-proper postcomposition leg. HTT smoothness of that leg alone fails at the terminal vertex. [Independent review](https://github.com/higher-category-formalization/lean-formalizations/pull/931#pullrequestreview-6512666678). Comparison with the Book model remains open.

**Detecting smoothness by base change (CIS-2, toward Cisinski 4.4.9 and HTT 4.1.2.11)**

- **Lean 4** — [Shared #935](https://github.com/higher-category-formalization/lean-formalizations/pull/935) `isIso_baseChange_identity_iff`, `smoothMaps_iff_isIso_baseChange_vertex`
- **Model** — Arbitrary simplicial bases in one universe
- **Hypotheses and notes** — On right-fibration components the mate (4.4.8.6) is invertible when pullback along p preserves right anodynes. This property of p is equivalent to invertibility after every base change. It suffices to test the identity of the standard point over right-cofinal vertices, retaining both Cartesian squares. [Independent review](https://github.com/higher-category-formalization/lean-formalizations/pull/935#pullrequestreview-6512750931). The contravariant model comparison remains open.

</details>

<details>
<summary>Finality, contravariant models and anodyne extensions</summary>

**Finality over one right fibration (CIS-2, Cisinski 4.1.8–11)**

- **Lean 4** — [Shared #938](https://github.com/higher-category-formalization/lean-formalizations/pull/938) `isIso_sliceComponents_map_iff_isRightCofinal`, `rightAnodyne_iff_comp_of_rightAnodyne`
- **Model** — Arbitrary simplicial sets in one universe
- **Hypotheses and notes** — Section-space right cofinality is equivalent to invertibility of the actual slice triangle after every postcomposition in the component localization. A single right-fibration target suffices. The initial vertex over the standard point shows why the target hypothesis matters. [Independent review](https://github.com/higher-category-formalization/lean-formalizations/pull/938#pullrequestreview-6512831813). The mono cancellation of 4.1.10 is complete. The model comparison in 4.1.8–9 and 4.1.11 remains open.

**Weak equivalences of supplied slice models (CIS-2, toward Cisinski 4.1.5–16)**

- **Lean 4** — [Shared #944](https://github.com/higher-category-formalization/lean-formalizations/pull/944) `IsContravariantModel.classes`, `forall_weakEquivalence_iff_of_rightFibration`
- **Model** — Any simplicial base, model with the three specifications in 4.1.5
- **Hypotheses and notes** — All weak equivalences are detected in the component localization. Right-anodyne containment and pointwise detection between right fibrations follow. This gives both finality tests for a supplied family. [Independent review](https://github.com/higher-category-formalization/lean-formalizations/pull/944#pullrequestreview-6512943150). The construction on general bases is recorded below.

**Contravariant slices over Kan bases (CIS-2, Cisinski 4.1.5–6 in part)**

- **Lean 4** — [Shared #949](https://github.com/higher-category-formalization/lean-formalizations/pull/949) `KanQuillen.kanBase`, `KanQuillen.slice_unique`
- **Model** — Kan base, arbitrary triangles
- **Hypotheses and notes** — Monos and right fibrant objects determine the induced Kan–Quillen slice. The component functor inverts precisely total-space weak homotopy equivalences, a test that fails over Δ[1]. [Independent review](https://github.com/higher-category-formalization/lean-formalizations/pull/949#pullrequestreview-6513048090). The general construction below identifies this specialization. The Book comparison remains open.

**Contravariant model recognition (CIS-2, Cisinski 4.1.5 in part)**

- **Lean 4** — [Shared #965](https://github.com/higher-category-formalization/lean-formalizations/pull/965) `trivialCofs_eq_llp`, `existsUnique_iff`, `factors_of_solutionSet`
- **Model** — Arbitrary simplicial base
- **Hypotheses and notes** — Let T be the monos inverted by the slice component functor. They are exactly the maps lifting on the left against right fibrations with right-fibrant target. The specified model exists uniquely iff all maps factor through T followed by T.rlp. Factorization holds over right-fibrant targets. In general a small solution set for squares from boundaries to component equivalences suffices. The solution set is constructed below. [Review](https://github.com/higher-category-formalization/lean-formalizations/pull/965#pullrequestreview-6513438616).

**Filtered colimits of contravariant equivalences (CIS-2, Cisinski 4.1.5 and 4.1.17 in part)**

- **Lean 4** — [Shared #967](https://github.com/higher-category-formalization/lean-formalizations/pull/967) `equivalences_iff_boundary_lifts`, `preservesColimitsOfShape_boundaryDetector`, `equivalences_stableUnderColimitsOfShape`
- **Model** — Arbitrary simplicial base and small filtered diagrams
- **Hypotheses and notes** — The right factor of the map into the replacement of the target detects the component equivalences by boundary lifts. The detector preserves filtered colimits of actual slice arrows. Thus the intrinsic class is closed under those colimits, and so is the weak equivalence class of a supplied model. The solution set is constructed below. [Review](https://github.com/higher-category-formalization/lean-formalizations/pull/967#pullrequestreview-6513544608).

**Contravariant model structure and final maps (CIS-2, Cisinski 4.1.5, 8–9, 11 and 17)**

- **Lean 4** — [Shared #972](https://github.com/higher-category-formalization/lean-formalizations/pull/972) `boundarySolutionSet`, `existsUnique_model`, `isRightCofinal_iff_isFinalInContravariantModels`
- **Model** — Arbitrary simplicial base
- **Hypotheses and notes** — A small solution set for boundary squares gives the missing factorization. The resulting unique model has mono cofibrations, right fibrant objects and the required right fibrations between fibrant objects. It agrees with the Kan–Quillen slice on Kan bases. The universal finality criterion gives the mono, factorization and least-class tests, and a single right-fibration target detects finality. Weak equivalences are closed under small filtered colimits. The full comparison with section spaces in 4.1.16 remains open. [Independent review](https://github.com/higher-category-formalization/lean-formalizations/pull/972#pullrequestreview-6513639024).

**Right anodyne extensions and the walking isomorphism (CIS-2, Cisinski 4.1.6–7)**

- **Lean 4** — [Shared #953](https://github.com/higher-category-formalization/lean-formalizations/pull/953) `RightAnodyneInterval.intervalAnodyne_sInf_eq`, `cells`
- **Model** — Simplicial sets, J′ on the left, both vertices
- **Hypotheses and notes** — The least J′-anodyne class containing the positive horns is the right anodyne class. Adding endpoint boxes leaves both the lifting test and the explicit cell class unchanged. [Independent review](https://github.com/higher-category-formalization/lean-formalizations/pull/953#pullrequestreview-6513168019). [Shared #959](https://github.com/higher-category-formalization/lean-formalizations/pull/959) proves the same minimum for the saturation condition of 2.1.2, with no extra coproduct or continuity assumption.

**One-sided anodyne extensions (CIS-1, Cisinski 3.4.1)**

- **Lean 4** — [Shared #959](https://github.com/higher-category-formalization/lean-formalizations/pull/959) `leftAnodyne_isLeast`, `rightAnodyne_isLeast`, `hornFibrations_eq_rlp`
- **Model** — Simplicial sets
- **Hypotheses and notes** — The left and right classes are the least saturated classes generated by the horns omitting the last and first indices, respectively. Their right lifting classes recover the corresponding fibrations. [Review](https://github.com/higher-category-formalization/lean-formalizations/pull/959#pullrequestreview-6513324392).

**Inner-anodyne maps of relative right cones (HTT 2.1.2.3 and 2.2.4.1, CIS-1 and CIS-2)**

- **Lean 4** — **Proved** `Straightening.isPushout_relativeRightConeMap`, `Straightening.innerAnodyneExtensions_relativeRightConeMap`, `Straightening.innerAnodyneExtensions_identityInclusionRelativeRightConeMap`
- **Model** — A right-anodyne map over a fixed simplicial set in a common universe. Only the identity-point specialization assumes a quasicategory
- **Hypotheses and notes** — The map of relative cones is the cobase change of the right-anodyne join comparison with the empty-to-point inclusion. The specialization at the identity point in the slice is the marked cone map inducing g. [Book #173](https://github.com/higher-category-formalization/higher-topos-theory/pull/173) and [#1516](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1516) pin the actual shared relative-cone, ordinary-anodyne Hom and point-cone inputs under the production Book lock. [Exact independent review](https://github.com/higher-category-formalization/higher-topos-theory/pull/173#pullrequestreview-6329029460)

**Geometric weak equivalences in the marked straightening triangle (HTT 2.2.4.1, CIS-2 and CIS-4)**

- **Lean 4** — **Proved** [Book #175](https://github.com/higher-category-formalization/higher-topos-theory/pull/175) and [#1111](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1111) `simplicialGeometricWeakEquivalences_pointToSliceStraightening`, `simplicialGeometricWeakEquivalences_fromStraightening`, `isIso_map_pointToSliceStraightening`, `isIso_map_fromStraightening`
- **Model** — A quasicategory with any two vertices and the actual Book coherent realization
- **Hypotheses and notes** — **Local correctness** — PASS for geometric weak equivalence of the original g and f″ and their inversion in every localization at that class. Both actual cone marks are preserved. The original triangle and point-cone isomorphism give f″ by right cancellation. **Source applicability** — Source-faithful for the two original maps. For right slices the first factor follows from the HHR proof of the full proposition. [Exact independent review](https://github.com/higher-category-formalization/higher-topos-theory/pull/175#pullrequestreview-6329673598) · [IAS p. 88](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=106)

</details>

<details>
<summary>Synthetic fibrations, directed univalence and straightening</summary>

**Inner / cartesian / cocartesian fibrations & composition**

- **Rzk** — `is-inner-family`, `is-cocartesian-family` (`rzk-shott`), `is-cartesian-composite`, `is-cocartesian-composite` (`rzk-formalizations` `20`, `23`–`25`)
- **Lean 4** — Planned (HTT §2.4)
- **Model** — Quasicategory / CSS
- **Hypotheses and notes** — Closure under composition via relative inner tetrahedral horn fillers

**Discrete reflections & Quillen's Theorem B (canonicity, converse & small classifier)**

- **Rzk** — `dual-quillen-B-base-change-left-fibration` (`35`), `quillen-B-comparison-agrees-with-arrow-based-comparison` (`43`), `equiv-on-reflected-slice-from-fiber-comparisons` (`47`), `quillen-B-with-small-classifier` (`49`)
- **Lean 4** — Planned
- **Model** — Quasicategory / CSS
- **Hypotheses and notes** — **Conditional**. Given a reflected comma family, 31–32 compute total reflection, fibers and reindexing. Module 49 takes a small classifier and 35/45 require additional base-change data. From transition equivalences, first descend the reflected diagram together with its units and check the size and canonical comparison. The [CCW comparison](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1397#issuecomment-7701933659) is Source-faithful at the informal level. The [proof clarification](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1535) is separate.

**Exponentiable families, Rezk $\Sigma$, inner-horn telescopes & cocartesian Yoneda pullbacks**

- **Rzk** — `is-rezk-total-type-from-segal` (`50`), `is-segal-exponentiable-family-composition` (`55`), `iff-segal-exponentiable-cocartesian-families-and-covariant-representables` (`61`), `last-fiber-evaluation-adjunction` (`70`), `localization-total-type-at-lifted-marks-of-family-with-both-lifts` (`77`), `is-segal-relative-inner-horn-telescope-from-stage-factorization` (`80`), `is-equiv-gap-on-family-maps-of-cocartesian-yoneda-restrictions` (`99o`)
- **Lean 4** — Planned (Conduché / Ayala–Francis / HTT)
- **Model** — Quasicategory / CSS
- **Hypotheses and notes** — Dependent products, both-lift exponentiability, Segal telescopes & cocartesian Yoneda pullback squares (`50`–`99o`)

**$(\infty,1)$-Yoneda Lemma**

- **Rzk** — `yoneda-lemma` (`09-yoneda.rzk.md`)
- **Lean 4** — Planned (HTT §5.1.3)
- **Model** — Quasicategory / CSS
- **Hypotheses and notes** — Evaluation at the identity for a covariant family over a Segal type, with FunExt. The [source](https://arxiv.org/pdf/1705.07442#page=46) and the CSS transport ([#706](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/706)) have distinct targets.

**Straightening / Unstraightening for Spaces & Directed Univalence**

- **Rzk** — `rar`, `amazing-predicate`, `is-a-cov`, `is-a-cov-shape-ext`, `S`, `dirglue`, `dua`, `S-is-rezk-II` (`triangulated/01–05`)
- **Lean 4** — Planned (HTT §2.2 / §3.2)
- **Model** — Quasicategory / Triangulated
- **Hypotheses and notes** — **Conditional** on the modal and tiny-interval inputs. Distinguish `dua` from Rezk completeness of S. Check the joint model and reachable postulates ([#1403](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1403), [#709](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/709), [#711](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/711)).

**Straightening / Unstraightening for $`\mathrm{Cat}_\infty`$**

- **Rzk** — Planned (synthetic universe of Segal/Rezk types)
- **Lean 4** — Planned (HTT §3.2)
- **Model** — Quasicategory / CSS
- **Hypotheses and notes** — Gateway to HTT Ch. 5–6 and HA Ch. 2

</details>

## HTT Book Cartesian wrappers

Book `da6219f441e4adc48c81073f89f7facd19e04b9a` records HTT 2.4.1.3 as proved and reuses the shared interfaces for 2.4.1.4–7, 2.4.2.1 and 2.4.2.3–4. For 2.4.1.3(3) the Book proves the converse for an inner fibration $p$ when the image edge is Cartesian for $q$ and the original edge is Cartesian for $p\gg q$. The proof compares the actual overcategory maps, using the base change of the comparison for $q$ and cancellation against a right fibration. The Book orientation agrees with the shared incoming Cartesian and outgoing cocartesian lifts. The independent review finds all eight ledger rows Source-faithful, with the converse proved locally and consolidation tracked in #1685. [Book module](https://github.com/higher-category-formalization/higher-topos-theory/blob/da6219f441e4adc48c81073f89f7facd19e04b9a/HigherToposTheory/Chapter2/CartesianFibrations.lean) · [#1681 handoff](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1681#issuecomment-7728639733).

## Relative slice comparisons (HTT Proposition 2.1.2.1)

Fix simplicial sets $A,B,X,S$ in one arbitrary universe (`SSet.{u}`), a monomorphism $k:A\to B$, a diagram $p:B\to X$, and $q:X\to S$. Both comparisons exist for arbitrary maps. The hypotheses below give their lifting properties. In each row $F$ is the displayed comparison, and its two equations describe the legs of the **categorical pullback** on every probe $T$. Here $pk=p\circ k$ and $qp=q\circ p$. [IAS HTT, April 2017, p. 60](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=78).

**Under.** For $q$ an inner fibration, $`F:X_{p/}\to X_{pk/}\times_{S_{qpk/}}S_{qp/}`$ is a left fibration.

- **Book construction and its two legs** — For $e:B\star T\to X$ extending $p$, $`\pi_1F(e)=e\circ(k\star1_T)`$ and $`\pi_2F(e)=q\circ e`$. These are `simplicialUndercategoryRelativeComparison_fst` and `_snd` via `simplicialUndercategoryHomEquiv_change`. [Book comparison](https://github.com/higher-category-formalization/higher-topos-theory/blob/7139b9e351f9e564988f6ffb544fce7cda995d0c/HigherToposTheory/Chapter2/RelativeUndercategories.lean)
- **Book lifting conclusion** — `isLeftFibration_simplicialUndercategoryRelativeComparison` proves the Book conclusion for every monomorphic shape restriction and ambient inner fibration. [Book theorem](https://github.com/higher-category-formalization/higher-topos-theory/blob/b87e6c1efb27510ae602428a5ecf93ad94ef5bef/HigherToposTheory/Chapter2/RelativeSliceFibrations.lean)

**Over.** For $q$ a left fibration, $`F:X_{/p}\to X_{/pk}\times_{S_{/qpk}}S_{/qp}`$ is a left fibration.

- **Book construction and its two legs** — For $e:T\star B\to X$ extending $p$, $`\pi_1F(e)=e\circ(1_T\star k)`$ and $`\pi_2F(e)=q\circ e`$. `simplicialOvercategoryRelativeComparison_fst`, `_snd` and `_homEquiv` identify both legs. [Book comparison](https://github.com/higher-category-formalization/higher-topos-theory/blob/7139b9e351f9e564988f6ffb544fce7cda995d0c/HigherToposTheory/Chapter2/RelativeOvercategories.lean)
- **Book lifting conclusion** — `isLeftFibration_simplicialOvercategoryRelativeComparison` proves the Book conclusion for every monomorphic shape restriction and ambient left fibration. [Book theorem](https://github.com/higher-category-formalization/higher-topos-theory/blob/b87e6c1efb27510ae602428a5ecf93ad94ef5bef/HigherToposTheory/Chapter2/RelativeSliceFibrations.lean)

Both Book conclusions use the pinned shared results directly. The shared bifunctor gives the same two pushout legs and comparison arrow in the Book. [Reuse tracker #580](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/580)

HTT Proposition 2.1.2.5 now holds for the actual Book relative undercategory comparison in both cases. The comparison is a trivial Kan fibration for a right-anodyne restriction over an inner fibration and for a Kan-anodyne restriction over a left fibration. Corollary 2.1.2.2 follows on the Book undercategory by specializing to the empty diagram and the terminal ambient map. The actual projection restricts to the free right join factor, is a left fibration, and has quasicategory domain. The same terminal comparison gives trivial Kan lifting of restrictions along any right-anodyne shape map. [Book #80](https://github.com/higher-category-formalization/higher-topos-theory/pull/80) [Book #79](https://github.com/higher-category-formalization/higher-topos-theory/pull/79) · [HCF #312](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/312)

## From coherent Homs to the strict point fiber (source audit #777)

Fix $q:C\to D$ between quasicategories and **ordered** vertices $a,x$ in $C$. Write $qa,qx$ on the target side. Work in one arbitrary universe $u$ for simplicial sets, enriched objects and hom simplices. [HTT Definition 1.2.10.1](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61) requires the maps on Homs of $hq$ to be isomorphisms in the homotopy category of spaces $\mathcal H$. The missing comparison must identify the **induced maps** in the following square.

$$
\begin{array}{ccc}
[L_C(a,x)] & \xrightarrow{\alpha_C} & [H_C(a,x)]\\
\downarrow [L(q)] && \downarrow [H(q)]\\
[L_D(qa,qx)] & \xrightarrow{\alpha_D} & [H_D(qa,qx)] .
\end{array}
$$

- $`H_X(a,x)=\operatorname{Map}_{\mathfrak C[X]}(\bar a,\bar x)`$, where bars use the inverse object–vertex identification. $H(q)$ is the enriched hom map of `coherentRealization.map q`, transported along naturality of that identification at **both** vertices. This is the right vertical map to which full faithfulness applies.
- $L(q)$ is `leftMappingSpacePostcomp q a x`. On a probe $T$, postcompose $\Delta^0\star T\to C$ with $q$, keeping the point at $a$ and $T$ constant at $x$ before applying $q$. For $R(q)$ use $T\star\Delta^0$ with $T$ constant at $a$ and tip $x$. The common cylinder $`W_X`$ represents $\Delta^1\times T\to X$ with $0$ at $a$ and $1$ at $x$. Both comparisons $`l_X:L_X\to W_X`$ and $`r_X:R_X\to W_X`$ keep this order. This route needs no reversal of realization.

### Required comparisons

1. Require $`W(q)l_C=l_DL(q)`$ and $`W(q)r_C=r_DR(q)`$ for actual postcomposition. The two comparison maps have simplicial homotopy inverses for quasicategories. [#855](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/855) now provides both squares in shared `ac755fb1f28a24a5cfa3955d80186bf4a2d8ddf0`, included in the Book pin used for #912. See `rightMappingSpaceToCylinderFiber_naturality` in `MappingSpaceCylinderOpposite` and `MappingSpaceTransport` for `leftMappingSpaceToCylinderFiber_naturality` and `rightLeftMappingIso_naturality` (the inverse iso goes left to right). For the left comparison still require `leftMappingSpacePostcomp q a x = leftMappingSpaceMap q a x` by agreement on join probes.
2. In [§2.2.2](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=94), collapse the base of $`\Delta^n\star\{y\}`$ to $b$ to obtain $J^n$. Set $`Q^n=H_{J^n}(b,y)`$ and write $`F(K)=|K|_{Q^\bullet}`$. Construct $\pi:Q^\bullet\to\Delta^\bullet$ using maximum on nonempty subsets, proving descent through the quotient description of the **actual** weight and compatibility with simplex operators. For all $K$, prove $`p_K:F(K)\to K`$ is a weak homotopy equivalence (Proposition 2.2.2.7), with $`p_{K'}F(f)=fp_K`$ for every $f:K\to K'$.
3. On the generator represented by a marked $j:J^n\to X$, require $`c_X:F(R_X)\to H_X`$ to act by $H(j)$ on $Q^n$, and $`c_D F(R(q))=H(q)c_C`$. [Proposition 2.2.4.1](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=106) adds that $`c_X`$ is a weak homotopy equivalence for **every quasicategory** $X$. The nerve of a locally Kan category alone cannot supply this quantifier.
4. In $\mathcal H$ take $`\alpha_X=[c_X][p_{R_X}]^{-1}[r_X]^{-1}[l_X]`$ (rightmost first). Naturality gives $`[L(q)]=\alpha_D^{-1}[H(q)]\alpha_C`$. [Book #190](https://github.com/higher-category-formalization/higher-topos-theory/pull/190) identifies Kan replacement as a localization at the source weak homotopy equivalences and gives their inversion in the Kan homotopy category. Apply the Kan inverse criterion **only** to $L(q)$ between Kan complexes. For the point reduction, write each map from $\Delta^0$ as the constant at its vertex. Transport the codomain of `simplicialUndercategoryFiberPostcomp` along both `SSet.const_comp` equalities to match `simplicialUndercategoryFiberChange`. The strict point-fiber square and this reduction then give the route to [Lemma 2.4.5.1](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=153) and [#725](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/725). The Book ledger still tracks the final application in Lemma 2.4.5.1.

For [#1037](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1037), use $`(\mathrm{St}_S S_{/y})(x)`$ between $f'$ and $f''$ in the proof of Proposition 2.2.4.1. Apply [Proposition 2.2.3.15](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=105) to the right fibration $`S_{/y}\to S`$ at $s=x$. Its fiber is the right mapping space from $x$ to $y$. The [April 9, 2017 edition, p. 88](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=106) uses $x$ in both maps and the triangle. In the [pinned TeX](https://github.com/mjdonovan/HTT/blob/38bec533b6c3f80180a4d33425dd329e21602a67/chap2sec2-equivalence.tex#L835-L846), line 841 instead ends at $y$, which does not match the domain on line 837 for general $x,y$. The proposition itself is unchanged.

### Reuse boundary and Book specialization

[Book `d7fadb5`](https://github.com/higher-category-formalization/higher-topos-theory/blob/d7fadb5169ea426afd99e3993af591c7260a05ed/lake-manifest.json) fixes shared `4b705cc53fbc54097a383a3d16ab191866d7d42d` and Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. Prefix Book modules below by `HigherToposTheory.` and shared modules by `LeanFormalizations.Quasicategories.`. The same $u$ applies throughout except for the representable formula as indicated.

**Book `Chapter1.SimplicialNerve`**

`cosimplicialThickening`, `thickeningFunctor_endpointVertex`, `simplicialNerveHomSimplexEquiv` (object and hom universes $u,v$, simplices in $`\max(u,v)`$).

**Book `Chapter1.CoherentRealization`**

`coherentRealization` is the left Kan extension. `coherentRealizationAdjunction` gives the adjunction to `simplicialNerveFunctor`. `coherentRealizationStdSimplexIso`, `coherentRealizationObjectsIso` and `coherentRealizationObjectsIso_stdSimplex` fix natural labels.

**Book `Chapter2.LeftMappingSpaces`, `Chapter2.UndercategoryFiberHomotopy`, `Chapter2.UndercategoryFiberSkeletal`**

`simplicialUndercategoryPointFiberIsoLeftMappingSpace_postcomp` compares the actual maps for arbitrary simplicial sets. `simplicialUndercategoryPointFiberChange_hasSimplicialHomotopyInverse_iff_leftMappingSpace` and `hasSimplicialHomotopyInverse_simplicialUndercategoryFiberPostcomp_of_points` use quasicategories.

**Shared `RightMappingSpaces`, `CylinderMappingFiber`, `MappingSpaceCylinderComparison`**

`rightMappingSpaceMap_homEquiv`, `cylinderMappingFiberHomEquiv`, `leftMappingSpaceHomEquiv`, `leftMappingSpaceToCylinderFiber_computation`, `rightMappingSpaceToCylinderFiber_computation` give the probe and simplex formulas.

**Shared `MappingSpacesKan`, `KanFiberEquivalence`, `MappingSpaceCylinderOpposite`**

`leftMappingSpace_kanComplex`, `rightMappingSpace_kanComplex`, `hasSimplicialHomotopyInverse_leftMappingSpaceToCylinderFiber`, `hasSimplicialHomotopyInverse_rightMappingSpaceToCylinderFiber` require a quasicategory.

**Shared `KanReplacement`**

`kanHomotopyEnrichmentMap` applies `toKanHomotopyCategory` to the actual enriched map. `toKanHomotopyCategory_isLocalization_of_le` requires anodyne inclusion and inversion. `isIso_toKanHomotopyCategory_map_iff_of_kan` requires Kan source and target.

**Book dependency ([#895](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/895)).** The [import check](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc3d80be6da5ee778b3695b6a157561188008cd3/tests/RightMappingComparisonImports.lean) exercises the shared weight, generator and naturality square alongside the Book realization and right mapping spaces. That import check used an arbitrary realization.

**Book specialization ([#912](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/912)).** [Book #108](https://github.com/higher-category-formalization/higher-topos-theory/pull/108) identifies the strict right mapping fiber with the shared model by fixed-leg join probes. For any simplicial set, the Q-realization comparison now uses the Book coherent realization and its vertex isomorphism. Each generator acts by the enriched map of its marked simplex with both endpoints transported. The square commutes with ambient postcomposition. The Book proves the maximum-projection equivalence in step 2 as `coherentRightMappingProjection_geometricWeakEquivalence`. Step 3 now holds for every quasicategory by `simplicialGeometricWeakEquivalences_rightMappingComparison`. The HHR §6.2 square uses weak contractibility of the strict fibers of the necklace cocone. [Book #273](https://github.com/higher-category-formalization/higher-topos-theory/pull/273) records the full proposition as `proved` by this route and proves its consequences in HTT 1.2.12.5 and 1.2.12.7. Its consequence `simplicialGeometricWeakEquivalences_fiberToStraightening_sliceProjection` identifies the original first factor as a geometric weak equivalence for right slices. The source straightening proof via the general right-fibration comparison in 2.2.3.15 remains open. [Book #271](https://github.com/higher-category-formalization/higher-topos-theory/pull/271) · [Book integration #277](https://github.com/higher-category-formalization/higher-topos-theory/pull/277)

For the inner coface $\delta^1:[1]\to[2]$, the endpoint path $`\{0,1\}`$ goes to $`\{0,2\}`$ by direct image (`thickeningFunctor_endpointVertex`). The maximum goes from $1$ to $2$. In particular $Q(\delta^1):Q^1\to Q^2$ goes **forward** on weights, whereas the marked generator $j:J^2\to X$ restricts to $j\circ J(\delta^1)$. Thus $H(j)Q(\delta^1)=H(j\circ J(\delta^1))$. This tests direction without assuming the quotient computation.

## Dependencies & Related

- **Depends on**: [00. Foundations & Models](00-foundations-and-models.md), [01. Basic (∞,1)-Categories](01-infty-categories-basics.md)
- **Unlocks**: [03. Presentability & HTT](03-presentability-and-htt.md), [04. Higher Algebra](04-higher-algebra.md)
- **Open problems**: [Triangulated Modalities & Directed Univalence](../open-problems/triangulated-modalities-and-directed-univalence.md)
- **Optional external Lean prior art**: [External Lean 4 (∞,1)-Category & HTT Prior Art](../references/lean-infty-prior-art.md) (`unaoya/SerrePositivity` Yoneda & Left Straightening, `yun2liu3/lean4-simplicial` left/right fibrations, `TauCeti` $`\mathrm{Cat}_\infty`$).
