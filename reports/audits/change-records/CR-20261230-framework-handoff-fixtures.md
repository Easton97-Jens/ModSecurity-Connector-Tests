# Change Record: CR-20261230-framework-handoff-fixtures

**Language:** English | [Deutsch](CR-20261230-framework-handoff-fixtures.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | CR-20261230-framework-handoff-fixtures |
| Date (UTC) | 2026-12-30 |
| Base revision | `bd97f4710bf45357bc7b377cf7c0c536a54e7b10` |

## Motivation and problem statement

Copied Parent fixtures retain the original repository prefix and omit the current passive workflow data file. This prevents the immutable-context regressions from reaching the intended control when the Parent uses the new origin and workflow-owned contract.

## Affected components and security boundaries

Only temporary Parent Git fixtures and their copied workflow references change. Parent product code, production source acquisition and MRTS are outside this Framework patch.

## Acceptance criteria

Project ordinary copied references for both fixed repository identities, retain separately reviewed frozen references, and populate the actual current passive workflow fixture. Invalid-loader tests must request the activated contract before exercising the intended loader guard. Preserve every assertion and negative control.

## Alternatives considered

Retaining the obsolete path prevents the intended negative controls from running. Weakening assertions or skipping those controls was rejected. Populate the current data and keep repeated immutable selections valid instead.

## Implementation decision

Extend only the copied-fixture reference pattern and the Git fixture data inventory. Use the selected current repository in the synthetic wrapper and the verifier activation hash in the loader-negative fixture. Product parsing, runtime contracts and admission checks remain unchanged. Repeated identical Git selections retain the existing committed Parent identity instead of requesting an empty commit.

## Changed files and tests

connector_suite/modsecurity_connector_tests/framework_sha_fixture.py, connector_suite/modsecurity_connector_tests/test_verify_framework_candidate_contract.py, owner-generated inventory/archive bindings when needed, and this paired record.

## Commands and results

The focused previously failing control and the complete native immutable-context regression module pass. Standard secret scans, owner inventory apply/check and definition archive generate/check pass; automatic selection is unchanged. Output remains external. Hosted current-head CI and Sonar are still required after publication.

## Security impact

Changes affect synthetic temporary repositories only. Production source loaders, executable import restrictions, pin validation, public project scope and token boundaries are unchanged. Existing poisoning, malformed-input, symlink, provenance and exception-identity controls remain enabled.

## Documentation and runtime evidence

No connector host execution is part of this fixture repair. Passing these tests would qualify their declared validation boundary only.

## Checks not run

Default Ruff reports unchanged E701/E702 diagnostics in both the exact base and candidate fixture files. The comparison finds no introduced diagnostics. The configured repository quality checks remain required in current-head CI.

Hosted current-head CI and Sonar have not yet run for this unpublished commit. Connector runtime, sanitizer and release checks are outside this fixture repair.

## Limitations and residual risk

Final native and hosted checks are pending. Parent consumer changes remain a separate repository delivery and require their own official Framework handoff.

The fixture setup must continue to reach the intended negative boundary. Do not mask an earlier fixture error with a weaker assertion or treat default selection as execution of the complete on-demand module.

## Final diff and review status

The scoped source diff and local paired record are prepared under the current publication and merge authorization. Native regression and owner metadata checks pass. Publication is followed by exact-head hosted checks; integration requires their passing results. Parent gitlink and MRTS remain unchanged by this Framework patch.
