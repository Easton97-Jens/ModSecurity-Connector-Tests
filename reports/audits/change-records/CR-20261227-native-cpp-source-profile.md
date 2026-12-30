# Change record: native source profiles and workflow-owned Sonar analysis

**Language:** English | [Deutsch](CR-20261227-native-cpp-source-profile.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | CR-20261227-native-cpp-source-profile |
| UTC date | 2026-12-27 |
| Framework base revision | b47be2547801ee20c8ba59546936dcd22611cc28 |

Source provenance: [upstream PR #330](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/330), delta ending at `69ae009bf59514a70cc064af30a9536b59d7b157`.

## Motivation and problem statement

A native C/C++ consumer retires specific Parent files while the shared test catalog still references them. An explicit source profile supports that consumer without making missing sources generally optional.

This delivery also moves Sonar implementations into workflow-owned payloads and recorded evidence into explicit external run roots. The canonical inventory and definition archive must preserve source ownership while those implementation paths change.

Workflow-owned helper contents travel as canonical literal JSON in bounded step-environment chunks. Dollar signs, opening collection characters and Action-reference separators inside those contents use JSON Unicode escapes. The runner restores the original file bytes; GitHub receives inert data rather than embedded workflow expressions. Executable step bodies remain within the platform's run-command limit.

## Affected components and security boundaries

The Connector facade, inventory admission, source-domain checks and native workflow contract share the explicit profile. The mixed Connector product continues to select `default`. Source ownership, revision, hash and no-follow checks remain required.

## Acceptance criteria

- Preserve all existing case IDs, selectors, groups and the 100-case ceiling.
- Retire only the three explicitly registered Product inputs in `native-cpp`.
- Reject retirement of a core dependency or an empty source closure.
- Accept external projections only when they exactly match the canonical projection.
- Keep Sonar implementations in workflow YAML and the permitted scanner properties file.
- Keep recorded measurements and run results outside versioned source reports while retaining declared test definitions.

- Admit only the declared format, contiguous bounded chunks, unique string paths and canonical JSON.
- Reject mixed literal/chunk authorities, altered payload bytes, unknown paths and changed materializer code.
- Keep one reviewed current contract digest and preserve the separately pinned passive runtime.

## Alternatives considered

A general missing-file fallback would weaken unrelated source checks. A second independently maintained catalog would allow case and selector drift. The explicit projection keeps one canonical catalog.

## Implementation decision

Validate the complete schema-5 graph first, then remap both source-index arrays by path identity. Keep fixed Framework bindings and the default profile intact. Materialize the projection only under a validated external authority and recheck its canonical identity before execution.

The support materializer validates the same clean, exact source revisions and external roots before decoding and writing its permitted helper leaves. The canonical reader inspects data without executing run blocks. The complete workflow validator checks decoded identities, the exact decoder call and all remaining workflow fields. Legacy literal data remains supported for the unchanged passive runtime. Ordinary Action-pin and Python-provisioning checks retain their existing rules.

## Changed files and tests

The inventory engine, Connector facade, inventory/source-domain regressions, closed native CI-contract tests, paired profile guide and scoped LF attributes define this change. Generated inventory/archive bindings require controlled regeneration from the actual integrated sources.

Reusable data readers and CI/provenance fixtures consume the reviewed workflow payloads after their separate implementation files are retired. Report producers select external output roots; source-only generators retain declarative case information and exclude MRTS runtime and drift readers. The bilingual setup documentation explains the independent repositories and selected profiles.

The transport regression coverage includes Unicode and literal escape round trips, duplicate and undeclared data, mixed authorities, nonliteral calls, data-only inspection, complete payload identities, materializer mutations and platform run limits. Existing workflow-source selectors remain available. The source-boundary fixture keeps long data scalars on one physical source line while asserting unchanged parsed YAML semantics.

## Commands and results

The profile guide documents admission with `python3 -P -m modsecurity_test_framework.connector --source-profile native-cpp --check` in an explicitly prepared native context. Run focused projection, source-domain and CI-contract regressions before renewing bindings. Store resulting logs and outcomes outside the repository; no recorded results are embedded here.

## Security impact

The profile adds no general missing-source exception, automatic specialist skipping or arbitrary alternate-inventory execution. The native workflow remains a separate closed validation case. This record makes no claim of security remediation or deployment qualification.

The transport change preserves the late scanner credential role, clean-source assertions, no-follow handling and exclusive helper-file creation. The passive scanner runtime and its process-lifecycle implementation are unchanged. Parent consumer hashes and the formal Framework gitlink require their separate reviewed handoff.

## Documentation and runtime evidence

The [profile guide](../../../docs/testing/native-cpp-source-profile.md) and variable reference describe the source contract. Runtime evidence and measurements belong in a selected external run directory.

## Checks not run

This record does not establish hosted CI, a published consumer pin, or host/protocol/CRS/load acceptance. Those checks require their own authorized execution and external evidence.

## Limitations and residual risk

Legacy specialist selectors remain in the catalog and may be inapplicable to a native-only product. The projection neither skips them automatically nor converts missing prerequisites into success. Unknown workflow files do not silently enter the reviewed source closure.

## Final diff and review status

Review the integrated diff and regenerate only reviewed source bindings after focused checks. Publication and consumer-pin handoff are separate steps. Recorded test outcomes and benchmark values remain external.
