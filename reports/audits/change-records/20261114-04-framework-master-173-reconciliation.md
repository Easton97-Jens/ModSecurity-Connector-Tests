# Change record: Framework master #173 reconciliation

**Language:** English | [Deutsch](20261114-04-framework-master-173-reconciliation.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | `20261114-04-framework-master-173-reconciliation` |
| UTC date | 2026-11-14 |
| Framework base revision | `b0b507a58d3c763ee39b631e79282b694703d13c` |
| Integrated upstream revision | `939d1718b7548a36ff7a550080ed8b811aad8a98` (#173) |
| Issue or pull request | Framework #169 |

## Motivation and problem statement

Master advanced while #169 was being prepared. The new logical Common-source
ownership checks overlapped the external-worktree diagnostic correction, and
both branches changed the generated test archive. The PR API retained an older
base SHA; the direct master ref established the actual integration input.

## Affected components and security boundaries

This is Framework-owned checker, diagnostic-test and generated-catalog
reconciliation. Parent implementations and the MRTS pin remain unchanged.
Logical Common ownership, complete source scanning and the runtime-only
ModSecurity include exception remain enforced.

## Acceptance criteria

Preserve both branches' actual test definitions and ordering; retain 100 active
cases and 80 selectors; verify both real Git layouts and unchanged negative
controls; test the adopted contracts against an exact compatible source fixture;
retain failures from an older external consumer as separate evidence.

## Alternatives considered

Keeping one generated archive would lose legitimate definitions. Keeping
physical-only labels would contradict the new logical Common ownership model.
The native producer combines the actual source definitions instead.

## Implementation decision

The resolved Common checker is byte-identical to upstream #173. One shared
assertion in the two real-layout tests now expects the logical
`common/{directory}/{name}{suffix}` identity. All four migrated-helper
rejections per layout, Common outside-runtime denial and runtime allowance
remain unchanged. Reversing only that assertion reproduces the entire base
test file.

## Changed files and tests

The normal merge retains upstream's Apache/HAProxy adoption checks, four test
owners and paired record. This reconciliation changes the layout diagnostic
assertion and regenerates the archive from current sources. It retains all 8437
base definitions and all 8211 entries in upstream's archived view, in relative
order, and adds exactly 13 actual methods over the base. The result is 8450
definitions with no rename or deletion. Active inventory bytes are unchanged.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

## Security impact

Scan scope, forbidden-token/function/include patterns and the logical
`common/runtime` exception are preserved. Independent source review confirmed
the exact upstream checker and one-literal test inverse. No validation, source
admission, CI requirement or Quality Gate was weakened.

## Documentation and runtime evidence
This paired record describes source and fixture evidence. The compatible
read-only fixture is external Parent #448 at
`b1017969f766209eb9401820a4aca01d71180636`, tree
`16ae9d0cea7e231f5322f3ff7ca6ebc25ddac085`. 138
selected source hashes remain fixed. This does not qualify Parent #445:
its original HEAD/index and the earlier failing diagnostic remain unchanged.
No SDK build, host execution or comprehensive acceptance was performed.

## Checks not run
Local Ruff/Pyright were not rerun; no tool installation is part of this change. This record
does not claim a future analysis result.

## Limitations and residual risk

A compatible-source fixture proves these Framework checks, not the older
consumer's implementation or runtime. Parent integration, final runtime evidence
and actual MRTS-main pin promotion remain independently owned work.

## Final diff and review status
Native conservation checks retain both source branches' definitions. The
coordinator owns final staged whitespace/documentation checks and publishes
actual commit, CI and merge outcomes separately; none is inferred from fixtures.
