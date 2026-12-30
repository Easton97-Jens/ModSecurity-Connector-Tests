# Change record

**Language:** English | [Deutsch](20261115-01-sonarcloud-framework-repairs.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | 20261115-01-sonarcloud-framework-repairs |
| UTC date | 2026-11-15 |
| Framework base revision | e4762167bed1ec6a28f7a207c8fb5b9ec258656a |
| Issue or pull request | Task branch `codex/framework-sonar-repair-20261115`; PR creation follows the initial commit |

## Motivation and problem statement
Analysis `f1f25af4-6af9-4df5-8b96-5a0645ac66cd`, dated `2026-11-14T23:21:13Z`, covers `452f7fc7ca1d9c44c9e768cef565f52882a40e2d`. Only the MRTS gitlink differs from the base revision; reported Framework source is identical.

## Affected components and security boundaries

Framework parser/runner helpers, private test-client filenames, qualification evidence input admission, shell guards, OSV result routing and report formatting. Parent source, its existing changes/gitlink, and MRTS remain unchanged by this task. Repairs do not establish connector runtime qualification.

## Acceptance criteria

Inventory every issue against current source; repair demonstrated defects and applicable maintainability findings without weakening analyzer scope, validation or gates; preserve valid behavior and ASCII protocol semantics; prove path rejection and legitimate receipts; review the combined diff and paired documentation. Fresh Cloud clearance and disposition of candidate false positives remain separate, unperformed external steps.

## Alternatives considered

No rule disablement, broad exclusion, `NOSONAR`, forced HTTPS rewrite or removal of required Python parentheses. Existing HTTPS servers remain intact. Trusted operator-selected CLI roots retain their contract. An isolated worktree preserves the original checkouts.

## Implementation decision

Two Traefik clients now accept only a bounded filename component before any filesystem/network use. Patched lighttpd proposal input JSON uses the existing `read_json()` / `evidence_path()` admission boundary. Pure helper extraction reduces parser/runner complexity, regex use retains ASCII digits, repeated values become constants, and exception/collection handling is simplified. Nine shell default branches explicitly preserve successful fallthrough. OSV passes its result path into the attempt helper and binds it locally, retaining the exact scanner command and retry contract. Report lines retain their order through one `extend()`.

## Changed files and tests

- `connector_suite/adapters/traefik/harness/i12/native/client.py`, `connector_suite/adapters/traefik/harness/i12_auth/client.py` and `connector_suite/modsecurity_connector_ci/runtime/lifecycle/i12/lighttpd/patched_qualification.py`.
- Runner modules: `nginx_lifecycle_sequence.py`, `nginx_native_operation_bundle.py`, `nginx_native_operation_contract.py`, `runner_core.py`, `nginx_event_boundary_operations.py`, `nginx_http11_framing.py`, `nginx_mime_operations.py`, `nginx_native_operation_projection.py`, `nginx_phase4_operations.py`, `nginx_raw_h1.py` under `tests/runners/`.
- `tests/normalizers/integrity_hash_chain_normalizer.py`, `tests/security_regression/git_provenance_test_support.py`, `ci/lib/common.sh`, `.github/workflows/ci-security-osv.yml`, `ci/reporting/generate-case-matrix.py`.
- New focused `tests/security_regression/test_sonar_path_boundaries.py`; seven methods cover 15 expanded scenarios. Existing active-inventory selection is unchanged.
- This English/German Change Record pair. Generated reports are not edited.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

## Security impact

Technical assessments remain individually bound to their source boundaries. JSON content must not redirect a fixed output filename. Snapshot `--build-root` intentionally selects local input and has no private input allowlist; none may be inferred from separately constrained report output. A future privileged service with untrusted CLI input would require its own contract. Python parentheses required for precedence remain intact. Actual scanner inventories and disposition readbacks are retained externally; this documentation applies no new classification or Cloud change.

## Documentation and runtime evidence

Only this paired Change Record changes reader-facing documentation. No host runtime, full lifecycle, matrix or historical I12 qualification was run. Focused tests exercise parser behavior and path admission only. No Parent integration or MRTS change is implied.

## Checks not run

Fresh complete Sonar analysis belongs to existing CI. On 2026-11-15 the user authorized commit, push and Draft PR for this reviewed task branch; Cloud disposition and merge are outside that approval. Current delivery and analysis evidence is recorded in the task plan and PR after publication. The local aggregate/agentic scanner and Sonar MCP were not used. Ruff is absent from the Framework environment; no package was installed. Full `make lint` expands unrelated suites and was replaced by scoped validation. The configured Framework venv reports Python 3.14.4 while `.python-version` pins 3.15.2; exact pinned-interpreter CI remains unverified. No toolchain/dependency files were changed.

## Limitations and residual risk

Local source corrections, independent technical review recommendations and server dispositions remain separate. Only a matching new Cloud analysis can confirm rule resolution or current gates. Bounded scenario definitions do not establish repository-wide technical enforcement of active inventory admission. Uncertain assessments remain open; no new blanket false-positive classification is applied. Actual finding counts and earlier analysis states are retained externally.

## Final diff and review status
Local task branch `codex/framework-sonar-repair-20261115` in the isolated Framework worktree. At completion of local verification, staging, commit, push and PR had not yet occurred. Subsequent user approval permits those delivery steps; merge and switching the original checkout are outside this delivery. Parent pre-existing handoffs and Framework checkout identity are preserved. Initial automatic edit hooks could not complete on the external worktree; successful explicit scans resolved that prerequisite before further reads. an initial external report verifier import error was corrected before its scenario ran. No secret values or raw findings are recorded.

Independent full-diff review found one introduced regression: an extracted body-limit mapper referenced unbound `field`. The `NameError` was reproduced and corrected with the fixed `"body_limit_outcome"` key. A real existing reject fixture now checks both value and original-event provenance. Repeated symbol analysis found no further undefined globals; full review reports no other material findings.

Final integrated invocation, normalized to the documented Framework `PYTHON` and `CODEX_RUN_ROOT`, from the task worktree:

```sh
"$PYTHON" -B "$CODEX_RUN_ROOT/framework-sonar-20261115/coordinator/run_integrated.py"
```

Manifest `framework-sonar-20261115/coordinator/verification.json` records actual expanded argv, cwd, complete test selectors, bounded non-secret environment values and every exit result. The six selections cover exactly 100 task-specific scenarios: runner 36, protocol tests 16, protocol parity 14, paths 15, shell/OSV/report tests 18 and report parity 1. This repeat exercises the integrated source; the same scenarios are not counted again as new cases.

Native documentation checks are `make check-doc-links check-change-records check-bilingual-docs check-repository-path-references` with configured Framework `PYTHON` and external `BUILD_ROOT`. The local-path check initially rejected machine-specific evidence references; documentation now uses portable configured roots. EN/DE review found equivalent facts and requested the exact command manifest now added. No scanner rule or check was weakened.
