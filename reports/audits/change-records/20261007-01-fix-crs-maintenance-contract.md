# Change record

**Language:** English | [Deutsch](20261007-01-fix-crs-maintenance-contract.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | `20261007-01-fix-crs-maintenance-contract` |
| UTC date | 2026-10-07 |
| Framework base revision | `dd637f30b249e92274290df9c8507694a29874d9` |
| Issue or pull request | [Framework PR #136](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/136) |

## Motivation and problem statement
The CRS v4.30.0 update correctly synchronized canonical pins, fixture and
schemas. The validation preceding automated
maintenance PR publication omitted that test suite.
The broad native check then exposed a second missing derived view: the public
package catalog still held the previous CRS provenance.

## Affected components and security boundaries

Framework contract tests and candidate validation in
`.github/workflows/check-common-versions.yml`, plus its exact reviewed script
profile in `ci/checks/security/check-ci-security-contract.py`, canonical generated
view orchestration and the package catalog. Provenance validation, publisher
permissions, Action pins and exact publication path controls remain enforced.
The Parent gitlink and MRTS are unchanged.

## Acceptance criteria

- Reproduce the original failure and correct it through the test fix.
- A further synthetic CRS update passes the full portable suite after
  synchronization; stale fixture and schema data remain rejected.
- The public package catalog follows the synchronized CRS fixture and is
  checked, published and restored on failure with the other generated views.
- Failure of that suite prevents `validated=true` before publication.
- Record relevant local checks and CI for the new PR head.

## Alternatives considered

Replacing the historical literals would make the next update fail again.
Removing provenance checks would weaken a valid control.

## Implementation decision

Expectations follow the reviewed pins in `ci/lib/common.sh`. Each present CRS
schema constant is checked against those pins. The offline regression changes
the tag, commit and digest in an isolated copy, then uses the real synchronizer
and all 29 portable contract tests. Negative controls detect omitted
synchronization and schema drift. Candidate validation runs that suite under
`set -euo pipefail` before `validated=true`; a workflow test enforces ordering.
The CI security contract continues to compare that script exactly against its
reviewed profile, which includes the added suite.
Canonical maintenance regenerates and checks the public catalog after CRS view
synchronization. Only its exact generated path is added to the existing candidate
and publisher allowlists and transaction snapshots. The future-release regression
rejects a stale catalog and verifies fresh profile provenance; rollback coverage
checks restoration after a partially regenerated catalog fails validation.

## Changed files and tests

- `.github/workflows/check-common-versions.yml`
- `ci/checks/security/check-ci-security-contract.py`
- `ci/tools/canonical_maintenance.py`
- `modsecurity_test_framework/data/framework-contract-catalog.json`
- `docs/framework-contract-api.md` and its German companion
- `tests/ci_security/test_canonical_maintenance.py`
- `tests/ci_security/test_five_connector_with_crs_no_mrts_contract.py`
- `tests/ci_security/test_sync_crs_contract_views.py`
- `tests/ci_security/test_unified_common_maintenance_workflow.py`
- `tests/ci_security/test_ci_security_contract.py`
- this paired English/German Change Record

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

## Security impact

No security remediation; existing controls remain active. The additional gate
prevents publication of an invalid candidate.

## Documentation and runtime evidence

This paired record documents the correction. No new connector or lifecycle
runtime evidence is collected or inferred.

## Checks not run

Local Pyright cannot run because Node.js is unavailable. CI runs Pyright using
canonical Node.js. Local Python is 3.14.7; CI checks independently with canonical
Python 3.14.8.

## Limitations and residual risk
The full native lint run exposed the missing catalog after passing its earlier
targets. After regeneration, the API target and the resumed native checks pass;
New PR-head CI remains pending at commit preparation. The maintenance allowlist
adds only the derived catalog. Manual
test/record edits remain outside it. No merge or Parent gitlink update is
authorized.

## Final diff and review status

The final scoped diff and exact reviewed workflow hashes were independently
reviewed without material findings. Whitespace, documentation and relevant local
checks pass. The correction is prepared as a normal follow-up commit for PR #136;
fresh head-bound CI evidence will be reconciled in the PR and execution plan.
No secrets or raw sensitive material were recorded in this Change Record.
