# Change record

**Language:** English | [Deutsch](20261008-04-nginx-phase4-closed-triggers.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | 20261008-04-nginx-phase4-closed-triggers |
| UTC date | 2026-10-08 |
| Framework base revision | `11e1d20990d4ecbbcf18641782b04f0bb6369c69` |

## Motivation and problem statement

Eight selected Required Phase-4 records have no scheduled native operation. Declarative future fixtures cannot prove split ingestion, EOS, Engine limit outcomes, or bounded native metadata.

## Affected components and security boundaries

Framework closed input helper, NGINX fixtures and focused unit tests. Actual Parent host operations and native product observations remain separate boundaries.

## Acceptance criteria

Closed inputs retain all eight identities, bounded response chunks, explicit Engine-owned limits, and deterministic reuse sources. Unknown identities fail. Input specifications contain no observed status or fabricated events.

## Alternatives considered

Reusing off evidence for safe, assigning observed outcomes from inputs, and accepting an arbitrary native event would not prove the exact contract. Closed inputs plus separate real observations preserve these distinctions.

## Implementation decision

`tests/runners/nginx_phase4_contracts.py` returns fresh bounded specifications and eight unique NGINX fixtures. A marker spans 16- and 11-byte chunks; neither chunk individually matches. Limit operations use 64/65-byte bodies and explicit `SecResponseBodyLimitAction` values `ProcessPartial` or `Reject`. The existing Required identity `phase4_deny_after_commit_log_only_minimal` uses the existing `safe` mode by the latest explicit user decision, "minimal muss in safe rein". No `minimal` parser mode or alias is introduced and the existing off legacy behavior is preserved. EOS reuses only the exact split operation; bounded metadata reuses only the exact over-limit operation.

## Changed files and tests

New helper, `tests/runners/test_nginx_phase4_contracts.py`, eight fixtures under `tests/cases/connector-specific/nginx/`, and this EN/DE pair. Shared catalog/schema/normalizer integration remains coordinator-owned.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

- `make check-documentation`

## Security impact

No selection reduction, validator weakening, payload events, synthetic native observations, or MRTS writes. Engine response-inspection policy remains Engine-owned; no connector cumulative budget is introduced.

## Documentation and runtime evidence

Input fixtures are not evidence. Native chunk delivery, rule/EOS observation, actual Engine inspection length/action, root/nobody, client outcome, cleanup and strict canonical mapping remain required. An Off invocation does not establish the separately selected Safe operation. Reject remains future under its source declaration until the real native operation contract is validated; no successful HTTP expectation is invented. Source changes establish neither final Exact-Head coverage nor Protected acceptance. Actual operation outcomes are retained externally.

## Checks not run

Complete Framework lint and final integrated host/CI/Sonar validation remain coordinator-owned; input tests do not substitute for them.

## Limitations and residual risk

Actual Engine retained-byte length and native limit outcome are not established by fixture size or bytes handed to append. Dedicated native observation and strict mapping remain mandatory.

## Final diff and review status

Exclusive worktree implementation; no publication or Parent Gitlink update by this workstream.
