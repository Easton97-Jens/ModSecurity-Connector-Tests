# Change record

**Language:** English | [Deutsch](20261009-42-nginx-early-mapper-event-evidence.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | 20261009-42-nginx-early-mapper-event-evidence |
| UTC date | 2026-10-09 |
| Framework base revision | b283851c1fd70a031832d2e95e10dfcc4bc4f068 |
| Issue or pull request | Draft Framework PR #137 follow-up |

## Motivation and problem statement

Real NGINX Common mapper failures occur before canonical request metadata is
recorded. Their source `protocol_error` therefore has empty `method` and `uri`,
while separately sealed access, fault, configuration and cleanup artifacts
bind the actual request and transaction. The bundle reader incorrectly
required the later access URI in the early event and could not retain genuine
R7 evidence.

## Affected components and security boundaries

The pure Common input-fault contract and strict NGINX native bundle reader.
Source authority, bytes, receipts, containment, revisions, status, worker
identity and cleanup boundaries remain unchanged.

## Acceptance criteria

Accept only an exact early `protocol_error` with empty-string method/URI and
the same transaction. Reject absent, nonempty, foreign, mistyped, duplicate or
misclassified events. Continue requiring exact access/fault/config/cleanup
correlation and `driver_exit_code == 0` before any Canonical projection.

## Alternatives considered

Populating the event from raw NGINX request data was rejected because the
Parent product explicitly limits this error path to already-recorded canonical
metadata. Omitting method/URI checks was rejected because it would broaden the
accepted shape.

## Implementation decision

Declare the two Common input-fault records' pre-mapping fields as exactly empty
in the pure helper and strict reader. Keep request/case identity in the already
authenticated transaction, access row, fixed configuration, own-worker fault
ledger and cleanup event. Never rewrite the retained source event.

## Changed files and tests

`tests/runners/nginx_common_input_faults.py`,
`tests/runners/nginx_native_operation_bundle.py`,
`tests/no_crs/test_nginx_common_input_faults.py`,
`tests/no_crs/test_nginx_native_operation_bundle.py`, and this paired record.
Positive controls cover both Required cases; negatives cover nonempty method
or URI plus existing identity, role, phase, rule, ordering, seal and path
mutations.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

- `make check-documentation`
- `make lint`

## Security impact

No validator is disabled. The accepted shape is narrowed to exact empty
strings and remains bound to immutable independent evidence. Security review
found an evidence-contract defect, not a validated vulnerability.

## Documentation and runtime evidence

This English/German Change Record pair documents the Framework contract. R7 is
retained Parent runtime FAIL evidence, not Framework PASS and not relabeled.
No post-fix hosted runtime has run.

## Checks not run

Remote CI/Sonar for the future commit, Parent gitlink integration, fresh build
and the 97-record lifecycle have not yet run. Ruff remains separately
unavailable and was not run.

## Limitations and residual risk

Unit and sealed-fixture success cannot prove NGINX runtime. The Parent selector
must be integrated with this reader, then fresh exact-source artifacts and real
Root/nobody requests must produce final Canonical evidence.

## Final diff and review status

Focused diff and independent code/security review found no actionable issue;
documentation, 405 no-CRS tests and correctly root-bound broad lint are green.
Final commit/push/readback and current-head remote quality status are pending.
No merge, history rewrite or MRTS change.
