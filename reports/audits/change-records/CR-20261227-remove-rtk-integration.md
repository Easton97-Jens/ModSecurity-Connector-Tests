# CR-20261227-remove-rtk-integration

**Language:** English | [Deutsch](CR-20261227-remove-rtk-integration.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | CR-20261227-remove-rtk-integration |
| Date (UTC) | 2026-12-27 |
| Base revision | a91e1bcb4744e4f5f9f289d21a73c4a3e1c1780a |

## Motivation and problem statement

Remove the mandatory local command proxy at the user's request.

## Affected components and security boundaries

Framework-local command execution and the files listed under changed files and tests. The implementation retains the Parent and MRTS gitlink boundaries.

## Acceptance criteria

No active wrapper requirement or command dependency in the changed files; repository boundaries preserved.

## Alternatives considered

Not separately documented in the original delivery record.

## Implementation decision

Launch native commands directly, adjust executable argument indices and direct-process PID expectations, normalize current emitted Traefik driver copies while retaining original capture objects, and update the exact native helper digest. Deliver without Parent or MRTS gitlink changes.

## Changed files and tests

`AGENTS.md`, `.codex/`, `connector_suite/`, `modsecurity_test_framework/haproxy_h2_bundle.py`, `docs/`.

## Commands and results

Historical execution records belong in external delivery storage. This source record retains the command-execution and repository-boundary contract without storing run results.

## Security impact

The historical delivery used a user-authorized one-off exception when its scanner was unavailable. That earlier exception does not authorize exceptions for later work. Persistent security and CI controls remain governed by their current owners.

## Documentation and runtime evidence

No new host execution or exact-commit runtime acceptance.

## Checks not run

No new Secrets scan, tests, build, lint or CI/Quality-Gate verification for this upload, following the explicit current user instruction.

## Limitations and residual risk

MRTS remains read-only. Historical source capture objects retain their provenance. Structural configuration and inherited digest checks remain independent acceptance requirements; execution observations belong in external delivery storage.

Delivery is unverified; no merge or integrated Parent/Framework acceptance is claimed.

## Final diff and review status

Task-owned changes isolated in a separate delivery worktree. Existing unrelated changes remain in the original checkout. Upload targets a new task branch; no merge is authorized.

