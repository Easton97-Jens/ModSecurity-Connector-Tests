# Change record

**Language:** English | [Deutsch](20261129-04-nginx-h1-native-evidence.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | 20261129-04-nginx-h1-native-evidence |
| UTC date | 2026-11-29 |
| Framework base revision | `e25df0d9b7f22a310ffb097b9ccdaf4a931158d6` |
| Issue or pull request | Follow-up to [Framework PR #197](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/197) |

## Motivation and problem statement
PR #197 fixes the private result stream. The launcher also had to make the new host-work ancestor traversable.

## Affected components and security boundaries

This change covers the No-CRS lifecycle entry point, collector, startup receipt schema and canonical bundle validator. Worker traversal, private result streams and retained process evidence are distinct boundaries.

## Acceptance criteria

- The fresh H1 host-work directory is traversable without being listable by the worker.
- The successful compound startup receipt binds both native invocations to the retained config, captures and master PID. Historical startup receipts without both optional objects remain valid.

## Alternatives considered

Preparing directories ad hoc at launch made the outcome depend on caller setup. The Framework now sets the required modes at creation and keeps its native dispatcher guard active.

## Implementation decision
Create the owned host-work parent with `0711`. PR #197 creates the private result stream atomically. Retain a paired parser and startup receipt for `valid_rules_file`, including bounded startup captures. PR #197 supplies the producer-side P3 identity binding.

## Changed files and tests

The runner and collector changes include regressions for the raw-run path boundary and the compound configtest receipt. The active inventory refresh changes three source digests. The test selection remains identical. The regenerated specialist archive passes its native check.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

- `make test-makefile-contract check-no-crs-catalog`
- `make test-contract-api`
- `make check-documentation`

## Security impact

Worker state and private diagnostics retain their access checks. The existing native append guard still rejects a nonprivate result stream. Changed startup arguments, master PID and capture digests are rejected.

## Documentation and runtime evidence
On those retained inputs, the private candidate retained and rehashed 12 startup artifacts. That run ended before canonical finalization.

## Checks not run

A fresh complete native Lifecycle requires a clean Framework commit and the matching Parent pin. The local Sonar precheck was suspended for this task. Hosted checks use the repository workflows.

## Limitations and residual risk

The affected host tests and evidence replay do not establish final H1 acceptance. A complete managed run on a matching source tuple remains necessary.

## Final diff and review status
The reviewed diff is scoped to Framework NGINX and its tests, bound inventory sources and this paired record.
