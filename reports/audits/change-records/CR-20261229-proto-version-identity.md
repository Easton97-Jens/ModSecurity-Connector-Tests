# Complete Go proto version identity

**Language:** English | [Deutsch](CR-20261229-proto-version-identity.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | CR-20261229-proto-version-identity |
| UTC date | 2026-12-29 |
| Framework base revision | `6caaf56832dd847953fbf033b6924d6360ba83f6` |
| Issue or pull request | Independent Framework contract candidate; delivery is tracked externally |

## Motivation and problem statement

The dependency contract must compare the complete Envoy proto module version
with the Parent's declared lock. A stable-version tuple cannot represent the
pinned Go pseudo-version's timestamp and revision suffix.

## Affected components and security boundaries

The existing CI-security workflow test module owns this static contract. The
Parent owns its module and declared pin. Existing stable minimum versions for
the other registered dependencies remain required.

## Acceptance criteria

Preserve complete module versions in single-line and block requirements.
Reject a shortened proto identity, a different revision, a below-floor security
dependency or a prerelease substituted for a required stable security release.

## Alternatives considered

Dropping the pseudo-version suffix loses dependency identity. Changing an
already selected Go dependency solely to suit a static tuple parser would
couple an unrelated dependency change to this correction.

## Implementation decision

The test helper retains complete version strings. The proto lock compares that
exact string. Stable security-floor checks separately require stable numeric
versions before comparing their numeric components.

## Changed files and tests

`connector_suite/modsecurity_connector_tests/test_ci_security_workflows.py`
updates the helper and existing dependency-floor method, and adds a regression
for complete stable and pseudo-version identities. Source metadata is maintained
through the existing binding/archive owners without changing case selection.

## Commands and results

Qualification uses the focused existing dependency-floor test, the complete
identity regression, negative identity/floor controls, the relevant source
checks, binding/archive checks, documentation checks and `git diff --check`.
Actual results and run artifacts remain outside the repository.

## Security impact

Exact proto identity and stable dependency floors are independent requirements.
The correction preserves both. No dependency, floor, scanner rule or runtime
capability changes here.

## Documentation and runtime evidence

This English/German record documents the test contract. Static dependency
validation is separate from connector build, host and production acceptance.

## Checks not run

Historical I12 campaigns, MRTS tasks and production acceptance are outside this
Framework-only correction. Hosted validation follows authorized publication.

## Limitations and residual risk

The Parent must separately keep its declared proto pin equal to its module.
This helper inventories supported require directives; the Go toolchain remains
responsible for full module syntax, checksum and build validation.

## Final diff and review status

The candidate uses its own Framework branch. It changes no Parent source,
gitlink or separate Sonar migration. Delivery status is tracked externally.
