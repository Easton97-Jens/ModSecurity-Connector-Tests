# Stabilize the Lighttpd Strict fixture barrier test

**Language:** English | [Deutsch](CR-20261211-lighttpd-strict-helper-stability.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | CR-20261211-lighttpd-strict-helper-stability |
| UTC date | 2026-12-11 |
| Framework base revision | `2dd0f9498c9bcd31431f84bd4a6e7d180d317527` |
| Issue or pull request | Lighttpd H1 qualification; separate Framework PR |

## Motivation and problem statement
The offline Strict helper suite intermittently lost the response tail. The test gave its backend fixture two seconds for readiness, atomic file publications, acknowledgement, tail, and follow-up. Its body assertion hid the backend thread's error. Stability requires an independent observation of the pause boundary.

## Affected components and security boundaries

The Strict fixture test changes. A comment in `run_patched_lifecycle_smoke.sh` is corrected to describe the existing P1–P4 and Strict host path. The production Strict probe, patched connector, host behavior, No-CRS guard, and result writer remain unchanged. The test exercises a local socket fixture and cannot qualify a patched host.

## Acceptance criteria

- The no-tail assertion runs after the fixture has published its paused state and before the client acknowledges it.
- The existing production acknowledgement helper validates the pause and releases the tail.
- Exact prefix, tail, declared length, follow-up, and backend receipt checks remain in force.
- The fixture thread terminates within a bounded deadline on success or failure; its error is visible.
- A targeted test and 20 fresh full helper-suite runs pass without errors or skips.
- The smoke entrypoint comment describes the existing P1–P4/Strict path without implying canonical qualification.

## Alternatives considered

Removing the no-tail check would weaken the barrier contract. Raising only one socket timeout would leave the shared two-second backend deadline and publication race. The selected test-only change gives the complete fixture a bounded ten-second budget and verifies the pause before the negative read.

## Implementation decision

The test uses one ten-second deadline for readiness and both exchanges, waits for `paused.json`, checks that the tail is still withheld, then calls `acknowledge_prefix()`. It uses the probe's bounded body readers, surfaces backend errors before comparing an incomplete body, and joins the fixture thread in `finally`. An active protocol exception remains primary, with later backend errors attached as notes. The runtime host timeout and product behavior are unchanged.

The smoke entrypoint comment no longer says P4 is unavailable: the existing full-lifecycle script already executes P4 Content-Length/chunked, first-byte, and Strict host probes. The comment retains the independent No-CRS qualification requirement.

## Changed files and tests

- `connector_suite/adapters/lighttpd/harness/test_patched_strict_probe.py`: bounded handshake and cleanup in one existing test.
- `connector_suite/adapters/lighttpd/harness/run_patched_lifecycle_smoke.sh`: correct the full-lifecycle P4 comment; no behavior change.
- `connector_suite/config/testing/active-cases.json`: refresh the smoke entrypoint's source digest.
- `connector_suite/reports/testing/test-selection-archive.generated.json`: refreshed specialist source digest without selecting an additional test.
- This English/German record and the matching index links.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

- `unittest -q adapters.lighttpd.harness.test_patched_strict_probe`

## Security impact

No production security remediation or validation bypass was made. The test now observes the pause boundary before claiming that the tail is withheld. The earlier failure remains an explicit diagnostic rather than a host qualification result.

## Documentation and runtime evidence

This paired record describes an offline socket fixture. No patched host runtime receipt or live No-CRS provenance was collected.

## Checks not run

The protected patched Full-Lifecycle host run cannot start here without a valid private namespace and independent live No-CRS provenance. PR CI and SonarCloud are checked on the final PR head before merge.

## Limitations and residual risk

Twenty green fresh runs increase confidence in the helper but do not prove that the fixture can never time out under extreme storage or scheduler delay. The ten-second bound remains finite. Canonical P1–P4 and Strict host evidence remains outstanding.

## Final diff and review status

The focused test diff, output logs, paired record, whitespace and Secrets results are reviewed before commit. Final PR checks and review state are verified at merge time.
