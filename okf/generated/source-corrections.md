---
type: generated-index
title: Source correction inventory
description: Refuted source items, passage reports and existing repair evidence at fixed revisions; candidates for classification under Hub #4978.
tags:
  - generated
  - source-corrections
---

# Source correction inventory

[Revisions](#revisions-checked) · [Sources](#sources) · [History](#changed-counts-in-the-htt-ledger) · [Refutations](#htt-rows-refuted-at-the-pin) · [Repairs](#recorded-repair-evidence) · [Other reports](#reported-items-outside-the-refuted-rows) · [Unmatched](#unmatched-records) · [Limits](#limits)

Do **not** edit this page or [`source-corrections.json`](source-corrections.json) by hand. Regenerate both with a clone of the organization `.github` repository:

```sh
python3 scripts/source_corrections.py --profile ../.github --fetch
```

Work unit [#4981](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4981), part of [#4978](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4978). The script reads committed files at the revisions below and no live Issue state. Repair evidence that no passage report names comes from the pinned records in [`scripts/source_corrections_evidence.json`](../../scripts/source_corrections_evidence.json). **Every link is a textual candidate.** A ledger note, a matching name or an unchanged file classifies nothing and grants no credit. The JSON file holds the full records, including declaration files, note links and candidate consumers.

## Revisions checked

- Book at the Hub pin · [`3758c342`](https://github.com/higher-category-formalization/higher-topos-theory/tree/3758c342b7a57b0163fe249608eb233c480373a1) · 2026-12-28T10:18:58+09:00
- Book main · [`3758c342`](https://github.com/higher-category-formalization/higher-topos-theory/tree/3758c342b7a57b0163fe249608eb233c480373a1) · 2026-12-28T10:18:58+09:00
- Shared library at the Hub pin · [`fce34f26`](https://github.com/higher-category-formalization/lean-formalizations/tree/fce34f26192e5876d556bd85dc94126464013ab6) · 2026-12-28T10:45:35+09:00
- Organization `.github` (passage reports, `corrections.js`) · [`86504019`](https://github.com/higher-category-formalization/.github/tree/86504019cbb896f4d8b58cda075f644ea1c0445e) · 2026-12-28T01:42:15Z
- Book baseline of `.github` `docs/ledger.js` · [`bc5b14c3`](https://github.com/higher-category-formalization/higher-topos-theory/tree/bc5b14c375e2f96467bddb248483541777a63b6f) · 2026-12-24T13:53:33+09:00
- Book coordinates of `.github` `scripts/source_reports.py` · [`bc43403c`](https://github.com/higher-category-formalization/higher-topos-theory/tree/bc43403cd19af649d796949ebb1c4121d042bc77) · 2026-12-26T04:54:07+09:00
- Book revision audited by `.github` `docs/corrections.js` · [`49aa1561`](https://github.com/higher-category-formalization/higher-topos-theory/tree/49aa15618acb953ee3f1f2df92f300e5260f7d8f) · 2026-12-26T11:11:18+09:00
- Shared coordinates of `.github` `scripts/source_reports.py` · [`b3ce2f5e`](https://github.com/higher-category-formalization/lean-formalizations/tree/b3ce2f5e177cf91870e5e2e3dcb36b79bd2d4a51) · —

## Sources

- [Lurie, Higher Topos Theory](https://github.com/higher-category-formalization/.github/blob/86504019cbb896f4d8b58cda075f644ea1c0445e/profile/finding/htt.md) · [1,730 ledger rows](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv) · 63 refuted · 158 passage reports
- [Cisinski, Higher Categories and Homotopical Algebra](https://github.com/higher-category-formalization/.github/blob/86504019cbb896f4d8b58cda075f644ea1c0445e/profile/finding/cisinski.md) · [848 ledger rows](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv) · 0 refuted · 29 passage reports
- [Riehl and Verity, Elements of ∞-Category Theory](https://github.com/higher-category-formalization/.github/blob/86504019cbb896f4d8b58cda075f644ea1c0445e/profile/finding/riehl-verity.md) · [1,097 ledger rows](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/rv.csv) · 0 refuted · 23 passage reports
- [Papers and other books (includes Higher Algebra passages)](https://github.com/higher-category-formalization/.github/blob/86504019cbb896f4d8b58cda075f644ea1c0445e/profile/finding/papers.md) · no ledger · 7 passage reports
- [Cisinski, Cnossen and Walde, Synthetic Category Theory](https://github.com/higher-category-formalization/.github/blob/86504019cbb896f4d8b58cda075f644ea1c0445e/profile/finding/synthetic-category-theory.md) · no ledger · 1 passage report

218 passage reports in total, 57 with a recorded check. Reports on sources without a ledger are listed in the JSON file and matched to nothing.

### Exclusions

- `profile/finding/lean-htt.md`: Implementation findings about the Lean Book, not about a printed source.
- `profile/finding/lean-shared.md`: Implementation findings about the shared Lean library.
- `profile/finding/lean-rzk-bridge.md`: Implementation findings about the Lean and Rzk bridge.
- `profile/finding/rzk-mrsk.md`: Implementation findings about Rzk libraries. Lane A is paused (#30).
- `external/higher-algebra`: The catalog records statement reviews and verified proofs. Higher Algebra passage reports are listed under papers in this snapshot.
- `external/rzk-formalizations, external/rzk-shott`: Paused Rzk libraries (#30) carry no source ledger.
- `external/directed-type-theory, external/rzk-lean-core`: No printed-source ledger with item verdicts.

## Changed counts in the HTT ledger

**Book baseline of `.github` `docs/ledger.js`** · `bc5b14c3`

- 1153 proved · 59 reused · 47 refuted · 471 planned
- Newly refuted · —
- No longer refuted · —

**Book coordinates of `.github` `scripts/source_reports.py`** · `bc43403c`

- 1410 proved · 60 reused · 51 refuted · 209 planned
- Newly refuted · A.2.9.23, A.3.2.20, A.3.5.8, A.3.6.7
- No longer refuted · —

**Book revision audited by `.github` `docs/corrections.js`** · `49aa1561`

- 1461 proved · 60 reused · 55 refuted · 154 planned
- Newly refuted · 5.4.7.10, 5.4.7.11, 7.2.4.15, A.3.5.10
- No longer refuted · —

**Book at the Hub pin** · `3758c342`

- 1524 proved · 60 reused · 63 refuted · 83 planned
- Newly refuted · 4.1.1.6, 5.3.6.10, 5.4.7.12, 5.4.7.14, 6.3.3.8, 6.3.4.10, A.3.1.9, A.3.2.21
- No longer refuted · —

**Book main** · `3758c342`

- 1524 proved · 60 reused · 63 refuted · 83 planned
- Newly refuted · —
- No longer refuted · —

At the pin 63 rows are refuted and at Book main 63. 61 have a passage report, 2 have recorded repair evidence, 56 record declarations and 18 changed status, declarations or notes since the correction survey. Of the survey's proposed repair anchors for these rows, 37 cite an unchanged file, 0 a changed file and 0 an absent file. 26 rows have no anchor.

## HTT rows refuted at the pin

Each item gives the earliest checked revision listing it as refuted. Declaration counts show the total recorded and the number found in exactly one Lean file. The survey checks the file cited by `corrections.js`. Consumer counts include other ledger rows citing the item or sharing a declaration and Lean files naming a located declaration.

<details>
<summary>HTT · Chapter 1 · 2 refuted</summary>

**[Example 1.1.5.9](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L36)** · p. 23 · Refuted by the baseline

- Reports · [Hub #781](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/781)
- Links in notes · —
- Declarations · 19 (16 uniquely located) · Survey · unchanged
- Consumers · 0 ledger rows · 5 Lean files

**[Remark 1.2.5.4](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L66)** · p. 36 · Refuted by the baseline

- Reports · [Hub #3443](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3443)
- Links in notes · [Hub #4109](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4109)
- Declarations · 0 (0 uniquely located) · Survey · unchanged
- Consumers · 0 ledger rows · 0 Lean files

</details>

<details>
<summary>HTT · Chapter 2 · 2 refuted</summary>

**[Proposition 2.1.2.11](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L135)** · p. 65 · Refuted by the baseline

- Reports · [Hub #355](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/355)
- Links in notes · [Hub #722](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/722)
- Declarations · 4 (4 uniquely located) · Survey · unchanged
- Consumers · 0 ledger rows · 3 Lean files

**[Proposition 2.4.7.10](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L286)** · p. 142 · Refuted by the baseline

- Reports · [Hub #1869](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1869)
- Links in notes · —
- Declarations · 13 (13 uniquely located) · Survey · unchanged
- Consumers · 2 ledger rows · 103 Lean files

</details>

<details>
<summary>HTT · Chapter 3 · 3 refuted</summary>

**[Proposition 3.1.3.5](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L314)** · p. 156 · Refuted by the baseline

- Reports · [Hub #2209](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2209), [Hub #2224](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2224)
- Links in notes · —
- Declarations · 8 (8 uniquely located) · Survey · unchanged
- Consumers · 2 ledger rows · 18 Lean files

**[Remark 3.2.5.3](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L371)** · p. 196 · Refuted by the baseline

- Reports · [Hub #3384](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3384)
- Links in notes · —
- Declarations · 24 (24 uniquely located) · Survey · unchanged
- Consumers · 0 ledger rows · 6 Lean files

**[Remark 3.2.5.10](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L378)** · p. 197 · Refuted by the baseline

- Reports · [Hub #3639](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3639)
- Links in notes · —
- Declarations · 19 (19 uniquely located) · Survey · —
- Consumers · 2 ledger rows · 5 Lean files

</details>

<details>
<summary>HTT · Chapter 4 · 4 refuted</summary>

**[Remark 4.1.1.6](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L422)** · p. 225 · Refuted at the pin

- Reports · [Hub #4115](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4115)
- Links in notes · —
- Declarations · 32 (32 uniquely located) · Survey · —
- Consumers · 1 ledger row · 7 Lean files

**[Corollary 4.1.2.3](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L432)** · p. 229 · Refuted by the baseline

- Reports · [Hub #2567](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2567)
- Links in notes · —
- Declarations · 15 (14 uniquely located) · Survey · unchanged
- Consumers · 1 ledger row · 10 Lean files

**[Proposition 4.2.4.4](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L486)** · p. 258 · Refuted by the baseline

- Reports · [Hub #3400](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3400)
- Links in notes · —
- Declarations · 6 (6 uniquely located) · Survey · —
- Consumers · 8 ledger rows · 11 Lean files

**[Remark 4.3.1.2](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L492)** · p. 261 · Refuted by the baseline

- Reports · [Hub #3120](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3120)
- Links in notes · —
- Declarations · 18 (18 uniquely located) · Survey · unchanged
- Consumers · 1 ledger row · 21 Lean files

</details>

<details>
<summary>HTT · Chapter 5 · 16 refuted</summary>

**[Lemma 5.3.2.6](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L724)** · p. 392 · Refuted by the baseline

- Reports · [Hub #1956](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1956)
- Links in notes · —
- Declarations · 17 (17 uniquely located) · Survey · unchanged
- Consumers · 0 ledger rows · 2 Lean files

**[Corollary 5.3.6.10](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L776)** · p. 416 · Refuted at the pin

- Reports · [Hub #4161](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4161)
- Links in notes · [Hub #4008](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4008)
- Declarations · 29 (28 uniquely located) · Survey · —
- Consumers · 0 ledger rows · 9 Lean files

**[Corollary 5.4.1.5](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L782)** · p. 421 · Refuted by the baseline

- Reports · [Hub #3405](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3405)
- Links in notes · [Hub #4779](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4779)
- Declarations · 18 (18 uniquely located) · Survey · —
- Consumers · 1 ledger row · 2 Lean files

**[Example 5.4.1.8](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L785)** · p. 423 · Refuted by the baseline

- Reports · [Hub #3398](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3398)
- Links in notes · —
- Declarations · 3 (3 uniquely located) · Survey · unchanged
- Consumers · 0 ledger rows · 18 Lean files

**[Lemma 5.4.5.11](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L823)** · p. 440 · Refuted by the baseline

- Reports · [Hub #2873](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2873)
- Links in notes · —
- Declarations · 2 (2 uniquely located) · Survey · unchanged
- Consumers · 2 ledger rows · 3 Lean files

**[Proposition 5.4.7.10](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L845)** · p. 452 · Refuted at the survey

- Reports · [Hub #3700](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3700)
- Links in notes · —
- Declarations · 13 (11 uniquely located) · Survey · unchanged
- Consumers · 2 ledger rows · 9 Lean files

**[Proposition 5.4.7.11](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L846)** · p. 452 · Refuted at the survey

- Reports · [Hub #4252](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4252)
- Links in notes · [Hub #3700](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3700)
- Declarations · 11 (11 uniquely located) · Survey · unchanged
- Consumers · 5 ledger rows · 13 Lean files

**[Remark 5.4.7.12](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L847)** · p. 453 · Refuted at the pin

- Reports · —
- Links in notes · [Hub #3700](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3700), [Hub #3934](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3934), [Hub #4252](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4252), [Hub #4630](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4630)
- Declarations · 32 (31 uniquely located) · Survey · —
- Consumers · 0 ledger rows · 10 Lean files

**[Remark 5.4.7.14](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L849)** · p. 453 · Refuted at the pin

- Reports · —
- Links in notes · [Hub #3700](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3700), [Hub #4644](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4644)
- Declarations · 22 (18 uniquely located) · Survey · —
- Consumers · 1 ledger row · 2 Lean files

**[Lemma 5.5.2.1](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L864)** · p. 462 · Refuted by the baseline

- Reports · [Hub #3181](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3181)
- Links in notes · —
- Declarations · 5 (5 uniquely located) · Survey · unchanged
- Consumers · 1 ledger row · 11 Lean files

**[Lemma 5.5.4.3](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L894)** · p. 474 · Refuted by the baseline

- Reports · [Hub #3104](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3104)
- Links in notes · —
- Declarations · 0 (0 uniquely located) · Survey · unchanged
- Consumers · 0 ledger rows · 0 Lean files

**[Lemma 5.5.4.4](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L895)** · p. 475 · Refuted by the baseline

- Reports · [Hub #3104](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3104)
- Links in notes · —
- Declarations · 3 (3 uniquely located) · Survey · unchanged
- Consumers · 0 ledger rows · 1 Lean file

**[Lemma 5.5.5.10](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L921)** · p. 489 · Refuted by the baseline

- Reports · [Hub #3232](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3232)
- Links in notes · —
- Declarations · 0 (0 uniquely located) · Survey · —
- Consumers · 1 ledger row · 0 Lean files

**[Remark 5.5.6.27](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L952)** · p. 500 · Refuted by the baseline

- Reports · [Hub #3225](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3225)
- Links in notes · [Hub #4741](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4741)
- Declarations · 29 (28 uniquely located) · Survey · —
- Consumers · 1 ledger row · 2 Lean files

**[Corollary 5.5.7.3](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L956)** · p. 501 · Refuted by the baseline

- Reports · [Hub #3298](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3298)
- Links in notes · —
- Declarations · 0 (0 uniquely located) · Survey · —
- Consumers · 0 ledger rows · 0 Lean files

**[Corollary 5.5.7.4](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L957)** · p. 502 · Refuted by the baseline

- Reports · [Hub #3300](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3300)
- Links in notes · [Hub #4773](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4773)
- Declarations · 17 (16 uniquely located) · Survey · —
- Consumers · 0 ledger rows · 2 Lean files

</details>

<details>
<summary>HTT · Chapter 6 · 5 refuted</summary>

**[Proposition 6.3.3.8](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1147)** · p. 609 · Refuted at the pin

- Reports · [Hub #3638](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3638), [Hub #4255](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4255)
- Links in notes · [Book #2155](https://github.com/higher-category-formalization/higher-topos-theory/pull/2155)
- Declarations · 6 (6 uniquely located) · Survey · —
- Consumers · 1 ledger row · 4 Lean files

**[Remark 6.3.4.10](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1157)** · p. 615 · Refuted at the pin

- Reports · [Hub #3636](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3636)
- Links in notes · [Hub #4657](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4657)
- Declarations · 34 (32 uniquely located) · Survey · —
- Consumers · 0 ledger rows · 2 Lean files

**[Corollary 6.3.5.6](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1163)** · p. 618 · Refuted by the baseline

- Reports · [Hub #3571](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3571)
- Links in notes · —
- Declarations · 2 (2 uniquely located) · Survey · unchanged
- Consumers · 1 ledger row · 4 Lean files

**[Remark 6.5.1.8](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1245)** · p. 661 · Refuted by the baseline

- Reports · [Hub #3753](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3753)
- Links in notes · —
- Declarations · 7 (7 uniquely located) · Survey · unchanged
- Consumers · 0 ledger rows · 4 Lean files

**[Remark 6.5.1.15](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1252)** · p. 662 · Refuted by the baseline

- Reports · [Hub #3645](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3645), [Hub #3647](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3647)
- Links in notes · —
- Declarations · 1 (1 uniquely located) · Survey · unchanged
- Consumers · 0 ledger rows · 1 Lean file

</details>

<details>
<summary>HTT · Chapter 7 · 10 refuted</summary>

**[Lemma 7.1.4.1](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1327)** · p. 698 · Refuted by the baseline

- Reports · [Hub #3103](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3103)
- Links in notes · —
- Declarations · 10 (8 uniquely located) · Survey · unchanged
- Consumers · 0 ledger rows · 8 Lean files

**[Lemma 7.1.5.2](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1333)** · p. 704 · Refuted by the baseline

- Reports · [Hub #3281](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3281), [Hub #3548](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3548)
- Links in notes · —
- Declarations · 5 (5 uniquely located) · Survey · —
- Consumers · 2 ledger rows · 6 Lean files

**[Lemma 7.1.5.7](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1338)** · p. 709 · Refuted by the baseline

- Reports · [Hub #3548](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3548), [Hub #3583](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3583)
- Links in notes · —
- Declarations · 4 (4 uniquely located) · Survey · —
- Consumers · 1 ledger row · 2 Lean files

**[Remark 7.1.6.2](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1343)** · p. 714 · Refuted by the baseline

- Reports · [Hub #3829](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3829)
- Links in notes · —
- Declarations · 7 (7 uniquely located) · Survey · unchanged
- Consumers · 0 ledger rows · 5 Lean files

**[Remark 7.2.1.16](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1373)** · p. 723 · Refuted by the baseline

- Reports · [Hub #3851](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3851)
- Links in notes · —
- Declarations · 19 (18 uniquely located) · Survey · —
- Consumers · 0 ledger rows · 13 Lean files

**[Lemma 7.2.2.10](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1384)** · p. 726 · Refuted by the baseline

- Reports · [Hub #3472](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3472)
- Links in notes · —
- Declarations · 2 (2 uniquely located) · Survey · —
- Consumers · 0 ledger rows · 5 Lean files

**[Remark 7.2.3.3](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1408)** · p. 738 · Refuted by the baseline

- Reports · [Hub #3319](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3319)
- Links in notes · [Hub #3739](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3739)
- Declarations · 10 (10 uniquely located) · Survey · unchanged
- Consumers · 0 ledger rows · 7 Lean files

**[Lemma 7.2.4.12](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1424)** · p. 745 · Refuted by the baseline

- Reports · [Hub #3013](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3013)
- Links in notes · —
- Declarations · 1 (0 uniquely located) · Survey · —
- Consumers · 0 ledger rows · 0 Lean files

**[Corollary 7.2.4.15](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1427)** · p. 747 · Refuted at the survey

- Reports · [Hub #3856](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3856)
- Links in notes · —
- Declarations · 14 (12 uniquely located) · Survey · unchanged
- Consumers · 0 ledger rows · 5 Lean files

**[Remark 7.3.1.17](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1451)** · p. 755 · Refuted by the baseline

- Reports · [Hub #3240](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3240)
- Links in notes · —
- Declarations · 26 (25 uniquely located) · Survey · —
- Consumers · 1 ledger row · 2 Lean files

</details>

<details>
<summary>HTT · Appendix A · 21 refuted</summary>

**[Remark A.1.2.6](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1515)** · p. 791 · Refuted by the baseline

- Reports · [Hub #3427](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3427)
- Links in notes · —
- Declarations · 2 (2 uniquely located) · Survey · —
- Consumers · 0 ledger rows · 2 Lean files

**[Example A.1.5.4](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1533)** · p. 800 · Refuted by the baseline

- Reports · [Hub #2761](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2761)
- Links in notes · —
- Declarations · 4 (4 uniquely located) · Survey · unchanged
- Consumers · 0 ledger rows · 3 Lean files

**[Remark A.2.9.10](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1595)** · p. 836 · Refuted by the baseline

- Reports · [Hub #2881](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2881)
- Links in notes · —
- Declarations · 2 (2 uniquely located) · Survey · unchanged
- Consumers · 1 ledger row · 2 Lean files

**[Proposition A.2.9.14](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1599)** · p. 837 · Refuted by the baseline

- Reports · [Hub #2852](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2852)
- Links in notes · —
- Declarations · 1 (1 uniquely located) · Survey · unchanged
- Consumers · 1 ledger row · 1 Lean file

**[Corollary A.2.9.15](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1600)** · p. 837 · Refuted by the baseline

- Reports · [Hub #2852](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2852)
- Links in notes · —
- Declarations · 10 (10 uniquely located) · Survey · unchanged
- Consumers · 1 ledger row · 5 Lean files

**[Remark A.2.9.16](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1601)** · p. 838 · Refuted by the baseline

- Reports · [Hub #2852](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2852)
- Links in notes · —
- Declarations · 7 (7 uniquely located) · Survey · unchanged
- Consumers · 0 ledger rows · 2 Lean files

**[Lemma A.2.9.17](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1602)** · p. 838 · Refuted by the baseline

- Reports · [Hub #2852](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2852)
- Links in notes · —
- Declarations · 0 (0 uniquely located) · Survey · unchanged
- Consumers · 0 ledger rows · 0 Lean files

**[Proposition A.2.9.19](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1604)** · p. 841 · Refuted by the baseline

- Reports · [Hub #2852](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2852)
- Links in notes · —
- Declarations · 6 (6 uniquely located) · Survey · unchanged
- Consumers · 3 ledger rows · 11 Lean files

**[Lemma A.2.9.20](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1605)** · p. 841 · Refuted by the baseline

- Reports · [Hub #2852](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2852)
- Links in notes · —
- Declarations · 2 (2 uniquely located) · Survey · unchanged
- Consumers · 0 ledger rows · 4 Lean files

**[Example A.2.9.22](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1607)** · p. 845 · Refuted by the baseline

- Reports · [Hub #2852](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2852)
- Links in notes · —
- Declarations · 0 (0 uniquely located) · Survey · —
- Consumers · 0 ledger rows · 0 Lean files

**[Remark A.2.9.23](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1608)** · p. 845 · Refuted at the report coordinates

- Reports · [Hub #2852](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2852)
- Links in notes · [Hub #3635](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3635)
- Declarations · 9 (9 uniquely located) · Survey · unchanged
- Consumers · 0 ledger rows · 6 Lean files

**[Proposition A.2.9.26](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1611)** · p. 847 · Refuted by the baseline

- Reports · [Hub #2852](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2852)
- Links in notes · —
- Declarations · 3 (2 uniquely located) · Survey · unchanged
- Consumers · 0 ledger rows · 3 Lean files

**[Remark A.3.1.9](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1625)** · p. 855 · Refuted at the pin

- Reports · [Hub #2938](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2938)
- Links in notes · —
- Declarations · 22 (22 uniquely located) · Survey · —
- Consumers · 1 ledger row · 12 Lean files

**[Remark A.3.2.17](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1645)** · p. 863 · Refuted by the baseline

- Reports · [Hub #3253](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3253)
- Links in notes · —
- Declarations · 1 (1 uniquely located) · Survey · —
- Consumers · 2 ledger rows · 3 Lean files

**[Lemma A.3.2.20](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1648)** · p. 864 · Refuted at the report coordinates

- Reports · [Hub #3253](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3253), [Hub #4222](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4222)
- Links in notes · [Hub #3373](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3373)
- Declarations · 7 (7 uniquely located) · Survey · unchanged
- Consumers · 2 ledger rows · 7 Lean files

**[Remark A.3.2.21](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1649)** · p. 864 · Refuted at the pin

- Reports · [Hub #3253](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3253), [Hub #4308](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4308)
- Links in notes · —
- Declarations · 4 (4 uniquely located) · Survey · —
- Consumers · 2 ledger rows · 4 Lean files

**[Lemma A.3.2.26](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1654)** · p. 865 · Refuted by the baseline

- Reports · [Hub #2949](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2949)
- Links in notes · —
- Declarations · 0 (0 uniquely located) · Survey · —
- Consumers · 1 ledger row · 0 Lean files

**[Corollary A.3.4.14](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1687)** · p. 890 · Refuted by the baseline

- Reports · [Hub #3400](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3400)
- Links in notes · —
- Declarations · 14 (14 uniquely located) · Survey · —
- Consumers · 2 ledger rows · 5 Lean files

**[Remark A.3.5.8](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1696)** · p. 894 · Refuted at the report coordinates

- Reports · [Hub #3109](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3109)
- Links in notes · —
- Declarations · 16 (16 uniquely located) · Survey · unchanged
- Consumers · 1 ledger row · 12 Lean files

**[Proposition A.3.5.10](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1698)** · p. 895 · Refuted at the survey

- Reports · [Hub #3176](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3176)
- Links in notes · [Hub #3109](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3109)
- Declarations · 19 (14 uniquely located) · Survey · unchanged
- Consumers · 2 ledger rows · 3 Lean files

**[Remark A.3.6.7](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1710)** · p. 899 · Refuted at the report coordinates

- Reports · [Hub #3974](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3974)
- Links in notes · [Hub #3966](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3966)
- Declarations · 6 (6 uniquely located) · Survey · unchanged
- Consumers · 1 ledger row · 4 Lean files

</details>

## Recorded repair evidence

Refuted rows that no passage report names, with the repair recorded by hand in `scripts/source_corrections_evidence.json`. Each file exists at the pin, and each declaration is recorded on the ledger row and declared in the linked file. The pull request heads and the integration commit are included for reference. The script does not verify them.

**[HTT 5.4.7.12](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L847)** · Work unit [Hub #4630](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4630) · Erratum [Hub #3700](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3700)

- Repair · [Book #2248](https://github.com/higher-category-formalization/higher-topos-theory/pull/2248) at `cad34db4`
- Integration · [Book #2358](https://github.com/higher-category-formalization/higher-topos-theory/pull/2358), merged as `216d3e0c`
- **Printed statement** · [`PrintedCocartesianClassifierSectionHypothesesStatement`](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/HigherToposTheory/Chapter5/CocartesianClassifierSectionHypotheses.lean)
- **Refutation** · [`not_printedCocartesianClassifierSectionHypothesesStatement`](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/HigherToposTheory/Chapter5/CocartesianClassifierSectionHypotheses.lean)
- **Corrected statement** · [`ClassifiesCocartesianFibration.satisfiesSectionLimitHypotheses_iff_factorsThrough`](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/HigherToposTheory/Chapter5/CocartesianClassifierSectionHypotheses.lean)

**[HTT 5.4.7.14](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L849)** · Work unit [Hub #4644](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4644) · Erratum [Hub #3700](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3700)

- Repair · [Book #2257](https://github.com/higher-category-formalization/higher-topos-theory/pull/2257) at `6a2f1009`
- Integration · [Book #2358](https://github.com/higher-category-formalization/higher-topos-theory/pull/2358), merged as `216d3e0c`
- **Printed statement** · [`PrintedLocallyCartesianSectionsStatement`](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/HigherToposTheory/Chapter5/CartesianSectionLimitCriteria.lean)
- **Refutation** · [`not_printedLocallyCartesianSectionsStatement`](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/HigherToposTheory/Chapter5/CartesianSectionLimitCriteria.lean)
- **Corrected statement** · [`locallyCartesianSectionsStatement`](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/HigherToposTheory/Chapter5/CartesianSectionLimitCriteria.lean)

## Reported items outside the refuted rows

A passage report on a row with another status is a candidate for the proof-only or clarification categories of #4978. The printed verdict stays as recorded.

<details>
<summary>HTT · Chapter 1 · 1 item</summary>

- [1.2.4.3](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L62) · proved · [Hub #633](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/633)

</details>

<details>
<summary>HTT · Chapter 2 · 17 items</summary>

- [2.2.3.7](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L175) · proved · [Hub #1306](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1306)
- [2.2.3.14](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L182) · proved · [Hub #1289](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1289)
- [2.2.4.1](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L184) · proved · [Hub #4115](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4115)
- [2.3.3.6](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L211) · proved · [Hub #1827](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1827)
- [2.3.4.5](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L218) · proved · [Hub #1831](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1831)
- [2.4.1.8](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L241) · proved · [Hub #1805](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1805)
- [2.4.2.11](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L256) · proved · [Hub #1785](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1785)
- [2.4.2.13](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L258) · proved · [Hub #1786](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1786)
- [2.4.2.14](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L259) · proved · [Hub #1786](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1786)
- [2.4.4.5](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L266) · proved · [Hub #626](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/626)
- [2.4.4.8](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L269) · proved · [Hub #2103](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2103)
- [2.4.5.1](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L271) · proved · [Hub #615](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/615)
- [2.4.6.2](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L273) · proved · [Hub #2159](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2159)
- [2.4.7.2](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L278) · proved · [Hub #1789](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1789)
- [2.4.7.5](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L281) · proved · [Hub #1789](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1789)
- [2.4.7.7](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L283) · proved · [Hub #2123](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2123)
- [2.4.7.8](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L284) · proved · [Hub #2123](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2123)

</details>

<details>
<summary>HTT · Chapter 3 · 9 items</summary>

- [3.1.1.5](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L300) · proved · [Hub #1847](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1847)
- [3.1.4.3](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L321) · proved · [Hub #2625](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2625)
- [3.2.1.11](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L343) · proved · [Hub #2957](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2957)
- [3.2.2.9](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L357) · proved · [Hub #2069](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2069)
- [3.2.2.13](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L361) · proved · [Hub #2711](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2711)
- [3.2.5.14](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L382) · proved · [Hub #3349](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3349)
- [3.3.1.6](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L395) · proved · [Hub #3006](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3006)
- [3.3.2.2](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L399) · proved · [Hub #3655](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3655)
- [3.3.3.2](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L407) · proved · [Hub #3661](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3661)

</details>

<details>
<summary>HTT · Chapter 4 · 5 items</summary>

- [4.2.1.6](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L456) · proved · [Hub #2024](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2024)
- [4.2.2.3](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L462) · proved · [Hub #2033](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2033)
- [4.2.4.1](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L483) · proved · [Hub #3387](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3387)
- [4.2.4.5](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L487) · planned · [Hub #3965](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3965)
- [4.4.2.1](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L536) · proved · [Hub #2390](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2390)

</details>

<details>
<summary>HTT · Chapter 5 · 25 items</summary>

- [5.1.4.4](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L592) · proved · [Hub #3663](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3663)
- [5.1.5.4](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L602) · proved · [Hub #3131](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3131)
- [5.2.5.3](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L652) · proved · [Hub #3585](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3585)
- [5.2.6.4](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L658) · proved · [Hub #3581](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3581)
- [5.2.6.7](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L661) · proved · [Hub #3062](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3062)
- [5.2.8.17](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L690) · proved · [Hub #2959](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2959)
- [5.3.1.6](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L702) · proved · [Hub #2410](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2410)
- [5.3.1.14](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L710) · proved · [Hub #1974](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1974)
- [5.3.1.15](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L711) · proved · [Hub #2375](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2375), [Hub #2379](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2379)
- [5.3.3.3](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L732) · proved · [Hub #2106](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2106)
- [5.3.5.13](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L763) · proved · [Hub #3590](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3590)
- [5.3.5.14](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L764) · proved · [Hub #3590](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3590)
- [5.3.6.5](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L771) · proved · [Hub #3536](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3536)
- [5.4.3.3](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L806) · proved · [Hub #3640](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3640)
- [5.4.5.6](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L818) · proved · [Hub #3323](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3323)
- [5.4.5.13](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L825) · proved · [Hub #2872](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2872)
- [5.4.6.4](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L832) · proved · [Hub #3039](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3039)
- [5.4.6.5](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L833) · proved · [Hub #3052](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3052)
- [5.4.6.6](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L834) · proved · [Hub #3053](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3053)
- [5.4.6.7](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L835) · proved · [Hub #2872](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2872)
- [5.4.7.5](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L840) · proved · [Hub #3339](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3339)
- [5.5.3.12](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L885) · proved · [Hub #3053](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3053)
- [5.5.7.10](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L963) · proved · [Hub #4504](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4504)
- [5.5.9.7](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L997) · proved · [Hub #3252](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3252)
- [5.5.9.8](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L998) · proved · [Hub #3291](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3291)

</details>

<details>
<summary>HTT · Chapter 6 · 22 items</summary>

- [6.1.5.3](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1064) · proved · [Hub #3344](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3344)
- [6.1.6.7](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1071) · proved · [Hub #4226](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4226)
- [6.2.1.2](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1074) · proved · [Hub #3353](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3353)
- [6.2.1.6](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1078) · proved · [Hub #4218](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4218)
- [6.2.2.9](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1087) · proved · [Hub #3163](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3163)
- [6.2.3.7](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1103) · proved · [Hub #3080](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3080)
- [6.2.3.8](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1104) · proved · [Hub #3143](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3143)
- [6.2.4.5](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1122) · proved · [Hub #3584](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3584)
- [6.2.4.6](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1123) · proved · [Hub #3174](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3174)
- [6.3.2.2](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1138) · proved · [Hub #3947](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3947)
- [6.3.3.1](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1140) · proved · [Hub #3638](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3638), [Hub #4255](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4255)
- [6.3.4.2](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1149) · proved · [Hub #3333](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3333)
- [6.3.5.5](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1162) · proved · [Hub #3571](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3571)
- [6.3.5.17](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1174) · proved · [Hub #3916](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3916)
- [6.3.5.18](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1175) · proved · [Hub #3916](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3916)
- [6.3.5.21](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1178) · planned · [Hub #3665](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3665)
- [6.4.5.6](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1232) · proved · [Hub #3577](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3577)
- [6.5.2.3](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1260) · proved · [Hub #3085](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3085)
- [6.5.2.7](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1264) · proved · [Hub #3250](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3250)
- [6.5.2.8](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1265) · proved · [Hub #3672](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3672)
- [6.5.2.13](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1270) · proved · [Hub #3667](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3667)
- [6.5.2.16](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1273) · proved · [Hub #3536](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3536)

</details>

<details>
<summary>HTT · Chapter 7 · 23 items</summary>

- [7.1.2.1](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1309) · proved · [Hub #3304](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3304)
- [7.1.4.2](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1328) · proved · [Hub #3528](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3528)
- [7.1.5.3](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1334) · proved · [Hub #3548](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3548)
- [7.1.5.5](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1336) · proved · [Hub #3673](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3673)
- [7.1.5.8](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1339) · planned · [Hub #3583](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3583)
- [7.1.6.5](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1346) · proved · [Hub #3657](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3657)
- [7.2.2.4](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1378) · proved · [Hub #3184](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3184)
- [7.2.2.11](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1385) · proved · [Hub #3598](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3598)
- [7.2.2.22](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1396) · planned · [Hub #3660](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3660)
- [7.2.2.25](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1399) · planned · [Hub #3662](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3662)
- [7.2.4.5](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1417) · proved · [Hub #3659](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3659)
- [7.2.4.7](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1419) · proved · [Hub #4216](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4216)
- [7.2.4.11](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1423) · proved · [Hub #3854](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3854)
- [7.2.4.14](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1426) · proved · [Hub #3857](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3857)
- [7.3.2.7](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1460) · proved · [Hub #3664](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3664)
- [7.3.2.12](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1465) · proved · [Hub #3536](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3536)
- [7.3.3.5](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1471) · proved · [Hub #3732](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3732)
- [7.3.4.10](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1485) · proved · [Hub #3516](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3516)
- [7.3.4.11](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1486) · proved · [Hub #3668](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3668)
- [7.3.5.1](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1489) · proved · [Hub #3130](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3130), [Hub #3322](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3322)
- [7.3.5.2](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1490) · proved · [Hub #3130](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3130), [Hub #3322](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3322)
- [7.3.6.1](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1493) · proved · [Hub #3536](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3536)
- [7.3.6.6](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1498) · proved · [Hub #3536](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3536)

</details>

<details>
<summary>HTT · Appendix A · 12 items</summary>

- [A.1.5.11](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1540) · proved · [Hub #2965](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2965)
- [A.2.6.9](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1562) · proved · [Hub #2910](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2910)
- [A.3.1.10](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1626) · planned · [Hub #2938](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2938)
- [A.3.3.8](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1664) · proved · [Hub #3361](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3361)
- [A.3.3.9](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1665) · proved · [Hub #2868](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2868)
- [A.3.4.9](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1682) · proved · [Hub #3965](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3965)
- [A.3.4.15](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1688) · proved · [Hub #3278](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3278)
- [A.3.6.5](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1708) · proved · [Hub #3093](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3093)
- [A.3.6.10](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1713) · proved · [Hub #3091](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3091)
- [A.3.6.14](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1717) · proved · [Hub #3100](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3100)
- [A.3.6.15](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1718) · proved · [Hub #3407](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3407)
- [A.3.7.1](https://github.com/higher-category-formalization/higher-topos-theory/blob/3758c342b7a57b0163fe249608eb233c480373a1/docs/ledger.csv?plain=1#L1722) · proved · [Hub #3069](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3069)

</details>

<details>
<summary>Cisinski · Chapter 2 · 5 items</summary>

- [2.1.2](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L68) · proved · [Hub #4233](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4233)
- [2.1.4](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L70) · planned · [Hub #4233](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4233)
- [2.4.32](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L158) · planned · [Hub #4282](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4282)
- [2.4.37](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L163) · planned · [Hub #4273](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4273)
- [2.4.38](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L164) · planned · [Hub #4273](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4273)

</details>

<details>
<summary>Cisinski · Chapter 3 · 6 items</summary>

- [3.1.7](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L182) · planned · [Hub #4177](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4177)
- [3.1.11](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L186) · proved · [Hub #4487](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4487)
- [3.4.5](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L240) · planned · [Hub #4175](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4175)
- [3.4.19](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L254) · planned · [Hub #4698](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4698)
- [3.5.9](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L266) · planned · [Hub #4276](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4276)
- [3.8.13](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L299) · planned · [Hub #4279](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4279)

</details>

<details>
<summary>Cisinski · Chapter 4 · 5 items</summary>

- [4.1.12](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L320) · reused · [Hub #1908](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1908)
- [4.3.8](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L346) · proved · [Hub #4217](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4217)
- [4.3.11](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L349) · proved · [Hub #4282](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4282)
- [4.3.15](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L353) · planned · [Hub #4282](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4282)
- [4.4.26](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L381) · planned · [Hub #4284](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4284)

</details>

<details>
<summary>Cisinski · Chapter 5 · 5 items</summary>

- [5.1.7](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L418) · proved · [Hub #4278](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4278)
- [5.1.9](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L420) · proved · [Hub #4712](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4712)
- [5.4.2](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L473) · planned · [Hub #4260](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4260)
- [5.6.11](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L518) · planned · [Hub #4257](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4257)
- [5.8.1](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L532) · planned · [Hub #4281](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4281)

</details>

<details>
<summary>Cisinski · Chapter 6 · 2 items</summary>

- [6.2.19](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L588) · planned · [Hub #4259](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4259)
- [6.7.5](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L642) · planned · [Hub #4263](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4263)

</details>

<details>
<summary>Cisinski · Chapter 7 · 14 items</summary>

- [7.3.5](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L691) · planned · [Hub #4286](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4286)
- [7.4.7](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L723) · planned · [Hub #4267](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4267)
- [7.4.8](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L724) · planned · [Hub #4267](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4267)
- [7.4.9](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L725) · planned · [Hub #4267](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4267)
- [7.4.18](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L734) · planned · [Hub #4269](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4269)
- [7.4.19](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L735) · planned · [Hub #4269](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4269)
- [7.4.20](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L736) · planned · [Hub #4269](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4269)
- [7.5.21](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L759) · planned · [Hub #4270](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4270)
- [7.6.15](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L783) · planned · [Hub #4289](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4289)
- [7.6.18](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L786) · planned · [Hub #4288](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4288)
- [7.7.10](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L796) · planned · [Hub #4271](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4271)
- [7.8.5](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L801) · planned · [Hub #4298](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4298)
- [7.8.8](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L804) · planned · [Hub #4297](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4297)
- [7.9.8](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/cisinski.csv?plain=1#L815) · planned · [Hub #4294](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4294)

</details>

<details>
<summary>Riehl–Verity · Chapter 3 · 2 items</summary>

- [3.1.1](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/rv.csv?plain=1#L154) · proved · [Hub #4524](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4524)
- [3.1.i](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/rv.csv?plain=1#L161) · proved · [Hub #4524](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4524)

</details>

<details>
<summary>Riehl–Verity · Chapter 10 · 1 item</summary>

- [10.4.2](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/rv.csv?plain=1#L590) · planned · [Hub #4714](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4714)

</details>

<details>
<summary>Riehl–Verity · Appendix A · 3 items</summary>

- [A.2.9](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/rv.csv?plain=1#L732) · planned · [Hub #4256](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4256)
- [A.2.vi](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/rv.csv?plain=1#L738) · planned · [Hub #4256](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4256)
- [A.6.1](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/rv.csv?plain=1#L773) · planned · [Hub #4220](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4220)

</details>

<details>
<summary>Riehl–Verity · Appendix B · 3 items</summary>

- [B.2.3](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/rv.csv?plain=1#L818) · planned · [Hub #4394](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4394)
- [B.3.9](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/rv.csv?plain=1#L828) · planned · [Hub #4397](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4397)
- [B.6.6](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/rv.csv?plain=1#L847) · planned · [Hub #4400](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4400)

</details>

<details>
<summary>Riehl–Verity · Appendix C · 7 items</summary>

- [C.1.19](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/rv.csv?plain=1#L868) · planned · [Hub #4401](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4401)
- [C.2.9](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/rv.csv?plain=1#L883) · planned · [Hub #4516](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4516)
- [C.3.16](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/rv.csv?plain=1#L909) · planned · [Hub #4303](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4303)
- [C.3.iv](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/rv.csv?plain=1#L913) · planned · [Hub #4296](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4296)
- [C.4.1](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/rv.csv?plain=1#L914) · planned · [Hub #4219](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4219)
- [C.5.15](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/rv.csv?plain=1#L943) · planned · [Hub #4295](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4295)
- [C.5.19](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/rv.csv?plain=1#L947) · planned · [Hub #4305](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4305)

</details>

<details>
<summary>Riehl–Verity · Appendix D · 2 items</summary>

- [D.2.13](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/rv.csv?plain=1#L986) · planned · [Hub #4229](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4229)
- [D.2.16](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/rv.csv?plain=1#L988) · planned · [Hub #4285](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4285)

</details>

<details>
<summary>Riehl–Verity · Appendix E · 1 item</summary>

- [E.2.5](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/rv.csv?plain=1#L1058) · planned · [Hub #4215](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4215)

</details>

<details>
<summary>Riehl–Verity · Appendix F · 5 items</summary>

- [F.1.i](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/rv.csv?plain=1#L1077) · planned · [Hub #4264](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4264)
- [F.3.1](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/rv.csv?plain=1#L1081) · planned · [Hub #4398](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4398)
- [F.4.1](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/rv.csv?plain=1#L1084) · planned · [Hub #4403](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4403)
- [F.4.8](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/rv.csv?plain=1#L1088) · planned · [Hub #4405](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4405)
- [F.5.5](https://github.com/higher-category-formalization/lean-formalizations/blob/fce34f26192e5876d556bd85dc94126464013ab6/docs/ledgers/rv.csv?plain=1#L1096) · planned · [Hub #4291](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4291)

</details>

### Categories already recorded on the tracker

- [Hub #4282](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4282) (cisinski 2.4.32, 4.3.15, 4.3.11): proof-only erratum; statements unchanged (stated in #4978 and #4282).

## Unmatched records

- Refuted HTT rows without a passage report: 5.4.7.12, 5.4.7.14.
- Refuted HTT rows with neither a passage report nor recorded repair evidence: none.
- Refuted HTT rows with neither a report nor an Issue or PR link in the notes: none.
- Refuted HTT rows without declarations: 1.2.5.4, 5.5.4.3, 5.5.5.10, 5.5.7.3, A.2.9.17, A.2.9.22, A.3.2.26.
- Refuted HTT rows without a survey anchor: 3.2.5.10, 4.1.1.6, 4.2.4.4, 5.3.6.10, 5.4.1.5, 5.4.7.12, 5.4.7.14, 5.5.5.10, 5.5.6.27, 5.5.7.3, 5.5.7.4, 6.3.3.8, 6.3.4.10, 7.1.5.2, 7.1.5.7, 7.2.1.16, 7.2.2.10, 7.2.4.12, 7.3.1.17, A.1.2.6, A.2.9.22, A.3.1.9, A.3.2.17, A.3.2.21, A.3.2.26, A.3.4.14.
- Survey anchors on rows not refuted at the pin: none.
- Rows refuted at an earlier revision and not at the pin: none.
- Refuted HTT rows recording a declaration name found in no Lean file at the pin: none.
- Refuted HTT rows whose notes link an Issue or PR absent from every guide: 1.2.5.4 (1), 2.1.2.11 (1), 5.3.6.10 (1), 5.4.7.12 (2), 5.4.7.14 (1), 6.3.3.8 (1), 6.3.4.10 (1), 7.2.3.3 (1), A.2.9.23 (1), A.3.2.20 (1), A.3.6.7 (1).
- Reports on a ledger source that name no ledger item: [Hub #3852](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3852), [Hub #1730](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1730), [Hub #2091](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2091), [Hub #3578](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3578), [Hub #4075](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4075), [Hub #3356](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3356), [Hub #4424](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4424).
- Reports naming an item number absent from the ledger: none.
- Issues that `.github` lists outside its guides: 5 under Counterexample, 21 under Source correction (see `issues_outside_guides` in the JSON file).
- Items with several reports: 11. Reports covering several items: 29.

## Limits

- Issue and PR state, labels and comments are not read. Follow the links for the live record.
- A declaration is located by its final name component when exactly one Lean file declares it. A consumer file is one that contains that component as an identifier. Neither is a Lean check.
- An unchanged survey file shows only that the cited text has not moved.
- Passage matching reads the item numbers in a report title. Clause-level scope is left to #4982.
