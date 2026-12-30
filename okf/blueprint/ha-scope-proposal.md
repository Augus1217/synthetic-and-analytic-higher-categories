---
type: reference
title: Higher Algebra scope decisions
description: Approved exclusions, retained claims and conditions for resuming deferred work in the September 2017 edition.
status: active
tags: [higher-algebra, scope]
---

# Higher Algebra scope decisions

[Open questions](#a-open-questions-as-presented-in-higher-algebra-2017) · [Research proposals](#b-other-research-proposals) · [Exposition](#c-exclude-only-the-exposition-in-43-passages) · [Definitions](#d-keep-two-definitions-by-reference) · [Deferrals](#e-five-deferrals-in-63) · [Boundaries](#mathematical-boundaries) · [Reviews](#review-basis)

[Track 04 decision, 29 December 2026](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29#issuecomment-8175397325) on [Hub #5444](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5444). Sections A–C exclude 49 specific obligations. Section D retains two definitions by reference. Section E defers five developments individually.

Follow the current [HA scope register](https://github.com/higher-category-formalization/higher-algebra/blob/main/docs/scope-decisions.csv) and live Hub decisions. Before starting a substantial development for a listed passage, check the work Issue and the [Book scope policy](../automation/workflows/work.md#book-scope). Keep independent claims and existing assignments intact.

The exclusions concern four questions presented as open in the 2017 edition, two other research proposals and 43 passages of exposition. The two definitions stay in scope. The five deferred developments in §6.3 remain open. There are no external premises in this decision.

Under the [Book scope policy](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/automation/workflows/work.md#book-scope), each decision applies only to the specified aspect. Preserve printed statements, hypotheses, existing work, independent mathematical claims and adjacent proofs. No decision supplies an axiom, earns proof credit, changes a review or releases an assignment. Any use of an unproved claim remains conditional.

## A. Open questions as presented in Higher Algebra (2017)

Here **open** means that Lurie presented the question as unsettled when writing the September 2017 edition. It says nothing about the state of research today. Exclude the obligation to settle each question. Preserve its statement and any results the book establishes independently.

The [catalog](https://github.com/higher-category-formalization/higher-algebra/blob/addfa357887dd671a8d7971c021bef089d82b6fa/catalog/items.csv) labels 4.5.4.9 and 5.5.4.12 as *Remarks*. Only the final sentence of each belongs in this group. The other two entries are HA’s numbered *Conjectures*. Conjecture 6.3.0.13 makes part (1) of 6.3.0.7 precise.

**[4.5.4.9](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=608) · p. 608**

- **Excluded aspect** — Final sentence only. Deciding whether presentability and preservation of small colimits separately by tensor suffice for a presentation as in 4.1.7.10.
- **Keep in scope** — The asserted necessity, with its hypotheses checked separately, and the construction in 4.1.7.10.

**[5.5.4.12](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=985) · p. 985**

- **Excluded aspect** — Final sentence only. Finding a simple characterization of which factorizable cosheaves on the Ran space including the empty set come from locally constant unital disk algebras.
- **Keep in scope** — The topology, the non-Hausdorff observation, the claimed fully faithful embedding by operadic left Kan extension and Theorem 5.5.4.10.

**[6.3.0.7](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1131) · p. 1131**

- **Excluded aspect** — Proving all three parts of the general chain rule for higher derivatives. These ask for an algebra on derivatives of the identity, compatible bimodules for functors, and a relative tensor product formula for composition.
- **Keep in scope** — The first derivative theorem 6.2.1.22, the reduction in 6.3.0.9 and the separate results on coderivatives in §§6.3.1–2.

**[6.3.0.13](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1133) · p. 1133**

- **Excluded aspect** — Constructing a unital stable ∞-operad on the opposite of the stabilization whose operations are opposite to the derivatives of the identity. This makes part (1) of 6.3.0.7 precise.
- **Keep in scope** — Proposition 6.3.0.14 on the stabilization itself, using derivatives of Cartesian products. Keep the construction from 6.2.4.14.

## B. Other research proposals

**[2.0.0.8](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=169) · p. 169**

- **Excluded aspect** — Establishing the predicted Quillen equivalence between dendroidal sets and ∞-preoperads, or finding shorter dendroidal proofs of 3.1.2.3 and 3.4.4.3.
- **Keep in scope** — The model structure in 2.1.4.6 and both HA theorems. Treat the separate tensor product claim in 2.2.5.8 independently.

**[After 5.3.3.31](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=920) · p. 920**

- **Excluded aspect** — In the unnumbered paragraph after the warning, deciding whether one multiplication map M(η) being an equivalence suffices in general, in place of all M(γ).
- **Keep in scope** — Warning (a)–(c), Proposition 5.3.3.30, the connected space of binary operations argument for Eₖ with k > 1, and 5.3.3.32–34, including the order of multiplication.

## C. Exclude only the exposition in 43 passages

All independent mathematical claims remain in scope.

### Naming and notation (14)

**[1.1.2.6](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=24) · p. 24**

- **Excluded aspect** — Subscripts indicating the ambient category.
- **Keep in scope** — Suspension and loop functors.

**[1.2.1.13](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=40) · p. 40**

- **Excluded aspect** — Historical notation and the preference for π over H.
- **Keep in scope** — Homological indexing, shifts and the truncation formula.

**[2.1.1.11](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=175) · p. 175**

- **Excluded aspect** — The rationale for shortening the name of a colored ∞-operad.
- **Keep in scope** — The colored definition and the essentially surjective choice of one color.

**[2.1.1.12](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=175) · p. 175**

- **Excluded aspect** — Suppressing the projection and naming the underlying ∞-category.
- **Keep in scope** — The projection and the fiber over the pointed singleton.

**[2.1.2.15](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=182) · p. 182**

- **Excluded aspect** — Calling the category over the colors itself monoidal over the operad.
- **Keep in scope** — The pullback and the structure in 2.1.2.13.

**[2.3.1.2](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=244) · p. 244**

- **Excluded aspect** — The history of competing uses of “unital”.
- **Keep in scope** — The distinction between unary identities and the nullary condition in 2.3.1.1.

**[4.1.1.11](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=457) · p. 457**

- **Excluded aspect** — Using the same name for the monoidal structure and its underlying fiber.
- **Keep in scope** — The map to the associative operad and its fiber.

**[4.1.3.7](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=466) · p. 466**

- **Excluded aspect** — The corresponding shorthand for an A∞-monoidal ∞-category.
- **Keep in scope** — The planar structure and its fiber at [1].

**[5.4.0.1](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=922) · p. 922**

- **Excluded aspect** — A separate proof obligation for the word “manifold”.
- **Keep in scope** — Paracompactness, the Hausdorff condition and fixed topological dimension throughout the relevant arguments.

**[5.5.0.1](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=964) · p. 964**

- **Excluded aspect** — Restating the manifold convention.
- **Keep in scope** — All those hypotheses in §5.5.

**[6.3.0.3](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1130) · p. 1130**

- **Excluded aspect** — Abbreviating a symmetric sequence by one indexed symbol.
- **Keep in scope** — The functors and symmetric group actions.

**[7.1.0.2](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1198) · p. 1198**

- **Excluded aspect** — The survey of names for ring spectra.
- **Keep in scope** — The distinction between coherent structures and algebra objects in the homotopy category.

**[7.1.3.12](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1217) · p. 1217**

- **Excluded aspect** — Calling the source alone a connective cover.
- **Keep in scope** — The map and universal property in 7.1.3.11.

**[7.3.0.1](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1280) · p. 1280**

- **Excluded aspect** — The name “topological André–Quillen homology” and its bibliography.
- **Keep in scope** — The cotangent complex and its homotopy groups.

### Attribution and reading references (18)

**[0.0.0.2](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=11) · p. 11**

- **Excluded aspect** — Attribution and historical names for ∞-categories.
- **Keep in scope** — The nerve of an ordinary category is an ∞-category.

**[0.0.0.3](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=11) · p. 11**

- **Excluded aspect** — Alternative introductions and recommended prerequisites.
- **Keep in scope** — Any mathematical inputs used later.

**[1.1.0.1](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=17) · p. 17**

- **Excluded aspect** — Earlier accounts using stable model categories and Segal categories.
- **Keep in scope** — The results on stable ∞-categories.

**[1.2.2.1](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=47) · p. 47**

- **Excluded aspect** — Reading suggestions on spectral sequences.
- **Keep in scope** — The construction and any precise comparison with filtered complexes.

**[1.3.0.1](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=78) · p. 78**

- **Excluded aspect** — Attribution to Verdier and introductory reading.
- **Keep in scope** — The derived category constructions.

**[1.3.5.2](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=121) · p. 121**

- **Excluded aspect** — Attribution of Grothendieck abelian categories.
- **Keep in scope** — The definition in 1.3.5.1.

**[1.4.3.2](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=150) · p. 150**

- **Excluded aspect** — The bibliography of alternative models of spectra.
- **Keep in scope** — The identification of the homotopy category of spectra with the classical stable homotopy category.

**[2.2.0.1](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=193) · p. 193**

- **Excluded aspect** — The Boardman–Vogt attribution and reading list.
- **Keep in scope** — The tensor product, its universal property and any precise comparison. Preserve the following discussion of Day convolution.

**[4.6.4.1](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=644) · p. 644**

- **Excluded aspect** — The pointer to the differential graded algebra literature.
- **Keep in scope** — Smoothness, properness and their criteria.

**[4.7.3.6](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=685) · p. 685**

- **Excluded aspect** — Reconstructing the cited classical proof of Barr–Beck as an extra task.
- **Keep in scope** — The ∞-categorical theorem 4.7.3.5.

**[5.5.6.1](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=999) · p. 999**

- **Excluded aspect** — Configuration space references and the attribution of a special case to Salvatore.
- **Keep in scope** — Nonabelian Poincaré duality in 5.5.6.6 with its hypotheses.

**[6.1.0.5](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1014) · p. 1014**

- **Excluded aspect** — Attribution to Goodwillie and commentary on adapting his papers.
- **Keep in scope** — The statements and proofs in §§6.1.1–4.

**[6.2.1.25](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1081) · p. 1081**

- **Excluded aspect** — Reconstructing the cited classical proof of the Klein–Rognes result.
- **Keep in scope** — Corollary 6.2.1.24.

**[6.3.0.8](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1132) · p. 1132**

- **Excluded aspect** — Reproducing the separate Arone–Ching argument for spectra and pointed spaces from the citation alone.
- **Keep in scope** — Any independently stated special case, including the calculation in 6.3.3.3.

**[7.0.0.2](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1197) · p. 1197**

- **Excluded aspect** — The survey of model category approaches to structured ring spectra.
- **Keep in scope** — The constructions of Chapter 7.

**[7.3.5.2](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1321) · p. 1321**

- **Excluded aspect** — Reproducing the cited alternative version of the theorem.
- **Keep in scope** — The fiber sequence in 7.3.5.1 and the functoriality assertion in 7.3.5.5.

**[7.4.0.1](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1335) · p. 1335**

- **Excluded aspect** — The classical deformation theory reading list.
- **Keep in scope** — The square-zero extension results.

**[A.4.1](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1418) · p. 1418**

- **Excluded aspect** — The reference to a related treatment for CW complexes.
- **Keep in scope** — The hypotheses and claims about locally constant sheaves that follow.

### Analogies, previews and reading advice (11)

**[1.1.1.10](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=20) · p. 20**

- **Excluded aspect** — The analogy with images and coimages in abelian categories.
- **Keep in scope** — The fiber and cofiber condition in Definition 1.1.1.9.

**[1.1.2.12](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=26) · p. 26**

- **Excluded aspect** — Why the terminology of distinguished triangles is introduced early.
- **Keep in scope** — Definition 1.1.2.11 under its stated hypotheses, including before stability is assumed.

**[1.4.4.10](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=159) · p. 159**

- **Excluded aspect** — The analogy with Giraud and Gabriel–Popescu and a separate reconstruction of those results from this remark.
- **Keep in scope** — The localization characterization in 1.4.4.9 and the independently stated HTT theorem.

**[2.1.1.17](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=176) · p. 176**

- **Excluded aspect** — Developing a second complete axiom system for coherent composition from the intuitive description.
- **Keep in scope** — Definition 2.1.1.10, multimorphism spaces and the composition data they actually provide.

**[2.3.3.5](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=259) · p. 259**

- **Excluded aspect** — Advice about skipping technical material.
- **Keep in scope** — All subsequent results in the section.

**[3.3.1.14](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=379) · p. 379**

- **Excluded aspect** — Repeating proofs at the forward reference to little cubes.
- **Keep in scope** — Theorem 5.1.1.1, Proposition 4.1.1.20 and the stated specializations.

**[6.2.2.21](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1089) · p. 1089**

- **Excluded aspect** — The forecast of typical applications to stable fibers.
- **Keep in scope** — The actual hypotheses of 6.2.2.20, without adding stability.

**[6.2.2.22](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1089) · p. 1089**

- **Excluded aspect** — The informal comparison with 1.4.2.22.
- **Keep in scope** — Both results and any concrete specialization between them.

**[7.3.5.7](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1324) · p. 1324**

- **Excluded aspect** — Developing noncommutative schemes for the final geometric analogy.
- **Keep in scope** — The fiber sequence and the identification of the augmentation ideal of the Koszul dual, including the shift.

**[A.6.1](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1428) · p. 1428**

- **Excluded aspect** — Deriving a separate comparison theorem with the classical exit-path 2-category from the analogy alone.
- **Keep in scope** — The exit-path ∞-category and the theorems about it.

**[B.0.22](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1468) · p. 1468**

- **Excluded aspect** — Reading advice and the unspecified stronger or weaker alternatives to B.0.20.
- **Keep in scope** — Theorem B.0.20, its proof, and the flat inner fibration results of §B.3.

## D. Keep two definitions by reference

Both entries retain their printed label *Remark*. Each gives a useful name to an existing construction or condition. In the formalization, reuse the underlying definition through an alias. Neither name creates a new theorem obligation.

**[2.1.4.7](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=190) · p. 190**

- **Definition to retain** — The ∞-operadic model structure on the category of ∞-preoperads is the structure of [Proposition 2.1.4.6](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=189).
- **Scope** — Name that construction once. All existence and characterization claims stay with 2.1.4.6.

**[4.7.4.15](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=698) · p. 698**

- **Definition to retain** — For a commutative square of ordinary categories, the left or right Beck–Chevalley condition means left or right adjointability, respectively, in the sense of [Definition 4.7.4.13](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=697).
- **Scope** — Specify which direction is meant. The corresponding adjoints must exist and the specified comparison must be a natural isomorphism. Keep the transposition result in 4.7.4.14 separate.

## E. Five deferrals in §6.3

The book sketches these constructions or postpones their justification. A deferral keeps the claim open. The first four are related, and the final one concerns the proposed route from coderivatives to derivatives.

**[6.3.0.6](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1131) · p. 1131**

- **Deferred aspect** — A complete construction and coherence proof for composition of symmetric sequences from the preceding informal formula.
- **What remains and when to revisit** — Keep the symmetric sequences and all concretely used operations. Resume when a consumer specifies the required composition and coherence.

**[6.3.0.10](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1132) · p. 1132**

- **Deferred aspect** — The full equivalence of coalgebras with invertible unary counit and unital stable ∞-operads on a fixed stable ∞-category.
- **What remains and when to revisit** — Keep the particular constructions. Resume when a formulation specifies the morphisms on both sides.

**[6.3.1.2](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1136) · p. 1136**

- **Deferred aspect** — The heuristic correspondence between compatible left and right coactions and stable correspondences satisfying the stated unit condition.
- **What remains and when to revisit** — Keep Proposition 6.3.1.3. Resume when the equivalence in 6.3.0.10 and the two-sided version are specified.

**[6.3.2.14](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1156) · p. 1156**

- **Deferred aspect** — Building the proposed (∞,2)-category of symmetric sequences and translating thinness into invertibility of its comparison 2-morphism.
- **What remains and when to revisit** — Keep Definition 6.3.2.12 and Theorems 6.3.2.1–2. Resume when a model of composition and the preceding correspondences are available.

**[6.3.0.17](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1135) · p. 1135**

- **Deferred aspect** — The asserted Koszul duality between derivatives and coderivatives of the identity and the suggested deduction of the conjectures.
- **What remains and when to revisit** — Keep HA’s independent Koszul duality results. Revisit the duality claim if a concrete application specifies the comparison. The conjectures remain excluded under this decision.

## Mathematical boundaries

- **Ordinary derivatives and coderivatives.** In HA, a coderivative uses the derivative of a functor applied to a Cartesian product, as in [6.3.0.15–16](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1134). The coderivative results in [6.3.0.14](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1133), [6.3.1.3](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1137) and [6.3.2.1](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1150) all remain in scope. The catalog flags a possible dependency from 6.3.0.14 to 6.3.0.13. The text constructs 6.3.0.14 using 6.2.4.14. No proof of 6.3.0.13 is needed for that step.
- **Items printed as Question.** Keep all seven numbered questions as guides to their actual answers. [4.1.0.3–4](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=452) lead to the group-like and path-connected qualifications in 4.1.0.5. [4.1.0.6](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=453) and [4.1.0.8](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=454) lead to lifting and rectification results with specific hypotheses. [6.1.0.1](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1012) motivates excisive approximation. [6.2.4.1](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1107) leads to the construction in 6.2.4.2 under stronger hypotheses. [6.3.0.1](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1130) should carry no additional requirement to settle the two conjectures.
- **Explicit assertions.** Keep [2.2.4.7](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=212) on extending the monoidal structure and [7.3.5.5](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1323) on functoriality. An unused result or a proof left to the reader can still be a mathematical claim.

## Review basis

The submitted source review checked the [book](https://www.math.ias.edu/~lurie/papers/HA.pdf) against the [catalog provenance](https://github.com/higher-category-formalization/higher-algebra/blob/addfa357887dd671a8d7971c021bef089d82b6fa/catalog/provenance.json) at [HA addfa357](https://github.com/higher-category-formalization/higher-algebra/commit/addfa357887dd671a8d7971c021bef089d82b6fa). The PDF, catalog and [citation table](https://github.com/higher-category-formalization/higher-algebra/blob/addfa357887dd671a8d7971c021bef089d82b6fa/catalog/edges.csv) match the recorded digests. The [scope register](https://github.com/higher-category-formalization/higher-algebra/blob/addfa357887dd671a8d7971c021bef089d82b6fa/docs/scope-decisions.csv) had no decisions at that revision.

The review screened the 2,866 catalog entries using the [provisional classifications](https://github.com/higher-category-formalization/higher-algebra/blob/addfa357887dd671a8d7971c021bef089d82b6fa/docs/triage.md), source wording and citation data, then read the candidate passages. The links open PDF pages. The paragraph on p. 920 has no number of its own. The counts refer to individual scope decisions. They confer no completion credit. This is a source review. It does not assess current research status or Lean proof status.

Only maintainer-approved exceptions should enter the register, each with a reference, the exact clause and a decision link.
