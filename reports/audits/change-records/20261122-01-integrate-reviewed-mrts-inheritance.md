# Change record: integrate reviewed MRTS inheritance

**Language:** English | [Deutsch](20261122-01-integrate-reviewed-mrts-inheritance.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | 20261122-01-integrate-reviewed-mrts-inheritance |
| UTC date | 2026-11-22 |
| Framework base revision | `e1964415efcd3cda11614ce13b7d34331ee0cf06` |
| Issue or pull request | External dependency: [MRTS #7](https://github.com/Easton97-Jens/MRTS/pull/7); this Framework follow-up PR has not yet been created. |

## Motivation and problem statement

Adopt the separately reviewed MRTS inheritance update through its actual official main merge commit. The Framework currently pins `ee2174431c4edf97e66afe32558ce8454deb2397`; the selected replacement is `488e75388d917615feecab91650c3278b9c78b1e`. A reviewed PR head is not substituted for the actual squash result.

## Affected components and security boundaries

Only `tools/MRTS` and this English/German Change Record pair change in the Framework. MRTS and Parent remain independently owned repositories. No Framework product, test-source, workflow, inventory-selection or validation-rule changes are included. The later Parent pin update is a separate integration step.

## Acceptance criteria

Require the official merged MRTS commit, forward ancestry from the current pin, a clean materialized nested checkout and truthful review evidence. Preserve the current 100 core cases, 80 execution selectors and 1144 separate offline exceptions. Check registered source bindings, specialist archive, active inventory and applicable documentation contracts. Require fresh exact-head Framework PR checks before its separately authorized regular merge.

## Alternatives considered

Keeping the old pin leaves the reviewed inheritance update unconsumed. Updating integrity values without reading their historical and current policy sources would not demonstrate semantic review. The constrained automatic publisher only admits a gitlink update; it is not used to publish the additional Change Record pair.

## Implementation decision

Root selected the actual MRTS #7 squash merge, verified that its tree equals the reviewed tree and that its single parent is the previous pin, materialized the clean detached checkout and staged the Framework gitlink. The native lineage checker accepts this forward transition. No validator, gate or source-authority control is weakened.

The external MRTS change updates exactly two inherited Parent bindings. The architecture policy removes an example reading-list entry while retaining source authority and repository ownership. Execution instructions come from the active repository command policy. Historical policy-byte and semantic reviews belong in external records; checksum agreement alone is not a safety proof.

## Changed files and tests

- `tools/MRTS`: previous pin to the actual merged commit above.
- This paired Change Record.

No tests are added or changed. Existing lineage tests cover equal/forward acceptance and backward, divergent, unavailable, noncommit, malformed and replacement-object rejection. Six targeted workflow-contract methods preserve the three lineage guards, resolved identities and publisher restrictions.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

- `make check-doc-links check-bilingual-docs check-repository-path-references check-change-records`

## Security impact

No product security remediation is performed. The change consumes reviewed governance bindings and preserves isolation, credential handling, lineage validation and ordinary delivery gates. No security finding is dispositioned and no runtime security conclusion is inferred.

## Documentation and runtime evidence
This maintained English/German pair records the Framework integration decision. External MRTS main at the selected commit has four successful hosted checks and two successful workflows; The hosted CPython 3.14.6 governance workflow validates an isolated policy fixture; it is not an actual local Parent/Framework/MRTS inheritance run.

Root's candidate policy-composition result checks 27 Parent entries, 21 Framework bindings and 12 MRTS bindings as a manifest-level check only. No host, protocol, lifecycle, full test campaign or new runtime evidence was collected by this pin integration.

## Checks not run
Both attempts remain in the private evidence.

The intended local MRTS CPython 3.14.6 environment is unavailable; no substitute interpreter is presented as a native MRTS test result. Full product/runtime campaigns are outside this pin change. This Framework PR's fresh hosted checks cannot yet be read because the PR is not created.

## Limitations and residual risk

MRTS hosted fixture governance, local manifest composition and Framework checks establish distinct evidence layers. Advisory status and Scorecard outcomes are separate evidence roles. New exact-head Framework checks and separately reviewed Parent pin propagation remain required. Existing runtime reports are not relabeled to this revision.

## Final diff and review status
The reviewed Framework difference consists of the forward `tools/MRTS` gitlink and this documentation pair. Product code, CI, test sources, active-case selection, registered source bindings and specialist archive remain unchanged. The inventory retains 100 core cases, 80 execution selectors and 1144 separate offline exceptions. The record pair follows all 13 template sections; own-file whitespace and selected whole-file Secrets review accompany the handoff. Fresh published-head CI and the separate Parent pin integration remain outstanding; no Framework commit or merge result is claimed here.
