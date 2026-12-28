# Change record

**Language:** English | [Deutsch](20261212-03-haproxy-h1-renderer-checker.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | 20261212-03-haproxy-h1-renderer-checker |
| UTC date | 2026-12-12 |
| Framework base revision | `6a0e4037c009ad9970676a0c2d4eec7809eb2a7e` |
| Related delivery | Parent HAProxy H1 PR #532; separate Framework checker PR pending. |

## Motivation and problem statement
Parent H1 PR #532 reduces the native decision metadata renderer to seven
arguments to resolve a new Sonar S107 finding. This change teaches the checker the new safe form.

## Affected components and security boundaries

The Framework HAProxy source checker, its mutation tests, the regenerated
selection archive, and this paired Change Record are in scope. The Parent owns the connector implementation and
host evidence. The checker must retain payload redaction, bounded reason code,
current transaction binding, and the rule that pre-ACK metadata never asserts
a physical host action or transport outcome.

## Acceptance criteria

The checker accepts both the prior explicit Phase 4 argument and the new
seven-argument renderer that derives the same Phase 4 predicate from the
current request, decision, and processing state. It rejects missing or altered
predicate conditions, an unbound writer or renderer, payload-bearing fields,
and projected host outcomes. A static PASS is not host runtime proof.

## Alternatives considered

Keeping the eight-argument renderer would leave the Parent Sonar issue open.
Removing the renderer and pre-ACK assertions would weaken CI. The bounded
two-form checker retains both the previous contract and the new derived state.

## Implementation decision

Recognize two closed renderer call shapes. For the derived form, require the
same fail-closed Phase 4 predicate and its use by both the writer and renderer.
Keep all existing Common event, redaction and host-observability assertions.

## Changed files and tests
The checker, focused mutation test module, and generated selection archive
are updated. The matrix covers the previous form,
the new H1 form and targeted unsafe mutations.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

## Security impact

The derived-form check requires the complete native P4 predicate in both
writer and renderer while retaining redaction and unobserved host outcomes.
It changes no runtime source or host policy.

## Documentation and runtime evidence
Receipt SHA256:
`1d3def39cd58f7913f38cfd94d7dfe4b7486a42494fd78eb5fb4df0394323b43`.
This static Framework change does not recreate that host evidence. An updated
Parent pin and PR head require fresh exact-source qualification.

## Checks not run

Framework PR current-head CI and explicit-key SonarQubeCloud issue/gate
checks, the official Parent Framework pin, and final Parent H1 PR validation
remain pending.

## Limitations and residual risk

The checker recognizes only the two reviewed source forms. Current-head CI,
Sonar, official Parent pin integration and final H1 PR verification remain
separate delivery gates.

## Final diff and review status

The paired EN/DE content was independently reviewed. Final diff, CI and
delivery checks remain pending. No raw payloads, logs or credentials are
stored in this record.
