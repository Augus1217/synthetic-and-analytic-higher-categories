---
type: architecture
title: Multi-Repository Organization Topology & Palomar Units
description: Blueprint for creating fresh code repositories under a shared GitHub Organization while keeping synthetic-and-analytic-higher-categories as a pure OKF + integration hub.
status: active-design
tags:
  - org
  - submodules
  - palomar
  - lake
  - rzk
updated: "2026-12-30"
---

# Multi-Repository Organization Topology (Option A)

[Repositories](#organization-repositories-higher-category-formalization) · [Dependencies](#dependency-direction-foundational-formalizations--book-repos) · [Submodules](#mounted-submodules-status)

To scale toward **Higher Topos Theory (HTT)** and **Higher Algebra (HA)** with multiple human contributors and autonomous LLM agents, each major layer lives in its own fresh repository under the shared GitHub Organization, and `synthetic-and-analytic-higher-categories` mounts them under `external/`.

## Organization Repositories (`higher-category-formalization`)

GitHub Organization: `https://github.com/higher-category-formalization`

**[directed-type-theory](https://github.com/higher-category-formalization/directed-type-theory)**

- **Mount path** — `external/directed-type-theory`
- **Role and scope** — Phase III C1, proof extraction and model reconstruction, with the earlier split and coherent papers and the companion reading editions `tiny`, `algorithms`, `transfer`, `cat-universe`, `presentability` and `operads` (paper-level, audited separately). [Archived coverage](../blueprint/directed-type-theory/index.md) under [#1587](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1587)
- **Toolchain and dependencies** — Markdown / OKF, no build dependency
- **Palomar unit** — N/A (research)

**`synthetic-and-analytic-higher-categories`** *(this repo)*

- **Mount path** — *(root)*
- **Role and scope** — Pure OKF Bilingual Blueprint (HTT/HA/Bridge), Open Problems, drift checker, LLM workspace
- **Toolchain and dependencies** — Python 3 (stdlib only)
- **Palomar unit** — N/A (meta-repo)

**`rzk-shott`**

- **Mount path** — `external/rzk-shott` *(live, Public)*
- **Role and scope** — Consolidated sHoTT foundation: HoTT, Segal/Rezk, covariant closures, `triangulated/` (`♭`/`ᵒᵖ`, tiny interval, directed univalence `S-is-rezk-II`)
- **Toolchain and dependencies** — `rzk`
- **Palomar unit** — N/A (Rzk)

**`rzk-formalizations`**

- **Mount path** — `external/rzk-formalizations` *(live, Public)*
- **Role and scope** — Synthetic $(\infty,1)$-categories, limits, Kan extensions, Fubini, fibrations, Quillen A/B, descent & marked localization
- **Toolchain and dependencies** — `rzk` + `sHoTT`
- **Palomar unit** — N/A (Rzk)

**`lean-formalizations`**

- **Mount path** — `external/lean-formalizations` *(live, Public)*
- **Role and scope** — Analytic $(\infty,1)$-categories in Lean 4 / Mathlib: quasicategories, Complete Segal Spaces, model comparisons
- **Toolchain and dependencies** — Lean 4 (`v4.35.0`) + Mathlib
- **Palomar unit** — **Primary Analytic Palomar repo** (per-milestone `Challenge`/`Solution`)

**`rzk-lean-core`**

- **Mount path** — `external/rzk-lean-core` *(live, Public)*
- **Role and scope** — [Synthetic proof compilation](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1090) + universe-stratified `RzkCore` verifier (strictly Mathlib-free) + Path 2 `CCTTWithShapes` direct semantics & bisimplicial soundness bridge
- **Toolchain and dependencies** — Lean 4 (`v4.35.0`; `RzkCore` Mathlib-free)
- **Palomar unit** — **Independent Metatheory Palomar repo**

**`higher-topos-theory`** *(book repo)*

- **Mount path** — `external/higher-topos-theory` *(live, Public)*
- **Role and scope** — Full-book formalization of Lurie's *Higher Topos Theory* (IAS April 9, 2017 edition, Ch. 1–7 & App. A, 1,730-item ledger)
- **Toolchain and dependencies** — Lean 4 (`v4.36.0`) + Mathlib
- **Palomar unit** — Book-level formalization repo

**[higher-algebra](https://github.com/higher-category-formalization/higher-algebra)**

- **Mount path** — `external/higher-algebra` *(Public)*
- **Role and scope** — Lean statements, proofs and reusable definitions for *Higher Algebra*. [Track 04 is active in Lean](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29).
- **Toolchain and dependencies** — Lean 4 (`v4.36.0`) + [pinned HTT](https://github.com/higher-category-formalization/higher-algebra/blob/main/lakefile.toml)
- **Palomar unit** — Lane B

### Dependency Direction (`Foundational Formalizations → Book Repos`)

Book repositories can depend on the core formalization libraries. Keep the core libraries independent of the books. Once a new book repo has an initial commit on `main`, mount it under `external/<repo>` and add a Hub link in its `README.md`.

`higher-algebra` pins its own HTT revision in Lake. Updating the Hub’s `external/higher-topos-theory` checkout leaves that dependency unchanged.

## Why Fresh Independent Org Repositories Beat a Monorepo at HTT/HA Scale

1. **Build & CI isolation**: `rzk-lean-core`'s `RzkCore` compiles in seconds with zero Mathlib; `lean-formalizations` uses Mathlib caches independently; Rzk repos run `rzk typecheck` without touching Lean.
2. **Clean Palomar submissions**. Palomar snapshots a single public GitHub repo + commit SHA with `Challenge`/`Solution`, `comparator.json`, `formalization.yaml`, and zero custom axioms. Keeping the analytic libraries and books separate from metatheory (`rzk-lean-core`) allows each proved milestone to be registered independently.
3. **Independent book builds**. Each book maintains its own Lake package and CI. The Hub indexes the mounted revisions together.
4. **Contributor permissions**: Collaborators receive `Write` access to the exact repositories they work on (e.g., Rzk only, Analytic Lean only, Metatheory only, or all) with PR-gated `main` branches.

## Mounted Submodules Status

See [`.gitmodules`](../../.gitmodules) for the mount paths and public URLs. Run `git submodule status --cached` in the Hub to see the pinned revisions.
