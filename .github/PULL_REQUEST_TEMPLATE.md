## Work Unit Metadata (For Adversarial Reviewer & Staging and Integration)

- **Hub Issue**: `higher-category-formalization/synthetic-and-analytic-higher-categories#<issue-number>`
- **Lane**: `lane:rzk` | `lane:lean` | `lane:core` | `lane:blueprint`
- **Blueprint Topic**: `okf/blueprint/<file>.md`
- **Target** — Give the edition and exact locator or versioned rule, and the pinned counterpart `path::decl`.

- **One outcome and rollback boundary** —
<!-- For partial work link the Issue with the consumer, follow-up owner and trigger. For a split explain the independent boundary and link its parents. -->
- **Provides** — stable source IDs and public declarations
- **Requires** — provider Issues, exact PR heads or mounted revisions
- **Replaces / overlaps** — previous heads, competing work and resolution
- **Verification** — tested SHA, targets, result and log or shared build comment link. For HTT distinguish generated or committed root, build and audit
- **Issue group** — candidate or deferred reason

## Declarations Added / Updated

```yaml
# Copy-ready for OKF Blueprint rzk_refs / lean_refs
- external/<repo>/<path>::<declaration_name>
```

## Model & Hypotheses Diff vs Source

- **Model** — Synthetic sHoTT, Quasicategory, Complete Segal Space, CCTTWithShapes or N/A.
- **Local claim** — State the precise hypothesis and conclusion and the verification stage reached.
- **Source applicability proposed for review** — Source-faithful, Conditional, Unverified or N/A.
- **Comparison** — Construct inputs from the source alone. Compare modes, universes, coherent choices and conclusions in each direction.
- **Open premises** — Name trusted parameters or missing comparisons. Link Issues and affected consumers.
- **Non-Trivial Witness / Sanity Check** — Give a brief example satisfying the hypotheses.

## Mechanical Verification Gates

- [ ] `rzk typecheck` passed (Lane A)
- [ ] `lake build` passed with 0 errors and 0 warnings (Lanes B/C)
- [ ] Zero `sorry`, zero custom `axiom`, `#print axioms` verified (Lanes B/C)
- [ ] `RzkCore` remains strictly Mathlib-free (Lane C)
- [ ] `python scripts/check_okf.py` passed (Blueprint and Integration)

## External Prior-Art & License Disclosure

- **External prior art consulted/adapted** — Give the repository URL, commit SHA and license audit result, or write “None”.
- **AI assistance disclosure** — Name the tool and model used for Palomar `formalization.yaml` provenance.
