---
type: blueprint-topic
title: 01. Basic (∞,1)-Categories, Limits, Cofinality & Kan Extensions
description: Functor categories, final/initial objects, adjunctions, limits and colimits, Quillen's Theorem A, pointwise Kan extensions, and Beck–Chevalley conditions across synthetic Rzk and analytic Lean models.
track: infty-categories
status: bilingual-in-progress
tags:
  - infty-categories
  - adjunctions
  - limits
  - cofinality
  - kan-extensions
  - beck-chevalley
updated: "2026-12-30"
refs_file: 01-infty-categories-basics.refs.yml
---

# 01. Basic $(\infty,1)$-Categories, Limits, Cofinality & Kan Extensions

[Scope](#mathematical-scope) · [Models](#bilingual-correspondence-model--hypothesis-tracking) · [Kan extensions](#kan-extensions-and-quillen-a-in-the-synthetic-model) · [Sifted colimits](#finite-products-of-sifted-simplicial-colimits) · [Strong finality](#strong-finality-in-the-book) · [Dependencies](#dependencies--downstream) · [Declaration list](01-infty-categories-basics.refs.yml)

## Mathematical Scope

Core formal $(\infty,1)$-category theory prerequisite to HTT and HA (cf. Lurie HTT Ch. 4, Kerodon Ch. 7, Riehl–Verity Ch. 2–4, CCW):
- Final/initial objects in functor categories $B^A$
- Adjunctions (transposing, unit/counit, postcomposition lifting, uniqueness & comparison coherence)
- Limits & colimits (pointwise computation in functor categories, preservation/reflection)
- Cofinality & Quillen's Theorem A (weakly contractible comma categories)
- Pointwise left/right Kan extensions, binary & triple composition coherence, fiberwise Kan extensions, and Beck–Chevalley mates

## Bilingual Correspondence (Model & Hypothesis Tracking)

Each entry identifies the model and hypotheses for the Lean 4 target, including those in `lean-formalizations`. It includes the synthetic Rzk counterpart where one is recorded.

<details>
<summary>Enriched categories, fundamental groupoids and homotopy groups</summary>

**Strong equivalences (HTT Definition 1.1.3.1)**

- **Lean 4** — `IsStrongEquivalence`, `isStrongEquivalence_iff`
- **Model** — CG-enriched categories
- **Hypotheses** — The given hom maps are homeomorphisms. Each target object is isomorphic to an image in the ordinary category of points. Object universes may differ. [#206](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/206)

**Homotopy category of a topological category (HTT Definition 1.1.3.2)**

- **Lean 4** — `classOf_eq_iff`, `classOf_composePoints`, `toHomotopyCategory_map`
- **Model** — CG-enriched categories
- **Hypotheses** — Objects are unchanged. Morphisms are path components of hom spaces. Paired paths into the CG product make composition well-defined. [#239](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/239)

**Weak homotopy equivalences (HTT Definition 1.1.3.4)**

- **Lean 4** — `IsWeakHomotopyEquivalence`, `zerothHomotopyMap`, `homotopyGroupMap`
- **Model** — Topological spaces
- **Hypotheses** — The map induces a bijection on path components and group isomorphisms at each source point in all positive degrees. No CW hypotheses. [#274](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/274)

**Fundamental groupoid (HTT Remark 1.2.3.4)**

- **Lean 4** — `homotopyCategoryIsoFundamentalGroupoid`
- **Model** — Simplicial sets
- **Hypotheses** — For a Kan complex the canonical comparison from its homotopy category to its simplicial fundamental groupoid is an isomorphism of categories that preserves vertices and generating edges in both directions.

**Fixed-vertex spine composition (Cisinski (3.7.7.6), CIS-1)**

- **Lean 4** — [Shared #1286](https://github.com/higher-category-formalization/lean-formalizations/pull/1286) `spineComponentsEquiv`, `compositionOfSection_components`
- **Model** — Quasicategories in `SSet`
- **Hypotheses** — For every prescribed vertex tuple in dimension at least two and every section of the actual spine restriction, the long edge on connected components is chronological composition of the consecutive arrows in the homotopy category.

**Commutativity of higher homotopy groups (Cisinski 3.8.2, CIS-1)**

- **Lean 4** — [Shared #1302](https://github.com/higher-category-formalization/lean-formalizations/pull/1302) `homotopyGroup_mul_comm_of_two_le`
- **Model** — Pointed Kan complexes
- **Hypotheses** — For each degree at least two, the original simplicial homotopy group multiplication is commutative. A section with both strict units induces a looped operation that interchanges with the chronological group law on components.

**Invariance of homotopy groups under equivalences of Kan complexes (Cisinski 3.8.5, CIS-1)**

- **Lean 4** — [Shared #1305](https://github.com/higher-category-formalization/lean-formalizations/pull/1305) `homotopyGroupIso`, `homotopyGroupIso_apply`
- **Model** — Kan complexes with a specified vertex and its image
- **Hypotheses** — A categorical equivalence induces a multiplicative isomorphism in every positive degree. Its underlying function is the actual map on components of the iterated fixed-endpoint cylinder map.

**Homotopy groups of arbitrary simplicial sets via Ex∞ (Cisinski 3.8.6, CIS-1)**

- **Lean 4** — [Shared #1307](https://github.com/higher-category-formalization/lean-formalizations/pull/1307) `exInfinityVertexEquiv`, `exInfinityHomotopyGroup`, `homotopyGroupExInfinityIso`
- **Model** — Pointed simplicial sets and Kan–Quillen
- **Hypotheses** — The canonical trivial cofibration induces the actual bijection on vertices. The original group at the image vertex defines the extended group, and the same unit induces the comparison isomorphism on Kan inputs in every positive degree.

**Invariance of Ex∞ homotopy groups (Cisinski 3.8.7, CIS-1)**

- **Lean 4** — [Shared #1309](https://github.com/higher-category-formalization/lean-formalizations/pull/1309) `exInfinityHomotopyGroupIso`, `exInfinityHomotopyGroupMap_apply`
- **Model** — Pointed simplicial sets and Kan–Quillen
- **Hypotheses** — For every positive degree a weak homotopy equivalence induces a group isomorphism at a vertex and its image. The homomorphism is the actual iterated Ex∞ component map with the image vertex identified by unit naturality.

</details>

<details>
<summary>Pointed simplicial sets, smash products and simplicial nerves</summary>

**Freely adjoining a point (opening of Cisinski 3.8.8, CIS-1)**

- **Lean 4** — [Shared #1311](https://github.com/higher-category-formalization/lean-formalizations/pull/1311) `freePointedSSetAdjunction`, `freePointedSSetAdjunction_homEquiv_symm_right`
- **Model** — Arbitrary simplicial sets and pointed targets
- **Hypotheses** — The new right inclusion marks the literal coproduct with the standard point. The unit is the old summand inclusion, and the adjoint extension computes both summand maps.

**Pointed simplicial smash quotient (Cisinski 3.8.8.2, CIS-1)**

- **Lean 4** — [Shared #1313](https://github.com/higher-category-formalization/lean-formalizations/pull/1313) `pointedWedgeIsoCoproduct`, `pointedSmash_isPushout`, `pointedSmashHomEquiv`
- **Model** — Arbitrary pointed simplicial sets
- **Hypotheses** — The wedge is the actual union of the two marked product axes. The pointed smash pushout collapses both axes and represents product maps with both axes sent to the target marking.

**Pointed smash bifunctor and symmetry (Cisinski 3.8.8.3, CIS-1)**

- **Lean 4** — [Shared #1316](https://github.com/higher-category-formalization/lean-formalizations/pull/1316) `pointedSmashBifunctor`, `pointedSmashMap_quot`, `pointedSmashSymmetryNatIso`
- **Model** — Arbitrary pointed simplicial sets and pointed maps
- **Hypotheses** — The cartesian product map and both cartesian swaps descend to the literal pointed smash quotients. The opposite swap gives the inverse and the symmetry is natural in both factors.

**Left unit of the pointed simplicial smash (Cisinski 3.8.8.3, CIS-1)**

- **Lean 4** — [Shared #1318](https://github.com/higher-category-formalization/lean-formalizations/pull/1318) `pointedSimplicialZeroSphere`, `pointedSmashLeftUnitNatIso`
- **Model** — Arbitrary pointed simplicial sets
- **Hypotheses** — The zero-sphere is the freely pointed standard point. The left unitor projects from the old summand and sends the marked summand to the original point. Its inverse selects the old summand.

**Book coherent ordinal thickening and nerves (HTT 1.1.5.1 and 1.1.5.3–5)**

- **Lean 4** — **Reused**: `SimplicialThickening`, `SimplicialThickening.functor`. **Proved**: `thickeningFunctor_endpointVertex`, `cosimplicialThickening`, `simplicialNerveHomSimplexEquiv_naturality`, `simplicialNerveFunctorIso`, `singularEnrichmentHomIso`, `topologicalNerve`
- **Model** — Book simplicial categories, topological categories and `SSet`
- **Hypotheses** — Ordinal thickenings form a cosimplicial simplicial category and their maps preserve the endpoint vertex. Maps from standard simplices into the nerve correspond naturally to enriched functors. The topological nerve uses the actual singular enrichment, whose products and hom comparisons come from the compact Hausdorff test simplices.

**Finite-chain coherent Homs of ordinary poset nerves ([HTT Example 1.1.5.9, p. 23](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=41))**

- **Lean 4** — [Book #176](https://github.com/higher-category-formalization/higher-topos-theory/pull/176) `EndpointChain`, `compOrderHom`, `map_comp`; [Book #180](https://github.com/higher-category-formalization/higher-topos-theory/pull/180) `realizationIso`, `endpoint_vertex`, `homIso`, `homIso_hom_unit`, `homIso_hom_join`, `isInitial_of_not_le`
- **Model** — Arbitrary small partial orders in Book `coherentRealization.obj (nerve A)`. Each chain support is finite.
- **Hypotheses** — **Local PASS and Source-faithful for the finite-chain target ([#1076](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1076)).** Actual simplicial Homs in `coherentRealization.obj (nerve A)` at the objects identified by `coherentRealizationObjectsIso` are isomorphic to `nerve (EndpointChain a b)`, sending identities to singleton chains and composition to levelwise union, with initial Homs for incomparable endpoints. **Conditional for printed HTT Example 1.1.5.9.** The [printed statement](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/781) omits the finiteness qualifier and fails for infinite chains; ledger row `1.1.5.9` remains `planned`. [Independent review](https://github.com/higher-category-formalization/higher-topos-theory/pull/180#pullrequestreview-6336873793)

**Simplicial nerve of a locally Kan simplicial category (HTT Proposition 1.1.5.10)**

- **Lean 4** — **Reused**: `CategoryTheory.SimplicialNerve.quasicategory`
- **Model** — Shared simplicial categories and `SSet`
- **Hypotheses** — Every actual inner horn in the simplicial nerve has a filler when all mapping simplicial sets are Kan. The proof uses the licensed TauCeti rigidified horn comparison and supports independent object and hom universes.

**Inner fibration of simplicial nerves (HTT Remark 1.1.5.11)**

- **Lean 4** — **Proved**: `CategoryTheory.SimplicialNerve.innerFibration_map`. **Reused in the Book**: `simplicialNerveMap_innerFibration`
- **Model** — Shared and Book simplicial categories and `SSet`
- **Hypotheses** — If a simplicial functor induces a Kan fibration on each mapping simplicial set, the actual nerve map lifts every inner horn over the prescribed bottom simplex. The Book uses the shared relative construction through its definitionally identical postcomposition map.

**Book topological nerve is a quasicategory (HTT Corollary 1.1.5.12)**

- **Lean 4** — **Proved**: `topologicalNerve_quasicategory`
- **Model** — Book topological categories and `SSet`
- **Hypotheses** — For any topological category, the actual singular mapping simplicial sets are Kan by their natural comparison with ordinary singular sets. The shared locally Kan nerve theorem then gives inner-horn fillers in the actual topological nerve.

**Simplicial categories and their degreewise description (HTT Definition 1.1.4.1 and Remark 1.1.4.2)**

- **Lean 4** — **Reused**: `SmallSimplicialCategory`. **Proved**: `degreewiseCategoriesFullyFaithful`, `degreewiseCategoryOfFixedObjectsIso`, `exists_degreewiseCategoriesIso_iff_constantObjects`
- **Model** — Book `SSet`-enriched categories and simplicial diagrams of `Cat`
- **Hypotheses** — A diagram arises from a simplicial enrichment exactly when its underlying object simplicial set is isomorphic to a constant diagram. The reconstruction recovers the whole diagram, and natural transformations correspond to enriched functors.

</details>

<details>
<summary>Geometric equivalences, singular complexes and cubical grids</summary>

**Equivalence tests under actual change of enrichment ([HTT pp. 19–20](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=37), [HTT p. 25](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=43), [Remark 1.2.10.2, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #155](https://github.com/higher-category-formalization/higher-topos-theory/pull/155) identifies the actual H-enrichments through strictly inverse comparisons natural in the original enriched functors, and proves both functor predicates invariant under realization and singularization.
- **Model** — Arbitrary CGWH and simplicial enriched functors with common hom universe and independent object universes. The numbered coherent criteria use arbitrary simplicial sets.
- **Hypotheses** — The ledger records 1.1.4.4, 1.1.5.14 and the numbered equivalence criterion in 1.1.5.17. [Book #160](https://github.com/higher-category-formalization/higher-topos-theory/pull/160) identifies the adjunction of the existing topological nerve and the actual composed counit on each original Hom pair in an arbitrary common object and Hom universe. The topological counit map is a weak homotopy equivalence exactly when the strict right mapping comparison for that pair is. The general strict comparison, the equivalence properties of the coherent nerve unit and counit, Theorem 1.1.5.13 and the Rzk comparison remain open.

**Equivalence of the geometric presentations of H ([HTT p. 19](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=37), [Remark 1.2.10.2, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #153](https://github.com/higher-category-formalization/higher-topos-theory/pull/153) descends the actual realization and singular functors with monoidal comparison squares. The localized adjunction is an equivalence.
- **Model** — The existing CGWH and simplicial geometric localizations in any common universe
- **Hypotheses** — The actual localized unit and counit are invertible. The square and reflection along each descended functor compare invertible localized maps in both directions. Application to enriched functors and the coherent nerve and Rzk comparisons remain open.

**Actual CGWH realization–singular adjunction and finite products ([HTT p. 19](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=37), [Remark 1.2.10.2, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #152](https://github.com/higher-category-formalization/higher-topos-theory/pull/152) constructs the actual adjunction, the strong monoidal realization, and proves the actual unit and counit are weak equivalences.
- **Model** — Arbitrary simplicial set and CGWH space in one universe
- **Hypotheses** — The forgetful comparison identifies the realization, singular complex and unit and counit with the existing ordinary ones. Compact Hausdorff probes of an arbitrary CGWH source give the actual binary product lift. The terminal comparison uses the realized point. Descent to the localized presentations of H and the coherent nerve conditions remain open.

**Compactly generated weakly Hausdorff simplicial realization ([HTT p. 19](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=37), [Remark 1.2.10.2, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #151](https://github.com/higher-category-formalization/higher-topos-theory/pull/151) proves closed realized subcomplex ranges, compact generation, and weak Hausdorffness for the actual ordinary realization.
- **Model** — Arbitrary simplicial set and subcomplex in one universe. The intermediate equalizer criterion uses a locally compact probe.
- **Hypotheses** — Positive faces descend through the actual adjunction. The closed diagonal calculates closed equality loci on probes and the final topology gives weak Hausdorffness. The actual CGWH realization adjunction, its monoidal comparison and the localized equivalence of the presentations of H remain open.

**Ordinary realization unit and singular detection of weak equivalences ([HTT p. 19](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=37), [Remark 1.2.10.2, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #150](https://github.com/higher-category-formalization/higher-topos-theory/pull/150) proves the actual ordinary unit is a geometric weak equivalence and `singular_map_weakEquivalence_iff` and `cgSingular_weakEquivalence_iff`.
- **Model** — Arbitrary simplicial set, ordinary continuous map or CGWH morphism in the respective existing models
- **Hypotheses** — The naturality square for the ordinary counit detects weak equivalences in both directions at the actual source basepoints. The canonical singular comparison supplies the same test on CGWH maps. The whole localized H comparison remains open.

**Relative simplicial representatives and ordinary singular evaluation ([HTT p. 19](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=37), [Remark 1.2.10.2, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #148](https://github.com/higher-category-formalization/higher-topos-theory/pull/148) proves `exists_simplicialRepresentative` and `singularEvaluationCounit_isWeakHomotopyEquivalence`.
- **Model** — Every finite based cube in an arbitrary simplicial realization, and the actual ordinary counit for every `X : TopCat.{u}`
- **Hypotheses** — The actual simplicial representative is homotopic to the given cube relative to the whole boundary. The ordinary evaluation counit is bijective on components and on the actual positive homotopy groups at every realized source point. The comparison of the whole CGWH and simplicial localizations remains open.

**Positive labels on actual grid simplices ([HTT Remark 1.2.10.2, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #147](https://github.com/higher-category-formalization/higher-topos-theory/pull/147) proves `exists_relativeGridLabels`.
- **Model** — Any finite based cube in the actual realization of `E(K)` for arbitrary `K : SSet.{u}`, at its zero-labeled lift
- **Hypotheses** — One uniform grid has actual natural label vectors positive throughout each characteristic simplex and identically zero on the full simplicial boundary. These supply the characteristic simplex approximation.

**Actual realized cubical grid and whole boundary ([HTT Remark 1.2.10.2, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #146](https://github.com/higher-category-formalization/higher-topos-theory/pull/146) proves `cubicalHomeomorph`, `cubicalHomeomorph_face` and `range_realization_gridBoundary`.
- **Model** — Arbitrary finite dimension and `n + 1` intervals per axis, in actual ordinary realization
- **Hypotheses** — The coordinate homeomorphism uses actual simplicial projections. The union of actual simplicial face ranges realizes to the exact cubical boundary, including the empty boundary in dimension zero. This supplies the boundary input for relative approximation.

**Actual realized interval grid ([HTT Remark 1.2.10.2, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #145](https://github.com/higher-category-formalization/higher-topos-theory/pull/145) proves `intervalHomeomorph`, the exact oriented half-interval formulas and vertex coordinates.
- **Model** — The finite incidence nerve for `n + 1` intervals in arbitrary simplicial universe, with ordinary `TopCat` realization
- **Hypotheses** — The actual barycentric coordinate is a homeomorphism taking the first and last nodes to the endpoints. The cubical grid uses this realization in each coordinate.

**Actual interpolation to a positive-label face ([HTT Remark 1.2.10.2, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #144](https://github.com/higher-category-formalization/higher-topos-theory/pull/144) proves `positiveInterpolation_zero`, `positiveInterpolation_one`, `positiveInterpolation_subset` and `positiveInterpolation_vertex`.
- **Model** — A finite nonempty set of positive labels in the actual ordinary realization of `E(K)`, with `K : SSet.{u}` arbitrary
- **Hypotheses** — The continuous interpolation starts at the point itself and ends at the actual recorded simplex with the chosen weights. It respects weights extended by zero and fixes the zero-labeled vertex. The relative approximation uses these equations on each characteristic grid simplex.

**Actual simplex faces on positive label intersections ([HTT Remark 1.2.10.2, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #143](https://github.com/higher-category-formalization/higher-topos-theory/pull/143) proves `positiveFaceRecord_realizationPoint` and `positiveFaceRecord_subset`.
- **Model** — An arbitrary simplicial set and a finite nonempty label set in actual ordinary `TopCat` realization
- **Hypotheses** — The continuous record into discrete target simplices keeps the actual restricted simplex. Distinct parallel simplices may share all vertices and labels. The record agrees with the actual face restriction on smaller label sets and supplies the face for relative interpolation.

**Positive label support in the realized resolution ([HTT Remark 1.2.10.2, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #142](https://github.com/higher-category-formalization/higher-topos-theory/pull/142) proves `labelWeights_realizationPoint`, `iUnion_positiveLabelLocus` and `mem_positiveLabelLocus_realizationPoint`.
- **Model** — An arbitrary simplicial set in `SSet.{u}` with actual ordinary `TopCat` realization
- **Hypotheses** — The continuous distribution pushes each barycentric vector along its labels. Its positive loci form an open cover, and the distinguished vertex lift belongs only to the label-zero locus. The finite intersections support the actual simplex records used in relative approximation.

</details>

<details>
<summary>Labeled resolutions and relative lifting</summary>

**Based lift through the realized labeled counit ([HTT Remark 1.2.10.2, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #141](https://github.com/higher-category-formalization/higher-topos-theory/pull/141) proves `exists_basedSection` and `exists_basedCubeLift`.
- **Model** — An arbitrary simplicial set in `SSet.{u}`, a chosen vertex and actual ordinary `TopCat` realization
- **Hypotheses** — The section sends the chosen vertex to its zero-labeled lift. Its counit composite is homotopic to the identity fixing that vertex, so an actual based cube lifts up to homotopy relative to the whole boundary. The relative simplicial representative uses this homotopy to return to the original realization.

**Realized latching lifts of the labeled cylinder ([HTT Remark 1.2.10.2, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #140](https://github.com/higher-category-formalization/higher-topos-theory/pull/140) proves `mappingCylinder_latching_llp` and `mappingCylinder_latching_deformationRetract`.
- **Model** — A simplicial monomorphism in `SSet.{u}` and actual ordinary `TopCat` realization
- **Hypotheses** — The actual latching map satisfies both singular lifting tests and deforms onto its entire realized source while fixing it. This deformation supplies the vertex-based lift.

**Latching monomorphisms of the labeled cylinder ([HTT Remark 1.2.10.2, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #139](https://github.com/higher-category-formalization/higher-topos-theory/pull/139) proves `cylinderSimplexEquiv`, `mappingCylinderBottom_isPullback` and `mappingCylinder_latching_mono`.
- **Model** — Any simplicial map for the bottom square, a monomorphism for the latching criterion
- **Hypotheses** — Degreewise the actual cylinder is the disjoint sum of the original simplices on the top and prism simplices outside time one. The bottom square is a pullback and the actual relative latching map over a simplicial mono is mono. The realized lifting result uses this monomorphism.

**Mapping cylinder of the labeled resolution ([HTT Remark 1.2.10.2, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #138](https://github.com/higher-category-formalization/higher-topos-theory/pull/138) proves `mappingCylinder_isPushout`, `mappingCylinderDeformation` and `mappingCylinderRepresentableContractible`.
- **Model** — Any `SSet.{u}`, with the standard simplex for the contractibility conclusion
- **Hypotheses** — The actual counit attaches the upper face of the prism. The realized cylinder deforms onto its top and fixes the top throughout. Over a standard simplex its realization is contractible. The representable contractibility feeds the realized latching proof.

**Labeled resolutions of standard simplices ([HTT Remark 1.2.10.2, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #137](https://github.com/higher-category-formalization/higher-topos-theory/pull/137) proves `representableNerveIso`, `representableContraction` and `representableContractible`.
- **Model** — Every `Δ[n] : SSet.{u}`
- **Hypotheses** — The labeled resolution is the nerve of pairs of labels and target vertices ordered by strict increase of labels and weak increase of destinations, with equality allowed. Shifting the labels gives a contraction of the actual realization to the zero-labeled lift of vertex zero. This supplies the representable input for the mapping cylinder and relative latching argument.

**Labeled simplicial resolution ([HTT Remark 1.2.10.2, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #136](https://github.com/higher-category-formalization/higher-topos-theory/pull/136) proves `LabeledSimplicialResolution.functor`, `counit` and `counit_vertex`.
- **Model** — Any `SSet.{u}`
- **Hypotheses** — A resolved simplex is a weakly increasing natural label vector together with a simplex on its ordered distinct labels. The quotient on labels gives a natural map back to the original simplicial set and the zero-labeled lift lies over the given vertex. The functor preserves colimits and monomorphisms. The representable contraction and relative comparison follow in subsequent units.

**Realized lifting tests ([HTT Remark 1.2.10.2, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #135](https://github.com/higher-category-formalization/higher-topos-theory/pull/135) proves `realizedLiftingTests_iff` and `realizedLiftingTests_iff_deformationRetract`.
- **Model** — Simplicial maps and ordinary `TopCat.{u}`, with monomorphism for the deformation retraction criterion
- **Hypotheses** — The singular terminal and compact-open path endpoint tests give realized extension of maps and homotopies with both ends and the full side prescribed. For a monomorphism these tests hold exactly when the realization admits a strong deformation retraction. This is an input to the relative representation comparison.

**Realization of ordinary Kan anodyne extensions ([HTT Remark 1.2.10.2, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #156](https://github.com/higher-category-formalization/higher-topos-theory/pull/156) proves `realizedDeformationRetract_of_anodyneExtensions` and `simplicialGeometricWeakEquivalences_of_anodyneExtensions`.
- **Model** — Any ordinary Kan anodyne map in `SSet.{u}` and actual ordinary `TopCat.{u}` realization
- **Hypotheses** — The image is fixed throughout the realized deformation, and the actual map induces bijections on components and positive based homotopy groups at every source point. This supplies the anodyne input for the ordinary Kan localization comparison.

**Extension across realized monomorphisms ([HTT Remark 1.2.10.2, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #134](https://github.com/higher-category-formalization/higher-topos-theory/pull/134) proves `realized_mono_hep` and `extend_into_contractible`.
- **Model** — Any simplicial monomorphism and any `TopCat.{u}` codomain
- **Hypotheses** — A homotopy on the realized source extends with the given initial map and entire prescribed side. Maps into a contractible space extend across the realized monomorphism. These are prerequisites for the relative representation comparison.

</details>

<details>
<summary>Evaluation on realized cubes, singular vertices and components</summary>

**Kernel classes represented on realized cubes ([HTT Remark 1.2.10.2, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #133](https://github.com/higher-category-formalization/higher-topos-theory/pull/133) proves `singularEvaluationCounit_represented_kernel`.
- **Model** — Any `TopCat.{u}` space, a realized singular vertex, a homeomorphism from `|T|` to the finite cube, a pointwise realized representative and a subcomplex `B` with the whole cube boundary as the image of `|B.ι|`
- **Hypotheses** — If evaluation sends such a class to the identity, the nullhomotopy lifts on the actual prism relative to the entire boundary and the original class is trivial. Relative representation supplies such a representative for every based class.

**Evaluation at arbitrary realized basepoints ([HTT Remark 1.2.10.2, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #132](https://github.com/higher-category-formalization/higher-topos-theory/pull/132) proves `homotopyGroupMap_equivOfPath` and `singularEvaluationCounit_homotopyGroupMap_surjective_at`.
- **Model** — Any continuous map for path transfer, and any `TopCat.{u}` space for evaluation
- **Hypotheses** — Natural transport of the based quotient along paths preserves and reflects injectivity and surjectivity of the induced homomorphism. The actual evaluation counit is surjective in every positive degree at every realized point. The same basepoint transfer supplies injectivity after applying the represented-kernel criterion at a vertex.

**Evaluation on based cubes at singular vertices ([HTT Remark 1.2.10.2, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #131](https://github.com/higher-category-formalization/higher-topos-theory/pull/131) proves `singularEvaluationCounit_genLoop_surjective` and `singularEvaluationCounit_homotopyGroupMap_surjective`.
- **Model** — Any `TopCat.{u}` space and any realized singular vertex
- **Hypotheses** — Every finite based cube lifts through `|Sing X| → X` with its entire boundary fixed at the chosen vertex. The induced homomorphism is surjective in every positive degree at that vertex.

**Evaluation on points and path components ([HTT Remark 1.2.10.2, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #130](https://github.com/higher-category-formalization/higher-topos-theory/pull/130) proves `singularEvaluationCounit_realizedVertex` and `singularEvaluationCounit_components_bijective`.
- **Model** — Any topological space in TopCat.{u}
- **Hypotheses** — The actual evaluation counit `|Sing X| → X` sends each singular vertex to its original point. Its map on path components is the canonical component bijection.

**Ordinary action under singular enrichment ([HTT Remark 1.2.10.2, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #129](https://github.com/higher-category-formalization/higher-topos-theory/pull/129) proves `TopologicalCategory.singularComponentComparison_map` and `isEssentiallySurjective_iff_singular`.
- **Model** — Any CGWH-enriched functor with independent object universes and a common hom universe
- **Hypotheses** — The actual `cgSingular` identifies the ordinary categories through a fully faithful comparison preserving objects, identities, composition and the functor action. It preserves and reflects essential surjectivity. Full faithfulness requires comparing the actual isomorphisms in the topological and simplicial geometric localizations.

**Invariance within a fixed enrichment ([HTT Remark 1.2.10.2, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #128](https://github.com/higher-category-formalization/higher-topos-theory/pull/128) proves `GeometricFunctorInvariance.precomp_iff` and `postcomp_iff` with the Book-facing topological, simplicial and coherent-realization specializations.
- **Model** — Three independently sized object types with a common monoidal enrichment
- **Hypotheses** — Composition by an enriched equivalence on either side preserves and reflects enriched full faithfulness and ordinary essential surjectivity, separately. The singular ordinary comparison is proved above. Comparisons on whole H-hom maps across models remain open.

**Geometric equivalence of simplicial functors and maps ([HTT 1.2.10.1 and the separate criterion after 1.2.10.2, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Rzk** — [Rzk #116](https://github.com/higher-category-formalization/rzk-formalizations/pull/116) proves the internal criterion for Rezk types under ExtExt.
- **Lean 4** — [Book #127](https://github.com/higher-category-formalization/higher-topos-theory/pull/127) proves `SimplicialFunctor.isGeometricEquivalence_iff` and `SimplicialMap.isGeometricEquivalence_iff`.
- **Model** — Arbitrary simplicial functors with independent object universes and a common hom universe, and any simplicial map via coherent realization
- **Hypotheses** — The actual geometric hF admits an enriched quasi-inverse iff each geometric hom map is invertible and the original ordinary homotopy functor is essentially surjective. Together with Book #116, all three input forms of the numbered definition and the separate p. 43 criterion are checked. Remark 1.2.10.2 tracks invariance across models.

**Ordinary action of geometric simplicial hF ([HTT 1.2.10.1, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #126](https://github.com/higher-category-formalization/higher-topos-theory/pull/126) proves `simplicialGeometricUnitPointEquiv_pair` and `SimplicialFunctor.geometricComponentComparison_map`.
- **Model** — Any simplicial functor with a common hom universe and independent object universes
- **Hypotheses** — The isomorphism from the monoidal unit to the localization of Δ[0] transports the point pairing to the actual monoidal pairing. The fully faithful comparison keeps the objects, preserves identities and composition, and intertwines the two maps on each hom.

**Geometric H-enrichment of simplicial functors ([HTT 1.2.10.1, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Rzk** — [Rzk #116](https://github.com/higher-category-formalization/rzk-formalizations/pull/116) is a partial counterpart. It uses equivalences of internal hom types for Rezk types under ExtExt.
- **Lean 4** — [Book #125](https://github.com/higher-category-formalization/higher-topos-theory/pull/125) proves `simplicialGeometricWeakEquivalences_tensor` and `SimplicialFunctor.isFullyFaithful_iff_geometric`.
- **Model** — Maps in SSet.{u} and simplicial functors with arbitrary object universes
- **Hypotheses** — Realized projections jointly classify based homotopy groups via cubes and relative homotopies. Product stability gives the monoidal localization of [p. 19](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=37) and the H-enriched hF. The pairwise test is enriched full faithfulness. The comparison above identifies its underlying ordinary functor with the component functor.

</details>

<details>
<summary>Realization of products and equivalences of enriched categories</summary>

**Realization of arbitrary products on locally compact probes ([HTT 1.2.10.1, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #124](https://github.com/higher-category-formalization/higher-topos-theory/pull/124) proves `bijective_prodComparison_probe` by two Yoneda density arguments.
- **Model** — Arbitrary X,Y in SSet.{u}, locally compact probes in TopCat.{u} and compact Hausdorff probes in Type 0
- **Hypotheses** — The realized projections are jointly bijective on points and on maps from probes. When X is a standard simplex, `isIso_prodComparison_stdSimplex_left` gives the actual homeomorphism for arbitrary Y. Continuity on compact Hausdorff probes supplies the homotopy group comparison above.

**Realization of standard products ([HTT 1.2.10.1, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #123](https://github.com/higher-category-formalization/higher-topos-theory/pull/123) proves `isIso_prodComparison_stdSimplex` and computes the actual projections by adapting [the Tau Ceti coordinate computation](https://github.com/TauCetiProject/TauCeti/blob/c7c4564a2d2b8569c6b0b754ab2de02515355909/TauCeti/AlgebraicTopology/SimplicialSet/Realization/Basic.lean#L64-L72).
- **Model** — All pairs of standard simplices Δ[p], Δ[q], any universe
- **Hypotheses** — The geometric comparison to the product of the two realizations is a homeomorphism. Its coordinates are the barycentric marginals and the ordered support gives a common face. All finite simplicial sets have compact realization. The comparison on locally compact probes follows above.

**Barycentric weights for geometric enrichment ([HTT 1.2.10.1, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #122](https://github.com/higher-category-formalization/higher-topos-theory/pull/122) proves `MonotoneCoupling.existsUnique_coupling` and `map_eq_coupling`, adapting [Tau Ceti prefix sums](https://github.com/TauCetiProject/TauCeti/blob/c7c4564a2d2b8569c6b0b754ab2de02515355909/TauCeti/Algebra/BigOperators/Finset/PartialSum.lean#L83-L133).
- **Model** — Real probability weights on two arbitrary finite ordinals
- **Hypotheses** — A unique distribution with those marginals has totally ordered support. `orderedCoupling_iff` identifies [the raw weight formulation](https://github.com/TauCetiProject/TauCeti/blob/c7c4564a2d2b8569c6b0b754ab2de02515355909/TauCeti/Data/Finsupp/OrderedCoupling/Existence.lean#L71-L76) on normalized finite inputs. Lower rectangles have mass equal to the minimum of the two prefix sums. The resulting standard-simplex comparison is proved above.

**Full faithfulness of simplicial maps ([HTT 1.2.10.1, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #121](https://github.com/higher-category-formalization/higher-topos-theory/pull/121) proves `SimplicialMap.isFullyFaithful_iff` and `localizedCoherentHomEquiv_naturality` using the shared `realizedHomMap`.
- **Model** — Any simplicial map in one universe, any geometric localization
- **Hypotheses** — The test asks for isomorphisms on the localized coherent homs of every vertex pair. The action on points recovers the ordinary functor. The inner horn Λ[2,1] distinguishes the coherent and right mapping objects at (0,2). The comparison on quasicategories remains open.

**Essential surjectivity of simplicial maps ([HTT 1.2.10.1, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #120](https://github.com/higher-category-formalization/higher-topos-theory/pull/120) proves `coherentRealizationComponentsIso` and `coherentRealization_isEssentiallySurjective_iff`.
- **Model** — Any map of simplicial sets in one universe
- **Hypotheses** — Taking components of coherent realization gives a natural isomorphism with Mathlib’s ordinary homotopy category functor. It preserves the vertex labels, so essential surjectivity agrees for all maps. The geometric H-valued hom criterion is separate.

**Essential surjectivity of simplicial functors ([HTT 1.2.10.1, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #119](https://github.com/higher-category-formalization/higher-topos-theory/pull/119) proves `SimplicialFunctor.isEssentiallySurjective_iff` and `localizedHomEquiv_comp`.
- **Model** — Any simplicial functor with a common hom universe and independent object universes
- **Hypotheses** — Every target is isomorphic to an image iff each admits opposite vertices whose two composites are joined to the identity vertices after realization. Localized points recover ordinary identities, composition and the functor action. Under H-valued full faithfulness, essential surjectivity detects ordinary equivalence. The monoidal localization is constructed above.

**Ordinary component categories ([HTT 1.2.10.1, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Lean #556](https://github.com/higher-category-formalization/lean-formalizations/pull/556) proves `SimplicialComponents.isEquivalence_iff`.
- **Model** — Any simplicial functor with a common hom universe and independent object universes
- **Hypotheses** — Taking components preserves finite products. The ordinary functor on hom components is an equivalence iff it is essentially surjective and induces a bijection on each set of hom components. The H-valued hom test implies these bijections. Its converse and invariance across models do not follow from this criterion.

**Localized simplicial points ([HTT 1.2.10.1, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #118](https://github.com/higher-category-formalization/higher-topos-theory/pull/118) proves `localizedSimplexEquiv` and `localizedSimplexEquiv_map`.
- **Model** — Every simplicial set X, every standard simplex Δ[m] and any localization L at geometric weak equivalences
- **Hypotheses** — The maps L(Δ[m]) → L(X) correspond naturally to π₀ X. Any vertex of a simplex f computes the component representing L(f). Every map between standard simplices is a geometric weak equivalence by a homotopy fixing the entire cube boundary.

**Geometric hom test for simplicial functors ([HTT 1.2.10.1, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #117](https://github.com/higher-category-formalization/higher-topos-theory/pull/117) proves `SimplicialFunctor.isFullyFaithful_iff` and `IsFullyFaithful.bijective_mapπ₀`.
- **Model** — Any simplicial functor with a common hom universe and independent object universes
- **Hypotheses** — The simplicial components of X correspond naturally to the path components of its realization. Invertibility of each hom map in any localization at geometric weak equivalences forces bijections on hom components. This necessary condition uses no Kan assumptions. The comparison with the Kan and CG models remains open.

**Topological equivalence criterion ([HTT 1.2.10.1 and the criterion after 1.2.10.2, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #116](https://github.com/higher-category-formalization/higher-topos-theory/pull/116) proves `isGeometricEquivalence_iff`.
- **Model** — Any CGWH-enriched functor with one universe for hom spaces and independent object universes
- **Hypotheses** — The induced geometric hF admits an H-enriched quasi-inverse iff each localized hom map is invertible and the functor on path-component categories is essentially surjective. The identification of the underlying action preserves composition. The simplicial criteria are checked above.

**Maps out of the geometric unit ([HTT 1.2.10.1, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #114](https://github.com/higher-category-formalization/higher-topos-theory/pull/114) proves `localizedPointEquiv` and `geometricUnitHomEquiv_apply`.
- **Model** — Any localization L of CGWH at geometric weak equivalences
- **Hypotheses** — The path components of X correspond naturally to the arrows from L of the point to L of X. In the monoidal presentation, each represented point maps by the unit constraint followed by localization of its point map.

**Geometric topological hF ([HTT 1.2.10.1, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Lean 4** — [Book #113](https://github.com/higher-category-formalization/higher-topos-theory/pull/113) proves `cgWeakEquivalences_tensor` and `geometricHomotopyFunctor_map`.
- **Model** — CGWH homs in one universe and independent object universes
- **Hypotheses** — The two tensor projections identify path components and all positive homotopy groups with products. The resulting monoidal localization at geometric weak homotopy equivalences sends each original hom morphism of F to the corresponding one of hF.

</details>

<details>
<summary>Homotopy enrichment, localization and coherent realization</summary>

**Enriched equivalence criterion ([HTT §1.2.10, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Rzk** — [Rzk #116](https://github.com/higher-category-formalization/rzk-formalizations/pull/116) proves `iff-equiv-rezk-map-homs-and-objects`.
- **Lean 4** — [Lean #545](https://github.com/higher-category-formalization/lean-formalizations/pull/545) proves `EnrichedEquivalence.isEquivalence_iff`.
- **Model** — Rzk uses ExtExt and Rezk types in U. Lean takes any monoidal V.
- **Hypotheses** — A Rezk map is a type equivalence iff it induces equivalences on all hom types and every object is isomorphic to one in its image. Full faithfulness makes each isomorphism fiber a proposition. A V-functor admits an enriched quasi-inverse exactly when each hom map is an isomorphism in V and its underlying functor is essentially surjective. Both comparison isomorphisms satisfy naturality on whole hom objects. The Kan enrichment application checks on both pins. Comparison with the geometric localization H and invariance across the three models remain open.

**Homotopy enrichment via Kan replacement (HTT §1.1.4)**

- **Rzk** — `is-discrete-reflection-product-of-reflections`
- **Lean 4** — **Proved in the Kan model**: `toKanHomotopyCategory_preservesFiniteProducts`, `isIso_toKanHomotopyCategory_map_iff_of_kan`, `kanHomotopyEnrichmentMap`
- **Model** — Synthetic discrete reflection and the simplicial homotopy category of Kan complexes
- **Hypotheses** — Rzk assumes FunExt and two given reflections. Lean constructs an anodyne replacement for every simplicial set and transports enriched functors. Invertibility detects actual homotopy inverses between Kan inputs. The Kan localization models the geometric localization H by the comparison below. The synthetic comparison remains open. The Book supplies Definitions 1.1.4.4 and 1.1.5.14 in its geometric presentation.

**Localization at anodyne extensions (HTT §1.1.4, CIS-2, CIS-4)**

- **Lean 4** — **Proved** `isIso_toKanHomotopyCategory_map_of_anodyneExtensions`, `map_eq_of_homotopy_of_inverts_anodyneExtensions`, `toKanHomotopyCategory_isLocalization_of_le`, `toKanHomotopyCategory_isLocalization`
- **Model** — `SSet`, `KanHomotopyCategory`
- **Hypotheses** — The Kan homotopy category localizes all simplicial sets at anodyne extensions and at any larger class inverted by the same functor. [Book #157](https://github.com/higher-category-formalization/higher-topos-theory/pull/157) proves that every map inverted by this ordinary Kan localization is a geometric weak equivalence. The proof uses both actual realized inverse homotopies and the two natural anodyne replacement units. The geometric converse is proved in the next row.

**Kan–Quillen model (CIS-1, Cisinski 3.1.8–9)**

- **Lean 4** — [Shared #949](https://github.com/higher-category-formalization/lean-formalizations/pull/949) `KanQuillen.model_spec`, `KanQuillen.unique`
- **Model** — Simplicial sets, Kan localization
- **Hypotheses** — Monomorphisms and Kan fibrant objects alone determine the model. Its trivial cofibrations are the anodyne extensions, its fibrations are the Kan fibrations and the Kan localization detects its weak homotopy equivalences. [Independent review](https://github.com/higher-category-formalization/lean-formalizations/pull/949#pullrequestreview-6513048090).

**Geometric weak equivalences and Kan localization ([HTT §1.1.4, p. 19](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=37))**

- **Lean 4** — [Book #190](https://github.com/higher-category-formalization/higher-topos-theory/pull/190) proves `simplicialGeometricWeakEquivalences_iff_isIso_toKanHomotopyCategory_map` and `toKanHomotopyCategory_isLocalization_simplicialGeometricWeakEquivalences`
- **Model** — Arbitrary maps in `SSet.{u}`, actual `TopCat.{u}` realization, and the Kan homotopy category at the same universe
- **Hypotheses** — **Local correctness** — PASS for the equivalence of map tests and the localization. **Source applicability** — Source-faithful for the simplicial-set presentation of H. Simplicial realizations are CW complexes, and the comparison uses their ordinary geometric weak homotopy equivalences. The Kan-fibration lifting step takes Kan complexes at both ends. The equivalence of map tests applies to all simplicial sets. [Independent statement review](https://github.com/higher-category-formalization/higher-topos-theory/pull/190#issuecomment-7724773900) · [Independent size review](https://github.com/higher-category-formalization/higher-topos-theory/pull/190#issuecomment-7724774287)

**Full subcategory by the actual nerve pullback ([HTT §1.2.11 p. 44](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=62))**

- **Lean 4** — [Book #149](https://github.com/higher-category-formalization/higher-topos-theory/pull/149) proves `quasicategoryFullSubcategoryPullbackIso`, `fullSubcategoryPullbackIso_hom_fst` and `mem_fullSubcategory_obj_zero`.
- **Model** — A quasicategory and an object property on its ordinary homotopy category. The underlying full-subcomplex comparison also holds for any simplicial set.
- **Hypotheses** — The pullback of the nerve of the full inclusion along the actual nerve-adjunction unit is the simplicial subset on the chosen vertices. The comparison identifies its projection over the original simplicial set and recovers the shared final-vertices subcomplex. This covers the full case. General subcategories, their factorization and the final-vertex Kan and contractibility result remain separate. The terminology remark remains planned in the ledger.

**Coherent realization and its objects (HTT §1.1.5 and object labels of Definition 1.1.5.14)**

- **Lean 4** — **Proved**: `coherentRealization`, `coherentRealizationAdjunction`, `coherentRealizationStdSimplexIso`, `coherentRealizationObjectsIso`, `coherentRealizationObjectsIso_stdSimplex`
- **Model** — Book simplicial categories and `SSet`
- **Hypotheses** — Small colimits of simplicial categories are formed degreewise. The pointwise extension of the ordinal thickening is left adjoint to the simplicial nerve. Its objects are naturally the vertices of the original simplicial set, with the canonical ordinal labels on standard simplices.

**Coherent realization of inner horns (HTT Lemma 2.2.5.2, CIS-1)**

- **Lean 4** — **Proved** `CoherentWeight.innerHornRealizationIso`, `CoherentWeight.realizedInnerHornFace_comp_innerHornRealizationIso`, `CoherentWeight.innerHornRealizationIso_comp_inclusion`, `CoherentWeight.anodyneExtensions_realizedInnerHornHom`, `CoherentWeight.anodyneExtensions_realizedInnerHornHomMap`
- **Model** — A realization with natural agreement with ordinal thickening on standard simplices and preservation of the actual face colimit for the given inner horn. The marked form also uses a natural identification of realized objects with vertices
- **Hypotheses** — The realized inner horn is isomorphic to its existing enriched horn thickening. Each realized face is its canonical thickened face, and the actual horn inclusion corresponds to the enriched inclusion into the ordinal thickening. The Book coherent realization supplies the hypotheses. The actual realized generator induces an ordinary Kan anodyne extension on the enriched Hom for every ordered pair of realized objects, including the maps with both vertex endpoint identifications. The realized single horn cobase-change theorem below extends the actual Hom calculation. Extension to all inner-anodyne maps and the geometric comparison remain tracked in [Hub #1111](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1111).

**Coherent realization of inner-anodyne maps (HTT Lemma 2.2.5.2, CIS-1)**

- **Lean 4** — **Proved** `CoherentWeight.innerFibration_smallCoherentNerve_map`, `CoherentWeight.hasLiftingProperty_coherentRealization_innerAnodyne`, `CoherentWeight.bijective_obj_coherentRealization_innerAnodyne`, `CoherentWeight.coherentRealization_innerHornPushout`
- **Model** — A realization left adjoint to the actual small coherent nerve. The object-bijection and pushout statements use a natural identification of realized objects with vertices
- **Hypotheses** — Every inner-anodyne map realizes to a map with the enriched left lifting property against simplicial functors inducing ordinary Kan fibrations on all mapping simplicial sets. Its realized object map is bijective under the vertex comparison. A simplicial pushout of a generating inner horn gives the actual enriched pushout and both conclusions for the cobase-change map, with no restriction on the attaching map. The Book coherent adjunction supplies the model. The single horn cobase-change Hom theorem below is available. Extending it to all inner anodynes and the geometric weak-equivalence argument remain tracked in [Hub #1111](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1111).

**Simplicial categories with a prescribed forward Hom (HTT Appendix A.3.2, CIS-1)**

- **Lean 4** — **Proved** `SimplicialWalkingArrow.walkingSimplicialArrow`, `SimplicialWalkingArrow.map_forward`, `SimplicialWalkingArrow.markedFunctorEquiv`, `SimplicialWalkingArrow.markedFunctorEquiv_precomp`
- **Model** — An arbitrary simplicial set K and any small simplicial category in the same universe with two specified objects, which may coincide
- **Hypotheses** — The two-object category [1]ₖ has forward Hom K, unit endomorphism Homs and initial reverse Hom. A map K → L induces the original map on the forward Hom and fixes both source and target names. Enriched functors to the specified objects are classified by maps from K to their target Hom with both endpoint transports. The classification is natural under precomposition in K. The Hom filtration for the geometric comparison remain tracked in [Hub #1111](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1111).

**Coherent realization of an inner horn as an enriched Hom attachment (HTT Lemma 2.2.5.2, CIS-1)**

- **Lean 4** — **Proved** `CoherentWeight.isPushout_innerHornThickeningAttachment`, `CoherentWeight.isPushout_realizedInnerHornAttachment`, `CoherentWeight.isPushout_realizedInnerHornHomAttachment`
- **Model** — An inner index. The actual-realization statements assume agreement with ordinal thickenings on standard simplices and preservation of the actual horn face colimit. The literal Hom form requires both identifications with the extreme realized objects.
- **Hypotheses** — The actual realized inclusion is a strict enriched pushout of the two-object simplicial category map induced by the extreme Hom inclusion. The literal Hom form acts on the Hom between the two specified objects and their actual images. The universal property applies to arbitrary small simplicial categories. The actual Hom theorem for a single cobase change uses this attachment below. The stability needed for all inner anodynes and the geometric comparison remain tracked in [Hub #1111](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1111).

</details>

<details>
<summary>Enriched Hom words, reductions and length filtrations</summary>

**Ordinary anodyne word boundaries for enriched Hom attachments (HTT Proposition A.3.2.4, CIS-1)**

- **Lean 4** — **Proved** `EnrichedHomWordBoundary.isPushout_middleWordBoundary`, `EnrichedHomWordBoundary.enrichedWordSlot`, `EnrichedHomWordBoundary.mem_enrichedWordBoundary`, `EnrichedHomWordBoundary.anodyneExtensions_enrichedWordBoundary`, `EnrichedHomWordBoundary.anodyneExtensions_enrichedWordBoundary_range`
- **Model** — An arbitrary small simplicial category, two attaching objects which may coincide, two arbitrary outside objects, a positive word length, and an attaching subcomplex. The anodyne results assume the original attaching inclusion is ordinary Kan anodyne.
- **Hypotheses** — The finite alternating Hom words have actual new-slot projections. The boundary consists of words with a slot in the attaching subcomplex, and the recursive middle boundary is a pushout-product. Every positive-length word boundary inclusion is ordinary anodyne under that attaching hypothesis, including for the range of a monomorphic anodyne map. Reductions, the enriched quotient pushout and geometric comparison remain tracked in [Hub #1111](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1111).

**Elementary slot reductions for enriched Hom attachment words (HTT Proposition A.3.2.4, CIS-1)**

- **Lean 4** — **Proved** `EnrichedHomWordBoundary.restrictedWord`, `EnrichedHomWordBoundary.reduceEnrichedWordSlot`, `EnrichedHomWordBoundary.reduceEnrichedWordSlot_last`, `EnrichedHomWordBoundary.reduceEnrichedWordSlot_castSucc`, `EnrichedHomWordBoundary.reduceEnrichedWordSlot_slot`
- **Model** — Arbitrary small simplicial category and attaching objects, an attaching subcomplex and map to the old marked Hom, and one specified slot in a positive-length word
- **Hypotheses** — The restricted domain is the preimage of the attaching subcomplex under that actual slot projection. The reduction replaces the specified slot by its attaching image and composes its adjacent old arrows. At length zero the codomain is the old Hom. All surviving slots retain their original values in order. Double reductions, the enriched quotient pushout and geometric comparison remain tracked in [Hub #1111](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1111).

**Old postcomposition of restricted enriched Hom words (HTT Proposition A.3.2.4, CIS-1)**

- **Lean 4** — **Proved** `EnrichedHomWordBoundary.postcomposeRestrictedWord`, `EnrichedHomWordBoundary.postcomposeRestrictedWord_ι`, `EnrichedHomWordBoundary.reduceEnrichedWordSlot_postcompose`
- **Model** — Arbitrary small simplicial category and attaching objects, attaching subcomplex and map to the old marked Hom, and an arbitrary specified slot and outgoing old Hom
- **Hypotheses** — Actual old postcomposition preserves each slot and restricts to the original preimage subcomplex. Reducing the chosen slot commutes with this original postcomposition for any slot, including a sole slot with the literal old Hom as result. Double reductions, the enriched quotient pushout and geometric comparison remain tracked in [Hub #1111](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1111).

**Double reduction of restricted enriched Hom words (HTT Proposition A.3.2.4, CIS-1)**

- **Lean 4** — **Proved** `EnrichedHomWordBoundary.twoRestrictedSlots`, `EnrichedHomWordBoundary.reduceIntoRestrictedSlot`, `EnrichedHomWordBoundary.reduceEnrichedWordSlot_comm`
- **Model** — Arbitrary small simplicial category, marked objects, attaching subcomplex and map to the old marked Hom, and two distinct specified slots
- **Hypotheses** — Each reduction maps the actual intersection to the shorter subcomplex imposing the other original slot via its exact survivor reindexing. The two simplicial composites agree, including in the literal old Hom at resulting length zero. The generated word quotient, stability and geometric comparison remain tracked in [Hub #1111](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1111).

**Degreewise normal forms of enriched Hom words (HTT Proposition A.3.2.4, CIS-1)**

- **Lean 4** — **Proved** `EnrichedHomWordBoundary.wordReduction_existsUnique_irreducible`, `EnrichedHomWordBoundary.wordReduction_eqvGen_iff_normalForm_eq`, `EnrichedHomWordBoundary.oldHomIntoWordQuotient_injective`
- **Model** — Arbitrary small simplicial category, marked objects, attaching subcomplex and map, in every fixed simplex degree
- **Hypotheses** — Each actual slot reduction removes one new slot. Each word has a unique reachable irreducible form, and equal normal forms characterize the generated equivalence. The literal old Hom embeds into the degreewise quotient. Simplicial quotient operations, the filtration pushout and geometric comparison remain tracked in [Hub #1111](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1111).

**Simplicial quotient of enriched Hom words (HTT Proposition A.3.2.4, CIS-1)**

- **Lean 4** — **Proved** `EnrichedHomWordBoundary.wordReduction_map`, `EnrichedHomWordBoundary.enrichedWordSimplicialQuotient`, `EnrichedHomWordBoundary.wordOfLengthToSimplicialQuotient_reduction`, `EnrichedHomWordBoundary.mono_oldHomToSimplicialWordQuotient`
- **Model** — Arbitrary small simplicial category, marked objects, attaching subcomplex and map to the old marked Hom
- **Hypotheses** — Actual simplex operators preserve elementary reduction at the same restricted slot and descend to the degreewise quotients. The canonical word maps identify the actual reduction, and the literal old Hom includes by a monomorphism. The filtration stages, enriched pushout and geometric comparison remain tracked in [Hub #1111](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1111).

**Length filtration of the enriched Hom word quotient (HTT Proposition A.3.2.4, CIS-1)**

- **Lean 4** — **Proved** `EnrichedHomWordBoundary.monotone_enrichedWordQuotientStage`, `EnrichedHomWordBoundary.iSup_enrichedWordQuotientStage`, `EnrichedHomWordBoundary.wordClass_mem_stage_iff`, `EnrichedHomWordBoundary.oldHomIsoWordQuotientStageZero_hom_ι`
- **Model** — Arbitrary small simplicial category, marked objects, attaching subcomplex and map to the old marked Hom
- **Hypotheses** — The actual subcomplex stages are increasing and exhaustive. In each simplex degree a class belongs to a given stage exactly when its irreducible representative has length at most the bound. The stage-zero comparison recovers the literal old Hom and its inclusion. The successor pushout, enriched composition and geometric comparison remain tracked in [Hub #1111](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1111).

**Successor pushouts of the enriched Hom word filtration (HTT Proposition A.3.2.4, CIS-1)**

- **Lean 4** — **Proved** `EnrichedHomWordBoundary.preimage_enrichedWordQuotientStage`, `EnrichedHomWordBoundary.injOn_enrichedWordToSuccStage_compl_boundary`, `EnrichedHomWordBoundary.isPushout_enrichedWordQuotientStage_succ`, `EnrichedHomWordBoundary.anodyneExtensions_enrichedWordQuotientStageSucc`
- **Model** — Arbitrary small simplicial category, marked objects, attaching subcomplex and map to the old marked Hom
- **Hypotheses** — The actual slot boundary is the preimage of the previous stage, and the actual word map is injective outside it. The canonical successor square is a pushout. Each successor inclusion is ordinary anodyne when the attaching inclusion is ordinary anodyne. The exhaustive chain comparison, enriched pushout and geometry remain tracked in [Hub #1111](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1111).

**Exhaustive sequential enriched Hom word filtration (HTT Proposition A.3.2.4, CIS-1)**

- **Lean 4** — **Proved** `EnrichedHomWordBoundary.enrichedWordFiltrationIsColimit`, `EnrichedHomWordBoundary.enrichedWordFiltrationTransfiniteComposition`, `EnrichedHomWordBoundary.anodyneExtensions_oldHomToSimplicialWordQuotient`
- **Model** — Arbitrary small simplicial category, marked objects, attaching subcomplex and map to the old marked Hom
- **Hypotheses** — The actual length-stage inclusions to the simplicial word quotient give its colimit. For an ordinary anodyne attaching inclusion, the literal old Hom inclusion is a sequential composition of ordinary anodyne successor inclusions and is ordinary anodyne. The transport theorem below applies this filtration to the actual old leg of every pushout of the original subcomplex span. The marked geometric comparison is tracked in [Hub #1111](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1111).

</details>

<details>
<summary>Composition and evaluation of enriched Hom words</summary>

**Actual enriched Hom word concatenation (HTT Proposition A.3.2.4, CIS-1)**

- **Lean 4** — **Proved** `EnrichedHomWordBoundary.concatEnrichedWord`, `EnrichedHomWordBoundary.concatEnrichedWord_zero_right`, `EnrichedHomWordBoundary.concatEnrichedWord_zero_zero`, `EnrichedHomWordBoundary.concatEnrichedWord_slot_left`, `EnrichedHomWordBoundary.concatEnrichedWord_slot_right`
- **Model** — Arbitrary small simplicial category, marked objects, intermediate old object and simplicial set of new slots
- **Hypotheses** — The actual concatenation composes adjacent old arrows, specializes to the original enriched composition at two zero lengths, and preserves all new slots at their literal left and right indices. The reduction and quotient composition laws below assemble these words into the strict pushout used by the route to [Hub #1111](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1111).

**Left reductions of actual enriched Hom word concatenation (HTT Proposition A.3.2.4, CIS-1)**

- **Lean 4** — **Proved** `EnrichedHomWordBoundary.concatLeftIndex`, `EnrichedHomWordBoundary.concatPositiveLeftWord`, `EnrichedHomWordBoundary.concatRestrictedLeftWord`, `EnrichedHomWordBoundary.concatRestrictedLeftWord_ι`, `EnrichedHomWordBoundary.reduceEnrichedWordSlot_concat_left`
- **Model** — Arbitrary small simplicial category, marked objects, intermediate old object, attaching subcomplex and attaching map
- **Hypotheses** — Concatenation lifts to the actual restricted word at its retained left slot. Elementary reduction at that slot agrees with first reducing the left word and concatenating with the same right word. Together with the right reduction below, this yields the strict pushout composition used by the route to [Hub #1111](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1111).

**Right reductions of actual enriched Hom word concatenation (HTT Proposition A.3.2.4, CIS-1)**

- **Lean 4** — **Proved** `EnrichedHomWordBoundary.concatEnrichedWord_postcompose_right_app`, `EnrichedHomWordBoundary.concatRestrictedRightWord`, `EnrichedHomWordBoundary.concatRestrictedRightWord_ι`, `EnrichedHomWordBoundary.reduceEnrichedWordSlot_concat_right`
- **Model** — Arbitrary small simplicial category, marked objects, intermediate old object, attaching subcomplex and attaching map
- **Hypotheses** — Concatenation lifts to the actual restricted word at its retained right slot. Elementary reduction there agrees with first reducing the right word and then concatenating. The last-slot argument uses the original old postcomposition interchange. The quotient composition and strict pushout below use this right reduction as a prerequisite for [Hub #1111](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1111).

**Composition of actual enriched Hom word quotients (HTT Proposition A.3.2.4, CIS-1)**

- **Lean 4** — **Proved** `EnrichedHomWordBoundary.enrichedWordSimplicialQuotientComp`, `EnrichedHomWordBoundary.enrichedWordSimplicialQuotientComp_words`, `EnrichedHomWordBoundary.enrichedWordSimplicialQuotientComp_old`
- **Model** — Arbitrary small simplicial category, marked objects, intermediate old object, attaching subcomplex and attaching map
- **Hypotheses** — Actual concatenation respects each elementary relation and descends to a simplicial composition map. It acts by the original concatenation on word representatives and by the original enriched composition on literal old Homs. The associativity and unit laws below use this actual composition to give the strict pushout used by the route to [Hub #1111](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1111).

**Associativity of actual enriched Hom word quotient composition (HTT Proposition A.3.2.4, CIS-1)**

- **Lean 4** — **Proved** `EnrichedHomWordBoundary.enrichedWordSimplicialQuotientComp_assoc`
- **Model** — Arbitrary small simplicial category, marked objects, intermediate old objects, attaching subcomplex and attaching map
- **Hypotheses** — The two parenthesizations of the actual simplicial quotient composition agree under the Cartesian simplicial associator. The original words associate by induction on the third length, including original old postcomposition at zero. The supplied unit laws below complete the enriched category of the strict pushout used by the route to [Hub #1111](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1111).

**Units of actual enriched Hom word quotient composition (HTT Proposition A.3.2.4, CIS-1)**

- **Lean 4** — **Proved** `EnrichedHomWordBoundary.concatEnrichedWord_app_rightUnit`, `EnrichedHomWordBoundary.enrichedWordSimplicialQuotientId`, `EnrichedHomWordBoundary.enrichedWordSimplicialQuotientComp_id_comp`, `EnrichedHomWordBoundary.enrichedWordSimplicialQuotientComp_comp_id`
- **Model** — Arbitrary small simplicial category, old objects, attaching marks, subcomplex and attaching map
- **Hypotheses** — The original enriched identity followed by the literal old Hom inclusion is the identity of the actual quotient Hom. Both Cartesian simplicial unit diagrams hold for the actual quotient composition. These unit maps give the original identities in the strict pushout below. The marked geometric comparison is tracked in [Hub #1111](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1111).

**The actual enriched category of Hom word quotients (HTT Proposition A.3.2.4, CIS-1)**

- **Lean 4** — **Proved** `EnrichedHomWordBoundary.enrichedWordQuotientCategory`, `EnrichedHomWordBoundary.enrichedWordQuotientCategory_hom`, `EnrichedHomWordBoundary.enrichedWordQuotientCategory_id`, `EnrichedHomWordBoundary.enrichedWordQuotientCategory_comp`, `EnrichedHomWordBoundary.oldEnrichedHomToWordQuotientCategory`, `EnrichedHomWordBoundary.oldEnrichedHomToWordQuotientCategory_obj`, `EnrichedHomWordBoundary.oldEnrichedHomToWordQuotientCategory_map`, `EnrichedHomWordBoundary.mono_oldEnrichedHomToWordQuotientCategory_map`
- **Model** — Arbitrary small simplicial category, old objects, attaching marks, subcomplex and attaching map
- **Hypotheses** — The actual quotient Homs, identities and composition give a simplicial category on the original objects. The original category includes by the same old objects and literal old Hom monomorphisms. The generator square and universal property below give the actual strict pushout on these objects. The marked geometric comparison is tracked in [Hub #1111](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1111).

**The actual marked generator square of enriched Hom word quotients (HTT Proposition A.3.2.4, CIS-1)**

- **Lean 4** — **Proved** `EnrichedHomWordBoundary.enrichedWordQuotientGeneratorMap`, `EnrichedHomWordBoundary.enrichedWordQuotientGeneratorMap_app`, `EnrichedHomWordBoundary.enrichedWordQuotientGeneratorMap_attaching`, `EnrichedHomWordBoundary.enrichedWordQuotientAttaching`, `EnrichedHomWordBoundary.enrichedWordQuotientGenerator`, `EnrichedHomWordBoundary.enrichedWordQuotientGenerator_source`, `EnrichedHomWordBoundary.enrichedWordQuotientGenerator_target`, `EnrichedHomWordBoundary.enrichedWordQuotientGenerator_homMap`, `EnrichedHomWordBoundary.enrichedWordQuotientAttachingSquare`, `EnrichedHomWordBoundary.enrichedWordQuotientAttachingCocone`
- **Model** — Arbitrary small simplicial category, attaching marks, original attaching subcomplex and map
- **Hypotheses** — The new generator is the length-one original quotient word with both old identities. Its restriction agrees with the original attachment and forms the actual enriched cocone with the old inclusion. The universal property below is for this exact cocone. The marked geometric comparison is tracked in [Hub #1111](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1111).

**Evaluation of actual enriched Hom words in target cocones (HTT Proposition A.3.2.4, CIS-1)**

- **Lean 4** — **Proved** `EnrichedHomWordBoundary.evaluateEnrichedWord`, `EnrichedHomWordBoundary.evaluateEnrichedWord_zero`, `EnrichedHomWordBoundary.evaluateEnrichedWord_append`, `EnrichedHomWordBoundary.evaluateEnrichedWord_app_generator`, `EnrichedHomWordBoundary.enrichedWordCoconeGenerator_source`, `EnrichedHomWordBoundary.enrichedWordCoconeGenerator_target`, `EnrichedHomWordBoundary.enrichedWordCoconeGenerator`, `EnrichedHomWordBoundary.enrichedWordCoconeGenerator_attaching`
- **Model** — Arbitrary small simplicial categories, original attaching data and target enriched cocone
- **Hypotheses** — The actual original finite words evaluate by the old enrichment map, the new slot map and the original ordered append decomposition. An arbitrary target cocone gives both marked images and the original attaching equation.

**Evaluation respects actual elementary enriched word reductions (HTT Proposition A.3.2.4, CIS-1)**

- **Lean 4** — **Proved** `EnrichedHomWordBoundary.evaluateEnrichedWord_postcompose`, `EnrichedHomWordBoundary.evaluateEnrichedWord_reduction`, `EnrichedHomWordBoundary.evaluateEnrichedWord_cocone_reduction`
- **Model** — Arbitrary small simplicial categories, original attaching data and target enriched cocone
- **Hypotheses** — The actual evaluator respects original old postcomposition and every original elementary restricted-slot reduction with its original attaching map. The target cocone supplies exactly the attaching equation.

**Evaluation of the actual simplicial enriched Hom word quotient (HTT Proposition A.3.2.4, CIS-1)**

- **Lean 4** — **Proved** `EnrichedHomWordBoundary.evaluateEnrichedWordSimplicialQuotient`, `EnrichedHomWordBoundary.wordOfLengthToSimplicialQuotient_evaluate`, `EnrichedHomWordBoundary.oldHomToSimplicialWordQuotient_evaluate`, `EnrichedHomWordBoundary.enrichedWordQuotientGeneratorMap_evaluate`, `EnrichedHomWordBoundary.evaluateEnrichedWordCoconeQuotient`
- **Model** — Arbitrary small simplicial categories, original attaching data and target enriched cocone
- **Hypotheses** — The original elementary reduction equality gives well-defined evaluation on each actual quotient class. It is natural on actual simplex operators, agrees with every original word evaluation, and preserves the literal old Hom and new generator maps. The arbitrary actual cocone supplies the exact attaching equation. The composition law for these descended maps is `EnrichedHomWordBoundary.evaluateEnrichedWordSimplicialQuotient_comp`.

**Composition of evaluation on actual enriched Hom word quotients (HTT Proposition A.3.2.4, CIS-1)**

- **Lean 4** — **Proved** `EnrichedHomWordBoundary.evaluateEnrichedWord_concat`, `EnrichedHomWordBoundary.evaluateEnrichedWordSimplicialQuotient_comp`, `EnrichedHomWordBoundary.evaluateEnrichedWordCoconeQuotient_comp`
- **Model** — Arbitrary small simplicial categories, original attaching data and target enriched cocone
- **Hypotheses** — The original evaluator carries literal concatenation to ordered target composition. The right zero-length case is old postcomposition and a positive right word retains both actual final factors. The descended evaluation preserves the original quotient composition, also for an arbitrary actual target cocone. This composition law gives the descent functor in the strict pushout below, a shared prerequisite for the geometric weak-equivalence and localization statements for the actual marked g and f″ in [Hub #1111](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1111).

</details>

<details>
<summary>Enriched pushouts, Kan criteria and finality</summary>

**Strict enriched pushout of actual Hom word quotients (HTT Proposition A.3.2.4, CIS-1)**

- **Lean 4** — **Proved** `EnrichedHomWordBoundary.enrichedWordQuotientCoconeDesc`, `EnrichedHomWordBoundary.enrichedWordQuotientCoconeDesc_inr`, `EnrichedHomWordBoundary.enrichedWordQuotientCoconeDesc_inl`, `EnrichedHomWordBoundary.enrichedWordQuotientCoconeDesc_unique`, `EnrichedHomWordBoundary.enrichedWordQuotientAttachingCoconeIsColimit`
- **Model** — Arbitrary small simplicial category, original attaching subcomplex, map and both marked objects, and arbitrary target cocone
- **Hypotheses** — The existing actual marked attaching cocone is a strict enriched pushout. Descent uses the original old-object function and quotient evaluation, gives both original leg equations, and is unique because every finite word is generated by actual old arrows and the original new slot before passing to the quotient. The isomorphism to arbitrary presentations of this original subcomplex span supplies the actual old Hom stability below. The realized single horn result below uses that transport. Extension to all inner anodynes is a further prerequisite for the marked geometric comparison in [Hub #1111](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1111).

**Anodyne old Homs of actual enriched attaching pushouts (HTT Proposition A.3.2.4, CIS-1)**

- **Lean 4** — **Proved** `EnrichedHomWordBoundary.enrichedWordQuotientPushoutIso`, `EnrichedHomWordBoundary.enrichedWordQuotientPushout_inr_obj_bijective`, `EnrichedHomWordBoundary.anodyneExtensions_enrichedWordQuotientPushout_inr_map`
- **Model** — Arbitrary small simplicial category, original subcomplex attachment and both marks, and any pushout of the original span. Ordinary anodyne subcomplex inclusion for the Hom statement
- **Hypotheses** — The canonical enriched isomorphism preserves both literal legs. The actual old leg is a bijection on objects and ordinary anodyne on the actual Homs of all original ordered pairs. The proof transports both Hom endpoints through the comparison with the strict word pushout. The single realizing horn cobase-change theorem below applies this transport. Extension to all inner anodynes is a shared prerequisite for the marked geometric comparison in [Hub #1111](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1111).

**Enriched model structure (HTT Proposition A.3.2.4)**

- **Lean 4** — **Proved** `HigherToposTheory.EnrichedModel.exists_enrichedModelCategory`
- **Model** — Categories enriched in a model category satisfying the original Appendix A.3.2 hypotheses.
- **Hypotheses** — The model uses the specified generated cofibrations and the original enriched weak equivalences. The proof checks the two prescribed pushouts and the full weak-equivalence class. [Book #951](https://github.com/higher-category-formalization/higher-topos-theory/pull/951) · [Book #1045](https://github.com/higher-category-formalization/higher-topos-theory/pull/1045)

**Actual old Homs of a realized inner-horn cobase change (HTT Lemma 2.2.5.2, CIS-1)**

- **Lean 4** — **Proved** `CoherentWeight.anodyneExtensions_realizedInnerHornCobaseChangeHom`
- **Model** — An original generating inner horn, any original attaching map and supplied simplicial pushout. The realization agrees on ordinal thickenings and preserves the actual horn face colimit and supplied pushout
- **Hypotheses** — The realized old leg is ordinary anodyne on the actual enriched Hom of every ordered pair of original objects. The proof pastes the actual marked attachment square and the actual realized simplicial pushout, and applies the old Hom theorem to the original extreme subcomplex. The actual Book coherent realization satisfies the preservation hypotheses. The extension to coproducts, sequences and retracts, and the marked geometric comparison, remain tracked in [Hub #1111](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1111).

**Book right mapping spaces are Kan (HTT Proposition 1.2.2.3)**

- **Lean 4** — **Proved**: `rightMappingSpaceStdSimplexEquiv`, `rightMappingSpaceStdSimplexEquiv_naturality`, `rightMappingSpace_kanComplex`
- **Model** — Book `SSet`
- **Hypotheses** — The strict fiber has the actual ambient simplices with constant prefix and prescribed last vertex. Every simplex operator acts on the prefix and fixes that vertex. Any pair of vertices of a quasicategory gives a Kan complex.

**Book first outer horn criterion for equivalence (HTT Proposition 1.2.4.3)**

- **Lean 4** — **Proved**: `isIso_homMk_iff_fillsFirstOuterHorns`, `firstOuterHornInitialEdge_ι`
- **Model** — Book `SSet`
- **Hypotheses** — In any quasicategory a map from the standard edge is invertible in the homotopy category exactly when every first outer horn of dimension at least two with that initial edge extends. The converse uses the actual first outer horns in dimensions two and three to obtain both inverse triangles.

**Kan complexes as ∞-groupoids (HTT Proposition 1.2.5.1)**

- **Lean 4** — **Proved**: `kanComplex_iff_quasicategory_and_isGroupoid`, `leftFibrations_terminal_iff_kanComplex`, `rightFibrations_terminal_iff_kanComplex`
- **Model** — `SSet`
- **Hypotheses** — For an arbitrary simplicial set, Kan fibrancy is equivalent to each one-sided horn filling condition and to being a quasicategory with groupoid homotopy category.

**Book four-way Kan criterion (HTT Proposition 1.2.5.1)**

- **Lean 4** — **Proved**: `kanComplex_iff_quasicategory_and_homotopyGroupoid`, `leftHornFilling_iff_kanComplex`, `rightHornFilling_iff_kanComplex`, `isLeftFibration_terminal_iff_kanComplex`, `isRightFibration_terminal_iff_kanComplex`
- **Model** — Book `SSet`
- **Hypotheses** — For every simplicial set the groupoid condition and both actual one-sided horn extension tests are equivalent to the Kan condition. The terminal projections give the same tests through the Book lifting predicates.

**Constant functor at final object is final in $B^A$**

- **Rzk** — `is-final-constant-is-final` (`01-final-objects.rzk.md`)
- **Lean 4** — **Proved**: `IsFinal`, `isFinal_constFunctor`, `isFinal_constFunctor_quasicategory` (`FinalObjects.lean`, Mathlib `v4.35.0`)
- **Model** — Quasicategory / `SSet` (direct) / CSS (via Track 05)
- **Hypotheses** — Rzk: `FunExt` (no Segalness needed); Lean: arbitrary `A B : SSet.{u}` via boundary-lifting `IsFinal` (HTT Prop. 1.2.12.4) + `[Quasicategory B]` specialization; witnesses `isFinal_stdSimplexOne_one`, `not_isFinal_stdSimplexOne_zero`

**Space of final vertices (HTT Prop. 1.2.12.9)**

- **Lean 4** — **Proved**: `finalVertices_eq_bot_or_contractibleKan`
- **Model** — Quasicategory / `SSet`
- **Hypotheses** — The full subcomplex on boundary-defined strongly final vertices is empty or a Kan complex with a trivial terminal projection. The proof applies to arbitrary simplicial sets with the boundary predicate of HTT Def. 1.2.12.3.

**Strong finality via the point-overcategory projection (CIS-2, HTT 1.2.12.3)**

- **Lean 4** — **Proved** `isFinal_of_rlp_leftJoinExtensionsProjection`, `isFinal_iff_rlp_leftJoinExtensionsProjection`, Book `isFinal_iff_trivialKanFibrations_simplicialOvercategoryProjection`
- **Model** — Any simplicial set X and vertex y. The projected slice is formed using the point map Δ[0] → X at y
- **Hypotheses** — The shared boundary predicate IsFinal X y holds exactly when the overcategory projection lifts against every monomorphism. The characterization by contractible right mapping spaces in HTT 1.2.12.4 is separate.

**Strong finality via right mapping spaces (HTT 1.2.12.4)**

- **Lean 4** — **Proved** `isFinal_iff_rlp_monomorphisms_rightMappingSpace`, Book `trivialKanFibrations_simplicialOvercategoryProjection_iff_rightMappingSpace`
- **Model** — Quasicategory C and vertex y
- **Hypotheses** — The vertex y is strongly final iff for every x the terminal map of the actual right mapping space from x to y lifts against every simplicial monomorphism. The converse uses the right fibration from the overcategory and its vertex fibers.

</details>

<details>
<summary>Simplicial joins, ordinal sums and cuts</summary>

**Simplicial joins (HTT Def. 1.2.8.1)**

- **Lean 4** — **Constructed**: `simplicialJoinBifunctor`, `simplicialJoinStdIso`; **Proved**: `simplicialJoinInl_naturality`, `simplicialJoinInr_naturality`
- **Model** — `SSet`
- **Hypotheses** — The join applies to arbitrary same-universe simplicial sets. Its two inclusions are natural in both factors and agree with the ordered block inclusions on representables. The construction supplies the joins used for cones and slices.

**Book join and ordered-sum comparison ([HTT Def. 1.2.8.1](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=58))**

- **Rzk** — [#819](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/819) gives conditional unit criteria for endpoint joins under FunExt.
- **Lean 4** — **Constructed** `simplicialJoinBifunctor`, `simplicialJoinStdIso`, `simplicialJoinLeftUnitIso`, `simplicialJoinRightUnitIso` and `simplicialJoinAugmentedStdNatIso`. **Proved** `terminalAugmentation_empty`, both block equations, `simplicialJoinStdIso_naturality`, `simplicialJoin_tensor` and the comparison of all four components
- **Model** — Book `SSet`
- **Hypotheses** — The Book uses the shared pointwise Kan extension with singleton augmentation. Its bifunctor is the scoped monoidal tensor and its two unit maps are the inverse unitors. The comparison for augmented ordinal sum agrees with the original standard comparison on nonempty inputs and with the appropriate unitors on empty inputs, including two empty blocks. The ledger records the complete definition.

**Book and shared join comparison (HTT Def. 1.2.8.1)**

- **Lean 4** — **Proved**: `augmentedJoinComparison_unit`, `simplicialJoinBifunctorComparison`, `simplicialJoinComparison_inl`, `simplicialJoinComparison_inr`, `simplicialJoinComparison_degreeEquiv_mk`
- **Model** — Book and shared `SSet`
- **Hypotheses** — The natural comparison goes from the original Book restriction in `LegacyJoin` to the shared join after reindexing ordinal sum. It preserves both input inclusions and all actual cut summands in all degrees, including either empty block.

**CI replay of the Book join upgrade**

- **Lean 4** — [Book #154](https://github.com/higher-category-formalization/higher-topos-theory/pull/154) independently replays both historical Book #100 locks.
- **Model** — Fixed published before and after commits in separate CI jobs
- **Hypotheses** — The two runs check all ten locked revisions, reject the other shared pin, and run the original public join regression. The newer run also checks the public monoidal join fixture. [Historical-lock CI](https://github.com/higher-category-formalization/higher-topos-theory/actions/runs/49113361768) · [#1097](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1097)

**Join models (HTT §1.2.8)**

- **Rzk** — `homotopy-join`, `is-contr-homotopy-join-is-contr-right`, `equiv-maps-from-join-and-extensions`
- **Lean 4** — `simplicialJoinBifunctor`, `simplicialJoinDegreeEquiv`
- **Model** — Types and ordered simplicial sets
- **Hypotheses** — The type-level pushout of the product projections is contractible for a contractible right input. Its mapping formula uses FunExt. The ordered simplicial join of two points is the directed interval. No comparison preserving the ordered cuts is claimed.

**Book determination and colimits of joins ([HTT Rem. 1.2.8.2](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=58))**

- **Rzk** — **Partial** [#844](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/844) reduces endpoint join pushout comparisons to pointwise tests with FunExt. General preservation and the model bridge remain open.
- **Lean 4** — **Proved** `simplicialJoinUnderRight_preservesColimitsOfShape`, `simplicialJoinUnderLeft_preservesColimitsOfShape` and `simplicialJoinBifunctorComparison_unique`. **Reused** `HigherToposTheory.simplicialJoin_unique_of_under_colimits` from the shared theorem
- **Model** — Book `SSet` and undercategories
- **Hypotheses** — Both fixed-factor joins preserve small colimits under their canonical inclusions. For simplicial sets in universe u the Book takes the lift hypotheses on index categories with objects and arrows in u. These imply the smaller hom bound for the shared proof. The specified comparison on augmented standards extends to a unique natural isomorphism with the Book join. In particular it determines the original Kan comparison as an isomorphism of bifunctors.

**Book ordered cuts of augmented ordinal maps (HTT Def. 1.2.8.1)**

- **Lean 4** — **Proved**: `augmentedOrdinalMapEquiv`, `augmentedOrdinalCut_spec`, `augmentedOrdinalCutFactorization`
- **Model** — Book `AugmentedSimplexCategory`
- **Hypotheses** — Inverse images in the left block determine an initial segment. The unique pair of actual ordinal maps reconstructs the original map along the canonical source split, including empty blocks. This supplies the finite ordinal step of the degreewise join formula.

**Book degreewise join (HTT Def. 1.2.8.1)**

- **Lean 4** — **Proved**: `augmentedJoinCutIndex_final`, `simplicialJoinDegreeEquiv`, `simplicialJoinDegreeEquiv_mk`, `simplicialJoinDegreeEquiv_map`
- **Model** — Book `SSet`
- **Hypotheses** — The actual Kan index has the discrete cuts as a final subdiagram. Each ordinary degree is the dependent sum of products over cuts with singleton empty factors. The summand inclusions are actual Kan legs and input maps act within the indicated summand.

**Book images and monomorphisms of joins (HTT Def. 1.2.8.1)**

- **Lean 4** — **Proved**: `simplicialJoin_map_mem_range_iff`, `simplicialJoin_map_mono`
- **Model** — Book `SSet`
- **Hypotheses** — In each cut the image of an arbitrary join map is the product of the augmented images. Joining two monomorphisms yields a monomorphism.

</details>

<details>
<summary>Nerves, enrichment and coherent realization of joins</summary>

**Ordinary nerve and join ([HTT §1.2.8, p. 41](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=59))**

- **Rzk** — **Partial** Rzk 99oa, FunExt and ExtExt. In the endpoint model a forward arrow exists with contractible lifts over the canonical interval arrow. If the realised interval is Segal, both inclusions induce equivalences on internal arrows and forward arrows are contractible. If it is Rezk, reverse arrows are impossible. The interval hypotheses, higher simplices, ordinary nerve comparison and transfer under [#31](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) remain open.
- **Lean 4** — **Proved for ordinary categories** `nerveJoinIso`, `nerveJoinIso_inl`, `nerveJoinIso_inr`, `nerveJoinIso_naturality`
- **Model** — `CategoryTheory.Join` with common object and Hom universes `u`, `v`, nerves in `SSet.{max u v}`
- **Hypotheses** — Unique forward cross arrows give `uniqueMixedSimplices_nerveJoin`. The endpoint fibers and `UniqueMixedSimplices.existsUnique`, `UniqueMixedSimplices.isIso` yield the two-sided comparison N(C ⋆ D) ≅ N(C) ⋆ N(D), natural for arbitrary functors, including empty inputs. The simplicial and topological cases and the distinct comparison for coherent realization are proved below.

**Enriched joins ([HTT §1.2.8, pp. 40–41](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=58))**

- **Rzk** — Rzk 99oa gives the partial arrow comparison above. The enriched nerve comparison and [#31](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) transfer remain open.
- **Lean 4** — **Constructed** `EnrichedJoin.presentation`, `EnrichedJoin.simplicialPresentation`. **Proved** `EnrichedJoin.existsUnique_desc`, `EnrichedJoin.mapPair_unique`, `EnrichedJoin.mapPair_id`, `EnrichedJoin.mapPair_comp`
- **Model** — Cartesian monoidal base with a strict initial object, in particular simplicial sets
- **Hypotheses** — Two full enriched inclusions cover the objects disjointly. Forward homs are terminal and backward homs initial. A pair of enriched functors with terminal forward homs between their images extends uniquely. This gives the functorial action on joins. The simplicial nerve case is proved below.

**Extension across two full enriched subcategories ([HTT §1.2.8, p. 41](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=59))**

- **Rzk** — Rzk 99oa gives only the endpoint arrow comparison under the interval hypotheses above. No enriched extension or [#31](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) transfer is proved in Rzk.
- **Lean 4** — **Proved** `existsUnique_enrichedFactor`, `existsUnique_enrichedExtension`, `existsUnique_enrichedJoinComparison`
- **Model** — Monoidal base for factorization. Cartesian monoidal with strict initial objects for extension and an initial object for comparison
- **Hypotheses** — A functor landing in a full block lifts uniquely through the object-injective inclusion. Two disjoint full blocks cover the source with initial backward homs. Terminal forward homs between their images in the target give a unique extension, even with nonterminal forward homs in the source. This includes the comparison into their join. The full blocks of ordinal thickenings and of coherent realization are verified below.

**Mixed simplices of the simplicial nerve ([HTT §1.2.8, p. 41](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=59))**

- **Rzk** — Rzk 99oa treats arrows in an endpoint model. The higher simplices, nerve comparison and [#31](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) transfer remain open.
- **Lean 4** — **Proved** `isIso_simplicialThickening_map`, `existsUnique_simplicialThickening_extension`, `uniqueMixedSimplices_simplicialNerve`
- **Model** — Ordinal thickenings and the actual simplicial nerve, independent object and hom universes
- **Hypotheses** — A convex order embedding induces isomorphisms of the mapping simplicial sets. For enriched functors to a common target with terminal forward homs between their images, each pair of p- and q-simplices extends uniquely across the two inclusions into degree p+q+1. The pure fibers complete the proof below.

**Simplicial nerve and join ([HTT §1.2.8, p. 41](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=59))**

- **Rzk** — Rzk 99oa gives the conditional endpoint arrow calculations above. Higher simplices, the enrichment comparison and [#31](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) transfer remain open.
- **Lean 4** — **Proved for simplicial categories** `existsUnique_simplicialNerveJoinIso`, `simplicialNerveJoinIso`, `simplicialNerveJoinIso_inl`, `simplicialNerveJoinIso_inr`, `simplicialNerveJoinIso_naturality`
- **Model** — `SimplicialNerve`, common independent object and hom universes `u`, `v`, values in `SSet.{max u v}`
- **Hypotheses** — For every enriched join presentation, the endpoint labels identify the pure fibers and give the unique isomorphism N(C ⋆ D) ≅ N(C) ⋆ N(D) respecting both inclusions. On the actual enriched join it is natural for arbitrary pairs of enriched functors, including empty inputs. No Kan condition is needed. See below for change of enrichment and the comparison in the other direction for coherent realization.

**Change of enrichment for joins ([HTT §1.2.8, p. 41](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=59))**

- **Rzk** — Rzk 99oa covers only the endpoint arrows under the hypotheses above. A comparison of enrichments, higher simplices and [#31](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) transfer remain open.
- **Lean 4** — **Proved** `enrichedFunctorTransport`, `EnrichedJoinPresentation.transport`, `EnrichedJoinPresentation.transportOfPreserves`, `existsUnique_transportedSimplicialNerveJoinIso`
- **Model** — Lax monoidal change of base, with independent object and simplicial hom universes for the nerve
- **Hypotheses** — The two full blocks are preserved. Terminal forward and initial backward homs after transport suffice for the unique isomorphism compatible with both inclusions. Preservation of initial and terminal objects gives these conditions. See the Book application to `cgSingular` below.

**Book nerves of joins ([HTT §1.2.8, p. 41](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=59))**

- **Rzk** — **Partial** [#868](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/868) computes the endpoint arrows under the hypotheses above. The higher simplices, enrichment comparison and [#31](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) transfer remain open.
- **Lean 4** — **Reused** `nerveJoinIso`, `simplicialNerveJoinIso`. **Proved** `cgSingularIsInitial`, `topologicalJoinPresentation`, `existsUnique_topologicalNerveJoinIso`, `topologicalNerveJoinIso`, `topologicalNerveJoinIso_naturality`
- **Model** — Book `simplicialJoin`, `simplicialCategoryJoin`, `topologicalNerveFunctor`, values in `SSet.{max u v}` for independent object and hom universes
- **Hypotheses** — All three comparisons use the actual nerves. The singular complex of an initial CG space has no vertices. This supplies the backward condition, and limit preservation supplies the forward one. The topological comparison is characterized by the two inclusions and natural in both categories. The statements are unnumbered.

**Full blocks detected by comparison with a join ([HTT §1.2.8, p. 41](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=59))**

- **Rzk** — **Partial** [#868](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/868) proves the internal Hom statements for the endpoint model under the interval assumptions above. Coherent realization, the identification of its enriched Homs and [#31](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) transfer remain open.
- **Lean 4** — **Proved** `EnrichedJoin.isInitial_of_comparison`, `EnrichedJoin.objectEquivOfComparison`, `EnrichedJoin.fullOfComparison`
- **Model** — Enrichment over a cartesian monoidal category with strict initial objects. Independent object universes.
- **Hypotheses** — A comparison E → A ⋆ B restricting to the inclusions makes the reverse Homs initial. If the two blocks extend uniquely into E ⋆ E with the specified left and right labels, the actual object sum A ⊕ B → E is bijective and both inclusions are full on enriched Homs. Forward Homs in E may be nonterminal. The Book discharges the hypotheses below using the realization adjunction.

**Coherent realization of a join ([HTT §1.2.8, p. 41](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=59))**

- **Rzk** — **Partial** Rzk [#868](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/868) gives endpoint arrow calculations under FunExt, ExtExt and interval hypotheses. It supplies no identification with coherent realization, higher simplices or [#31](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) transfer.
- **Lean 4** — **Proved** `existsUnique_coherentRealizationJoinComparison`, `coherentRealizationJoinComparison_naturality`, `coherentRealizationJoinObjectEquiv`, `coherentRealizationJoinFull`, `coherentRealizationJoinBackward`, `coherentRealizationJoin_not_nonempty_iso`
- **Model** — Book `coherentRealization`, `simplicialCategoryJoin`, `SSet.{u}` and `SmallSimplicialCategory.{u}`
- **Hypotheses** — For arbitrary S,T the unique C[S ⋆ T] → C[S] ⋆ C[T] respecting both inclusions is natural. The two full blocks form a disjoint sum on objects and reverse homs are initial. C[Δ¹ ⋆ Δ⁰] has two distinct paths from 0 to 2, whereas all homs of C[Δ¹] ⋆ C[Δ⁰] are subterminal. There is no isomorphism in that case. The later equivalence (Corollary 4.2.1.4) remains open.

**Joins of quasicategories ([HTT 1.2.8.3](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=59), Joyal)**

- **Rzk** — **Partial** [#811](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/811) proves `equiv-endpoint-join-family-start`, `equiv-endpoint-join-family-end` and `iff-endpoint-join-preserves-segal` for endpoint data over the realised interval.
- **Lean 4** — **Proved** `quasicategory_simplicialJoin`, **reused** by `HigherToposTheory.quasicategory_simplicialJoin`
- **Model** — Rzk realised interval and the shared `SSet` used by the Book
- **Hypotheses** — For all `X Y : SSet.{u}` with `X.Quasicategory` and `Y.Quasicategory`, including empty inputs. The interval projection classifies cuts of the actual Kan extension and both blocks of a mixed cut lie in the inner horn. [TauCeti](https://github.com/TauCetiProject/TauCeti/blob/fbeda6c2032bcedbd0c2be03f6aca7f38f0f65be/TauCeti/AlgebraicTopology/SimplicialSet/Join/Basic.lean) uses endpoint data and [SerrePositivity](https://github.com/unaoya/SerrePositivity/blob/d5ba1dd6c7b8fe902324105c69cf61dc4124e6ac/SerrePositivity/InfinityCategories/Kerodon/FibrationsOfInfinityCategories/CovariantTransport/JoinQuasicategory.lean) uses explicit cuts. HCF proves the needed generator and restriction identities directly. In Rzk the endpoint families recover the inputs under FunExt. Under ExtExt, preserving all Segal pairs is equivalent to Segality of the interval and Segal exponentiability of both endpoint path families. These three conditions and the identification with the directed join in a sound model remain open. The homotopy pushout join in 67, 68 and 97 and sHoTT’s `join-square-arrow` give no such identification. The Book proof applies the shared theorem directly to its public join. No #31 transport is claimed.

</details>

<details>
<summary>Simplicial cones, overcategories and undercategories</summary>

**Book simplicial cones (HTT Notation 1.2.8.4)**

- **Lean 4** — **Constructed**: `simplicialLeftCone`, `simplicialRightCone`; **Proved**: `simplicialLeftConeVertex_map`, `simplicialRightConeVertex_map`
- **Model** — Book `SSet`
- **Hypotheses** — Join with the point on the indicated side gives the two cone functors. The diagram and point inclusions are natural, and the point inclusion supplies the distinguished vertex.

**Book diagram overcategory (HTT Proposition 1.2.9.2)**

- **Lean 4** — **Constructed**: `simplicialOvercategory`; **Proved**: `simplicialOvercategoryHomEquiv`, `simplicialOvercategoryHomEquiv_naturality`, `simplicialOvercategoryHomEquiv_stdSimplex`
- **Model** — Book `SSet`
- **Hypotheses** — For any diagram and any simplicial probe, maps into the overcategory correspond naturally to maps out of the actual join with the prescribed right restriction. On standard simplices the equivalence recovers the existing one. The actual Book slice agrees with the shared slice on every probe, over the ambient simplicial set and on both projections after arbitrary base change.

**Book overcategory quasicategory (HTT Proposition 1.2.9.3, first assertion)**

- **Lean 4** — **Proved**: `isRightFibration_simplicialOvercategoryProjection`, `quasicategory_simplicialOvercategory`
- **Model** — Book `SSet`
- **Hypotheses** — For every simplicial diagram in a quasicategory, the projection that retains the free left factor is a right fibration. Its domain is a quasicategory. The second assertion below is proved for the shared restriction test.

**Book induced overcategory and fixed-vertex fiber maps (HTT Proposition 1.2.9.3 and dual of Lemma 2.4.5.1)**

- **Lean 4** — **Constructed**: `simplicialOvercategoryChange`, `simplicialOvercategoryFiberChange`; **Proved**: `simplicialOvercategoryHomEquiv_change`, `simplicialOvercategoryChange_projection`, `simplicialOvercategoryFiberChange_fst`, `simplicialOvercategoryFiberChange_snd`
- **Model** — Book `SSet`
- **Hypotheses** — Change restricts the diagram and postcomposes in the ambient simplicial set on every probe. It commutes with projection and gives the specified two legs on the strict vertex pullback. Strict fiber invariance under fully faithful maps remains open.

**Brown factorization under arbitrary diagrams ([HTT 1.2.9.3, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Rzk** — Rzk cones and cocones model extensions. Identification with simplicial slices and [#31](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) transfer remain open.
- **Lean 4** — **Proved** `hasFunctorialFactorization_quasicategoryIsofibrations`, `quasicategoryIsofibrations_llp_le_categoricalAnodyneExtensions`, `categoricalEquivalences.exists_brownFactorization`, `categoricalEquivalences_map_under`
- **Model** — `SSet.categoricalEquivalences` on quasicategories in one universe
- **Hypotheses** — The graph of an equivalence q gives a common source P of two trivial fibrations r,t and a section s with s ≫ r = id and s ≫ t = q. A functor from Under K sending such trivial fibrations between quasicategories to categorical equivalences preserves q over every diagram, including for empty K. Both join adjunctions satisfy this criterion.

**Ambient equivalences on slices ([HTT 1.2.9.3 and 1.2.9.5, p. 43](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=61))**

- **Rzk** — **Proved** `is-equiv-postcompose-cone-with-map` and `is-equiv-postcompose-cocone-with-map` for type equivalences under FunExt and ExtExt, for every index type. For Rezk source and target, `is-equiv-from-inverse-isos-in-rezk-types` takes separate inverses up to natural isomorphism.
- **Lean 4** — **Proved** `categoricalEquivalences_map_under_of_adjunction`, `categoricalEquivalences_leftJoinExtensionsPostcomp`, `categoricalEquivalences_joinExtensionsPostcomp`
- **Model** — sHoTT arrow totals and shared `SSet.categoricalEquivalences`
- **Hypotheses** — For every diagram p : K → C and categorical equivalence q : C → D between quasicategories in one universe, postcomposition gives equivalences on both actual slices. K may be empty or nonfibrant. The restriction test on isomorphism classes still needs comparison with HTT 1.1.5.14 via H-enriched realization. Comparing the synthetic indices, arrows and equivalences with the simplicial construction and [#31](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) transport remains open.

**Book postcomposition on both slices (HTT 1.2.9.3 and 1.2.9.5)**

- **Rzk** — See the cone and cocone comparison above.
- **Lean 4** — **Proved** `simplicialOvercategoryIsoShared_postcomp`, `categoricalEquivalences_simplicialOvercategoryPostcomp`, `categoricalEquivalences_simplicialUndercategoryChange`
- **Model** — Book maps, shared `SSet.categoricalEquivalences`
- **Hypotheses** — Both comparisons commute with arbitrary ambient postcomposition. For any diagram, the Book maps inherit invariance under categorical equivalences of quasicategories in the restriction test. The second assertion of 1.2.9.3 stays planned pending the H-enriched comparison.

**Book overcategory of a simplex and ordinary slice nerve (HTT Remarks 1.2.9.4 and 1.2.9.6)**

- **Lean 4** — **Constructed**: `simplicialOvercategoryAtSimplex`; **Proved**: `nerveOvercategoryIso`, `nerveOvercategoryIso_hom_app_forget`
- **Model** — Book `SSet` / ordinary categories
- **Hypotheses** — The diagram at a simplex is its Yoneda map. At an object of an ordinary nerve the point overcategory is naturally isomorphic to the nerve of the ordinary slice. Forgetting the maps to the fixed object recovers the entire initial chain.

**Book diagram undercategory (HTT Remark 1.2.9.5)**

- **Lean 4** — **Constructed**: `simplicialUndercategory`, `simplicialUndercategoryAtSimplex`; **Proved**: `simplicialUndercategoryHomEquiv`, `simplicialUndercategoryHomEquiv_naturality`
- **Model** — Book `SSet`
- **Hypotheses** — For any diagram and probe, maps into the undercategory correspond naturally to maps from the actual join extending the diagram on the left. The simplex notation uses its Yoneda map.

</details>

<details>
<summary>Augmented simplices and the degreewise join</summary>

**Join indexing for overcategories and undercategories (HTT §1.2.9, CIS-1)**

- **Lean 4** — **Constructed**: `simplicialJoinUnderLeft`, `simplicialJoinUnderRight`
- **Model** — `SSet`
- **Hypotheses** — For any fixed simplicial set $K$, the join with $K$ on either side is functorial under its canonical copy of $K$. Restriction to standard simplices gives the indexing used in the slice and coslice constructions.

**Naturality of joins of standard simplices (HTT §1.2.8, CIS-1)**

- **Lean 4** — **Proved**: `simplicialJoinStdIso_naturality`
- **Model** — `SSet`
- **Hypotheses** — Under the existing join comparison, the join of two arbitrary simplex-category maps is the standard-simplex map of their ordered sum.

**Augmented standard simplices ([HTT Def. 1.2.8.1](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=58))**

- **Rzk** — [#819](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/819) gives conditional unit criteria under FunExt for Rzk 81c–81d. The endpoint hypotheses and comparison with all ordered simplicial operators remain open.
- **Lean 4** — **Proved** `simplicialJoinAugmentedStdNatIso`, `simplicialJoinAugmentedStdIso_naturality`, `simplicialJoinAugmentedStdIso_inl` and `simplicialJoinAugmentedStdIso_inr`
- **Model** — Shared `SSet`
- **Hypotheses** — The simplex functor on augmented ordinals takes the empty ordinal to the initial simplicial set. Its comparison for join and ordered sum is natural for all pairs of monotone maps, including either or both empty blocks becoming nonempty. Positive components are the ordinary comparisons and empty components are the unitors. The determination by colimits in Remark 1.2.8.2 is a separate claim.

**Determination of the join ([HTT Rem. 1.2.8.2](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=58))**

- **Rzk** — **Partial** [#844](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/844) proves `iff-fixed-left-join-preserves-pushout` and `iff-fixed-right-join-preserves-pushout` in Rzk 81e
- **Lean 4** — **Proved** `simplicialJoin_unique_of_under_colimits` by `stdSimplexWithEmpty_isDense`, `isConnected_augmentedSimplexDiagram` and `stdSimplexWithEmpty_prod_restriction_bijective`
- **Model** — Realised interval in Rzk and shared `SSet`
- **Hypotheses** — For any bifunctor whose two fixed-factor functors lift up to isomorphism to colimit-preserving functors under the fixed factor, the specified comparison φ on all augmented standards extends uniquely to a natural isomorphism with the join. Shapes with objects in the simplicial-set universe and homs in universe zero suffice. The initial empty simplex makes the canonical diagrams connected, including over empty and disconnected objects. The claim determines the underlying operation with φ. It makes no independent uniqueness claim about arbitrary lifts. In Rzk, for any fixed type and span, FunExt gives an iff between the homotopy pushout comparison being an equivalence and all its comparisons on the paired endpoint data being equivalences. The total comparison uses the actual inclusions and the image of the glue. The pointwise tests for arbitrary spans, undercategory colimits, augmented density, model comparison and [#31](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) transfer remain open.

**Cofaces in point joins (HTT §1.2.8, CIS-1)**

- **Lean 4** — **Proved**: `tensorHomOf_point_delta`, `tensorHomOf_delta_point`
- **Model** — `AugmentedSimplexCategory`
- **Hypotheses** — Prepending a point shifts the omitted vertex by one. Appending a point keeps the omitted vertex in the original block.

**Cuts of maps into ordered sums (HTT §1.2.8, CIS-1)**

- **Lean 4** — **Proved**: `OrdinalSum.cut_spec`, `OrdinalSum.cut_unique`, `OrdinalSum.recombine`
- **Model** — `Fin`, `OrderHom`
- **Hypotheses** — A finite monotone map splits at the unique cut into its two ordered-block restrictions. Recombining the restrictions recovers the original map.

**Augmented ordinal vertex coordinates (HTT §1.2.8, CIS-1)**

- **Lean 4** — **Proved**: `homOrderHomEquiv`, `homOrderHomEquiv_inl_val`, `homOrderHomEquiv_inr_val`
- **Model** — `AugmentedSimplexCategory`
- **Hypotheses** — The actual augmented simplex maps identify with monotone maps on vertices, including the empty ordinal. The two ordered-sum inclusions preserve the left indices and shift the right indices by the size of the left block.

**Cut objects in the join index (HTT §1.2.8, CIS-1)**

- **Lean 4** — **Proved**: `joinIndexToCut_index`, `joinIndexToCut_eq`, `joinCutFunctor_final`
- **Model** — `CostructuredArrow augmentedOrdinalSum`
- **Hypotheses** — Each index admits exactly one arrow to the canonical split of its cut, and only to that split. The discrete cut family is final for the pointwise join.

**Degreewise simplicial join (HTT §1.2.8, CIS-1)**

- **Lean 4** — **Proved**: `simplicialJoinDegreeEquiv`, `simplicialJoinDegreeEquiv_mk`, `simplicialJoinDegreeEquiv_map`
- **Model** — `SSet`
- **Hypotheses** — In each ordinary degree the join simplices form the dependent sum of products over all vertex cuts. The inclusion maps are the actual Kan cocone legs, and input maps act on the matching factors within each cut.

**Evaluation of the standard-simplex join comparison (HTT §1.2.8, CIS-1)**

- **Lean 4** — **Proved**: `augmentedJoinStdIso_apply_index`
- **Model** — `AugmentedSimplexCategory`
- **Hypotheses** — The comparison evaluates each actual cocone generator by composing its index map with the ordered sum of the two augmented representable maps.

**Images of simplicial join maps (HTT §1.2.8, CIS-1)**

- **Lean 4** — **Proved**: `simplicialJoin_map_mem_range_iff`, `simplicialJoin_map_mono`
- **Model** — `SSet`
- **Hypotheses** — Within each cut, the image of the join map is the product of the two augmented images. Joining monomorphisms gives a monomorphism.

**Vertex images of ordinal joins (HTT §1.2.8, CIS-1)**

- **Lean 4** — **Proved**: `tensor_mem_range_inl`, `tensor_mem_range_inr`, `joinCutObject_range_comp`
- **Model** — `AugmentedSimplexCategory`
- **Hypotheses** — A target vertex is hit exactly when its coordinate is hit in the matching block. Precomposition with the canonical index of a cut preserves the full image.

</details>

<details>
<summary>Point joins, horns and boundary pushouts</summary>

**Prefixed point-join horns (HTT §1.2.8–9, CIS-1)**

- **Lean 4** — **Proved**: `prefixPointJoinStdIso_base`, `prefixPointJoinHorn_image`, `prefixPointJoinHorn_sup_base`
- **Model** — `SSet`
- **Hypotheses** — With a point prepended, the joined positive-dimensional horn maps to the union of its shifted faces. Adding the base face gives the horn at the successor of the original omitted index.

**Pushouts from simplicial range unions (CIS-1)**

- **Lean 4** — **Proved**: `SSet.Subcomplex.isPushout_of_range_sup_inf`
- **Model** — `SSet` / subcomplex
- **Hypotheses** — A commuting square with monomorphic ambient legs and common composite presents the union as a pushout when their intersection equals the range of the common source.

**Base intersection of a prefixed point-join horn (HTT §1.2.8–9, CIS-1)**

- **Lean 4** — **Proved**: `prefixPointJoinHorn_preimage_base`, `prefixPointJoinHorn_inf_base`
- **Model** — `SSet` / subcomplex
- **Hypotheses** — Pulling back the joined horn image along the base coface recovers the source horn, and its intersection with the base is the image of that horn within the base.

**Prefixed point-horn pushout (HTT Lemma 2.1.2.3, CIS-1)**

- **Lean 4** — **Proved**: `prefixPointJoinHorn_isPushout`, `prefixPointJoinHornToHorn_ι`, `prefixPointJoinBaseToHorn_ι`
- **Model** — `SSet`
- **Hypotheses** — The shifted horn is the pushout of the point-joined horn and its full base. The two maps compose with the ambient inclusion to the actual join comparison and base coface.

**Point undercategory left fibration (HTT Cor. 2.1.2.2, CIS-1)**

- **Lean 4** — **Proved**: `leftFibrations_joinExtensionsProjection_point`, `quasicategory_joinExtensions_point`
- **Model** — Quasicategories
- **Hypotheses** — For a vertex of a quasicategory, its point undercategory projects by a left fibration and is itself a quasicategory. The proof fills the shifted inner horn obtained from the point-join pushout.

**Cofaces in standard-simplex joins (HTT Lem. 2.1.2.3, CIS-1)**

- **Lean 4** — **Proved**: `tensorHomOf_delta_id`, `tensorHomOf_id_delta`
- **Model** — `AugmentedSimplexCategory`
- **Hypotheses** — For arbitrary standard factors the left coface keeps its omitted vertex, while the right coface shifts by the number of vertices in the left block.

**Nonempty unions of joined subcomplexes (HTT Lem. 2.1.2.3, CIS-1)**

- **Lean 4** — **Proved**: `simplicialJoin_range_iSup_left`, `simplicialJoin_range_iSup_right`
- **Model** — `SSet`
- **Hypotheses** — Joining with any fixed simplicial set distributes over the ambient images of nonempty subcomplex unions in either variable.

**Pushout of joined subcomplexes (HTT Lem. 2.1.2.3, CIS-1)**

- **Lean 4** — **Proved**: `simplicialJoin_range_subcomplex_inf`, `simplicialJoin_subcomplex_isPushout`
- **Model** — `SSet`
- **Hypotheses** — For subcomplexes of either factor, the joined images meet in the image of their join. Their ambient union is a pushout along the two actual joined inclusions.

**Monomorphisms from joined pushouts (HTT §2.1.2, CIS-1)**

- **Lean 4** — **Proved**: `simplicialJoin_range_inf`, `mono_of_isPushout_join`
- **Model** — `SSet`
- **Hypotheses** — For arbitrary maps the two joined images intersect in the image of the join of the maps. If both maps are monic, the comparison from their actual joined pushout into the ambient join is monic.

**Standard boundary–horn join union (HTT Lem. 2.1.2.3, CIS-1)**

- **Lean 4** — **Proved**: `standardBoundaryHornJoin_range_sup`
- **Model** — `SSet`
- **Hypotheses** — For positive-dimensional standard factors, the images of the joined left boundary and right horn unite to the horn with the omitted index shifted by the left vertex count. Both endpoint indices are included.

**Standard boundary–horn join pushout (HTT Lem. 2.1.2.3, CIS-1)**

- **Lean 4** — **Proved**: `standardBoundaryHornJoin_isPushout`, `standardBoundaryHornJoin_innerAnodyne`
- **Model** — `SSet`
- **Hypotheses** — The shifted horn is the pushout of the joined boundary and joined horn for positive-dimensional standard factors. Its map into the ambient join is inner anodyne for every left horn index.

**Degree-zero boundary–horn join (HTT Lem. 2.1.2.3, CIS-1)**

- **Lean 4** — **Proved**: `zeroBoundaryHornJoin_isPushout`, `zeroBoundaryHornJoin_innerAnodyne`
- **Model** — `SSet`
- **Hypotheses** — The empty boundary of a vertex yields the actual joined span through its canonical right inclusion isomorphisms. Its shifted horn is the pushout, with inner-anodyne induced map for the left horn indices.

</details>

<details>
<summary>Relative overcategories and anodyne joins</summary>

**Overcategory restriction (HTT Prop. 1.2.9.2, CIS-1)**

- **Lean 4** — **Proved**: `leftJoinExtensionsRestrict`, `leftJoinExtensionsRestrict_projection`, `leftJoinExtensionsRestrict_homEquiv`
- **Model** — `SSet`
- **Hypotheses** — Restriction along a map of right-hand diagrams preserves the ambient projection. Under the join–slice adjunction it precomposes by the actual joined map for every free shape.

**Relative overcategory comparison (HTT Prop. 2.1.2.1, CIS-1)**

- **Lean 4** — **Proved**: `leftJoinExtensionsRelativeComparison`, `leftJoinExtensionsRelativeComparison_fst`, `leftJoinExtensionsRelativeComparison_snd`
- **Model** — `SSet`
- **Hypotheses** — Restriction of the right-hand fixed diagram commutes with ambient postcomposition. Both projections of the actual pullback comparison are identified on arbitrary diagrams.

**Relative overcategory lifting along left horns (HTT Lem. 2.1.2.3, CIS-1)**

- **Lean 4** — **Proved**: `hasLiftingProperty_leftJoinExtensionsRelativeComparison_of_isPushout`, `rlp_monomorphisms_leftJoinExtensionsRelativeComparison_horn`
- **Model** — `SSet`
- **Hypotheses** — The joined pushout lift yields the relative overcategory lift. For a left horn in the fixed right-hand diagram over an inner fibration, the comparison lifts against all monomorphisms.

**Joined monomorphism and left horn (HTT Lem. 2.1.2.3, CIS-1)**

- **Lean 4** — **Proved**: `hasLiftingProperty_of_leftJoinExtensionsRelativeComparison`, `innerAnodyneExtensions_of_isPushout_join_leftHorn`
- **Model** — `SSet`
- **Hypotheses** — Relative overcategory lifting for all fixed diagrams recovers the ambient lift on the joined pushout. A monomorphism in the left factor and a left horn in the right factor give an inner-anodyne comparison.

**Inner-anodyne joined pushouts (HTT Lem. 2.1.2.3, CIS-1)**

- **Lean 4** — **Proved**: `innerAnodyneExtensions_of_isPushout_join_of_leftAnodyne`, `innerAnodyneExtensions_of_isPushout_of_rightAnodyne_join`
- **Model** — `SSet`
- **Hypotheses** — The actual comparison is inner anodyne for a left-anodyne map in the right factor and a monomorphism in the left factor, or a right-anodyne map in the left factor and a monomorphism in the right factor.

**Left-anodyne joined pushouts (HTT Lem. 2.1.2.4, CIS-1)**

- **Lean 4** — **Proved**: `leftAnodyneExtensions_of_isPushout_join`
- **Model** — `SSet`
- **Hypotheses** — The actual joined pushout comparison is left anodyne when its left factor changes by an arbitrary left-anodyne map and its right factor by a monomorphism.

**Anodyne joins of single horns (HTT Lem. 2.1.2.4, CIS-1)**

- **Lean 4** — **Proved**: `rightAnodyneExtensions_of_isPushout_join_horn`, `leftAnodyneExtensions_of_isPushout_horn_join`
- **Model** — `SSet`
- **Hypotheses** — A monomorphism joined with a horn on the right gives a right-anodyne pushout comparison. Simplicial opposite transports the actual pushout and gives the left-anodyne comparison for a horn in the left factor.

**Relative overcategory left fibration (HTT Prop. 2.1.2.1, second assertion, CIS-1)**

- **Lean 4** — **Proved**: `leftFibrations_leftJoinExtensionsRelativeComparison`
- **Model** — `SSet`
- **Hypotheses** — For a monomorphic restriction of the fixed right-hand diagram and an ambient left fibration, the actual relative overcategory comparison is a left fibration.

**Relative overcategory Kan lifting (HTT §2.1.2, CIS-1)**

- **Lean 4** — **Proved**: `fibration_leftJoinExtensionsRelativeComparison`, `leftAnodyneExtensions_of_isPushout_join_of_anodyne`
- **Model** — `SSet`
- **Hypotheses** — Over an ambient left fibration, a monomorphic restriction of the fixed diagram gives relative overcategory lifting against every horn. A Kan-anodyne left factor and monomorphic right factor therefore give a left-anodyne joined comparison.

**Relative overcategory lifting over a trivial Kan fibration (HTT §2.1.2, CIS-1)**

- **Lean 4** — **Proved**: `rlp_monomorphisms_leftJoinExtensionsRelativeComparison_of_rlp_monomorphisms`
- **Model** — `SSet`
- **Hypotheses** — For a monomorphic diagram restriction over an ambient map lifting against every simplicial monomorphism, the actual relative overcategory comparison lifts against every simplicial monomorphism.

</details>

<details>
<summary>Undercategory restriction and relative lifting</summary>

**Undercategory restriction (HTT Rem. 1.2.9.5, CIS-1)**

- **Lean 4** — **Proved**: `joinExtensionsRestrict`, `joinExtensionsRestrict_projection`, `joinExtensionsRestrict_homEquiv`
- **Model** — `SSet`
- **Hypotheses** — Restriction along any map of left-hand diagrams preserves the ambient projection. The join–slice adjunction identifies it with precomposition by the joined map for every free shape.

**Relative undercategory comparison (HTT Prop. 2.1.2.1, CIS-1)**

- **Lean 4** — **Proved**: `joinExtensionsRelativeComparison`, `joinExtensionsRelativeComparison_fst`, `joinExtensionsRelativeComparison_snd`
- **Model** — `SSet`
- **Hypotheses** — Restriction of the fixed diagram commutes with ambient postcomposition. The actual comparison into the pullback has restriction and postcomposition as its projections.

**Lifting against the relative undercategory comparison (HTT Prop. 2.1.2.1, CIS-1)**

- **Lean 4** — **Proved**: `hasLiftingProperty_joinExtensionsRelativeComparison_of_isPushout`
- **Model** — `SSet`
- **Hypotheses** — An inner-anodyne map from the actual joined pushout transfers the ambient inner-fibration lift to the relative undercategory comparison. Both pullback components and the original lifting equations agree.

**Direct lifting transfer to relative undercategories (HTT §2.1.2, CIS-1)**

- **Lean 4** — **Proved**: `hasLiftingProperty_joinExtensionsRelativeComparison_of_isPushout_of_hasLiftingProperty`
- **Model** — `SSet`
- **Hypotheses** — A lift against the actual joined-pushout comparison gives a lift against the relative undercategory map. The inner-anodyne transfer follows by specialization.

**Recovering ambient lifts from relative undercategories (HTT §2.1.2, CIS-1)**

- **Lean 4** — **Proved**: `hasLiftingProperty_of_joinExtensionsRelativeComparison`
- **Model** — `SSet`
- **Hypotheses** — Lifting against the relative undercategory map for every fixed diagram gives a lift from the actual joined pushout over the ambient map. Both equations follow from the adjunction and the pullback components.

**Relative undercategory left fibration (HTT Prop. 2.1.2.1, first assertion, CIS-1)**

- **Lean 4** — **Proved**: `leftFibrations_joinExtensionsRelativeComparison`
- **Model** — `SSet`
- **Hypotheses** — The actual relative comparison is a left fibration for every monomorphic diagram restriction and ambient inner fibration. The proof applies in all dimensions and includes the first outer horn.

**Relative undercategory trivial Kan fibration (HTT Prop. 2.1.2.5, right-anodyne case, CIS-1)**

- **Lean 4** — **Proved**: `rlp_monomorphisms_joinExtensionsRelativeComparison_of_rightAnodyne`
- **Model** — `SSet`
- **Hypotheses** — A right-anodyne diagram restriction over an ambient inner fibration gives right lifting against every simplicial monomorphism for the actual relative comparison.

**Relative undercategory trivial lifting over a left fibration (CIS-1)**

- **Lean 4** — **Proved**: `rlp_monomorphisms_joinExtensionsRelativeComparison_of_anodyne`
- **Model** — `SSet`
- **Hypotheses** — A Kan-anodyne diagram restriction over a left fibration gives right lifting against every simplicial monomorphism for the actual relative comparison. This is a sufficient variant for the source discrepancy tracked in [#312](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/312).

**Relative undercategory lifting over a trivial Kan fibration (HTT §2.1.2, CIS-1)**

- **Lean 4** — **Proved**: `rlp_monomorphisms_joinExtensionsRelativeComparison_of_rlp_monomorphisms`
- **Model** — `SSet`
- **Hypotheses** — If the diagram restriction is monic and the ambient map lifts against every simplicial monomorphism, the actual relative comparison lifts against every simplicial monomorphism.

**Lifting against overcategory restriction (HTT §2.1.2, CIS-1)**

- **Lean 4** — **Proved**: `hasLiftingProperty_leftJoinExtensionsRestrict_of_isPushout`
- **Model** — `SSet`
- **Hypotheses** — For a quasicategory target, an inner-anodyne map from the actual joined pushout gives lifting against restriction of overcategories by the join–slice adjunction.

**Overcategory restriction along left horns (HTT §2.1.2, CIS-1)**

- **Lean 4** — **Proved**: `rlp_monomorphisms_leftJoinExtensionsRestrict_horn`
- **Model** — `SSet`
- **Hypotheses** — For a diagram on a standard simplex in a quasicategory, the actual restriction to a left horn has the right lifting property against every simplicial monomorphism.

**Arbitrary undercategory projection (HTT Cor. 2.1.2.2, CIS-1)**

- **Lean 4** — **Proved**: `leftFibrations_joinExtensionsProjection`, `quasicategory_joinExtensions`
- **Model** — Quasicategories
- **Hypotheses** — For any simplicial diagram in a quasicategory, the actual undercategory projects by a left fibration and its domain is a quasicategory.

</details>

<details>
<summary>Opposites, join associativity and colimits</summary>

**Augmented ordinal join reversal (HTT §§1.2.1, 1.2.8, CIS-1)**

- **Lean 4** — **Proved**: `revEquivalence`, `revTensorNatIso`, `revTensorIso_inl`, `revTensorIso_inr`
- **Model** — `AugmentedSimplexCategory`
- **Hypotheses** — Simplex reversal extends to the empty ordinal and identifies the reversed sum naturally with the sum of the exchanged reversed factors, including both canonical block maps.

**Augmented simplicial join reversal (HTT Def. 1.2.8.1, CIS-1)**

- **Lean 4** — **Proved**: `augmentedJoinReverseIso`, `augmentedJoinReverseIso_app_unit`, `augmentedJoinReverseIso_naturality`
- **Model** — Augmented simplicial sets
- **Hypotheses** — Opposite reversal identifies the actual augmented join with the join of the exchanged reversed presheaves. The comparison exchanges the inputs of the defining Kan extension unit and is natural in both presheaves.

**Opposite of the ordinary simplicial join (HTT §§1.2.1, 1.2.8, CIS-1)**

- **Lean 4** — **Proved**: `simplicialJoinOpIso`, `simplicialJoinOpIso_inl`, `simplicialJoinOpIso_inr`, `simplicialJoinOpIso_naturality`
- **Model** — `SSet`
- **Hypotheses** — The opposite of the actual join is the join of the exchanged opposite factors, with the two canonical inclusions interchanged naturally.

**Opposite duality for simplicial slices (HTT Prop. 1.2.9.2, CIS-1)**

- **Lean 4** — **Proved**: `leftJoinExtensionsOpIso`, `leftJoinExtensionsOpIso_projection`
- **Model** — `SSet`
- **Hypotheses** — The actual opposite of an overcategory is the undercategory of the opposite diagram. The simplicial comparison intertwines the two ambient projections.

**Inner fibrations under opposite (HTT §§1.2.1, 2.0, CIS-1)**

- **Lean 4** — **Proved**: `innerFibrations_iff_op_innerFibrations`, `quasicategory_op`
- **Model** — `SSet`
- **Hypotheses** — Reversing simplices exchanges interior horn indices and preserves and reflects the inner fibration lifting property. The opposite of a quasicategory is a quasicategory.

**Arbitrary overcategory projection (dual of HTT Cor. 2.1.2.2, CIS-1)**

- **Lean 4** — **Proved**: `rightFibrations_leftJoinExtensionsProjection`, `quasicategory_leftJoinExtensions`
- **Model** — Quasicategories
- **Hypotheses** — The actual overcategory of any diagram in a quasicategory projects by a right fibration. Its domain is a quasicategory, the first assertion of HTT Prop. 1.2.9.3.

**Empty simplicial set as join unit (HTT §1.2.8, CIS-1)**

- **Lean 4** — **Proved**: `isIso_simplicialJoinInl_initial`, `isIso_simplicialJoinInr_initial`
- **Model** — `SSet`
- **Hypotheses** — The actual canonical map from a simplicial set into its join with the empty simplicial set is an isomorphism on either side.

**Augmented join associativity (HTT §1.2.8)**

- **Lean 4** — `augmentedJoinAssociator` and `augmentedJoinAssociator_naturality`
- **Model** — Augmented simplicial sets
- **Hypotheses** — Day convolution of the ordered sum gives the isomorphism between both bracketings, natural in all three factors.

**Join and terminal augmentation (HTT §1.2.8)**

- **Lean 4** — `augmentedJoinEmptyValueIso`, `terminalAugmentationJoinIso`, and `terminalAugmentationJoinIso_naturality`
- **Model** — Augmented simplicial sets
- **Hypotheses** — The join value at the empty ordinal is the product of the two augmented values. For terminal augmentations the comparison with the ordinary join is natural and has identity components in ordinary degrees.

**Ordinary join associativity (HTT Def. 1.2.8.1, Lem. 5.3.1.21)**

- **Lean 4** — **Proved**: `simplicialJoinAssociator`, `simplicialJoinAssociator_naturality`
- **Model** — `SSet`
- **Hypotheses** — The actual joins of three ordinary simplicial sets admit canonical reassociation, natural in all three factors.

**Monoidal structure of ordinary join ([HTT Def. 1.2.8.1](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=58))**

- **Rzk** — **Partial** [#819](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/819) proves `iff-endpoint-join-right-unit` and `iff-endpoint-join-left-unit` for Rzk 81c’s endpoint data.
- **Lean 4** — **Proved** `simplicialJoin_pentagon`, `simplicialJoin_triangle` and `simplicialJoinMonoidalCategory`
- **Model** — Realised interval in Rzk and shared `SSet`
- **Hypotheses** — For arbitrary inputs in a common universe, the tensor acts by the existing Kan extension bifunctor. The inverse unitors are the two inclusions with the empty factor. Restricting both pentagon paths to the first factor and the join of the remaining three suffices by rigidity of join endomorphisms. The opt-in `SimplicialJoinMonoidal` scope selects the data and laws together. The cartesian instance remains the default. In Rzk, E is the empty path type from start to end. Let L(t), R(t) be paths to t from the start and end. Under FunExt the right unit law for all inputs is equivalent to (R(t) → E) → L(t) for all t. The left unit law exchanges L and R. Both implications, coherent reassociation and comparison in a sound model remain open. No #31 transfer is claimed. The Book identifies this tensor with its public bifunctor and verifies both unit maps.

**Connected colimits of fixed-factor joins (HTT §§1.2.8–9, CIS-1)**

- **Lean 4** — **Proved**: `simplicialJoinLeft_preservesConnectedColimits`, `simplicialJoinRight_preservesConnectedColimits`
- **Model** — `SSet`
- **Hypotheses** — Joining with a fixed simplicial set on either side preserves connected colimits whose diagram objects are small in the simplicial-set universe. This includes pushouts and coequalizers.

**Small colimits in the category under the fixed factor (HTT Rem. 1.2.8.2, CIS-1)**

- **Lean 4** — **Proved**: `simplicialJoinUnderLeft_preservesColimitsOfShape`, `simplicialJoinUnderRight_preservesColimitsOfShape`
- **Model** — `SSet` / undercategory
- **Hypotheses** — Both join functors preserve all colimits whose diagram objects are small in the simplicial-set universe when valued in the category under the fixed factor. This includes empty and disconnected diagrams.

</details>

<details>
<summary>Ordinary and enriched slices</summary>

**Ordinary join with a point ([HTT §1.2.9, p. 42](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=60))**

- **Rzk** — Synthetic slices do not prescribe an equality of ordinary functors.
- **Lean 4** — [Lean #539](https://github.com/higher-category-formalization/lean-formalizations/pull/539) proves `JoinWithTerminal.fixedEquiv` and strict naturality in both directions.
- **Model** — Ordinary categories
- **Hypotheses** — For every J, a thin D with one object gives strict inverse functors between J ⋆ D and `WithTerminal J`. Diagrams with fixed right restriction correspond to diagrams taking the star to the prescribed object.

**Ordinary overcategory ([HTT §1.2.9, p. 42](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=60))**

- **Lean 4** — [Book #111](https://github.com/higher-category-formalization/higher-topos-theory/pull/111) proves `ordinaryOvercategoryHomEquiv` and its strict naturality in both directions.
- **Model** — Ordinary categories
- **Hypotheses** — For every J and x from [0] to C, functors from J to C/x(0) correspond bijectively to functors on J ⋆ [0] whose right restriction equals x. The left block forgets the structure arrows and each mixed edge recovers its structure arrow.

**Strict enriched slice ([HTT §1.2.9, p. 42](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=60))**

- **Rzk** — The sHoTT cone totals use function-type arrows. Comparison under [#31](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) remains open.
- **Lean 4** — [Lean #531](https://github.com/higher-category-formalization/lean-formalizations/pull/531) constructs `EnrichedOver.Fibers.enrichment` and proves `forget_map` and `triangle_tensor`.
- **Model** — Cartesian monoidal enrichment
- **Hypotheses** — The ordinary slice acquires the chosen strict hom fibers of postcomposition. Unit points recover exactly commuting triangles. `ofHasPullbacks` supplies the canonical choice. Remark 1.2.9.1 refers to Lemma 6.1.3.13 for bifibrant objects in the induced model slice, including the fibration to the bifibrant base.

**Strict topological slice ([HTT §1.2.9, p. 42](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=60))**

- **Rzk** — The synthetic cone totals do not specify a subspace topology.
- **Lean 4** — [Book #110](https://github.com/higher-category-formalization/higher-topos-theory/pull/110) proves `StrictOvercategory.forget_isClosedEmbedding`, `mem_range_forget_iff`, `comparison_homEquiv` and `comparison_projection`.
- **Model** — CG-enriched categories
- **Hypotheses** — For arbitrary object and space universes, $\operatorname{Map}_{C/X}(a,b)$ is the closed subspace of maps $f$ with $b \circ f=a$. For space universe $u$ and object universe $\max(u,v)$, the enriched cone gives $N(C/X)\to N(C)/X$ over $N(C)$. Restriction to bifibrant objects of the model slice and equivalence remain open.

**Nerve of the strict simplicial slice ([HTT §1.2.9, p. 42](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=60))**

- **Lean 4** — [Lean #534](https://github.com/higher-category-formalization/lean-formalizations/pull/534) constructs `EnrichedOver.simplicialNerveComparison` and proves `nerveComparison_app_right` and `nerveComparison_projection`.
- **Model** — Simplicial categories
- **Hypotheses** — For any object $X$, the enriched cone has the structure arrows as mixed maps. Its nerve gives $N(C/X)\to N(C)/X$ by 1.2.9.2. The comparison projects to the nerve of the forgetful functor. Hom simplices lie in universe $v$ and objects in $\max(u,v)$. No fibrancy or equivalence assumption. [Book #110](https://github.com/higher-category-formalization/higher-topos-theory/pull/110) transfers the comparison and the classifying extension and projection equations through `simplicialOvercategoryIsoShared`.

**Simplicial undercategory and projection (HTT §1.2.9, CIS-1)**

- **Lean 4** — **Constructed**: `joinExtensions`, `joinExtensionsSimplexEquiv`, `joinExtensionsProjection`
- **Model** — `SSet`
- **Hypotheses** — For any $p:K\to X$, the $n$-simplices are maps $K\star\Delta^n\to X$ extending $p$. The projection restricts to $\Delta^n$. On the walking arrow the source extends to the target, and a reverse extension would violate monotonicity.

**Simplicial overcategory and projection (HTT Prop. 1.2.9.2, CIS-1)**

- **Lean 4** — **Constructed**: `leftJoinExtensions`, `leftJoinExtensionsSimplexEquiv`, `leftJoinExtensionsProjection`
- **Model** — `SSet`
- **Hypotheses** — For any $p:K\to X$, the $n$-simplices are maps $\Delta^n\star K\to X$ extending $p$ on the right. The projection restricts to the free left simplex.

**Ambient maps of slices (HTT §1.2.9, CIS-1)**

- **Lean 4** — **Constructed**: `joinExtensionsArrow`, `leftJoinExtensionsArrow`
- **Model** — `SSet`
- **Hypotheses** — For either join order, a map of diagrams under $K$ postcomposes each extension and gives a commuting square between the existing projections.

**Slice universal properties (HTT Prop. 1.2.9.2, CIS-1)**

- **Lean 4** — **Proved**: `simplicialJoinUnderLeftAdjunction`, `simplicialJoinUnderRightAdjunction`
- **Model** — `SSet` / undercategory
- **Hypotheses** — For every test shape, a map into either slice corresponds naturally to a map from the matching join extending the fixed diagram. The existing slice projections are restrictions to the free right or left factor, respectively. The narrow adjunction and both slice restriction imports check at the foundation Lean 4.35.0 and HTT Book Lean 4.36.0 pins.

</details>

<details>
<summary>Inner anodyne maps, categorical equivalences and the coherent interval</summary>

**Vertex invariant for inner anodyne extensions (CIS-1)**

- **Lean 4** — **Proved**: `SSet.innerAnodyneExtensions.bijective_app_zero`
- **Model** — `SSet`
- **Hypotheses** — An inner anodyne map between arbitrary simplicial sets is bijective in degree zero. This supplies the vertex condition for the comparison with categorical equivalences in [CIS-1](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/9).

**Restriction along inner anodyne extensions (CIS-1)**

- **Lean 4** — **Proved**: [`SSet.innerAnodyneExtensions.rlp_pullbackObjObjπ`](https://github.com/higher-category-formalization/lean-formalizations/blob/05af4438e44902ea4240755f8f353ca7c0224e67/LeanFormalizations/Quasicategories/InnerAnodyneRestriction.lean#L29), `rlp_pre`
- **Model** — `SSet` / quasicategory
- **Hypotheses** — For inner anodyne $A\to B$ and inner fibration $X\to Y$, the pullback-hom $X^B\to X^A\times_{Y^A}Y^B$ lifts against every monomorphism. At terminal base this gives restriction $Q^B\to Q^A$ for each quasicategory $Q$.

**Isomorphism classes under a trivial fibration (CIS-1)**

- **Lean 4** — **Proved**: `SSet.bijective_hoIsoClasses_of_rlp_monomorphisms`
- **Model** — `SSet`
- **Hypotheses** — A simplicial map lifting against every monomorphism induces a bijection on isomorphism classes in homotopy categories. This applies to restriction along an inner anodyne map into a quasicategory.

**Coherent section of a trivial fibration (CIS-1)**

- **Lean 4** — **Proved**: `SSet.exists_coherentSection_of_rlp_monomorphisms`
- **Model** — `SSet`
- **Hypotheses** — Any map lifting against all simplicial monomorphisms has a strict section. Its section composite and the identity are joined by a coherent homotopy over the base, with endpoint restrictions given by the walking coherent isomorphism.

**Categorical-equivalence test (CIS-1)**

- **Lean 4** — **Proved**: `SSet.innerAnodyneExtensions.categoricalEquivalence` and the multiplication, two-out-of-three and retract-closure instances for `SSet.categoricalEquivalences`
- **Model** — `SSet` / quasicategory
- **Hypotheses** — The test asks for a bijection on homotopy-category isomorphism classes under precomposition into every same-universe quasicategory. The middle horn inclusion in degree two supplies a witness.

**Coherent endpoint in the categorical-equivalence test (CIS-1)**

- **Lean 4** — **Proved**: `categoricalEquivalence_of_rlp_monomorphisms`, `coherentIso.categoricalEquivalence_sourceInclusion`, `coherentIso.not_innerAnodyne_sourceInclusion`
- **Model** — `SSet`
- **Hypotheses** — Trivial fibrations pass the test by using their coherent sections. Cancelling the terminal projection shows the endpoint inclusion passes. It fails the inner-anodyne vertex condition because a point cannot cover the two interval vertices.

**Forward Joyal fibration comparison (CIS-1)**

- **Lean 4** — **Proved**: `categoricalFibrations_le_quasicategoryIsofibrations`
- **Model** — `SSet`
- **Hypotheses** — Right lifting against all monomorphisms passing the categorical-equivalence test implies right lifting against the inner horns and the coherent source. Both kinds of inclusions belong to the tested class.

**Coherent-isomorphism lifting criterion (CIS-1)**

- **Lean 4** — **Constructed**: `SSet.quasicategoryIsofibrations`; **Proved**: `quasicategoryIsofibrations_iff`, `quasicategoryIsofibrations_terminal_from`
- **Model** — `SSet` / quasicategory
- **Hypotheses** — The tests are the inner horns and the source inclusion of the walking coherent isomorphism. The class is stable under composition, pullback and retracts, and contains the terminal projection of every quasicategory.

**Coherent interval over a point (CIS-1)**

- **Lean 4** — **Proved**: `SSet.coherentIso.rlp_terminal_from`
- **Model** — `SSet`
- **Hypotheses** — The terminal projection of the walking coherent isomorphism lifts against every simplicial monomorphism. Lifts extend the vertex function and use the codiscrete nerve to determine all simplices.

**Coherent interval cylinder (CIS-1)**

- **Lean 4** — **Proved**: `coherentIso.rlp_cylinder_fst`, `coherentIso.categoricalEquivalence_cylinder_endpoint`, `coherentIso.sourceContraction_equations`
- **Model** — `SSet`
- **Hypotheses** — The product projection lifts against all simplicial monos, and both endpoint sections pass the categorical-equivalence test. The interval contraction runs from the constant source to the identity and fixes the source throughout.

**Nondegenerate simplices of the coherent interval (CIS-1)**

- **Lean 4** — **Proved**: `coherentIso.mem_nonDegenerate_iff_adjacent_ne`, `coherentIso.nonDegenerateEquivBool`
- **Model** — `SSet`
- **Hypotheses** — The two nondegenerate simplices in each degree are the alternating sequences of vertices. Taking the zeroth face of a positive-dimensional alternating simplex switches its starting vertex.

</details>

<details>
<summary>Functor categories, homotopy inverses and Kan tests</summary>

**Vertices of simplicial function spaces (HTT §1.2.7, CIS-1)**

- **Lean 4** — **Constructed**: `functionSpaceVertexEquiv`; **Proved**: `functionSpaceVertexEquiv_pre`, `functionSpaceVertexEquiv_post`
- **Model** — `SSet`
- **Hypotheses** — For arbitrary simplicial sets, maps correspond to degree-zero simplices of the Cartesian internal hom. Both composition laws use its actual precomposition or postcomposition maps.

**Functor simplicial sets (HTT Notation 1.2.7.2 and Proposition 1.2.7.3(1))**

- **Lean 4** — **Constructed** `functorSimplicialSetSimplexEquiv`. **Proved** `functorSimplicialSetSimplexEquiv_naturality` and `functorSimplicialSet_quasicategory`.
- **Model** — Book `SSet`
- **Hypotheses** — In a common simplicial universe, the $n$-simplices of the Cartesian internal hom correspond to maps $K\times\Delta[n]\to C$ and respect every simplex operator. The source $K$ is arbitrary and a quasicategory target $C$ gives a quasicategory of functors.

**Inverse criterion for categorical equivalences (CIS-1)**

- **Lean 4** — **Proved**: `SSet.categoricalEquivalences_iff_exists_inverse`
- **Model** — Quasicategories
- **Hypotheses** — A map between quasicategories passes the categorical-equivalence test exactly when it admits a simplicial inverse up to isomorphism in the homotopy categories of both function spaces.

**Coherent homotopy inverses of quasicategories (CIS-1, RV 1.1.23 and 1.2.10)**

- **Lean 4** — **Proved** `coherentIsoEvaluation`, `functionSpaceIsoClass_eq_iff_exists_coherentHomotopy`, `HasCoherentHomotopyInverse`, `categoricalEquivalences_iff_hasCoherentHomotopyInverse`, `QCat.hasCoherentHomotopyInverse_iff_representable`
- **Model** — Quasicategories
- **Hypotheses** — A categorical equivalence admits a single inverse with coherent isomorphisms from the identity to gf and from fg to the identity, and conversely. The same condition is detected and preserved by all simplicial representables.

**Equivalence on ordinary homotopy categories (CIS-1, RV 1.1.24, HTT §1.2.5)**

- **Lean 4** — **Proved** `homotopyCategoryFunctionSpaceComparison`, `homotopyCategoryEquivalenceOfCoherentInverse`, `isEquivalence_hoFunctor_map_of_categoricalEquivalences`, `kanComplex_iff_of_categoricalEquivalences`
- **Model** — Quasicategories
- **Hypotheses** — The two coherent homotopies give natural isomorphisms on homotopy categories. Thus the induced functor is an equivalence with inverse induced by the chosen inverse map. The source is Kan exactly when the target is Kan.

**Kan target tests and the replacement unit (CIS-1, CIS-4, HTT §1.2.5)**

- **Lean 4** — **Proved** `categoricalEquivalences_iff_hasSimplicialHomotopyInverse_of_kan`, `isIso_toKanHomotopyCategory_map_iff_kanTests`, `categoricalEquivalences_iff_kanComplex_and_isIso`, `categoricalEquivalences_kanReplacementUnit_iff`
- **Model** — Simplicial sets and the Kan homotopy category
- **Hypotheses** — Restriction into every Kan complex detects inversion in the Kan homotopy category on arbitrary maps. A map from a quasicategory to a Kan complex is a categorical equivalence exactly when the source is Kan and the map is inverted. The anodyne replacement unit of a quasicategory is therefore a categorical equivalence exactly for Kan sources.

**Gluing at simplex attachments (CIS-4, CIS-2, HTT Proposition 2.2.2.7)**

- **Lean 4** — **Proved** `isIso_toKanHomotopyCategory_map_iff_pre`, `isIso_toKanHomotopyCategory_map_of_isPushout`, `isIso_toKanHomotopyCategory_map_pushout_map`
- **Model** — Two simplicial pushout squares with the first leg of each span monic
- **Hypotheses** — Restriction into every Kan complex detects inversion by Kan replacement via simplicial homotopy inverses. A commuting comparison of pushouts is inverted if all three span maps are inverted. The other attaching maps are arbitrary.

**Sequential gluing in the Kan homotopy category (CIS-4, CIS-2, HTT Proposition 2.2.2.7)**

- **Lean 4** — **Proved** `isIso_toKanHomotopyCategory_map_colimMap_of_sequence`, `isIso_toKanHomotopyCategory_map_of_isColimit_sequence`
- **Model** — A natural transformation of sequences of simplicial sets indexed by ℕ
- **Hypotheses** — Kan replacement inverts the map of colimits whenever it inverts every component. This holds for any two colimit cocones, with no monicity or fibrancy hypotheses. It gives the step from all skeleta to the whole simplicial set. General filtered diagrams and the geometric comparison remain separate.

**Coproducts in the Kan homotopy comparison (CIS-4, CIS-2, HTT Proposition 2.2.2.7)**

- **Lean 4** — **Proved** `isIso_toKanHomotopyCategory_map_sigmaMap`, `isIso_toKanHomotopyCategory_map_of_isColimit_discrete`
- **Model** — A small family of simplicial maps in one universe
- **Hypotheses** — Kan replacement inverts the coproduct map whenever it inverts every member, including for empty and infinite families. This holds for any commuting comparison of discrete colimit cocones. It treats all cells and all boundaries of a given degree at once. The skeletal induction and geometric comparison remain separate.

**Simplex tests for the Kan homotopy comparison (CIS-4, CIS-2, HTT Proposition 2.2.2.7)**

- **Lean 4** — **Proved** `isIso_toKanHomotopyCategory_map_iff_simplex_tests`
- **Model** — A natural transformation of colimit-preserving endofunctors of simplicial sets, each sending every boundary inclusion to a monomorphism
- **Hypotheses** — Kan replacement inverts the components on all simplicial sets exactly when it inverts them on each standard simplex. Both boundary hypotheses give the monic arms in the simultaneous skeletal attachment.

</details>

<details>
<summary>Subdivision, Q-realization and mapping weights</summary>

**Monomorphism preservation on simplicial sets (CIS-1, CIS-2, CIS-4, HTT Proposition 2.2.2.9)**

- **Lean 4** — **Proved** `preservesMonomorphisms_iff_mono_map_boundary_one`, `preservesMonomorphisms_of_projection`
- **Model** — An adjunction F ⊣ U of simplicial-set endofunctors
- **Hypotheses** — F preserves monomorphisms exactly when it sends ∂Δ[1] → Δ[1] to a monomorphism. A natural transformation F → Id suffices.

**Last vertices before the Q quotient (CIS-2, CIS-4, HTT §2.2.2)**

- **Lean 4** — **Proved** `subdivisionLastVertex`, `SubdivisionCollapse.map`, `SubdivisionCollapse.lastVertex_eq`
- **Model** — Mathlib’s subdivision of the standard simplices. One coordinate i belongs to every subset in both chains, with equal membership strictly above i at every vertex
- **Hypotheses** — Taking largest elements gives a cosimplicial map to the standard simplices, constant on each elementary collapse. Direct images respect the collapse at f(i) for all simplex operators.

**Quotient of subdivision by elementary collapses (CIS-2, CIS-4, HTT §2.2.2)**

- **Lean 4** — **Proved** `SubdivisionCollapse.trans`, `SubdivisionCollapseQuotient.mk_eq_iff`, `subdivisionCollapseQuotientMap_desc`, `subdivisionCollapseQuotientMap_projection`
- **Model** — Cosimplicial quotient model. Equality of classes requires one coordinate i throughout both chains with equal membership strictly above i
- **Hypotheses** — The larger of two witnesses gives transitivity. Every compatible cosimplicial map descends uniquely, including the last-vertex map to the standard simplices.

**Deformation and realization of the subdivision quotient (CIS-2, CIS-4, HTT §2.2.2)**

- **Lean 4** — **Proved** `SubdivisionCollapseQuotient.deformationHomotopy`, `SubdivisionCollapseQuotient.isIso_map_projection`, `isIso_map_simplicialWeightRealizationProjection`, `isIso_map_subdivisionQuotientRealizationProjection`
- **Model** — For each n, a simplicial homotopy from the identity of the quotient Mₙ to projection followed by the initial-segment section. For every simplicial set X, the Kan localization inverts the natural map from realization with M to X
- **Hypotheses** — The sections need no cosimplicial naturality. The realization argument applies to any projection of weights to the standard simplices inverted componentwise by the Kan localization. The comparison with geometric weak equivalences remains separate.

**Mixed paths modulo precomposition (CIS-2, CIS-4, HTT §2.2.2)**

- **Lean 4** — **Proved** `MixedPathQuotient.precomp_map`, `MixedPathQuotient.existsUnique_degree`, `MixedPathQuotient.existsUnique_desc`, `MixedPathQuotient.toQuotient_naturality`
- **Model** — Enriched Homs from the initial block to the tip of the simplicial thickening of [n+1]. The target is an arbitrary set in each degree or a simplicial set in the common universe
- **Hypotheses** — Deleting the tip and taking the class in the subdivision quotient Mₙ is universal for families unchanged by precomposition inside the initial block. The maps commute with arbitrary ordinal operators extended by a final point. The strict category pushout below uses this presentation in each degree.

**Strict category pushout collapsing an initial block (CIS-2, CIS-4, HTT §2.2.2)**

- **Lean 4** — **Proved** `MixedCategoryPushout.Collapses.isPushout`, `MixedCategoryPushout.exists_isPushout`
- **Model** — Small categories in a common universe. A full block and one extra object partition the objects, with no arrows back into the block and only the identity at the extra object. The maps from mixed arrows to M are invariant under precomposition within the block, jointly surjective and universal for such families of maps to sets
- **Hypotheses** — Collapsing the block to a one-object, identity-only category gives the strict pushout WalkingParallelFamily M. Each mixed arrow becomes its specified line after endpoint transport.

**Forward Hom in any pushout collapsing a full block (CIS-2, CIS-4, HTT §2.2.2)**

- **Lean 4** — **Proved** `MixedPushoutHom.ofIsPushout`, `MixedPushoutHom.Identification.naturality`
- **Model** — Strict pushout in Cat of a full block along a map to a point. Small categories in one universe. The only extra object has only its identity and no arrows back. Mixed arrows present M modulo block precomposition. Maps preserve the block, tip, endpoints and classes, and intertwine the cone legs
- **Hypotheses** — The entire Hom from the image of the point to the image of the tip is equivalent to M. Every mixed arrow goes to its prescribed class after endpoint transport. Naturality allows noninjective maps.

**Realized right mapping weight over the standard-simplex span (CIS-2, CIS-4, HTT §2.2.2)**

- **Lean 4** — **Proved** `RightMappingWeightPushout.isPushout`, `RightMappingWeightPushout.source`, `RightMappingWeightPushout.target`, `RightMappingWeightPushout.coneLeg_naturality`, `RightMappingWeightPushout.pointLeg_naturality`
- **Model** — A functor R from simplicial sets to any category and a natural isomorphism from stdSimplex ⋙ R to a cosimplicial T. Only the pushout assertion needs R to preserve the defining pushout of Jⁿ
- **Hypotheses** — R(Jⁿ) is a pushout of T[n+1] and T[0] over T[n] along the initial inclusion and the constant map. The point leg gives the source and the final vertex gives the target. Both legs are natural for all ordinal maps.

**The coherent Hom weight as a quotient of subdivision (CIS-2, CIS-4, HTT §2.2.2)**

- **Lean 4** — **Proved** `rightMappingCoherentWeightIso`, `rightMappingCoherentWeightIso_mixed`
- **Model** — A functor R into small simplicial categories. Its objects are naturally identified with vertices and its values on standard simplices with ordinal thickenings. In each degree R preserves the defining pushouts of Jⁿ
- **Hypotheses** — The forward Hom from the collapsed source to the tip in R(Jⁿ) is naturally isomorphic to the subdivision quotient for all simplicial and cosimplicial operators. Each mixed generator maps to its subdivision class after deletion of the tip. Inversion of the weighted comparison to coherent Homs remains separate.

**Maximum projection on Q-realization (CIS-2, CIS-4, HTT 2.2.2.7 and 2.2.2.9)**

- **Lean 4** — **Proved** `rightMappingCoherentWeightProjection_subdivision`, `rightMappingRealizationProjection_generator`, `isIso_map_rightMappingRealizationProjection`, `isIso_map_rightMappingRealization_iff`, `preservesMonomorphisms_rightMappingRealization`
- **Model** — A realization into small simplicial categories with the natural vertex and ordinal-thickening identifications above, preserving the defining pushouts after degree evaluation. Arbitrary simplicial sets
- **Hypotheses** — The projection to the identity takes vertexwise maxima and then applies the indexing simplex. Kan replacement inverts every component. Q-realization preserves monomorphisms and preserves and reflects maps inverted by Kan replacement. [Book #157](https://github.com/higher-category-formalization/higher-topos-theory/pull/157) proves that the actual Book projection induces a geometric weak equivalence for every simplicial set. The weight is naturally the subdivision quotient and the original map takes maxima on each generator. The full Quillen equivalence remains open. [HTT 2.2.2.7, pp. 76–77](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=94)

**Q-realization counit on Kan targets (CIS-2, CIS-4, HTT 2.2.2.10)**

- **Lean 4** — **Proved** `isIso_map_projectionMate`, `isIso_map_counit_of_projection`, `isIso_map_rightMappingRealizationCounit`
- **Model** — An adjunction of simplicial set endofunctors with a projection from the left adjoint to the identity inverted objectwise by Kan replacement. In particular, the Q-adjunction under the hypotheses above. Kan target
- **Hypotheses** — Kan replacement inverts both the mate of the projection and the counit on every Kan target. [Book #157](https://github.com/higher-category-formalization/higher-topos-theory/pull/157) proves that the actual Book Q-counit is a geometric weak equivalence for every Kan target, with actual evaluation on each indexed weight generator. [Book #158](https://github.com/higher-category-formalization/higher-topos-theory/pull/158) identifies the coherent nerve comparison composite through this actual counit. The full Quillen equivalence remains open. [HTT 2.2.2.10, p. 77](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=95)

**Transpose of the right mapping comparison (CIS-2, CIS-4, HTT 2.2.2.13 and 2.2.4.1)**

- **Lean 4** — **Proved** `rightMappingAdjunction_counit_generator`, `rightMappingRealizationProjection_mate_app`, `rightMappingComparisonTranspose_nerve_app`, `rightMappingComparisonTranspose_counit`, `isIso_map_rightMappingComparisonTranspose_iff`
- **Model** — A realization with the natural vertex identification, and a right adjoint for the nerve case. The maximum and inversion criterion also use the ordinal and degreewise pushout hypotheses above. Kan target for inversion
- **Hypotheses** — On a simplicial nerve the transpose after postcomposition by the enriched counit acts on a marked simplex by the forward Hom map of its adjoint. Realizing the transpose and applying the Q-counit recovers the composite. Kan replacement inverts the composite exactly when it inverts the transpose. [Book #158](https://github.com/higher-category-formalization/higher-topos-theory/pull/158) checks this transpose is invertible on the actual strict right mapping spaces of the Book nerve, with the vertex identities at both original objects. The Book proves the right mapping comparison for every quasicategory by the HHR route. [Book #273](https://github.com/higher-category-formalization/higher-topos-theory/pull/273)

</details>

<details>
<summary>Marked objects and equivalences of quasicategories</summary>

**Marked objects and Homs of the realized cone (CIS-2, CIS-4, HTT 2.2.2.13)**

- **Lean 4** — **Proved** `rightMappingCoherentMarkedShape`, `EnrichedMarkedShape.endo_eq`
- **Model** — A realization with natural vertex and ordinal identifications preserving the defining pushout in each simplicial degree
- **Hypotheses** — The two marked vertices are distinct and every object equals one of them. The reverse Hom is empty and each endomorphism simplex is the identity in its degree. Together with the forward Hom weight Q this gives all four cases. Classification of marked enriched functors remains separate.

**Marked enriched functors from realized cones (CIS-2, CIS-4, HTT 2.2.2.13)**

- **Lean 4** — **Proved** `EnrichedMarkedShape.functorEquiv`, `rightMappingCoherentFunctorEquiv`, `rightMappingCoherentFunctorEquiv_apply`
- **Model** — Two distinct source marks exhausting all objects, only identity endomorphisms and empty reverse Hom. The realized cone uses the preceding vertex, ordinal and pushout hypotheses. Arbitrary target objects, possibly equal
- **Hypotheses** — Each simplicial map from the forward Hom to the Hom between the prescribed images extends uniquely to a marked enriched functor. For R(Jⁿ) the classifying map is the transported action on Qⁿ. Restriction of the adjunction to marked maps and identification of the counit endpoints remain separate.

**Realization adjunction on marked maps (CIS-2, CIS-4, HTT 2.2.2.13)**

- **Lean 4** — **Proved** `simplicialAdjunctionVertexEquiv`, `simplicialAdjunctionVertexEquiv_naturality`, `simplicialAdjunction_mark_iff`, `markedRealizationAdjunctionEquiv`
- **Model** — R ⊣ N with the natural object and vertex identification for R and an isomorphism from R(Δ[0]) to the ordinal thickening of a point. Arbitrary marks and target simplicial category
- **Hypotheses** — Evaluation by the counit identifies vertices of N(C) naturally with objects of C. The adjunction preserves and reflects the two prescribed endpoint conditions, including repeated marks. The simplicial isomorphism of right mapping spaces with Q-singular Homs remains separate.

**Right mapping spaces of simplicial nerves (CIS-2, CIS-4, HTT 2.2.2.13)**

- **Lean 4** — **Proved** `nerveRightMappingSimplexEquiv_apply`, `nerveRightMappingIso`, `nerveRightMappingIso_hom`, `nerveRightMappingIso_naturality`, `nerveRightMappingIsoOfObjects`, `isIso_map_rightMappingComparison_counit`
- **Model** — R ⊣ N with the natural vertex and ordinal identifications for R and preservation of the cone pushouts degreewise. Any small simplicial category C, including repeated endpoints
- **Hypotheses** — The transpose of the comparison followed by the enriched counit identifies right mapping spaces of N(C) naturally with Q-singular complexes of the corresponding Homs. For a Kan Hom, Kan replacement inverts the composite. [Book #158](https://github.com/higher-category-formalization/higher-topos-theory/pull/158) adapts the shared proof to the actual strict Book space at any common object and Hom universe and proves the geometric weak equivalence of the composite. The ledger reuses the numbered result. [Book #159](https://github.com/higher-category-formalization/higher-topos-theory/pull/159) proves geometric right cancellation by a weak homotopy equivalence without requiring surjectivity on points. For the actual Book nerve and each pair with Kan Hom, it identifies the two assertions that the strict comparison and the counit Hom are geometric weak equivalences. Establishing the first comparison remains open. [HTT 2.2.2.13, p. 78](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=96)

**Joyal and representable homotopy-category tests (CIS-1, HTT §2.2.5, RV 1.4.7)**

- **Lean 4** — **Proved** `categoricalEquivalences_iff_isEquivalence_hoFunctor_pre`, `categoricalEquivalences_iff_isEquivalence_hoFunctor_ihom`, `QCat.categoricalEquivalences_iff_hoRepresentable`
- **Model** — Simplicial sets, quasicategories and native QCat representables
- **Hypotheses** — The project predicate on arbitrary maps agrees with equivalence of ordinary hFun categories by restriction into every quasicategory. Between quasicategories one can instead use postcomposition with all simplicial sources or all native representables. The coherent-realization comparison remains separate.

**Maps into quasicategories after categorical localization (CIS-1, CIS-4, HTT §2.2.5)**

- **Lean 4** — **Proved** `isIso_map_iff_categoricalEquivalences`, `categoricalLocalization_map_eq_iff`, `categoricalLocalization_map_surjective`, `categoricalLocalizationHomEquiv`
- **Model** — Ordinary localization at the categorical-equivalence predicate
- **Hypotheses** — For arbitrary X and a quasicategory Q, maps from L(X) to L(Q) correspond naturally to isomorphism classes in hFun(X,Q). Every map has a simplicial representative, with equality detected by its class. For arbitrary simplicial maps, L detects categorical equivalences.

**Ordinary Kan reflection after categorical localization (CIS-1, CIS-4, HTT Remark 1.2.5.6)**

- **Lean 4** — **Proved** `kanReflectionAdjunction`, `isIso_kanReflectionAdjunction_unit_app_iff`, `kanReflection_isLocalization_map`
- **Model** — Ordinary homotopy categories with the restriction-test predicate
- **Hypotheses** — The Kan homotopy category embeds fully faithfully into the ordinary categorical localization. The reflector computes Kan replacement. Its unit at any simplicial set is the localized replacement map, invertible at a quasicategory exactly when it is Kan. Geometric and higher comparisons remain open.

**Postcomposition criterion for equivalences (CIS-1)**

- **Lean 4** — **Proved**: `SSet.categoricalEquivalences_iff_postcomposition`
- **Model** — Quasicategories
- **Hypotheses** — A map of quasicategories is a categorical equivalence exactly when postcomposition gives a bijection on homotopy-category isomorphism classes from every simplicial test shape.

**Function-space restriction criterion (CIS-1)**

- **Lean 4** — **Proved**: `SSet.categoricalEquivalences_iff_pre`
- **Model** — `SSet` / quasicategory
- **Hypotheses** — A map of simplicial sets is a categorical equivalence exactly when restriction into each quasicategory is a categorical equivalence of function quasicategories.

**Functorial quasicategory replacement (CIS-1)**

- **Lean 4** — **Constructed**: `quasicategoryReplacement`; **Proved**: `categoricalEquivalences_quasicategoryReplacement_map_iff`
- **Model** — `SSet`
- **Hypotheses** — The inner horn factorization of a terminal map gives a natural inner anodyne map into a quasicategory. Applying this construction to a simplicial map preserves and reflects categorical equivalence.

**Products of categorical equivalences (HTT Cor. 2.2.5.4, CIS-1)**

- **Lean 4** — **Proved**: `categoricalEquivalences.whiskerLeft`, `whiskerRight`, `tensorHom`
- **Model** — `SSet`
- **Hypotheses** — Product with any fixed simplicial set on either side preserves categorical equivalences. The product of two categorical equivalences is a categorical equivalence.

**Coherent-source pushout-product (CIS-1, RV-1)**

- **Lean 4** — **Proved**: `categoricalAnodyneExtensions_coherentSource_pushoutProduct`
- **Model** — `SSet`
- **Hypotheses** — The pushout-product of any simplicial monomorphism and the coherent source inclusion is a monomorphism and passes the categorical-equivalence test.

</details>

<details>
<summary>Adjunctions, pointwise limits, cofinality and Kan extensions</summary>

**Postcomposition lifts adjunctions**

- **Rzk** — `is-transposing-adj-postcomp` (`02-adjunctions.rzk.md`)
- **Lean 4** — **Milestone 2**
- **Model** — Quasicategory / CSS
- **Hypotheses** — Rzk: `FunExt`, Segalness; Lean: mapping space adjunction on $B^A$

**Pointwise limits in functor categories**

- **Rzk** — `pointwise-limit`, `is-final-evaluate-pointwise-limit-cone` (`03-pointwise-limits.rzk.md`)
- **Lean 4** — **Milestone 3**
- **Model** — Quasicategory / CSS
- **Hypotheses** — With FunExt, ExtExt, a Segal target and a transposing right adjoint to the fixed-shape diagonal, evaluation yields the counit cone.

**Quillen's Theorem A (cofinality)**

- **Rzk** — `is-weakly-contractible`, `is-initial-functor-point-is-initial`, `is-final-functor-point-is-final` (`05`), `cofinality-of-realised-inner-horn-to-unit` (`81a`), `is-initial-functor-realised-interval-start`, `is-final-functor-realised-interval-end` (`81b`)
- **Lean 4** — **Proved** [HTT 4.1.3.1 and its dual](https://github.com/higher-category-formalization/lean-formalizations/pull/509) and preservation and reflection of universal cocones and cones along the appropriate cofinal maps (cf. HTT 4.1.1.8).
- **Model** — Simplicial sets / quasicategories
- **Hypotheses** — Lean uses a common universe and tests section restriction against right or left fibrations. The comma criteria require only the codomain to be a quasicategory. Weak contractibility uses Kan replacement. Restriction tests a given cocone or cone in a quasicategory without global existence assumptions. Rzk **Conditional**. In 05 the comma tests imply section invariance with FunExt. The converse also uses ExtExt and Segal codomain. The horn and endpoint cases in 81a/b compute section restriction directly. The endpoint join in 99oa uses the converse with its interval data ([#1399](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1399#issuecomment-7701083048)).

**Geometric weak contractibility and Quillen's Theorem A (HTT 4.1.3.1)**

- **Lean 4** — [Book #193](https://github.com/higher-category-formalization/higher-topos-theory/pull/193) reuses the shared criterion through `isCofinal_iff_isWeaklyContractible_pullback` and its left-cofinal dual. `simplicialGeometricWeakEquivalences_of_isCofinal` proves 4.1.1.3(3).
- **Model** — Arbitrary simplicial maps in one universe. The cofinality criteria assume that the target is a quasicategory.
- **Hypotheses** — **Source-faithful** for 4.1.3.1. The test quantifies over every vertex using the actual undercategory pullback for right cofinality and the overcategory pullback for left cofinality. Weak contractibility uses geometric realization, with the shared Kan replacement criterion proved equivalent. The geometric weak homotopy equivalence of cofinal maps in 4.1.1.3(3) requires no quasicategory hypothesis. The simplicial form of 4.1.3.3 still needs comparison with the nerve of the strict fiber-product category. [Independent review](https://github.com/higher-category-formalization/higher-topos-theory/pull/200#issuecomment-7732190535) · [IAS HTT pp. 236–238](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=254)

**Composition and products of cofinal maps, and right anodyne cancellation (HTT 4.1.1.3, 4.1.1.13, 4.1.2.2)**

- **Lean 4** — **Proved** in the Book. `isCofinal_comp_iff` reuses shared cofinal composition and one-sided cancellation, completing 4.1.1.3 with the isomorphism, geometric weak-equivalence and monomorphism cases. `IsCofinal.whiskerLeft` proves the product corollary. `isRightAnodyne_of_comp` proves the cancellation corollary.
- **Model** — Simplicial sets in one universe. Composition assumes the first map is cofinal. Right anodyne cancellation assumes the second map is a monomorphism.
- **Hypotheses** — **Source-faithful**. The product proof takes products of the right anodyne and trivial Kan fibration factors. The cancellation proof applies the relations between cofinality and right anodyne inclusions in 4.1.1.3. The Book tests the two directions of cofinal composition, including failure of the composite after the interval collapse and the initial-vertex inclusion. The product tests include the nonmonic collapse, and the right anodyne test uses the non-invertible interval diagonal. [Book #196](https://github.com/higher-category-formalization/higher-topos-theory/pull/196) · [IAS HTT pp. 223, 228–229](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=241)

**Pointwise Kan extensions, weighted counit & composition coherence**

- **Rzk** — `pointwise-right-kan`, `pointwise-left-kan`, `is-iso-right-kan-composite-comparison`, `right-kan-triple-comparison-coherence`, `equiv-pointwise-left-kan-reflected-comma-pullback`, `equiv-weighted-restriction-counit-of-reflected-values` (`04`, `06`, `08`, `12`, `14`, `99q`–`99s`)
- **Lean 4** — Planned (HTT §4.3)
- **Model** — Quasicategory / CSS
- **Hypotheses** — Rzk **Conditional** on ordinary families of universal cones or cocones. For the restriction counit, 99p–s give stability over discrete bases, representable reflection with chosen lifts, preservation of a given pointwise pullback after specified reflections and a unit-compatible weighted comparison. Identify the localization at the required size and compare the actual counit legs before using Sattler–Wärn Lemma 5.3 ([#1400](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1400#issuecomment-7700221623)).

**Beck–Chevalley & fiberwise base change**

- **Rzk** — `is-iso-right-beck-chevalley`, `is-iso-left-beck-chevalley`, `right-kan-base-change-cartesian-family`, `left-beck-chevalley-horizontal`, `left-beck-chevalley-vertical` (`09`–`11`, `16`)
- **Lean 4** — Planned
- **Model** — Quasicategory / CSS
- **Hypotheses** — Rzk **Conditional**. With chosen comma data 09 constructs the mates and 11 and 16 prove pasting. Invertibility needs internal comma cofinality, obtained in 10 for the indicated family pullbacks with lifts. General smooth or proper base change remains **Unverified** ([#1393](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1393#issuecomment-7699256929)).

**Fubini for Grothendieck constructions & total-type (co)limits**

- **Rzk** — `grothendieck-fubini-limit-comparison`, `grothendieck-fubini-colimit-comparison`, `cocartesian-total-colimit` (`17`, `21`–`22`, `29`–`30`)
- **Lean 4** — Planned
- **Model** — Quasicategory / CSS
- **Hypotheses** — Rzk **Conditional**. The ordinary choices in 17 and 19 must vary over the base. Module 18 uses both directions of Quillen A. Tower coherence in 21 takes comma choices for the composite. Reindexing in 22 compares operations on both total types. In 29 the transitions must preserve the selected cones or cocones. The constant family in 99xc reduces to one fixed shape ([#1394](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1394#issuecomment-7699419659)).

</details>

## Kan extensions and Quillen A in the synthetic model

**Kan extensions.** In [GWB v4 §5.1](https://arxiv.org/pdf/2501.13229v4#page=29), fix a size, small flat categories A and B, a flat functor u from A to B and a flat coefficient category C with locally small homs. Write `u*` for restriction. Cocompleteness gives `Lanᵤ ⊣ u*` and completeness gives `u* ⊣ Ranᵤ`. The formulas for flat F and b use colimits over (u ↓ b) and limits over (b ↓ u), respectively.

The [reviewed comparison](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1391#issuecomment-7698072422) and [independent review](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1391#issuecomment-7699104900) find that 06 and 04 transpose maps correctly by inspection with FunExt, Segal B and C, and families of those cocones or cones universal for **ordinary** F and b. An adjunction for each fixed flat shape leaves the varying family open. Even on the walking arrow the vertex values must assemble using the first injection on the left and the second projection on the right in the two-object test. The fixed-shape and Unit cases in 02, 03 and 12 cannot decide this.

To recover the source adjunctions, for each flat F represent `G ↦ Hom(F,u*G)` on the whole diagram category [B,C], naturally in G, and dually represent `G ↦ Hom(u*G,F)`. Check the resulting counit and unit on the original comma legs. Reconstruction in Rzk remains **Unverified**.

**Quillen A.** The [two-direction audit](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1392#issuecomment-7698076658) compares ordinary covariant section tests for initiality and contravariant tests for finality with the flat space-valued diagrams of [GWB v4 §§5.2–5.3](https://arxiv.org/pdf/2501.13229v4#page=30). The products still bind ordinary points. Module 05 tests each ordinary comma against discrete targets in the same universe. Initiality uses (u ↓ b), finality (b ↓ u).

The [reviewed source argument](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1392#issuecomment-7699094520) is **Source-faithful** in the small flat setting. Take L = Lanᵤ 1_A in spaces and let κ from L to 1_B transpose to the identity. Precomposition by κ followed by transposition is restriction. Contractible comma completions at flat points make κ invertible by flat detection. Conversely, lifting the universal element at L gives a left inverse to κ and terminality gives the other composite. Apply this argument on opposites for finality. The two endpoint inclusions into the walking arrow pass opposite tests, and an empty comma fails.

Both Rzk comparisons remain **Conditional**. Construct the single representing diagram with its evaluation formula, identify the decoded restriction square in each variance and compare reflection units with completion at the same size and mode. Flat classification alone leaves arbitrary ordinary families open. Using 06 here would still require its colimit family. [Open comparisons](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1387)

## Finite products of sifted simplicial colimits

For a small sifted category `J`, the usual colimit functor on `J`-diagrams of simplicial sets preserves finite Cartesian products. At each stage the canonical binary comparison carries the pointwise product leg to the product of the original legs. The terminal comparison composed with each leg of the constant unit diagram is the identity. [Lean #644](https://github.com/higher-category-formalization/lean-formalizations/pull/644) supplies this input for [#1355](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1355). [Lean #646](https://github.com/higher-category-formalization/lean-formalizations/pull/646) uses these equations for [#1378](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1378).

For a small sifted diagram of simplicial enrichments on a fixed object type, the colimit enrichment has the usual simplicial colimit of the original Hom diagram at every ordered pair. The enriched cocone legs fix each object and are the original simplicial colimit legs on Homs. The cocone is colimiting among enrichments of that object type, and the map it induces on each Hom is the usual simplicial colimit mediator.

[Lean #649](https://github.com/higher-category-formalization/lean-formalizations/pull/649) proves the ambient universal property for [#1386](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1386). The actual image of the fixed-object cocone is colimiting in small simplicial categories. Every compatible ambient cocone has a common map on objects. Its mediator uses that map and the ordinary simplicial colimit mediator at each ordered Hom, with both endpoint images identified.

[Lean #652](https://github.com/higher-category-formalization/lean-formalizations/pull/652) proves the normalization theorem for [#1408](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1408). A natural identification from a constant type of labels to the actual object diagram gives a fixed-object enrichment diagram naturally isomorphic to the original. The components use the given labels and identity Hom maps. The transitions use the original ordered Hom maps with the given endpoint labels.

[Lean #655](https://github.com/higher-category-formalization/lean-formalizations/pull/655) constructs the natural labels from the original arrows out of a specified initial stage for [#1417](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1417). For a simplicial-category diagram those arrows must induce bijections on objects. For a coherent-realization diagram, initial-stage inner-anodyne arrows and the natural vertex identification give these bijections. Each constant label is an initial vertex and realizes to the image of that vertex under the original stage arrow.

[Lean #658](https://github.com/higher-category-formalization/lean-formalizations/pull/658) computes the ordered Homs of the specified ambient colimit for [#1425](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1425). Given natural constant labels on a small sifted diagram of small simplicial categories, every original leg carries a given label to its common image. The Hom between any two such images in the actual colimit point is the ordinary simplicial colimit of the corresponding stage Homs. Its legs are the original enriched leg maps with the two endpoint identifications.

[Lean #662](https://github.com/higher-category-formalization/lean-formalizations/pull/662) proves ordinary-anodyne stability of the original first ordered Hom leg of a given natural-number ambient colimit for [#1433](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1433). The actual diagram has natural constant labels. Each original successor enriched Hom map at the ordered labels is assumed ordinary anodyne after the endpoint identifications. The actual ambient colimit gives a sequential composition in simplicial sets with the literal original first Hom leg and its two actual endpoint images.

[Lean #665](https://github.com/higher-category-formalization/lean-formalizations/pull/665) proves retract stability of ordinary Kan anodyneness on the actual ordered Hom maps for [#1443](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1443). An actual arrow retract of enriched functors gives a retract between the original ordered Hom maps. The larger ordered source pair consists of the actual images under the source component of the section. The enriched squares and split identities determine both transports. Applying coherent realization to an original simplicial retract yields such an enriched retract.

[Lean #668](https://github.com/higher-category-formalization/lean-formalizations/pull/668) computes the actual limit-stage ordered Hom for [#1452](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1452). In a small well-order-continuous diagram with natural constant labels, the ordinary colimit of the earlier ordered Homs is the ordered Hom at the actual limit-stage object. Its legs are the original enriched maps with the two endpoint identifications. The ordered Hom diagram is therefore well-order-continuous. Given an ambient colimiting cocone for the whole diagram and ordinary Kan anodyneness of the original successor Homs, the literal first enriched Hom leg exhibits an ordinary simplicial transfinite composition and is ordinary anodyne.

[Lean #671](https://github.com/higher-category-formalization/lean-formalizations/pull/671) constructs the partial attachments of a specified original family of cells for [#1466](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1466). Each subset uses the original attaching maps, and the maps of the diagram preserve the original base leg and each selected original cell map. Inserting one missing original cell gives the actual pushout of its given generating map along its original attaching map into the previous partial stage. The empty stage compares to the original base and the full stage compares to the original simultaneous attachment on the base and all original cell legs.

[Lean #675](https://github.com/higher-category-formalization/lean-formalizations/pull/675) assembles these stages into an actual well-ordered transfinite refinement for [#1480](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1480). A well-order on the original indices with a terminal stage adjoined selects exactly the cells strictly before each stage. At every genuine limit, the original earlier stages and inclusion maps give a colimit cocone at the actual partial stage. Each nonterminal successor is the pushout of its original generating map along its original attaching map into the earlier stage. The bottom and top comparisons recover the supplied simultaneous attachment and each original cell leg.

[Lean #678](https://github.com/higher-category-formalization/lean-formalizations/pull/678) proves ordinary Kan anodyneness for each actual ordered Hom of the coherent realization of a given simultaneous inner-horn attachment for [#1490](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1490). The actual initial maps of the refinement give common object labels. The original one-cell pushouts give the anodyne successor Hom maps, and the realized colimit gives the result on the literal Hom map of the originally supplied attachment. The target marks are the actual images of both original source objects.

[Lean #681](https://github.com/higher-category-formalization/lean-formalizations/pull/681) proves ordinary Kan anodyneness on each actual ordered Hom of the coherent realization of any given inner-anodyne map for [#1506](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1506). The actual natural-number composition gives the successor attachments and natural labels. The realized colimit and actual arrow retract give the original Hom map with both literal target images. Applicability to the complete HTT Lemma 2.2.5.2 is **Conditional**. The raw marked geometric comparisons and their localization remain tracked in [#1111](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1111).

## Strong finality in the Book

[IAS HTT, pp. 44–46](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=62) defines finality in the H-enriched homotopy category (.1). [Definition 1.2.12.3](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=63) asks whether the slice projection is a trivial fibration for **any** simplicial set. Reuse `LeanFormalizations.Quasicategories.FinalObjects` directly. For `C : SSet.{u}` and vertex x, [`IsFinal C x`](https://github.com/higher-category-formalization/lean-formalizations/blob/c41355ff417f00e66e5de44f0f9481c575bf66ba/LeanFormalizations/Quasicategories/FinalObjects.lean#L64-L79) gives exactly the boundary version. Appending x on the right selects `boundaryLastVertex n`, the vertex `Fin.last (n + 1)` of ∂Δ[n + 1]. The empty boundary has no such vertex. The equivalence with contractible right mapping spaces (.4) requires a quasicategory. Strong implies final in general, with the converse for quasicategories (.5). The shared `finalVertices_eq_bot_or_contractibleKan` concerns .9 separately. The [Book ledger](https://github.com/higher-category-formalization/higher-topos-theory/blob/5a4b4926a1e24c012fc8c42eac9498d8e0e5d36c/docs/ledger.csv#L87-L95) records .3 and .4 as reused.

**Shared projection criterion proved.** For `p := (SSet.const x : Δ[0] ⟶ C)`, `isFinal_iff_rlp_leftJoinExtensionsProjection` identifies the boundary condition with lifting against all monomorphisms for `leftJoinExtensionsProjection p`. A lift over a vertex y against the empty boundary gives an edge y → x. In higher dimensions, transpose the joined part of the boundary, lift over the base simplex and transpose back. The two restrictions determine the original boundary by `suffixPointJoinBoundary_isPushout`.

**Shared mapping-space criterion proved.** [Lean #537](https://github.com/higher-category-formalization/lean-formalizations/pull/537) proves Proposition 1.2.12.4 in the shared library. For a quasicategory C, the projection from the slice over y to C is a right fibration. Its fiber over each vertex x is `rightMappingSpace x y`. The vertex y is strongly final exactly when all these fibers are contractible Kan complexes. The proof uses the lifting property of the projection. In Δ[1] this holds at 1, while the right mapping space from 1 to 0 has no vertex. The Book pin includes this shared criterion.

**Book projection criterion proved.** [Book #112](https://github.com/higher-category-formalization/higher-topos-theory/pull/112) exports `IsFinal C x ↔ trivialKanFibrations (simplicialOvercategoryProjection p)` from the root for any simplicial set C and vertex x, using the shared pin `32815bb`. The comparison `simplicialOvercategoryIsoShared_projection` gives an isomorphism over C. Transport lifting along it and use `SSet.rlp_monomorphisms` to recover the Book boundary criterion. In Δ[1] the Book projection at 1 lifts against all boundaries. At 0, a lift against the empty boundary over 1 would give an edge 1 → 0.

**Book mapping-space criterion proved.** [Book #115](https://github.com/higher-category-formalization/higher-topos-theory/pull/115) transfers Proposition 1.2.12.4 to the strict fibers of the Book projection. For a quasicategory, the projection at y is a trivial Kan fibration iff every Book right mapping space into y has a trivial Kan terminal map. The comparison uses `rightMappingSpaceIso` over the identity of the terminal object. The root tests cover both directions and both endpoints of Δ[1]. The ledger records Proposition 1.2.12.4 as reused.

**Enriched finality and the space of strong final vertices.** [Book #189](https://github.com/higher-category-formalization/higher-topos-theory/pull/189) defines finality by terminal enriched hom objects (HTT 1.2.12.1). The full subcategory on strongly final vertices is empty or contractible, including in the Book pullback presentation. The comparison in 1.2.12.5 is now available. The statement for the full subcategory on enriched final vertices in 1.2.12.9 still needs that specialization.

**Weak-contractibility characterization of H-finality and reduction of 1.2.12.5.** [Book #209](https://github.com/higher-category-formalization/higher-topos-theory/pull/209) proves unconditionally that H-finality (HTT 1.2.12.1) is equivalent to geometric weak contractibility of every coherent Hom into the vertex (`SimplicialMap.isHFinal_iff_weakEquivalence`), closing the previous saturation gap. For a quasicategory, it reduces HTT 2.2.4.1 to its first factor `f'` (`simplicialGeometricWeakEquivalences_rightMappingComparison_iff`) and proves both assertions of HTT 1.2.12.5 conditionally on 2.2.4.1 (`SimplicialMap.isHFinal_iff_isFinal_of_rightMappingComparison`, `SimplicialMap.isHFinal_of_isFinal_of_rightMappingComparison`). [Book #273](https://github.com/higher-category-formalization/higher-topos-theory/pull/273) discharges the comparison by the HHR route and records both propositions as `proved`. Every strongly final vertex is H-final, and for quasicategories H-finality implies strong finality.

**Initial objects, nerve finality, and failure of equivalence-invariance outside ∞-categories.** [Book #217](https://github.com/higher-category-formalization/higher-topos-theory/pull/217) defines enriched/H-initial objects and dual projection/mapping-space characterizations of strong initiality (HTT 1.2.12.6, `planned`), proves strong finality and initiality on nerves of arbitrary categories and H-finality on poset nerves, and proves both readings of HTT Remark 1.2.12.8 (`proved`: equivalence in the homotopy category on a non-quasicategory preorder subcomplex, and along the categorical equivalence `Λ[2,1] ⟶ Δ[2]`). [Book #273](https://github.com/higher-category-formalization/higher-topos-theory/pull/273) proves 1.2.12.7 for nerves of all small categories, identifying H-final and H-initial vertices with terminal and initial objects, respectively. Remark 1.2.12.6 still has partial coverage.

**Idempotents, retracts, and cofinality of `Idem → Idem⁺`.** [Book #210](https://github.com/higher-category-formalization/higher-topos-theory/pull/210) constructs `Idem⁺` and `Ret`, proves weak contractibility of `Idem` via its right-cone retraction (`isWeaklyContractible_idem`), and proves cofinality of `Idem → Idem⁺` (`isCofinal_idemToIdemPlus`), closing HTT 4.4.5.2, 4.4.5.3, 4.4.5.10, and 4.4.5.11 in the Book ledger.

**Ordinary-category Quillen's Theorem A (HTT Cor. 4.1.3.3).** [Book #216](https://github.com/higher-category-formalization/higher-topos-theory/pull/216) constructs the simplicial isomorphism `nerveStructuredArrowIso` identifying the nerve of the comma category `StructuredArrow d F` with `N(C) ×_{N(D)} N(D)_{d/}`, proves cofinality of `nerveMap F` from weak contractibility of every comma nerve (`isCofinal_nerveMap_iff`), and proves HTT Corollary 4.1.3.3 (`simplicialGeometricWeakEquivalences_nerveMap_of_isWeaklyContractible_nerve_structuredArrow`, `proved`), while generalizing the nerve-undercategory API of #210 to independent object/hom universes `{C : Type v} [Category.{u} C]`.

**Colimits in ∞-categories (HTT 1.2.13.4–1.2.13.8) and cofinal undercategories (HTT 4.1.1.7–4.1.1.8).** [Book #222](https://github.com/higher-category-formalization/higher-topos-theory/pull/222) defines `IsInfinityColimit`/`IsInfinityLimit` via strong initiality/finality in slices, proves uniqueness as an empty-or-contractible Kan complex, full-subcategory colimit preservation, and the overcategory/undercategory slice isomorphism `(C_{/q})_{p/} ≅ (C_{p₀/})_{/r}` (rows `1.2.13.4`–`1.2.13.8` remain `planned` pending the enriched-vs-strong comparison and remaining directions). [Book #223](https://github.com/higher-category-formalization/higher-topos-theory/pull/223) proves HTT Proposition 4.1.1.7 (`IsCofinal.hasSimplicialHomotopyInverse_simplicialUndercategoryFiberRestrict`, `proved`) and the forward implications `(1)⇒(2)` and `(1)⇒(3)` of Proposition 4.1.1.8 (`4.1.1.8` remains `planned`).

**The ∞-category of spaces `S = N(Kan)` (HTT 1.2.16.1, 1.2.16.2, 1.2.16.4).** [Book #233](https://github.com/higher-category-formalization/higher-topos-theory/pull/233) defines `InfinityCategoryOfSpaces` as the coherent nerve of the simplicial category of Kan complexes and proves the HTT 1.2.16.1, 1.2.16.2, and 1.2.16.4 items (`InfinityCategoryOfSpaces.lean`).

## Dependencies & Downstream

- **Depends on**: [00. Foundations & Models](00-foundations-and-models.md)
- **Used by**: [02. Fibrations & Straightening](02-fibrations-and-straightening.md), [03. Presentability & HTT](03-presentability-and-htt.md), [04. Higher Algebra](04-higher-algebra.md)
- **Open-problem intersection**: Universe polymorphism in `is-weakly-contractible` → [Universe Hierarchy & Strict Stability](../open-problems/universe-hierarchy-and-strict-stability.md).
- **Optional external Lean prior art**: [External Lean 4 (∞,1)-Category & HTT Prior Art](../references/lean-infty-prior-art.md) (`yun2liu3/lean4-simplicial` Quillen Theorem A, `unaoya/SerrePositivity` limits, Mathlib4 internal hom $X^K$).
