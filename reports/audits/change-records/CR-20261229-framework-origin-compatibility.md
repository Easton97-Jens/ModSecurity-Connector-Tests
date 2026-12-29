# Framework workflow origin compatibility

**Language:** English | [Deutsch](CR-20261229-framework-origin-compatibility.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | CR-20261229-framework-origin-compatibility |
| UTC date | 2026-12-29 |
| Framework base revision | `703716fb0c6e5404ff497bc813d6aeb67ab625d4` |
| Issue or pull request | Independent Framework candidate; delivery is tracked externally |

## Motivation and problem statement

Connector callers using `Easton97-Jens/ModSecurity-Connector-Tests/` need the
same offline source expansion as callers using
`Easton97-Jens/ModSecurity-test-Framework/`. Otherwise checks can inspect the
thin caller without its pinned action or reusable-workflow implementation.

## Affected components and security boundaries

The Framework workflow reader and its existing connector-adapter tests own
this compatibility change. Repository names, action paths, reusable-workflow
paths, revision identity and caller contracts remain explicit allowlists.
The separately frozen private Sonar role keeps its original exact identity.

## Acceptance criteria

Both ordinary repository identities produce the same expanded source.
Wrong revisions, foreign paths, traversal, skipped execution, invalid input
bindings and changed protected-job permissions must still be rejected.
Existing execution selectors and case definitions remain unchanged.

## Alternatives considered

A caller-only rewrite leaves offline checks unable to read the new origin.
An arbitrary owner parameter would widen the accepted source boundary.
Importing the separate Sonar migration would couple unrelated delivery work.
Two fixed ordinary repository identities preserve the existing contract.

## Implementation decision

Use a closed tuple for ordinary owner detection and regular-expression
construction. Continue enforcing exact revision and complete caller
validation. Preserve the legacy owner constant used by the frozen Sonar role.

## Changed files and tests

`modsecurity_test_framework/workflow_sources.py` supplies the compatibility
mapping. `tests/connector_adapter/test_workflow_sources.py` adds equivalent
action expansion, rejected action/input variants, protected expansion and
permission regression cases. Existing tests remain intact.

Construct changed caller inputs before entering the expected-exception scope,
so that scope contains only the workflow expansion being tested.

The inventory maintenance owner refreshes only the two existing source digest
slots. The archive generator describes the current retained definitions,
including earlier source changes that were absent from the committed archive.
It does not activate specialist tests or record their execution.

## Commands and results

Validation uses the existing workflow-source test module,
`update-inventory-bindings.py --check`, `update-test-archive.py --check`, the
repository documentation checks and `git diff --check`. Actual run results,
logs, measurements and delivery receipts are retained outside this repository
under the maintainer's evidence policy.

## Security impact

The compatibility mapping retains the closed source and permission contracts.
The new repository name does not authorize an additional private Sonar role.
This record makes no vulnerability or runtime security qualification claim.

## Documentation and runtime evidence

This English/German record documents the source-reading contract. Connector
runtime evidence and production promotion are separate requirements. No host
runtime evidence is embedded in the repository.

## Checks not run

Historical I12 host campaigns, MRTS tasks and connector production acceptance
are outside this Framework compatibility change. Public CI is evaluated only
after a separately authorized publication.

## Limitations and residual risk

Supporting the new name does not move the Parent gitlink, publish a callee
revision or make a caller select this Framework revision. Those independent
integration decisions remain necessary. Static archive maintenance does not
establish that an archived specialist definition was executed or passed.

## Final diff and review status

The candidate is maintained on its own Framework branch. It does not merge
the separate Sonar migration. Commit, review and delivery status are tracked
outside the repository; integration and Parent gitlink changes require their
own authority.
