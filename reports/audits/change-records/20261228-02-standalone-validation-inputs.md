# Change record: standalone validation inputs

**Language:** English | [Deutsch](20261228-02-standalone-validation-inputs.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | 20261228-02-standalone-validation-inputs |
| UTC date | 2026-12-28 |
| Framework base revision | `6b0c4799a9e879434b6ecedcdfcd2a7a2b9688e9` |
| Issue or pull request | Framework draft PR #2 |

## Motivation and problem statement

Direct execution of the workflow checker must locate its Framework package without an inherited `PYTHONPATH`. The HTTP request-stream fixture must implement the selected Product callback interface so that native analysis can compile the maintained test source.

## Affected components and security boundaries

The Framework owns the checker, its launch regression and the native test callback adapter. The Product callback declaration remains the interface authority. The workflow contracts, source inventory and compiler warning policy retain their existing checks.

## Acceptance criteria

Run the checker from an unrelated working directory with `PYTHONPATH` removed and Python safe-path mode enabled. Compile the native fixture with the selected Product headers and exercise its existing request-stream scenarios.

## Alternatives considered

The checker can derive its package directory from its own file. This avoids requiring a caller-specific environment setup. The fixture follows the same callback adapter pattern as the existing companion fixtures.

## Implementation decision

Add the checker-owned repository directory to its import path. Strengthen its existing subprocess regression. Adapt the struct-based callback to the existing fixture helper without changing its assertions or transaction ownership handling.

Include the Product's mode-name, request-event preparation and companion-report
functions in the maintained HAProxy host projection. Keep the fixture's native
P2-event boundary explicit: an unexpected call fails rather than inventing an
engine event. Remove the obsolete private-reference helper and its unreachable
skip branches from the checker; active action/source checks remain in force.

## Changed files and tests

`ci/checks/security/check-ci-security-contract.py`, `tests/ci_security/test_ci_security_contract.py` and `connector_suite/modsecurity_connector_tests/engine_http_request_stream_test.c`. Source-bound metadata is refreshed through its owning generators.

The follow-up also changes `ci/checks/analysis/native-cfamily-recipes.py` and
`connector_suite/modsecurity_connector_tests/haproxy_i10_host_caller_test.c`.

## Commands and results

Validation commands: the workflow checker, `python -B -m unittest tests.ci_security.test_ci_security_contract -v` and the existing `test_genuine_http_service_large_request_before_companion_handoff` method in `test_engine_response_limits`. Execution results and compiler diagnostics belong in external task storage and delivery checks.

Additional validation selects the existing productive HAProxy host-caller
method, the ordinary native C-family compile and the CI-security suite. These
checks do not start a historical host campaign.

## Security impact

These are validation launch and fixture API compatibility corrections. No scanner rule, inventory member, warning requirement or Product runtime implementation is changed.

## Documentation and runtime evidence

This paired record describes the Framework source changes. The native fixture scenarios do not establish connector host acceptance or production readiness.

## Checks not run

Connector host qualification and historical I12 campaigns are outside this correction.

## Limitations and residual risk

Successful compilation is a prerequisite for native analysis. Scanner completion and the applicable Quality Gate require their own current-head checks.

## Final diff and review status

Deliver as a normal follow-up commit in the existing draft PR after focused validation. Keep logs, observed results and generated build artifacts outside both product repositories. The PR remains unmerged.
