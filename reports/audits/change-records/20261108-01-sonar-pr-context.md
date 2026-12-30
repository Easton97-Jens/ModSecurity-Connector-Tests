# Sonar pull-request context contract

**Language:** English | [Deutsch](20261108-01-sonar-pr-context.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | 20261108-01-sonar-pr-context |
| UTC date | 2026-11-08 |
| Framework base revision | `d14937ce8fe7a534bb755cffa6597e62eadbb126` |
| Issue or pull request | [Framework Draft PR #169](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/169) |

## Motivation and problem statement

The Framework workflow contract required Parent C++20/C++23 scans to override
the branch as `master`, including during pull requests. This prevented those
analyses from providing the intended pull-request contexts. Parent owns the
workflow correction; Framework owns its validation contract.

## Affected components and security boundaries

The validator in `connector_suite/modsecurity_connector_tests/test_ci_security_workflows.py`,
its on-demand registration in `connector_suite/config/testing/active-cases.json`
and this English/German record change. The exact project keys, standards,
advisory behavior, source scope, scanner secret restrictions and Quality Gates
remain covered. MRTS remains read-only.

## Acceptance criteria

The corrected workflow passes the contract. Reinserting a `branch_args` matrix
field into any of the three variants fails. Direct scanner overrides of
`branch.name`, `branch.target`, `pullrequest.key`, `pullrequest.branch` and
`pullrequest.base` fail. Every negative mutation must change its input.

## Alternatives considered

Keeping the `master` override would retain the wrong analysis context. Explicit
pull-request arguments would duplicate GitHub event detection and create an
additional route for contradictory identities.

## Implementation decision

Remove `branch_args` from the exact expected matrix and reject direct scanner
branch or pull-request properties. The existing scanner selects context from
the actual GitHub event. Preserve the existing full-scope and advisory tests.
The new offline mutation test reads the admitted Parent YAML directly because
it tests scanner/matrix fields, without expanding unrelated composite actions.
Offline process and network guards remain unchanged.

## Changed files and tests

The validator gains one routing check. One regression test covers the corrected
workflow and eight negative mutations. The paired Change Record documents the
Framework contract and external Parent dependency.
The new on-demand execution is
`offline.sonar-merged-contract.sonar-standard-matrix-rejects-context-overrides`,
with eight expected subtests and explicit cases. The 80 default selectors and
100 default cases are unchanged. Native binding/archive generators are run by
the coordinating task after registration.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

## Security impact

This corrects analysis identity validation; it does not remediate a runtime
security vulnerability. No scanner exception, source exclusion, gate change or
credential change is introduced.

## Documentation and runtime evidence

This record has an English/German companion. No host-runtime evidence is
collected by this focused contract change. Fresh hosted analyses must establish
the delivered-head PR contexts and gate results independently.

## Checks not run

The complete acceptance campaign remains **NOT_RUN**. Full paired regression,
generated inventory/archive checks and hosted CI belong to the coordinating
task and are not certified by this record.

## Limitations and residual risk

A local contract pass cannot prove that SonarCloud created a PR context or
stored an issue decision. Existing master-branch findings remain separate from
the corrected PR contexts until independently reconciled.

## Final diff and review status
The canonical candidate-verifier Git fixture now commits the real diagnostic
companion together with the trusted parser and poisons candidate parser,
companion and package initializer sources. Additional real-Git variants cover
an explicitly minimal companion-free loader fixture, missing or invalid companion
blobs, wrong export types, unreviewed imports and unchanged ambient import state.
Separate local checks loaded the genuine historical `62b411` and `31531f` parsers
from immutable Git and expanded their actual workflow data without a companion;
CI fixtures do not depend on those historical objects. Follow-up source snapshots retain separate rerun evidence. The Parent
verifier owns the closed-loader correction; the protected publisher and frozen
diagnostic executable are unchanged. All 8319 existing archived definitions
were retained; four authored methods increased the count to 8323. The 100
default cases and 80 default selectors are unchanged. Final committed-pair
validation and hosted analysis remain pending; no runtime result is claimed.

Maintenance reconciliation on 2026-11-14 preserves the current master tool
updates, including the reviewed Sonar v8.4.1 action identity. The private
diagnostic executable remains pinned to its unchanged reviewed commit. A Git
fixture regression covers atomic publication from the exact previous private
v8.4.0 base, stale working callers and mutated prior inputs. The 100 default
cases and 80 default selectors remain the required inventory contract. Native
regeneration and focused validation results are recorded by the coordinating
task; this note alone claims no test or hosted analysis result.

The subsequent Common security checker correction covers the already supported
external Framework layout. Product source labels remain unchanged; the four
mapped test-result helpers retain their native submodule labels. Two real-Git/CLI
layout methods check clean nested and external layouts, reject forbidden
ModSecurity includes individually in all four helpers and in Common outside its
runtime directory, and retain the permitted runtime include.
The 100 default cases and 80 default selectors remain unchanged. These are local
source results; final committed-pair validation and hosted analysis remain
pending, and no host runtime result is claimed.

Changes are handed to the coordinating task for scoped diff review, native
documentation/generator checks and normal delivery on the existing Draft PR.
This record does not declare the overall task complete.
