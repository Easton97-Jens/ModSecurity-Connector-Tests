# Sonar parser and exception-test follow-up

**Language:** English | [Deutsch](20261108-03-sonar-parser-exception-followup.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | 20261108-03-sonar-parser-exception-followup |
| UTC | 2026-11-08 |

Framework base: `2fefbf6e91bbd910c7447f80fe84c54d3f295f49`.
Scope: local source preparation for [Draft PR #169](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/169).

## Motivation and problem statement

The follow-up source changes address the Common shell permission-check
representation and isolate the expected exception call. A gate status does not
establish complete parser coverage; analyzer results require external evidence.

## Affected components and security boundaries

Framework owns `ci/lib/common.sh`, `connector_suite/modsecurity_connector_tests/test_ci_security_workflows.py` and `tests/ci_security/test_five_connector_with_crs_no_mrts_contract.py`, plus native inventory/archive postimages and this paired record. The Host Git and fresh private-directory trust checks retain their ownership, file-type and permission boundaries. Parent orchestration, delivery and Gitlink updates remain separate; no MRTS product or test source is changed.

## Acceptance criteria

Preserve the exact 022 and 077 permission decisions and status 77 for rejected input. Keep the valid workflow expansion outside the exception assertion and reject its manipulated SHA. Require current-source regression results and a fresh hosted readback before claiming finding or parser closure.

## Alternatives considered

Removing permission checks, broadening accepted modes, suppressing rules, reducing analysis scope or weakening the Gate would invalidate the contract. Moving multiple potentially failing calls into the expected-exception block would weaken the negative control.

## Implementation decision

Use validated octal-digit patterns for both permission masks, with explicit no-op default branches. The 022 mask rejects write bits in group/other digits; the 077 mask rejects any group/other access. Calculate mutation inputs before the assertion. Keep only `expand_workflow_source` inside the expected `WorkflowSourceError` block, after a separate valid expansion.

The FIFO-rejection fixture requires nonblocking reads. A strict first `bootstrap-ready` message now separates a bounded ten-second startup from the unchanged two-second ready, one-second result and one-second join budgets. All read-only/nonblocking flags, regular-file rejection, natural child exit zero for a PASS and cleanup checks remain required.

## Changed files and tests

Reviewed source SHA256 values are `404d38eed61418f8d5c096ed4539c9a80c35af2cf84eccd7ee4a057235a43779` for Common and `f6230a3f205c4f33f3900461bec50751d467c866f4dd3ca60a8ad7dc3f62e66c` for the workflow test. The FIFO test source SHA256 is `0bdeeedbfaa6a7f5a6aad47eb4b2d73fa4c2618855774e5e77a6358bb9eb104e`. Subsequent edits require renewed binding and verification.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

- `modsecurity_connector_tests.test_ci_security_workflows.CiSecurityWorkflowTest.test_all_remote_actions_are_immutable_sha_pins`

## Security impact

Invalid modes, untrusted ownership and unsafe existing paths remain rejected. These changes introduce no credential mutation, scanner exception, source exclusion, Gate change or merge.

## Documentation and runtime evidence

Private review artifacts are under `$RUN_ROOT/followup-review/`; receipts are under `$EVIDENCE_ROOT/followup-review/`: `validation.json`, `workflow-control.log`, `report.de.md` and `secrets-selection-incident.json`. The resolved missing-file selection incident involved no content access between failure and successful recovery. Additional source-bound receipts are `$EVIDENCE_ROOT/followup-source/full48-python3152.json`, `native-generator-exact-diff.json` and `$EVIDENCE_ROOT/quick-check/fifo-bootstrap-closure/fifo-bootstrap-local-closeout.json`. No service or runtime acceptance campaign was started.

## Checks not run
Fresh hosted Ruff and Sonar checks for the formatting follow-up described below remain pending. Final published-pair verification and the complete acceptance campaign remain **NOT_RUN**.

## Limitations and residual risk

Native equivalence does not prove hosted parser or finding closure. FIFO/JSON analysis gaps and other independently reported analyzer limitations remain open until separately verified. A passing base Gate cannot certify these modified sources.

## Final diff and review status
This record describes verified local preparation and does not declare overall readiness. The coordinator owns final checks, native metadata generation, EN/DE integration, ordinary Git delivery and exact-head hosted readback. Existing records remain historical.

Ruff 0.17.3 subsequently accepted lint but required four line-wrap corrections in the FIFO test. Those layouts preserve the complete file's Python AST, every expression, all critical timeout budgets and all method identities. The native inventory remains byte-identical; native archive regeneration changes only that test file's source hash. The completed native runtime run above is retained at its actual commit; an additional full runtime replay is not claimed for this AST-identical formatting change. Current-head hosted Ruff remains the required formatter proof.
