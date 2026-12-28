# Exercise more Envoy no-CRS cases on the native host

**Language** | [Deutsch](CR-20261203-envoy-h1-active-coverage.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | CR-20261203-envoy-h1-active-coverage |
| UTC date | 2026-12-03 |
| Framework base revision | `5e2dfc171db9b382b40ca764aff9ff19c7bcd256` |

## Motivation and problem statement

The Envoy lifecycle declares 80 cases. The H1 runner needs active probes for the three P1 behaviors and strict binding of client and Engine observations to their original cases. A case catalog or existing runner does not establish full execution or acceptance.

## Affected components and security boundaries

The change is in the Framework Envoy runner, its HTTP client, the lifecycle collector and the case normalizer. The probes use private TLS loopback and synthetic markers in the existing no-CRS fixture.

## Acceptance criteria

Observe 429 and 302 with their exact phase-1 rule and transaction IDs, verify the redirect target, and send a lowercase header name for the case-insensitivity test. Associate pre-commit phase-3 denial and phase-4 log-only with the matching client and native event. Keep the existing selection.

## Alternatives considered

A status-only summary cannot distinguish client traffic from a rule decision on another request. The collector uses the client records and native intervention events together.

## Implementation decision

The H1 baseline sends three additional requests. The collector correlates the phase-3 403 and the phase-4 first-byte witness with the respective native event. Phase-3 status reuse requires the host intervention event because Envoy also emits the separate engine decision.

## Changed files and tests

The Envoy H1 shell runner and client, no-CRS collector and finalizer, and their existing focused test modules are updated. The native inventory bindings and specialist test archive were regenerated.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

## Security impact

The normalizer requires exact run and transaction identity and a native host intervention. Negative tests cover a foreign request, a different run, conflicting intervention facts and duplicate native host interventions.

## Documentation and runtime evidence

This change produces more evidence from the existing runtime path. The local run and exported comparison retain the native and normalized observations.

### Native transport coverage

The full lifecycle invokes the five maintained H2 probes and a separate Strict H1 probe for the selected cases. An independent client observes the HTTP/2 stream terminal or the incomplete HTTP/1.1 response. The peer and follow-up are observed independently. The finalizer retains and reopens the raw client and host records and binds their digests to the exact run and source revisions. It keeps Common's engine decision and the client-observed transport facts separate.

The Safe H1 fixture also sends the P4 marker over two response chunks. The collector retains the split flag after the client observes the first part at the barrier, the correct whole entity completes, and the matching native event and completion establish the decision. The event metadata allowlist accepts only the new Boolean fact.

The private H1 lifecycle probes run a single request followed by shutdown and an uninterrupted 200/403/200 request sequence. The P1 audit fixture enables the supported transaction-ID header setting in its private service, omits header/body audit sections, and binds rule IDs to HTTP responses and native completions. Additional native observations reopen their sealed files before they satisfy selected catalog cases.

## Checks not run

Canonical acceptance requires clean exact sources, unchanged provenance validation and full coverage of selected original cases. Actual invocations, final reports and execution outcomes are retained outside the repository.

## Limitations and residual risk

H1 and H2 evidence remain separate until joined to canonical evaluation. The selected P4 `minimal` contract retains its original clarification requirement because Envoy admits Off, Safe and Strict. Source or unit checks imply no new profile approval.

## Final diff and review status

The candidate was validated locally against Parent `5e2199dc`. The pinned Framework commit remains `5e2dfc17`.
