# Change record

**Language:** English | [Deutsch](20261202-16-traefik-run-roots-and-eof.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | 20261202-16-traefik-run-roots-and-eof |
| UTC date | 2026-12-02 |
| Framework base revision | 5c99e0fcb8604c77abbd0bf3d087c478797a3e94 |
| Issue or pull request | [Framework #222](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/222) |

## Motivation and problem statement
The source contract must preserve separate run roots and require physical EOF.
Source identity, client evidence and canonical admission remain independent;
preparation alone cannot produce a client-case or contract-result claim.

Error presentation must not treat a `RuntimeError` originating from an
`OSError` as proof of a particular subtype or timeout cause. EOF/timeout
regressions check their defined error conditions; they do not retrospectively
diagnose a historical run.

## Affected components and security boundaries

Framework CRS orchestration and the Native H1 test client's completion observation are affected. Parent product code and gitlink are unchanged; MRTS remains read-only. Prepared-root confinement, pinned CRS provenance, real peer EOF and canonical evidence gates remain required.

## Acceptance criteria

Fresh run-derived CRS paths must reach the child despite conflicting snapshot defaults; missing or empty paths and wrong snapshot cache/target must fail before make dispatch. Non-CRS execution must retain snapshot defaults. EOF timeout handling must wait on the same socket only until the existing request deadline; extra bytes, reset, malformed or incomplete bodies must remain failures. Native generated bindings and paired documentation must match the integrated source.

## Alternatives considered

Relaxing CRS include confinement, accepting cache paths as fresh run source, treating timeout as EOF, or resending the request during completion would compromise provenance or transaction identity. Those alternatives were rejected.

## Implementation decision

Integrated commit `0fcee582` derives and exports `SOURCE_ROOT`, `CRS_SOURCE_DIR` and `CRS_RUNTIME_DIR` after fresh CRS acquisition. The dispatcher captures them for an explicit CRS runtime and restores them after its existing snapshot cache/target checks. The native provenance verifier remains authoritative.

Integrated commit `5c99e0fc` passes the existing 15-second request deadline to the physical EOF helper. Only `TimeoutError` permits another receive on the same completion socket. Actual `recv() == b""` is still required. Extra-tail and reset errors remain immediate failures; response, connection and duplicated socket still close in the existing resource cleanup.

## Changed files and tests

`run-with-crs-no-mrts.sh`, `run-remaining-connector-target.sh` and `test_with_crs_no_mrts_runtime.py` cover fresh bindings, absent/conflicting ambient values, missing/empty paths, wrong snapshot cache/target and unchanged non-CRS behavior. `runtime_native_smoke.py` and `test_traefik_native_local_plugin.py` cover timeout followed by FIN with exactly one request/socket, bounded permanent timeout, and immediate extra-tail/reset failure. Existing closure/symlink and incomplete-body checks remain. Native generators refresh the two source digests and archive test-source hashes/method definitions without expanding active selection. Record16 and both indexes form the EN/DE documentation change.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

## Security impact

This repairs evidence/orchestration correctness; no exploitable control break was established. The old CRS path fails closed at provenance verification. The fix preserves that verifier and snapshot validation. EOF completion still requires actual peer close and does not create another request or transaction. Read-only independent source reviews found no concrete security blocker; focused tests are distinct from a fresh host result.

## Documentation and runtime evidence
The paired record and indexes document these Framework changes. The coordinating task separately retains the Native-H1 and H1-CRS host receipts bound to `8617f586`; this record does not promote them to the later synchronized head.

The EOF text is now one module constant; the first wait still executes for its completion effect, and only the second result is assigned to `events`. This preserves the physical EOF gate and both transaction waits. The two changed script digests were refreshed through the native inventory generator, followed by native archive regeneration.

A normal Framework master sync preserves the new upstream execution identities and refreshes the merged inventory bindings. The public contract count fix keeps the explicit sentinel membership checks. Hosted CI and SonarCloud must be repeated on the final PR head; finding dispositions require that exact-head analysis.

## Checks not run

Fresh canonical Native-H1/CRS retakes on the synchronized source pair and hosted current-head CI/SonarCloud are pending in the coordinating task. The hosted target remains successful current-head gates, zero new open/confirmed issues and zero new hotspots. Local Sonar CLI/hooks are suspended by the user's instruction; no local Secrets PASS is claimed.

## Limitations and residual risk

The original Native error subtype is unknown; a fresh host retake must test the new behavior. Full matrix, separate hostruntime attestation, terminal RELEASE/FINISH-ACK evidence and production readiness remain independent requirements. These Framework fixes do not alter product capability claims.

## Final diff and review status

Scoped generated outputs and paired documentation were reviewed against the two integrated fixes. Validation outcomes and the documentation commit are handed to the coordinating task. No raw payloads, sensitive logs or credentials are recorded. No remote update, Parent gitlink change or master merge is performed here.
