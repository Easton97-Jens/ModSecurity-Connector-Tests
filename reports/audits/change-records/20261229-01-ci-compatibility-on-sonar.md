# CI compatibility on the Sonar migration base

**Language:** English | [Deutsch](20261229-01-ci-compatibility-on-sonar.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | 20261229-01-ci-compatibility-on-sonar |
| UTC date | 2026-12-29 |
| Framework base revision | fb73036cf66b0389609fbe83144a3196de47a819 |
| Issue or pull request | Framework delivery branch `codex/framework-ci-compatible-sonar` |

## Motivation and problem statement

The repository-origin and Go module identity corrections were developed on a
different base from the Sonar migration. This composition makes both behaviors
available together while retaining the migrated scanner implementation.

## Affected components and security boundaries

Framework workflow source composition and dependency-contract tests change.
Parent implementations, the Parent gitlink and MRTS are separate delivery units.
The immutable Sonar payload, scanner admission and runtime contract stay exact.

## Acceptance criteria

Both named Framework origins resolve the same pinned ordinary test source.
Wrong revisions, foreign paths, execution changes and permission changes remain
rejected. Go requirements retain their complete version identity. Automatic
test selection remains unchanged, and generated source bindings are current.

## Alternatives considered

Replacing the Sonar branch with the older compatibility branch would lose the
migration. Changing the Parent gitlink would mix delivery units. The limited
Framework composition preserves the reviewed behaviors of both source lines.

## Implementation decision

Keep the current repository as the primary origin and add the legacy repository
as a closed alias for ordinary action and reusable-workflow composition. Preserve
the existing exact Sonar-role checks. Compare complete Go module versions,
including prerelease suffixes; retain stable security-floor checks.

Keep runtime-step admission in a separate small helper so ordinary action edit
collection stays readable. The helper retains the same exact owner mapping,
workflow identity and reviewed runtime contract. Its call precedes ordinary
action expansion, including jobs without Framework action calls.
Use one constant for the unchanged Sonar workflow filename across payload
loading and admission checks.

## Changed files and tests

`modsecurity_test_framework/workflow_sources.py` recognizes both explicit origins.
`tests/connector_adapter/test_workflow_sources.py` exercises legacy-origin
composition and rejects changed pins, paths, execution and permissions.
`connector_suite/modsecurity_connector_tests/test_ci_security_workflows.py`
retains complete module identities. Native owner tools regenerate the existing
inventory bindings and definition archive without activating definitions.
An on-demand regression rejects misplaced runtime markers and token-bearing
steps for wrong workflow/job identities and incomplete reviewed-runtime shapes.

## Commands and results

Framework-owned Python ran the workflow-source regressions and focused Go
requirement tests successfully. The complete current Framework Sonar contract
and fail-closed mutations also passed. Repository-wide undefined-name and
unused-import checks, native inventory/archive checks and `git diff --check`
passed. Run output is retained outside the repository. Parent integration is a
separate prerequisite and is not included in this completion claim.
The focused workflow-source and complete runtime-contract regressions also
cover the admission-helper extraction and its unchanged rejection behavior.

## Security impact

This composes previously published compatibility corrections. No scanner
suppression, permission expansion, secret transport change or new security
remediation is introduced. Existing immutable-source and execution guards remain
enforced. Runtime connector safety is outside this Framework-only change.

## Documentation and runtime evidence

This paired Change Record documents the composition and delivery boundary.
No connector runtime, performance measurements or production evidence is added.

## Checks not run

The composition and admission-helper refactor are tracked in Framework PR #6.
A remote CI/Sonar analysis of the subsequent filename-constant cleanup still
requires publication.
Connector host acceptance and Parent submodule integration require separate work.

## Limitations and residual risk

Focused Framework checks do not certify Parent workflows or connector behavior.
The Parent migration and dedicated submodule handoff remain independent delivery
dependencies. This composition does not authorize integration or release.

## Final diff and review status

The limited source diff and owner-generated metadata were reviewed privately.
The active selection is unchanged. Integration requires separate authorization;
the delivery revision and remote checks are tracked in the Framework pull request.
