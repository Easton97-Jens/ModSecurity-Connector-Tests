# Change Record: CR-20261230-selected-mrts-gitlink

**Language:** English | [Deutsch](CR-20261230-selected-mrts-gitlink.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | CR-20261230-selected-mrts-gitlink |
| Date (UTC) | 2026-12-30 |
| Base revision | `a8590baf47076afab54a75e929594466d04a8f45` |

## Motivation and problem statement

The generic with-CRS/no-MRTS normalizer must record the selected MRTS revision
even when its checkout is intentionally uninitialized. A Git command inside
an empty submodule directory can resolve the enclosing Framework repository.

## Affected components and security boundaries

Framework owns the normalizer and its existing regression module. Parent
owns connector runtime evidence and the separate Framework handoff. MRTS
remains uninitialized and unchanged; it supplies no runtime input here.

## Acceptance criteria

Read the exact committed `tools/MRTS` Gitlink from Framework HEAD. Require
mode `160000`, object type `commit`, the exact path and a full revision.
Reject a missing or regular-file entry. Neither an absent checkout directory
nor an uncommitted index change may substitute the selected revision.

## Alternatives considered

Reading MRTS HEAD requires a checkout that this profile does not use.
The committed Gitlink already records the selected revision without it.

## Implementation decision

Read one exact `git ls-tree -z HEAD -- tools/MRTS` entry from the selected
Framework root. Preserve the existing repository-root admission and clean
Git process environment. Do not initialize, execute or modify MRTS.

## Changed files and tests

The generic normalizer, its existing runtime test module, this record pair
and owner-generated source bindings. Real temporary Git fixtures cover
uninitialized and absent checkouts, index changes and invalid entry types.
Existing normalizer tests retain all host, isolation and evidence assertions.

## Commands and results

Required checks include the complete existing `test_with_crs_no_mrts_runtime`
and `test_with_crs_no_mrts_profile` modules, source lint, native record/language/
link checks and the source-binding generator followed by its check mode.
Execution receipts and results remain outside Git. Hosted checks must certify
the published head before integration.

## Security impact

Bind the provenance field to the existing selected revision. Preserve all
downstream strict validation, runtime observations, isolation assertions,
scanner scope, credentials, permissions and automatic test selection.

## Documentation and runtime evidence

This paired record describes revision selection only. Temporary Git fixtures
and unit tests do not certify a connector host or production use.

## Checks not run

Full connector host and release campaigns remain separate requirements.
Current published-head CI and Sonar are required after approved delivery.

## Limitations and residual risk

An existing runtime observation must still match all selected revisions and
the unchanged common contract. Parent must separately adopt the verified
official Framework revision.

## Final diff and review status

Only Framework-owned files are in scope. Regenerate derived bindings through
their owner. No Parent gitlink or MRTS source change is included. Complete
private review and the required checks before public delivery.
