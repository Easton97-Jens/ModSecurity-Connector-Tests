# Verify offline provenance, subcases and Lighttpd namespace source boundaries

**Language** | [Deutsch](CR-20261212-offline-provenance-and-subcases.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | CR-20261212-offline-provenance-and-subcases |
| UTC date | 2026-12-12 |
| Framework base revision | `b24dbe7981f9e067e9f1445f165ff5819668b7da` |

## Motivation and problem statement
Eleven registered offline workflow selectors could not read a Framework
workflow after the process guard was installed: `framework_revision()` launched
Git on every call.
Protected Lighttpd namespace run `48982481737` then stopped at
`runtime.source_symlink`: its final scan also inspected nine symlinks in the
trusted Framework checkout, although the Parent candidate has none.

## Affected components and security boundaries

The Framework context, offline child bootstrap, Lighttpd namespace workflow and
helper, focused tests, the active inventory, and the generated specialist archive
change. The Parent connector and its publisher remain separate. The offline
process and network guard is unchanged.

## Acceptance criteria

Each offline child freshly verifies the requested Framework checkout before
the guard; later reads of the same identity need no process start. A different
root or requested revision cannot reuse a cached result. Every observed
Lighttpd and native Sonar mutation subcase has a stable, checked inventory ID.
The protected workflow must reject every candidate symlink while permitting only
the exact, verified trusted Framework subtree. Python imports must not use the
candidate working directory, including in namespace child interpreters.

## Alternatives considered

Allowing Git under the offline guard would weaken isolation. Increasing only
`expected_subtests` would conceal missing case identities.

## Implementation decision

Cache only successful Framework Git checks by resolved root and requested
revision, and clear the cache for the bootstrap validation. Attach explicit
`inventory_case_id` values to all observed variants. Keep the existing
Lighttpd anchor IDs, add two delegation IDs and seven native Sonar IDs, then
regenerate the indexed source digests and specialist archive.
Scan the complete candidate before materializing the trusted Framework, then
repeat the scan before test execution while pruning only that exact trusted
subtree. Run the trusted test from its Framework directory with Python `-P` and
`PYTHONSAFEPATH=1`; retain the safe-path setting in the helper's cleared child
environment.
Bind the exact amended workflow bytes to the existing immutable Connector
integration snapshot with a reviewed current-source digest. Do not change the
snapshot or create an unbounded workflow exemption.

## Changed files and tests

`connector_context.py`, `active_test_inventory.py`, focused cache/bootstrap
tests, the Lighttpd and native Sonar tests, `active-cases.json`, and
`test-selection-archive.generated.json` change together. The protected Lighttpd
namespace workflow, its contract test, and the fixture helper and test also
change.
The Connector integration authority and its exact-digest regression test also
change.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

- `make check-active-inventory`

## Security impact

The offline guard still blocks unreviewed process and network effects.
Framework identity is verified before it takes effect. Subcase IDs are checked
against the exact ordered inventory instead of being inferred from a count.
The candidate symlink ban remains full and precedes trusted materialization;
only the verified trusted subtree is pruned from the final scan. Safe-path
settings prevent the candidate directory from supplying Python imports.

## Documentation and runtime evidence

Run-private dispatcher logs and the selected summary remain outside Git. This
change provides test and catalog evidence; it does not qualify a host runtime.
The exact protected run is linked above, and the fixed callee needs a new
protected-master dispatch after integration.

## Checks not run
The full 987-selector offline partition and the H1/H2/H3 host inventories have
not been rerun on a final delivered revision.

## Limitations and residual risk

A HEAD change inside one process with unchanged root and requested revision is
noticed at the next explicit fresh validation. The offline child validates
freshly before installing its process guard. Parent integration and final
exact-head verification remain open.

## Final diff and review status

The focused diff and source-bound catalog were reviewed; a separate read-only
security review found no concrete flaw. PR checks and clean-head validation
remain required before delivery.
