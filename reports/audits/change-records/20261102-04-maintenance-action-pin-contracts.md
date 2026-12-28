# Canonical Action pins in maintenance contract tests

**Language:** English | [Deutsch](20261102-04-maintenance-action-pin-contracts.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | 20261102-04-maintenance-action-pin-contracts |
| UTC date | 2026-11-02 |
| Framework base revision | 92bd63630e0593e51b7a248bcfe1dd37fcefc518 |
| Issue or pull request | Follow-up to Actions run 41453911536, job 125307348645; no new PR assigned at documentation handoff |

## Motivation and problem statement
The previous maintenance repair was already merged at
this baseline. This follow-up corrects the test contract for legitimate reviewed
canonical pin updates.

## Affected components and security boundaries

Framework CI contract tests validate the identities and immutable commits of
`actions/upload-artifact`, `actions/download-artifact`, `actions/checkout`, and
`actions/setup-python`. This change does not modify canonical pins, workflows,
dependency versions, permissions, artifact bindings, or runtime behavior. Parent
source and its Framework gitlink remain unchanged; MRTS remains unchanged and
was not initialized for the replay.

## Acceptance criteria

Canonical old and updated commits pass without editing expected SHA literals.
Mutable, malformed, foreign, or noncanonical references fail. A simultaneous
foreign repository in canonical data and workflow must fail. Portable workflow
checks select exactly one expected named step in `portable-contract`. The exact
original update plan applies offline, the two original failures reproduce before
the fix, and all four original candidate test modules pass after it. Generated
views remain synchronized through their native generator.

## Alternatives considered

Replacing the four literals with today's commits would repeat the next-update
failure. Accepting any 40-character SHA would lose canonical equality. Reading
both expected repository and commit from the same mutable source would permit a
foreign repository to satisfy the check. The selected helper retains fixed
repository identities and independently reads the canonical commit.

## Implementation decision

`assert_canonical_action_pin` uses the existing nonexecuting
`load_canonical_ci_pins` reader, verifies the fixed expected repository, requires
a lowercase 40-hex commit, and compares the complete `uses` value with
`repository@commit`. YAML parsing binds checkout/setup-python to their exact
named steps in the intended job. Existing security assertions, permissions,
caller-bound artifact names, paths, and downstream controls are retained.

## Changed files and tests

- `tests/ci_security/workflow_contract_test_support.py`: shared canonical pin assertion.
- `tests/ci_security/test_unified_common_maintenance_workflow.py`: upload/download assertions and three regression methods with 19 subcases: two legitimate commits, nine invalid workflow references, and eight invalid canonical tuples, including simultaneous foreign source/workflow identity.
- `tests/ci_security/test_five_connector_with_crs_no_mrts_contract.py`: YAML-based checkout/setup-python assertions with unique named-step checks.
- `connector_suite/reports/testing/test-selection-archive.generated.json`: native generated archive refresh: two affected test-source hashes, three new on-demand test IDs, and count 8034 → 8037; source/evidence/native/extraction/case flags are unchanged. `active-cases.json` is byte-identical.
- This English/German Change Record pair.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

Existing command examples without recorded outcomes:

```sh
env ON_DEMAND_TESTS=1 FRAMEWORK_ROOT="$FRAMEWORK_ROOT" TEST_ROOT="$FRAMEWORK_ROOT" PYTHONPATH="$FRAMEWORK_ROOT:$FRAMEWORK_ROOT/connector_suite" PYTHONPYCACHEPREFIX="$EXTERNAL_CACHE" TMPDIR="$EXTERNAL_TMP" "$FRAMEWORK_PYTHON" -m unittest tests.ci_security.test_unified_common_maintenance_workflow.CanonicalActionPinAssertionTests tests.ci_security.test_unified_common_maintenance_workflow.UnifiedCommonMaintenanceWorkflowTests.test_caller_bound_plan_artifact_is_uploaded_once_and_consumed_by_downstream_jobs tests.ci_security.test_five_connector_with_crs_no_mrts_contract.FiveConnectorWorkflowSecurityContractTest.test_workflow_is_a_read_only_portable_contract_gate -v
```

```sh
"$FRAMEWORK_PYTHON" -m unittest -v tests.ci_security.test_unified_common_maintenance_workflow tests.security_regression.test_common_version_descriptor_series tests.security_regression.test_runtime_component_lock tests.ci_security.test_five_connector_with_crs_no_mrts_contract
```

## Security impact

This repairs maintenance test freshness while preserving supply-chain controls;
it is not a claim of a newly remediated exploitable vulnerability. Negative
coverage rejects mutable tags, short/nonhex/uppercase/mismatched commits,
foreign/nested repositories, trailing newlines, missing values, and invalid
canonical identities. The simultaneous foreign-source/workflow case prevents
matching untrusted identities from validating each other. Existing artifact and
workflow security bindings are unchanged.

## Documentation and runtime evidence

Only this paired reader-facing record is added. Native generated output was
updated through its generator. Evidence is static contract and offline local
subprocess evidence. No live publishing workflow was dispatched; no connector
host, I12, runtime matrix, or hosted publishing success is claimed.

## Checks not run

Hosted PR checks and applicable quality gates, including Sonar, require
separate delivery evidence; no remote result is claimed here. Connector
builds/runtime matrices are outside this test-only correction; live publishing was deliberately not exercised.

## Limitations and residual risk

Offline replay does not prove upstream availability, hosted runner timing, or
publication success. The FIFO result depended on the evidenced local cache
correction; retained initial failures make that environmental condition visible.
Canonical pin review remains an independent prerequisite. No validation or
security control was relaxed.

## Final diff and review status
An independent read-only review of the three code files found no findings.
The generated archive diff was reviewed against its source inventory; only the
expected hashes, new IDs, and count changed.
No secrets, raw sensitive logs, credentials, or complete environment values
are included. No new commit, push, PR, merge, or hosted success is asserted
by this record.
