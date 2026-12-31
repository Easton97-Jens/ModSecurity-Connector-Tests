# Change Record: CR-20261230-haproxy-report-output-context

**Language:** English | [Deutsch](CR-20261230-haproxy-report-output-context.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | CR-20261230-haproxy-report-output-context |
| Date (UTC) | 2026-12-30 |
| Base revision | `a8590baf47076afab54a75e929594466d04a8f45` |

## Motivation and problem statement

The HAProxy with-CRS/no-MRTS invocation starts with a clean environment. Its
selected external report directory must remain available to the existing
runtime report-root preflight after that transition.

## Affected components and security boundaries

Framework owns the profile action, current-source admission and its regression
tests. Parent owns connector code and its separate Framework handoff. MRTS
remains uninitialized and unchanged.

## Acceptance criteria

Derive the report directory from the already bound build root, require the
outer selection to match it, and pass that exact directory into the clean
environment. Missing, mismatched, source-internal and symlink roots must fail.
Keep the existing ownership, mode and non-following path checks.

## Alternatives considered

Use the existing explicit external-root contract. Inheriting the ambient
environment or changing the output validator is unnecessary.

## Implementation decision

Carry the derived `runtime-component-reports` directory through the existing
HAProxy environment allowlist. Preserve namespace, identity, capability,
interpreter and revision boundaries. Renew the exact current action digest
under the unchanged immutable migration anchor.

## Changed files and tests

The profile action, current-source amendment, existing pin-regression module,
this record pair and owner-generated source bindings. Transport regressions
execute the actual environment assignments with the unchanged output validator.
Automatic test selection is unchanged.

## Commands and results

Required checks include the complete `tests.ci_security.test_connector_action_pins`
module, the profile contract, native documentation checks, source lint and
`ci/tools/sync-maintenance-test-views.py --write` followed by `--check`.
Execution receipts and results remain outside Git. Hosted checks must certify
the published head before integration.

## Security impact

The selected path is bound more explicitly across the existing clean
environment. The validator, permissions, source scope, scanner gates and
credential boundaries remain unchanged.

## Documentation and runtime evidence

This paired record documents environment propagation. The focused transport
checks do not qualify privilege isolation, a host runtime or production use.

## Checks not run

Full connector host and release campaigns are separate requirements. Current
published-head CI and Sonar remain necessary after delivery.

## Limitations and residual risk

Parent must separately adopt the verified official Framework revision.
Subsequent runtime stages retain their own acceptance requirements.

## Final diff and review status

Only Framework-owned files are in scope. Preserve the immutable source
authority and all validation functions; regenerate derived bindings through
their owner. No Parent gitlink or MRTS source change is included.
