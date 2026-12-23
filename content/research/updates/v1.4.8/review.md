# Edition 1.3 — Independent chapter review

**Review date:** 2026-12-23

**Framework:** gh-aw v0.88.7 → v1.4.8

**Target commit:** `8320375318b28229673a6b518c5208d774f7f30c`

**Reviewed fingerprint:** `bc2d1d6114a5c22f08d97d8c59067d4870e0567bd4950d975a21d281223b971e`

## Assessment

The incremental update meets the editorial and technical requirements for edition 1.3. All three previous findings are closed. No outstanding must-fixes were identified.

Reversing only the reviewed manuscript and TOC corrections in memory reproduced the previous fingerprint, `48a9b7f6570867df90d03790c971286017d66527100a45ee73394500f0a6155b`. This confirms that the renewed assessment covers the same previously reviewed source corpus with the specified corrections.

## Findings and resolution

| Severity | Location | Resolution | Owner |
|---|---|---|---|
| HIGH — Closed | Chapter 14, `fleets-and-adoption.html:94` | Replaced unsupported `current` shorthand with `${{ github.repository }}` and linked Chapter 8. Matches the [tagged schema](https://github.com/github/gh-aw/blob/v1.4.8/pkg/parser/schemas/main_workflow_schema.json#L5172), compiler validation and verified Chapter 8 example. | Chapter author |
| MEDIUM — Closed | Chapter 4, `toc.yml:116`, `triggers.html:148–149` | The worked-example heading now promises a daily sweep rather than nighttime execution, consistent with the [schedule reference](https://github.com/github/gh-aw/blob/v1.4.8/docs/src/content/docs/reference/schedule-syntax.md). The derived slot matches and the former anchor remains available. | Chapter author and orchestrator |
| LOW — Closed | Chapter 13, `toc.yml:334`, `governance-and-finops.html:140–142` | The heading now accurately describes a budgeted assistant and separate policy probes without claiming organizational compliance. The derived slot matches and the former anchor remains available. | Orchestrator |

The revised impact matrix documents both heading changes and the repository-scope migration decision.

## Chapter decisions

All fourteen update decisions are justified by the fixed-target framework delta.

| Chapter | Assessment |
|---|---|
| 01 — Introduction | Least privilege, enforceable label limits and execution evidence are distinguished correctly. |
| 02 — First workflow | Authentication alternatives, deployment prerequisites and manual no-work behavior are clear. |
| 03 — Compile model | Generated provenance, runtime prompt loading and compilation boundaries are supported. |
| 04 — Triggers | Admission, scheduling and widened sweep authority are explained accurately; corrected heading verified. |
| 05 — Engines | Engine availability, maturity, routing and model pinning are appropriately differentiated. |
| 06 — Safe outputs | Label calls versus batch sizes, incomplete work and caution reviews are distinguished. |
| 07 — Defense in depth | Isolation, network access, detection limitations and strict-policy behavior are appropriately bounded. |
| 08 — Tools and MCP | Repository scope, hosted web access and connector boundaries are consistent with the verified example. |
| 09 — Triage and docs | Event intake and label-gated sweeps are separated; independent output-target limitations are disclosed. |
| 10 — Review and testing | Fork and stack admission, publication authority and test-patch restrictions are distinguished. |
| 11 — Reuse and memory | Shared instructions, editable memory and durable ledger history have distinct purposes and limitations. |
| 12 — Observability | Requested actions, applied effects and subsequent adoption are distinguished without claiming live evidence. |
| 13 — Governance | Routing, request policy, budgeting and forecasts are correctly scoped; revised heading verified. |
| 14 — Fleets | Queue migration, retry-safe effects, consumer deployment and corrected repository scope are supported. |

## Verification evidence

Reviewed `impact.json`, `framework-delta.md`, `verification.json`, `embedded-inventory.json` and `policy-control-verification.json`.

- All **25 recorded compilations passed**, with zero failures, emitted v1.4.8 locks and effective strict mode. The results cover 24 Copilot workflows and one Claude workflow.
- All 31 canonical example inputs remain accounted for. Independently reconstructed frontmatter and body hashes match all 25 recorded lock metadata pairs, including imported fragments.
- Across 90 code blocks, all 18 complete embedded workflows and two shared fragments match their canonical sources after documented normalization. Shared fragments are verified through their consumers.
- Both repository-policy controls establish effective `strict: true` without a CLI override. Without adjacent policy, the corresponding metadata field is omitted rather than explicitly false.
- Generated action-pin and material safe-update warnings remain disclosed. Passing compilation does not eliminate the need to review those warnings before deployment.

The unchanged canonical inputs support continued reliance on the existing strict-compilation evidence. No new compilation or live workflow execution was performed during this renewed review.

## Consistency and scope

All fourteen chapters retain their six populated instructional sections. All 84 TOC-derived slots and authored titles align, including the two corrected worked examples. All 196 internal link references resolve against authored chapters and anchors. Historical research retains its original inspected versions; current-facing guidance targets v1.4.8.

The manuscript consistently distinguishes configuration from enforcement, compilation from execution, and requested outputs from delivered effects. The progression from individual workflows through reusable patterns to organizational governance remains coherent.

This assessment covers the reviewed manuscript, examples and framework pin. It does not certify runtime behavior, authorize publication or replace subsequent release checks. Changes to fingerprinted inputs require renewed review.

Verdict: ACCEPT
