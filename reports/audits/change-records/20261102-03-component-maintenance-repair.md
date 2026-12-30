# Repair component maintenance imports and diagnostics

**Language:** English | [Deutsch](20261102-03-component-maintenance-repair.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | 20261102-03-component-maintenance-repair |
| UTC date | 2026-11-02 |
| Framework base revision | 67483d5140b531e77c12f8a32252f72bc889f8ee |
| Issue or pull request | Follow-up to Actions run 41403875624; task branch codex/component-maintenance-repair-20261102 |

## Motivation and problem statement
The common maintenance resolver launches the CRS view synchronizer directly.

## Affected components and security boundaries

Framework-owned generator imports, canonical maintenance diagnostics, and the
trusted workflow artifact boundary. Parent source, its Framework gitlink, and
MRTS are unchanged. Upstream diagnostic text must not become Markdown markup or
GitHub runner commands.

## Acceptance criteria

Direct CRS checks and writes work without `PYTHONPATH` from a separate data
directory. Failed generated checks retain the final exception cause. Reports
contain bounded, escaped reasons; logs disable command interpretation while
printing them. Failed resolver/reconciliation jobs retain their same-run plan
without allowing downstream publication.

## Alternatives considered

Setting `PYTHONPATH` only in the initial job leaves other direct callers exposed.
Installing the package adds an unnecessary prerequisite. Ignoring generated-check
failures would weaken the existing contract and was rejected.

## Implementation decision
Bootstrap the trusted package path from the resolved script location, independently
of `--root`. Escape
bounded diagnostic text and print the report between unpredictable runner
stop/resume markers. Upload the run-and-attempt-bound plan with `!cancelled()`;
resolver exit codes, digest checks, permissions and downstream gates are retained.
The security checker requires the exact reviewed resolver-body digest and the
exact failure-retention condition; removing command guards or changing the
artifact condition remains a contract violation.

## Changed files and tests

- `ci/tools/sync-crs-contract-views.py` and its existing real-subprocess tests.
- `ci/tools/canonical_maintenance.py` and `tests/ci_security/test_canonical_maintenance.py`.
- `.github/workflows/check-common-versions.yml` and `tests/ci_security/test_unified_common_maintenance_workflow.py`.
- `ci/checks/security/check-ci-security-contract.py` and `tests/ci_security/test_ci_security_contract.py` bind the reviewed workflow profile and reject altered retention/command guards.
- `docs/github-actions-workflow-security.md` / `docs/github-actions-workflow-security.de.md` and this record pair.

The import regression removes `PYTHONPATH` and runs from the fixture directory.
Diagnostics coverage includes a long traceback, HTML/Markdown/control text, and
execution of the workflow's report block with a fatal exit and command-like text.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

## Security impact
The import source is the trusted script checkout rather than caller-selected
contract data. Newly displayed reasons are bounded and escaped; log command
processing is disabled around the report. No secret values, complete logs,
credentials, or payloads were added.

## Documentation and runtime evidence

Updated the paired workflow security guide and this record pair. Real local
subprocess execution proves the import correction. No connector runtime or hosted
maintenance publication evidence is claimed; the original checkout and gitlinks
remain unchanged.

## Checks not run

No live publishing maintenance workflow was dispatched. Full connector builds and
historical runtime matrices are outside this CI-helper change. Hosted PR checks
and applicable quality gates are separate delivery evidence.

## Limitations and residual risk

Upstream API availability can still block a plan. Earlier anonymous online
inspection reached a GitHub rate limit; deterministic local checks do not prove
live upstream availability or successful publication. Cancelled runs do not
guarantee artifact upload.

## Final diff and review status
This
record contains no claim of merge, hosted qualification, or automatic publication.
