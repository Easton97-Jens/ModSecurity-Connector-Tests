# Submodule updater repository identity contract

**Language:** English | [Deutsch](20261230-01-submodule-updater-origin-contract.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | 20261230-01-submodule-updater-origin-contract |
| UTC date | 2026-12-30 |
| Framework base revision | `f21c9332719d2fad3d697850e3bfbcb27e1c66fa` |
| Issue or pull request | `codex/submodule-origin-contract-v19` |

## Motivation and problem statement

The reusable updater contract and local Git fixtures assumed the original repository branch. The independent repositories require their own fixed identity while retaining compatibility with the original callers.

## Affected components and security boundaries

Framework workflow validation and local Git fixture construction change. Parent workflow delivery, its Framework gitlink and MRTS remain separate ownership boundaries.

## Acceptance criteria

Accept only the complete original or independent repository identity. Reject mixed or foreign identity values. Derive fixture branches and refs from the configured `DEFAULT_BRANCH` and `SUBMODULE_REF`; retain the existing author, ancestry and PR-state rejection cases. Preserve default selection.

## Alternatives considered

A single renamed identity and a reusable closed registry were considered. The closed registry preserves the original callers while representing the independent origin explicitly.

## Implementation decision

Derive the expected exact guard expressions from a fixed identity registry. Validate the candidate text without rewriting it. Build local Git histories and PR fixtures with their configured branch. Preserve existing test identities and keep the new repository-pair regression on demand.

## Changed files and tests

- `connector_suite/modsecurity_connector_tests/test_ci_security_workflows.py`
- `connector_suite/modsecurity_connector_tests/test_update_submodules_local_git.py`
- `connector_suite/config/testing/active-cases.json`
- `connector_suite/reports/testing/test-selection-archive.generated.json`
- `reports/audits/change-records/20261230-01-submodule-updater-origin-contract.md`
- `reports/audits/change-records/20261230-01-submodule-updater-origin-contract.de.md`

## Commands and results

With explicit Parent/Framework checkouts, Framework-owned Python completed the following regressions for both workflow identities. The native owners refreshed only existing digest slots and the retained definition archive; selection fields remained identical. Selected-source secret scanning and whitespace checks completed successfully. Outputs remain outside the repository.

```sh
ON_DEMAND_TESTS=1 python -m unittest -v \
  modsecurity_connector_tests.test_ci_security_workflows.CiSecurityWorkflowTest.test_submodule_updater_keeps_complete_repository_identity_pairs \
  modsecurity_connector_tests.test_ci_security_workflows.CiSecurityWorkflowTest.test_update_submodules_separates_validation_from_publishing \
  modsecurity_connector_tests.test_update_submodules_local_git
```

```sh
python connector_suite/modsecurity_connector_ci/tools/update-inventory-bindings.py --apply
python connector_suite/modsecurity_connector_ci/tools/update-inventory-bindings.py --check
python connector_suite/modsecurity_connector_ci/tools/update-test-archive.py
python connector_suite/modsecurity_connector_ci/tools/update-test-archive.py --check
git diff --check
```

## Security impact

The fixed repository admission contract remains closed. Wrong refs, foreign repositories, altered PR authors, invalid ancestry and publisher-state changes remain rejected by the existing regressions. Real GitHub publication was not exercised.

## Documentation and runtime evidence

This paired record documents the Framework validation change. It adds no connector host, performance or production evidence. Execution data stays outside version control.

## Checks not run

Hosted CI and Sonar for this private candidate require approved publication. Real GitHub App publication and Parent submodule integration were not performed.

## Limitations and residual risk

Local fixtures qualify the tested validation behavior. A live updater still needs its reviewed exact candidate and separate Parent delivery. This Framework change cannot authorize a merge or update a Parent gitlink.

The default Ruff profile retains existing `E402` and `E702` diagnostics on unchanged source lines. A comparison with the base confirms no new diagnostics; the separate names/import checks pass. Baseline style cleanup remains separate from this identity migration.

## Final diff and review status

The limited source changes and native metadata are reviewed privately, with source/base hashes verified before adoption. The active selection is unchanged. Publication and integration remain separately authorized actions.
