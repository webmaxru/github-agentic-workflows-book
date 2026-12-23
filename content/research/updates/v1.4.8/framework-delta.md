# From content 1.2 to the December edition

The baseline [content-v1.2](https://github.com/webmaxru/github-agentic-workflows-book/releases/tag/content-v1.2)
covered [v0.88.7](https://github.com/github/gh-aw/releases/tag/v0.88.7).
On 2026-12-23 the [latest published stable release](https://github.com/github/gh-aw/releases/tag/v1.4.8)
was v1.4.8 (December 5, commit `8320375318b28229673a6b518c5208d774f7f30c`).
The release's opening sentence says "prerelease", but GitHub marked it neither
draft nor prerelease and returned it from `releases/latest`. All nine subsequent
releases up to v1.5.4 were marked prerelease. They are not the teaching target.

## How the backlog was reconciled

The [release list](https://api.github.com/repos/github/gh-aw/releases?per_page=100&page=1)
reached both endpoints on page one: 66 published records after the baseline
through the target, including 13 non-prereleases. We checked the [tagged diff](https://github.com/github/gh-aw/compare/v0.88.7...v1.4.8),
especially the [workflow schema](https://github.com/github/gh-aw/blob/v1.4.8/pkg/parser/schemas/main_workflow_schema.json),
repository policy, `.github/aw` and tagged docs. The scans are candidate lists,
not evidence of shipped behavior. The live routing, queue, safe-output, trigger
and engine pages were reachable; the tag and compiler take precedence over a
moving website or an older announcement.

| Scan issues | Cross-check and disposition |
|---|---|
| [12](https://github.com/webmaxru/github-agentic-workflows-book/issues/12), [13](https://github.com/webmaxru/github-agentic-workflows-book/issues/13), [14](https://github.com/webmaxru/github-agentic-workflows-book/issues/14) | [v0.89.21](https://github.com/github/gh-aw/releases/tag/v0.89.21), [v0.89.22](https://github.com/github/gh-aw/releases/tag/v0.89.22), [v0.90.3](https://github.com/github/gh-aw/releases/tag/v0.90.3): check label limits, attribution, hosted web, runtime removal, package mappings, ledgers and cached logs. Do not assume a historical web-tool announcement is a cross-engine guarantee. |
| [16](https://github.com/webmaxru/github-agentic-workflows-book/issues/16) | [v0.91.12](https://github.com/github/gh-aw/releases/tag/v0.91.12) and [v0.91.14](https://github.com/github/gh-aw/releases/tag/v0.91.14): separate request policy from router candidates; review fork admission, MCP, and multi-checkout. |
| [17](https://github.com/webmaxru/github-agentic-workflows-book/issues/17), [18](https://github.com/webmaxru/github-agentic-workflows-book/issues/18) | [v0.92.0](https://github.com/github/gh-aw/releases/tag/v0.92.0), [v0.93.0](https://github.com/github/gh-aw/releases/tag/v0.93.0) to [v1.0.1](https://github.com/github/gh-aw/releases/tag/v1.0.1): check admission, diagnostics, lock updates, provenance and session outcomes. A transient CLI pin is not an installation recommendation. |
| [20](https://github.com/webmaxru/github-agentic-workflows-book/issues/20), [28](https://github.com/webmaxru/github-agentic-workflows-book/issues/28), [29](https://github.com/webmaxru/github-agentic-workflows-book/issues/29) | [v1.2.2](https://github.com/github/gh-aw/releases/tag/v1.2.2) to [v1.3.0](https://github.com/github/gh-aw/releases/tag/v1.3.0): terminal outputs, policy, ledgers, connectors and routing. An imported engine definition is not a built-in. |
| [30](https://github.com/webmaxru/github-agentic-workflows-book/issues/30) | [v1.4.1](https://github.com/github/gh-aw/releases/tag/v1.4.1) to [v1.4.8](https://github.com/github/gh-aw/releases/tag/v1.4.8): queue retries and task Issues, caution review identity, intervals, repository scopes, cost routing, telemetry. Exclude unreleased docs changes. |

## Impact by chapter

All fourteen retain their sequence, objectives and worked-example roles. Paths
in the last column are under `examples/`. No release-specific churn in slides,
internal CI or upstream dependency bumps warrants a new chapter.

Editorial review identified two misleading generated headings. The Chapter 4
example schedules a scattered daily run, not a guaranteed nighttime run. The
Chapter 13 example demonstrates budget settings and separate policy probes,
not organizational compliance. Update both TOC titles and their derived slots
together, retaining the former fragment IDs on the opening paragraphs for
existing links. No chapter moves or changes slug.

| Chapter | Decision | Reader-facing change and target evidence | Example |
|---|---|---|---|
| 01 What are agentic workflows? | update | Separate instructions from enforced [label limits](https://github.com/github/gh-aw/blob/v1.4.8/docs/src/content/docs/reference/safe-outputs.md) and execution proof. | ch02 triage |
| 02 First workflow | update | Validate setup and the two [Copilot authentication paths](https://github.com/github/gh-aw/blob/v1.4.8/docs/src/content/docs/reference/auth.mdx); manual dispatch is not an issue. | ch02 |
| 03 Compile model | update | Inspect the regenerated [lock and compilation boundary](https://github.com/github/gh-aw/blob/v1.4.8/docs/src/content/docs/reference/compilation-process.md), not a stale transcript. | ch02 |
| 04 Triggers | update | [Even intervals](https://github.com/github/gh-aw/blob/v1.4.8/docs/src/content/docs/reference/schedule-syntax.md), admission vs triggers and bounded sweeps. | ch04 |
| 05 Engines | update | [Agy and Gemini status](https://github.com/github/gh-aw/blob/v1.4.8/docs/src/content/docs/reference/engines.md), default routing vs pinning. | ch05 |
| 06 Safe outputs | update | Terminal signals, label batching and separate [caution reviews](https://github.com/github/gh-aw/blob/v1.4.8/docs/src/content/docs/reference/safe-outputs-pull-requests.md). | ch02, ch06 |
| 07 Defense in depth | update | Recheck [isolation](https://github.com/github/gh-aw/blob/v1.4.8/docs/src/content/docs/reference/sandbox.md), egress, detection and strict-policy behavior. | ch07 |
| 08 Tools and MCP | update | [Hosted web](https://github.com/github/gh-aw/blob/v1.4.8/docs/src/content/docs/reference/network.md), repository scope and connector boundaries. | ch08 |
| 09 Triage and docs | update | Split event triage from the opt-in sweep. Review [output targets](https://github.com/github/gh-aw/blob/v1.4.8/docs/src/content/docs/reference/safe-outputs.md), label gates, docs patch paths and no-work outcomes. | ch09 intake, new sweep and Docs |
| 10 Continuous review | update | Distinguish [fork admission](https://github.com/github/gh-aw/blob/v1.4.8/docs/src/content/docs/reference/fork-support.md), checkout and publication authority. Enforce the test directory on draft patches. | ch10 |
| 11 Reuse and memory | update | Explain when to use a [ledger](https://github.com/github/gh-aw/blob/v1.4.8/.github/aw/ledger.md) rather than shared instructions or free-form memory. | ch11 |
| 12 Observability | update | Follow [audit](https://github.com/github/gh-aw/blob/v1.4.8/docs/src/content/docs/reference/audit.md) and session evidence to distinguish attempts from applied effects. | ch12 |
| 13 Governance | update | Replace deprecated `model: auto`, distinguish [routing](https://github.com/github/gh-aw/blob/v1.4.8/docs/src/content/docs/reference/model-routing.md) from policy, forecasts and caps. | ch13 |
| 14 Fleets | update | [Queue](https://github.com/github/gh-aw/blob/v1.4.8/docs/src/content/docs/reference/work-queue.md) protocol v5, incompatible v4 ledgers, retries, project-mode task Issues, package and repository scope. | ch14 |

## Compiler provenance

The authenticated GitHub CLI request for upstream metadata was refused by
organization SSO. We read the public [tagged release](https://api.github.com/repos/github/gh-aw/releases/tags/v1.4.8)
directly, checked the API digests for both `checksums.txt` and `windows-amd64.exe`,
then matched the single checksum entry for the binary before running it.
SHA-256: `df66a342521504f8661a1b537e7032b947cf0de90b2dca8cef316a1807e7a926`.
The isolated executable reported `gh aw version v1.4.8`. The original 24
workflows passed strict compilation but the model policy fixture raised a
deprecation warning. A green compile alone does not verify prose, live
permissions, model availability, or the number of labels in one tool call.

## Migration checks

These are isolated compiler experiments, not workflow runs. For each experiment
use a fresh Git repository, stage the source under `.github/workflows/` and
compile just that file. The following variants are **not** recommendations to
weaken the production configuration.

| Question from the interval | Observation at v1.4.8 | Decision |
|---|---|---|
| Does `max: 1` mean one label? | The [handler contract](https://github.com/github/gh-aw/blob/v1.4.8/docs/src/content/docs/reference/safe-outputs.md) counts calls separately from `max-labels`; defaults are five calls and ten labels per call. | Set both. Keep the intake default target in Chapter 9; require `triage-ready` on both outputs of the separate manual/daily sweep. |
| Can a friendly schedule run every five hours? | Changing `daily` to `every 5h` in the Chapter 4 trigger example failed strict compilation: the interval must divide 24. | Teach the divisibility constraint, not a blanket promise of arbitrary intervals. |
| Does an earlier web-search announcement apply to default Copilot? | Adding `tools: {web-search: null}` to the Chapter 2 workflow failed strict validation of `tools.web-search`. See the [target reference](https://github.com/github/gh-aw/blob/v1.4.8/docs/src/content/docs/reference/web-search.md). | Choose tools by engine and check the resulting network boundary. |
| How should an operator constrain GitHub reads to this repository? | The cross-repository guide shows `current`, but the tagged compiler rejects that shorthand. The Chapter 8 workflow compiles with `allowed-repos: ${{ github.repository }}`. | Teach the verified expression in Chapters 8 and 14. This is not a checkout or write restriction. |
| Can the review pattern cover all stack layers? | Adding `max-stack: -1` under `on.pull_request` in the review example compiled with `--strict` and emitted a lock. | Retain the top-only default; document the explicit alternative. No live admission measurement. |
| Is the test runner's Bash policy portable? | Changing only the engine to Codex in the incoming Chapter 10 tester failed strict compilation: that engine does not support the Bash command allowlist. | Retain Copilot and add a separate `tests/**` patch check. |
| Did the repository policy really override `strict: false`? | Compiling each `strict-policy/opt-out.md` without a CLI override emitted a header with `strict: true` beside its `aw.json`; removing the adjacent policy in a fresh fixture omitted the field. | Preserve both outcomes in [the control record](policy-control-verification.json). Omission is not a literal `false` value. |

The whole-corpus [verification report](verification.json) retains compiler
diagnostics, including generated action-pin warnings. Only the machine-local
executable path is shortened to its basename. The [embed inventory](embedded-inventory.json)
compares decoded complete examples with those same source inputs. Partial
excerpts illustrate selected fields; they are not standalone compilation
targets. No generated lock, engine credential or live execution is part of
the edition. In a deployment repository, inspect the lock diff and approval
warnings, confirm the effective credentials and pilot the output policy before
enabling recurring work.
