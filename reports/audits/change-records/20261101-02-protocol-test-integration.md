# Protocol integrity integration after test migration

**Language:** English | [Deutsch](20261101-02-protocol-test-integration.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | 20261101-02-protocol-test-integration |
| UTC date | 2026-11-01 |
| Framework base revision | `d503ddbea1a3b6df7766edc247b0a9886ff10668` |
| Issue or pull request | Framework integration for Parent Draft #348; publication pending |

## Motivation and problem statement

The completed migration moved all connector tests into Framework. Thirteen
Parent #348 checker/test deltas remained at deleted paths. Dropping them loses
24 definitions and Common protocol assertions; restoring them breaks ownership.
The user also selected the verified artifact/QUIC fixes from Drafts #143/#144.

## Affected components and security boundaries

Framework Common/Apache/NGINX checkers, seven Python test modules, three Go test
sources and fixture admission. A mutation checker must inspect its actual copied
fixture, not an inherited real Parent root. Parent source is an explicit external
validation dependency; no Product source, MRTS or unrelated host-context work is
changed here.

## Acceptance criteria

Preserve all13 mapped deltas and24 definitions; retain100 standard cases/
80 executions and all selectors. Regenerate bindings/archive/map natively.
Positive controls pass; mutated inputs reach and fail the real checkers.
Verify this integration before the separately authorized Framework-master merge
and exact dependent Parent pin. No Parent-master merge or broad qualification.

## Alternatives considered

No resurrected Parent tests, copied old-schema hashes, mocked checker behavior,
weakened context/gates/warnings or unverified pointer. Cwd-only fixture selection
was insufficient. A genuine isolated fixture Git snapshot preserves the existing
context contract without a production bypass.

## Implementation decision

Normally merge verified #143 `b7d643f` and #144 `9e49913`, then port Parent
`db431efa` deltas through the current source map. Retain the default selection.
Each checker child selects its isolated fixture's post-mutation Git HEAD, with
sanitized Git overrides, isolated configuration and disabled hooks/templates/
signing. Framework code/context remains real and unchanged. Register idempotent
Close cleanup after Open in the new incomplete-response UDS test.

## Changed files and tests

The13 mapped sources preserve19 Go and five Python definitions plus existing
test extensions/Common assertions. A shared test-only fixture-repository helper
corrects Apache/NGINX mutation inputs. Update four generated inventory/archive/
migration-map views, paired ownership docs and this record. #143/#144 retain
their own records and16 newly authorized on-demand methods. No standard cases
are added or hidden in collectors.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

- `make check-common-helpers-c17 ON_DEMAND_TESTS=1`

## Security impact

Restores mutation-input provenance and preserves fail-closed protocol/phase/EOS
contracts. No authentication, isolation, warnings, gates or production context
validation is weakened. Integrity/regression maintenance, not a new validated
connector vulnerability or authenticated external-attestation claim.

## Documentation and runtime evidence

Updated EN/DE ownership guide and record. Unit/race/Common results do not prove
real host/TLS/H2/H3 traffic or lifecycle/stream isolation. Skipped
`TestUDSEngineNativeBodyPolicy` requires a private Common/libModSecurity UDS
service; its real-service behavior remains unverified.

## Checks not run

No full historical/default-suite campaign, live host/TLS/H2/H3 qualification,
new module/toolchain version or MRTS execution. Local Go 1.27.3 matches the selected
toolchain; module minimum directives remain 1.26.9, not the toolchain pin.
Unpublished-head hosted PR/master checks and Sonar
remain pending.

## Limitations and residual risk

Protocol-aware checker expectations bind the explicitly selected Parent parity
source. Framework-master integration and exact Parent lock/workflow pin remain
separate required delivery steps; broader original qualification stays open.

## Final diff and review status

The inherited German informational-response guide keeps its English/German language switch. The 31 new informational-response leaf definitions retain their separate Product dependency; source availability or compilation does not establish execution or full Traefik qualification. Foreign Product fixes, selectors, assertions, rules and gates remain unchanged. Native generation, admission, documentation, hosted CI/Sonar, Framework delivery and dependent Parent pin each require matching evidence. Actual earlier execution outcomes and run counts are retained exclusively externally.
