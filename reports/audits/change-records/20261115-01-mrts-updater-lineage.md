# Change record: MRTS updater lineage

**Language:** English | [Deutsch](20261115-01-mrts-updater-lineage.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | 20261115-01-mrts-updater-lineage |
| UTC date | 2026-11-15 |
| Framework base revision | `e4762167bed1ec6a28f7a207c8fb5b9ec258656a` |
| Issue or pull request | Updater repair; delivery status is recorded in the associated PR. |

## Motivation and problem statement

Framework #174 changed `tools/MRTS` from `9a855b092645733ea8ff73a512aff7bfe916407e` to its ancestor `ee2174431c4edf97e66afe32558ce8454deb2397`. The updater checked SHA shape and official branch identity but did not require forward ancestry. Parent run `43690159562`, validator job `132739018750`, correctly rejected this backward nested transition before executing candidate validation.

The user explicitly selected updater-only repair and retained the existing pin. This change prevents future backward publication; it does not resolve that existing Parent candidate conflict.

## Affected components and security boundaries

Framework MRTS updater resolution, read-only validation, privileged publication, and the existing sealed workflow security contract. Candidate Git objects are data; checker code comes from the trusted Framework default revision. Parent source/pins and MRTS source/checkout/branches are outside this change.

## Acceptance criteria

Accept equal or descendant commit objects. Reject backward/divergent history, malformed or unavailable/noncommit objects, Git errors and replacement-object ancestry forgery. Enforce the check before resolver outputs, candidate checkout and index mutation/publication. Bind validator input to both resolver identities. Preserve existing publication restrictions and the current MRTS pin.

## Alternatives considered

Weakening Parent ancestry validation would hide a real backward update. Restoring the MRTS pin was proposed and explicitly declined. Executing the publisher helper from an existing maintenance branch would either use stale code or fail when that branch predates the helper; obtain it from the trusted default revision instead.

## Implementation decision

A dependency-free Bash helper inspects local Git objects with replacement objects and lazy fetching disabled. The workflow fetches both exact revisions from the official MRTS repository and calls the helper at each boundary. Validation also rejects a changed current Framework gitlink. Publication checks lineage against the fetched default-branch pin and loads the helper with `git show origin/$DEFAULT_BRANCH:ci/tools/verify-mrts-update-lineage.sh`.

The canonical publisher SHA-256 is rebound to the independently reviewed profile: `9eb62da1c72de0a2a409a9225bf27bbd6b5682823f5a1b55f21b99a9d2ec54a7`. The exact-profile comparison remains mandatory; required guard calls and resolver bindings are additionally checked.

## Changed files and tests

- `.github/workflows/update-submodules.yml`
- `ci/tools/verify-mrts-update-lineage.sh`
- `ci/checks/security/check-ci-security-contract.py`
- `tests/ci_security/test_mrts_update_lineage.py`
- `tests/ci_security/test_ci_security_contract.py`
- This English/German Change Record pair.

The focused selection is 16 unittest methods, representing 37 expanded Git/contract scenarios. Existing first-party PR, official-ref, credential, force-push and publisher-extension rejection cases remain. This is a scoped selection, not technical enforcement of the broader default-suite inventory cap.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

## Security impact

The repair prevents an official but older MRTS branch tip from becoming an automated
downgrade. Regression contracts require same/forward controls, rejection of the
backward object pair and replace-ref forgery with real Git objects. Existing
permissions, Draft/first-party PR rules, exact publisher profile and non-force
publication remain effective.

## Documentation and runtime evidence

Both Change Record languages describe the same scope and limits. There is no new connector or host runtime evidence. The helper tests use real isolated bare Git fixtures; the actual object controls do not modify MRTS.

## Checks not run
At this local verification checkpoint, hosted analysis/delivery had not yet been qualified. No updater publication, MRTS change, Parent candidate quick-check, connector campaign or comprehensive acceptance was launched. Ruff/Pyright are absent locally; no packages were installed.

## Limitations and residual risk

The existing `ee2174431c4edf97e66afe32558ce8454deb2397` pin remains unchanged by explicit user decision. Parent admission must continue to reject a backward nested transition; this
repair does not establish a successful Parent run. Partial-clone lazy-fetch behavior is guarded but was not exercised by the local full-object fixtures. Concurrent remote movement after observed refs remains a normal publication race limitation.

## Final diff and review status
The scoped source, selected tests and documentation checks are complete. Task-branch delivery and current-head hosted results are recorded separately in the associated PR. No merge authority is inferred.
