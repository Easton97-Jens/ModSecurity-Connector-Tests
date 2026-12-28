# HTTP/2 reader fixture digest compatibility

**Language:** English | [Deutsch](20261129-06-h2-reader-fixture-digests.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | 20261129-06-h2-reader-fixture-digests |
| UTC date | 2026-11-29 |
| Framework base revision | `132d8162111749f089a685db378e08c0569419a4` |
| Issue or pull request | Local follow-up to Framework PR #208 |

## Motivation and problem statement

The shared HTTP/2 validator now requires client body digests. Archived companion metadata predates that field, causing four reader tests to fail before reaching their intended controls. A separate HAProxy wire-writer test constructed a client without initializing its new digest collection.

## Affected components and security boundaries

Only the companion reader test and HAProxy SPOP HTTP/2 test setup change. The production digest validator and archived client metadata remain unchanged. Generated specialist definitions follow their source generator.

## Acceptance criteria

Reader controls accept explicit synthetic digests and reject absent or corrupted digests. Archived metadata alone remains rejected by the current validator. The wire-writer failure control reaches its intended exclusive-write failure and closes its socket.

## Alternatives considered

Adding inferred digests to archived client observations would misstate their provenance. Disabling the validator would weaken its contract. The tests instead construct clearly synthetic digest inputs in memory.

## Implementation decision

A test helper derives digests from the harmless entities emitted by the current upstream producer and verifies their lengths against the archived byte counts. Test names identify synthetic digest inputs. Missing and corrupted digest controls remain effective. The manually constructed wire client initializes its digest collection exactly as its constructor does.

## Changed files and tests

`test_companion_h2_acceptance.py` adds synthetic setup and an explicit rejection of unmodified archived metadata; existing corruption checks also cover missing and wrong digests. `test_haproxy_spop_h2_acceptance.py` initializes the writer fixture. The native archive generator refreshes source hashes and renamed specialist definitions. Active inventory selection remains 80 selectors and 100 cases.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

## Security impact

No security remediation or production control change. Digest rejection remains enforced. No secrets or raw private traffic were added.

## Documentation and runtime evidence

This paired change record documents the test correction. No new host runtime or lifecycle evidence was collected or claimed. The synthetic digests do not establish that archived clients observed those fields.

## Checks not run

No full host matrix or GitHub workflow was started. Local Sonar was omitted under the user's explicit instruction; hosted quality checks remain a separate delivery requirement.

## Limitations and residual risk

These tests verify reader and writer contracts. They do not requalify historical host runs or supply missing historical client observations.

## Final diff and review status

The focused diff and whitespace were reviewed. Archived metadata is byte-identical to the base. The change is retained as a local Framework commit for later batching; no Parent or MRTS change is included.
