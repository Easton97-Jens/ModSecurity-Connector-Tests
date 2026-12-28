# Change record

**Language:** English | [Deutsch](20261129-01-haproxy-combined-parent-root.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | 20261129-01-haproxy-combined-parent-root |
| UTC date | 2026-11-29 |
| Framework base revision | ee3ae6ed09b164c933c5c93546b0c06954da444a |
| Issue or pull request | None; local task worktree |

## Motivation and problem statement

The combined harness moved into Framework but still inferred the Parent source root from its own location. This selected Framework adapter paths for Parent MRC1 and HTX version inputs.

## Affected components and security boundaries

`connector_suite/adapters/haproxy/harness/combined_spop_htx/run_combined_spop_htx.sh`, `connector_suite/modsecurity_connector_tests/test_haproxy_combined_spop_htx_harness_contract.py`. The change concerns explicit cross-repository path selection before any host process or runtime directory is created.

## Acceptance criteria

A missing or wrong Parent root is rejected before runtime creation; a valid explicit Parent reaches existing dependency guards. Existing prepared-artifact, MRC1, private-socket and cleanup contracts continue to pass.

## Alternatives considered

Copying Parent source into Framework or retaining location-derived fallback paths would obscure ownership. Explicit CONNECTOR_ROOT matches the native HTX launcher.

## Implementation decision

Require absolute, supported path text and an existing CONNECTOR_ROOT, canonicalize it with pwd -P, then derive connectors/haproxy. Reject a root without that connector directory with BLOCKED/77.

The coordinated second correction initializes the valid HTTP/1.1 version in `run_spop_sample_framing_self_test()` in `connector_native_tests/connectors/haproxy/src/haproxy_spop_diagnostic_runtime.inc`. Its positive framing fixture had no version metadata after zero-initialization and was correctly rejected by the product as incomplete. Product checks and assertions are preserved. The existing active selection remains 80 selectors and 100 expanded cases. The binding generator updated exactly the two expected source digests for the shell runner and native fixture.

## Changed files and tests

`connector_suite/adapters/haproxy/harness/combined_spop_htx/run_combined_spop_htx.sh`, `connector_suite/modsecurity_connector_tests/test_haproxy_combined_spop_htx_harness_contract.py`. Added one negative root contract with three preparation variants and one positive existing-root control. Both record language versions are added.

Also changed: `connector_native_tests/connectors/haproxy/src/haproxy_spop_diagnostic_runtime.inc`, generated `connector_suite/config/testing/active-cases.json` and `connector_suite/reports/testing/test-selection-archive.generated.json`. The generators preserve active selection.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

## Security impact

No security vulnerability remediation is claimed. Explicit source selection retains the existing provenance, artifact, socket privacy and process-ownership checks.

## Documentation and runtime evidence
This English/German Change Record pair documents the Framework fix. No new production hosted runtime or lifecycle evidence was collected. Parent runtime validation is an external follow-up.

## Checks not run
No full connector matrix or CI run was performed for this focused fix.

The normal controls include the missing HTTP-version sample, which must still be rejected; only the intended valid HTTP/1.1 fixture was completed. Active and archived selections remain separate. Archived definitions increase only through the two new on-demand contract methods from 8618 to 8620. Exact commands and external paths are retained in task-owned `chat05-continue-20261129.jjjNJL/combined-commands.json`.

## Limitations and residual risk

Canonicalization selects an existing caller-supplied checkout; existing provenance checks remain responsible for production source and artifact admission. This local fix does not update the Parent gitlink or qualify a different checkout.

## Final diff and review status
Prepared for one atomic local task-branch commit. The exact commit and delivery state are recorded in the final handoff. This record makes no push, PR or merge claim. No credentials or raw sensitive material are included.
