# HAProxy direct spool and terminal-response reference

**Language:** English | [Deutsch](20261229-001-haproxy-spooling-reference.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | `20261229-001-haproxy-spooling-reference` |
| UTC date | 2026-12-29 |
| Framework base revision | `0c4b0c04bf29545a91857028539978b802c12412` |
| Issue or pull request | Framework task branch; delivery is tracked externally |

## Motivation and problem statement

The legacy reference omits file-backed request gating and describes direct
Strict as an unattempted abort. A forward declaration also makes the old source
checker inspect an unrelated body instead of the EOS definition.

## Affected components and security boundaries

The Framework owns the configuration renderer and source regressions. Parent
owns the HTX implementation, examples, generated references, and host acceptance.
Parent gitlink remains unchanged; MRTS remains read-only. This change does not
activate tests or reopen historical I12 qualification.

## Acceptance criteria

Select the new native request-spool and direct Strict descriptions only from
recognized parser/lifecycle source. Preserve the legacy description for legacy
source; reject partial upgrades. Document conditional directory requirements,
the separate storage budget, worker permissions, synchronous IO, and the
distinction between valid Safe rule interventions and native errors. Keep SPOP
separate. Source descriptions never confer transport or production capability.

## Alternatives considered

Changing generated Markdown alone loses source traceability. Treating every
token mention as an implemented contract admits comments and partial upgrades.

## Implementation decision

Fix function-body extraction to select one definition after a prototype and
reject missing or duplicate definitions. Follow the actual shared stream-abort
helper rather than requiring the shutdown primitive in each caller. Preserve
precommit/postcommit fail-closed routing and host-generated correlation.

## Changed files and tests

The configuration-reference generator, its focused regression module, the
HAProxy HTX source checker, and its response-handle regressions change together.
The existing native binding lifecycle driver also checks exact request-version
boundaries, including the HTTP/3 version emitted by the host. Unknown, incomplete,
and prefixed values remain rejected. It uses real transaction creation and
abort cleanup rather than a duplicated version predicate. The old Product mapper
is the negative control for the additional supported version.
English/German option prose is emitted by the owner generator. Existing source
binding and definition-archive metadata must be renewed through their owners
after the affected checks; selection remains unchanged.
The native driver has no inventory digest slot; its existing native archive
entry alone is renewed. Default execution selectors remain unchanged.

`native_source_patch_regression.py` adds explicitly on-demand verification of
the Parent's native source-patch application. It runs a real patch application
when GNU `patch` is available and rejects changed source bytes, changed patch
bytes, and an unlisted target even when its patch digest matches. A missing
GNU `patch` is reported as an unmet prerequisite, not simulated success.
Fixtures and run output remain outside both repositories. This command is not
part of default test selection and does not promote host runtime support.

## Commands and results

Use the Framework-owned Python with explicit Parent and Framework context.
Run the focused native-reference/negative controls and existing SPOP reference
test, the HTX source checker and response-handle regressions, pinned Ruff,
binding/archive checks, documentation/link checks, and `git diff --check`.
Use the existing `framework-native-selftest` Make target with an explicit
`haproxy-modsecurity-binding` target, lifecycle rules, SDK and external output
directory for the request-version boundary checks.
Actual statuses, logs, counts, and host artifacts remain outside the repository.
Checks still pending remain pending in the external execution record.

## Security impact

No scanner rule, dependency, engine policy, or automatic test selection changes.
This static contract preserves fail-closed routing and distinguishes technical
storage capacity from native inspection limits.

## Documentation and runtime evidence

The paired record and generated EN/DE options describe source behavior.
Actual host artifacts and measurements remain outside the repository. This
Framework change does not itself produce or qualify runtime evidence.

## Checks not run

Historical I12 campaigns, MRTS tasks, and production acceptance are outside this
Framework change. Hosted checks follow separately approved publication.

## Limitations and residual risk

The new source variant depends on a separate Parent implementation. This
Framework change does not update that implementation or the Parent pin. It does
not qualify HTTP/3, TLS, SSE, gRPC, SPOP Strict, concurrency, or production use.
## Final diff and review status

The current task authorizes publication and clean integration after required checks.
The isolated source diff and regenerated metadata require current-head CI and
the separate Parent handoff. No secrets or raw traffic are included.
