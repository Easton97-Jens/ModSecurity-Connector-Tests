# Change record

**Language:** English | [Deutsch](20261009-45-nginx-timeout-event-separation.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | 20261009-45-nginx-timeout-event-separation |
| UTC date | 2026-10-09 |
| Framework base revision | 567d36acc010a68882462b5ffe23b9e94bff5d73 |
| Issue or pull request | Draft Framework PR #137 follow-up |

## Motivation and problem statement

Early Engine-return telemetry and later terminal host action have different emission points. The validator must check each against the fields available at its own boundary.

## Affected components and security boundaries

The reusable NGINX lifecycle sequence validator and its Engine-budget tests.
The Required selection remains 97. Source authority, receipts, event identity,
monotonic timing, wire evidence, Root/nobody roles and cleanup remain required.
Parent product code and MRTS are unchanged by this Framework change.

## Acceptance criteria

Validate early timing telemetry and later terminal host action according to
their respective emission points. Require the same phase, transaction, URI,
technical timeout classification and empty rule identity in both events.
Reject missing, duplicate, foreign or mismatched events, invalid budget
measurements and incorrect terminal stage, commitment, status or abort facts.

## Alternatives considered

Copying terminal host-action fields into the early measurement would invent
facts that were unavailable at its emission point. Dropping event identity or
terminal action checks would hide mismatches. Neither approach is used.

## Implementation decision

Keep shared identity and classification checks for both events. Check the
measurement against its initialized transport defaults and actual measured
Engine return. Check the terminal timeout event separately for its required
stage and final host action. Phase 1 retains a complete HTTP 504 response;
Phase 4 retains the already visible HTTP 200 and connection abort after commit.
The admitted event shape requires Engine return 1 and an incomplete rejected phase.

## Changed files and tests

`tests/runners/nginx_lifecycle_sequence.py`,
`tests/no_crs/test_nginx_engine_budget_sequence.py`, and this paired record.
Regression fixtures represent the observed separation of the two events.
Negative controls mutate shared identity, early transport defaults and required
terminal fields independently in both phases.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

Existing command examples without recorded outcomes:

```text
env PYTHONDONTWRITEBYTECODE=1 "${FRAMEWORK_PYTHON}" -m unittest tests.no_crs.test_nginx_engine_budget_sequence -v
```

```text
env PYTHONDONTWRITEBYTECODE=1 "${FRAMEWORK_PYTHON}" -m unittest tests.no_crs.test_nginx_engine_budget_sequence tests.no_crs.test_nginx_native_operation_projection tests.no_crs.test_nginx_native_operation_bundle tests.no_crs.test_nginx_lifecycle_sequence -q
```

```text
make lint PYTHON="${FRAMEWORK_PYTHON}" FRAMEWORK_ROOT="${FRAMEWORK_WORKTREE}" CONNECTOR_ROOT="${FRAMEWORK_WORKTREE}" OUTPUT_ROOT="${FRAMEWORK_WORKTREE}" BUILD_ROOT="${TASK_ROOT}/build" TMP_ROOT="${TASK_ROOT}/tmp" LOG_ROOT="${TASK_ROOT}/logs" MRTS_BUILD_ROOT="${TASK_ROOT}/mrts" SOURCE_ROOT="${TASK_ROOT}/source" EVIDENCE_ROOT="${TASK_ROOT}/evidence" CI_ROOT="${FRAMEWORK_WORKTREE}/ci"
```

```text
make test-no-crs-contract PYTHON="${FRAMEWORK_PYTHON}" FRAMEWORK_ROOT="${FRAMEWORK_WORKTREE}" CONNECTOR_ROOT="${FRAMEWORK_WORKTREE}" OUTPUT_ROOT="${FRAMEWORK_WORKTREE}" BUILD_ROOT="${TASK_ROOT}/build" TMP_ROOT="${TASK_ROOT}/tmp" LOG_ROOT="${TASK_ROOT}/logs" MRTS_BUILD_ROOT="${TASK_ROOT}/mrts" SOURCE_ROOT="${TASK_ROOT}/source" EVIDENCE_ROOT="${TASK_ROOT}/evidence" CI_ROOT="${FRAMEWORK_WORKTREE}/ci"
```

- `make check-documentation PYTHON="${FRAMEWORK_PYTHON}"`

## Security impact

No validator or authority guard is disabled. Early telemetry cannot claim
later terminal action, and terminal evidence must still prove the required
host result. Required records continue to need genuine runtime evidence.

## Documentation and runtime evidence

This English/German Change Record pair documents the event contract. No
runtime evidence is synthesized or relabeled. Historical event validation by a changed helper does not establish a fresh source-bound lifecycle result.

## Checks not run

Fresh runtime, Canonical finalization, remote CI/Sonar and Parent gitlink
integration remain pending.

## Limitations and residual risk

Unit fixtures and read-only rechecks cannot replace a fresh Root/nobody run.
The independent Phase-4 body-reject issue remains outside this change. No
overall E2E PASS is established by the focused tests.

## Final diff and review status

Technical event boundaries and original negative controls remain intact. Actual RED/GREEN, contract, lint, documentation and whitespace results are retained externally. This documentation implies no merge, history rewrite or MRTS change; secrets, request bodies and sensitive raw payloads do not belong here.
