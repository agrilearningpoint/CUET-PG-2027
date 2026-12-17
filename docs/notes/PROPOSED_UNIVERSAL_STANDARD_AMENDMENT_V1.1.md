# PROPOSED UNIVERSAL NOTES STANDARD AMENDMENT — V1.1

**Status:** `PROPOSAL_ONLY — NOT_APPROVED — NOT_ACTIVE`  
**Active Frozen Standard:** `UNS-CUET-AGRI-2027-V1.0` (`docs/notes/UNIVERSAL_NOTES_STANDARD.md` & `docs/notes/universal_notes_standard.json`, preserved verbatim)  
**Proposed Version:** `UNS-CUET-AGRI-2027-V1.1` (Draft Proposal)  
**Date:** 2026-12-17  
**Governance Rule:** Per project policy, `UNS-CUET-AGRI-2027-V1.0` has **not** been modified. This amendment requires explicit written user approval before activation.

## 1. Purpose of This Proposal

The Phase 1 system recovery audit identified concrete conflicts between the frozen `UNS-CUET-AGRI-2027-V1.0` specification (effective 2026-12-16) and later mobile-first editorial and pedagogical requirements established in the project handover. Resolving these conflicts explicitly through a versioned amendment prevents inconsistent formatting and QA gate ambiguity across N02–N60.

## 2. Documented Differences: V1.0 vs. Later Requirements

| Dimension | Frozen Standard (`V1.0`) | Later Mobile-First Editorial Requirements | Conflict Severity |
| :--- | :--- | :--- | :--- |
| **Hindi Typography** | `Noto Serif Devanagari` (MD) / `Noto Serif Devanagari / Mukta` (JSON) | `Mukta` or `Noto Sans Devanagari` (sans-serif for crisp mobile rendering) | High |
| **Heading Typography** | `Caveat` (handwritten cursive script) | Clean readable heading hierarchy (avoiding decorative cursive where it harms legibility) | Medium |
| **English Body Font** | `Inter` | `Inter` or equivalent readable sans-serif | Aligned |
| **Body Font Size & Leading** | Not explicitly floored in V1.0 (N01 v7.1 had 6–8pt secondary text) | ~13pt body on A4 equivalent, 1.55 line-height; no tiny text; comfortable on smartphones | High |
| **Content Structure & Page Layout** | Fixed 12-page slot map (Page 1 Cover ... Page 12 Quick Revision) & `10-14 dense` target | Topic-specific structure; natural page flow; educational quality over page count; never force one identical layout on all 60 notes | High |
| **Color Palette** | 3 core colors (`#14512F`, `#C89F2A`, `#FFFDF6`) | Expanded 9-token accessible system (`#14512F`, `#237447`, `#C89F2A`, `#FFFDF6`, `#202820`, `#59635C`, `#EEF5EF`, `#FBF3DC`, `#D9E3D9`) | Low (Additive) |
| **Header / Footer & Student Cleanliness** | Requires Note ID + page count in footer; did not explicitly ban internal QA badges | Single clean running header/footer only; zero internal QA/rebuild metadata visible to students | High |
| **Quality Status Vocabulary** | 3 gates (`CONTENT_QA`, `DESIGN_QA`, `TECHNICAL_QA`) | Separate tracked statuses (`CONTENT_STATUS`, `SOURCE_STATUS`, `DESIGN_STATUS`, `PDF_QA_STATUS`, `MOBILE_READABILITY_STATUS`, `MCQ_STATUS`, `FINAL_APPROVAL`) | Medium |
| **Exam Pattern Guardrail** | Not explicitly encoded in V1.0 | `2027_PATTERN_STATUS: AWAITING_OFFICIAL_CONFIRMATION`; prior cycles marked `HISTORICAL_REFERENCE_ONLY` | High |

## 3. Educational & Engineering Rationale

1. **Smartphone Readability:** Sans-serif Devanagari (`Mukta` / `Noto Sans Devanagari`) paired with `Inter` at ~13pt body and >=10pt minimum secondary text renders far more legibly on 6-inch mobile screens than `6–8pt` labels or thin serifs.
2. **Preventing Blank-Page & Clipping Bugs:** Hardcoded per-page templates (Page 1 through Page 12) caused forced `page-break-after: always` defects in N01 v7 and cover-bleed defects in v7.1. Natural flow with clean cover separation (`break-after: page` on cover only) and `break-inside: avoid` on cards/tables eliminates both bugs.
3. **Pedagogical Fidelity Across Diverse Subjects:** Agronomy, Plant Physiology, Entomology, Agricultural Economics, and Statistics require different balances of prose, diagrams, formulas, and comparison tables rather than a single rigid 12-page mold.
4. **Student Trust:** Removing internal build labels (`REBUILD v5`, `QA GATE PASS`, `Phase 01.5`) ensures the published PDF reads like a premium coaching textbook.

## 4. Compatibility Implications for N01 v7.1

- **Backward Compatibility:** `N01 - Agronomy - CUET PG Agriculture 2027 - v7.1.pdf` remains valid as the preserved historical V1.0 reference artifact on Google Drive.
- **Non-Retroactive Default:** Activating `V1.1` does **not** require deleting or overwriting N01 v7.1. If approved, N01 can either remain grandfathered as `V1.0` or be cleanly re-issued as `N01 v7.2` under `V1.1` in a later authorized phase.

## 5. Recommended Revised Requirements (If V1.1 Is Approved)

1. Lock the 9-token color palette and switch default Devanagari body font to `Noto Sans Devanagari` / `Mukta` + `Inter` (English), with embedded TrueType/CID fonts (avoiding Chromium Type 3 subset issues where possible).
2. Enforce typography floors: ~13pt body, ~1.55 line-height, and >=10pt for headers/footers/tables/diagram labels.
3. Replace the rigid 12-page slot layout with topic-adaptive sections + natural pagination (single cover break only, zero forced mid-body page breaks, zero duplicate footers, zero leaked internal QA text).
4. Adopt the 7-dimension independent QA status model and mandatory `2027_PATTERN_STATUS: AWAITING_OFFICIAL_CONFIRMATION` guardrail.

---
**Approval Gate:** Do **not** activate `V1.1` or edit `V1.0` until the project owner explicitly approves this amendment.
