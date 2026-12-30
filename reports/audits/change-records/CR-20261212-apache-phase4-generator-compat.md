# Change record: CR-20261212-apache-phase4-generator-compat

**Language:** English | [Deutsch](CR-20261212-apache-phase4-generator-compat.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | CR-20261212-apache-phase4-generator-compat |
| UTC date | 2026-12-12; validation in progress |
| Initial Framework base revision | `fce679af0f968067d039a8a519848a27289d8415` |
| Issue or pull request | [PR #264](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/264), follow-up to merged [PR #256](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/256) |

## Motivation and problem statement

The configuration-reference generator described the new Apache Phase-4 output path unconditionally. The external Parent submodule-update workflow `48960087250` consequently rejected three generated references on the existing Parent master as stale, preventing the required dependency-first integration. The generator must describe the implementation in the selected Parent source checkout.

## Affected components and security boundaries

Framework-owned files are `connector_suite/modsecurity_connector_ci/checks/documentation/connector_config_reference.py`, `connector_suite/modsecurity_connector_tests/test_connector_config_reference.py`, the generated `connector_suite/reports/testing/test-selection-archive.generated.json`, and this English/German record pair. The boundary is source-derived documentation: recognized source must select the corresponding description, and unknown source must be rejected. Parent and MRTS changes are outside this Framework commit.

## Acceptance criteria

The original generator check must pass for both the existing external Parent master and the Apache product candidate, preserving their respective generated references. Tests must cover English/German descriptions, alternating source roots without shared-state mutation, and rejection of unknown, partial, duplicated, or reordered output paths. Full Framework checks, PR CI, Secrets review, and a completed SonarQube Cloud analysis with zero new PR issues and a green Quality Gate must pass before integration.

## Alternatives considered

Updating Parent generated references before its implementation changes would describe behavior absent from that source. Relaxing the generation check would remove the dependency validation. Selecting the description from the complete recognized source tail preserves the validation and supports both integration stages.

## Implementation decision

The generator removes C comments while preserving literals, recognizes one Apache output-filter function, and compares its complete prepare-to-finish tail with the old and new supported forms. The new form requires both the empty-brigade guard and the precommit completion branch in their expected order. Unknown forms raise an error. Each extraction overrides only its local option fields, preserving global metadata and both German translations.

## Changed files and tests

The generator adds source selection and restores the legacy German translation. Tests exercise both descriptions in both languages across alternating roots and reject malformed paths, including comment-only branches and duplicated filters. The original archive generator refreshed the generated test-selection archive for the two added tests; its original check passes.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

- `python -m unittest modsecurity_connector_tests.test_connector_config_reference -v`
- `make check-connector-config-reference`
- `make check-documentation`
- `make quick-check`
- `make lint`
- `make -o lint quick-check`

## Security impact

This change preserves rejection of unsupported source shapes and does not change connector execution or acceptance criteria. No security remediation is claimed. Negative tests cover false selection through comments, partial changes, and reordered output.

## Documentation and runtime evidence

This record has a matching German companion. The generator selects the existing English/German reference text appropriate to the selected source. No runtime evidence was collected for this isolated Framework follow-up; generator and unit results prove their respective layers only.

## Checks not run
The failure is retained as a local execution limit, not counted as a pass. Parent pin and host acceptance belong to the coordinating task.

## Limitations and residual risk

The recognized source tails are intentionally closed. Future output-filter changes require updating this documentation contract and its regression coverage. Host acceptance and integrated-master verification belong to the coordinating Apache closeout and remain separate requirements.

## Final diff and review status

The five-file PR diff, targeted results, generated archive and completed CI on `7c0ccf7b` were reviewed by the coordinator. This record update requires a new Secrets check, documentation check, final CI and exact-head Cloud review. No follow-up merge or integrated Parent result is claimed here.
