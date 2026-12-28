# Lighttpd Stock framing regressions

**Language:** English | [Deutsch](20261129-02-lighttpd-stock-framing.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | 20261129-02-lighttpd-stock-framing |
| UTC date | 2026-11-29 |
| Framework base revision | `ed2de63098effb27933506a043cc7c55b7620568` |
| Issue or pull request | Pre-publication review on `codex/lighttpd-h1-framing-strict-20261129` |

## Motivation and problem statement

The external Parent Sidecar accepted signed Content-Length values and rejected close-delimited backend responses. Framework coverage must distinguish valid clean EOF from timeout/reset and exercise the Stock Strict P4 contract.

## Affected components and security boundaries

Framework-owned Stock Sidecar tests and real-backend catalog. External dependency: Parent parser/EOF correction. Preserve independent operator artifact attestation, real host provenance, transaction/event binding and private service context. Parent gitlink unchanged; MRTS read-only.

## Acceptance criteria

Reject signed/overflowing lengths before forwarding, accept HTTP optional whitespace, finish close-delimited P4 only at clean EOF, preserve bodyless/framing behavior, and retain deadline/reset failures. The official Stock Strict case must check its observed abort action and healthy follow-up without claiming withheld bytes after Content-Length completion.

## Alternatives considered

Treating all missing lengths as errors discards valid close-delimited responses. Adding chunked support would enlarge the transport contract; the user selected close-delimited support first. Replacing external attestation with a self-issued file was rejected.

## Implementation decision

Exercise the real C Sidecar against bounded synthetic HTTP backends. Add sign/overflow, whitespace, clean/empty close-delimited, stalled/continuously readable deadline and synchronized reset cases. Link standalone C harnesses to the real Common headers implementation. Extend the official Stock catalog with `p4_strict_abort`, checking full declared bytes, correlated abort_connection/connection_aborted with connection_aborted=true, and follow-up while retaining admission gates.

## Changed files and tests

`connector_suite/adapters/lighttpd/tests/test_stock_sidecar_contract.py`: eight behavioral regressions and Common linkage. `connector_suite/adapters/lighttpd/harness/run_stock_sidecar_real_backend.py` and new `connector_suite/adapters/lighttpd/tests/test_stock_strict_real_backend_catalog.py`: Strict catalog, abort evidence and follow-up checks.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

- `make check-change-records check-bilingual-docs check-doc-links PYTHON="${PYTHON}" PYTHON_ENV_AUTO=0`

## Security impact

Tests enforce numeric/framing consistency and prevent timeout/reset from being treated as successful EOS. They preserve transfer-coding rejection and admission gates. No request-smuggling exploit or new Sonar scan pass is claimed; local Sonar is suspended by current user instruction.

## Documentation and runtime evidence

This English/German pair describes Framework changes. Component tests use the
real C Sidecar; the P4 fixture requires its complete 15 declared bytes. The
static backend contract supplies Content-Length. Close-delimited behavior requires
separate component and host evidence; actual run artifacts remain exclusively external.

## Checks not run
Official Stock qualification remains unavailable without independent operator attestation. Full CI and current-head Quality Gate have not run.

## Limitations and residual risk

Chunked, H2 and connection reuse remain outside this change. Clean close-delimited EOF cannot prove how many bytes an origin intended. Strict at EOS cannot retract bytes already sent. Component and bounded host results do not promote the official Stock route.

## Final diff and review status
Pre-publication review snapshot: the candidate has a local commit rebased onto trusted Framework master `ed2de63098effb27933506a043cc7c55b7620568`; the integration follow-up is locally validated. Publication, current PR checks and merge have not been established by this record. Parent gitlink and MRTS are unchanged. No raw payloads, credentials or sensitive logs are recorded.

During the repeated full run, a coordinated Parent commit advanced HEAD while tests were running. Five subprocess provenance checks then rejected the stale `CONNECTOR_REVISION`; `framework-stock-race.log`). The interrupted full run is not represented as a single PASS.
