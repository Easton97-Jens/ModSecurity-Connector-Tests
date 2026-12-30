# Change Record: CR-20261230-no-mrts-revision-preflight

**Language:** English | [Deutsch](CR-20261230-no-mrts-revision-preflight.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | CR-20261230-no-mrts-revision-preflight |
| Date (UTC) | 2026-12-30 |
| Base revision | `bf888997d29cf2cf11103345d02bcd7f2e1d8765` |

## Motivation and problem statement

The exact-five with-CRS/no-MRTS workflow checks out only the direct Framework
submodule. Its revision reader currently requires an initialized MRTS checkout
before any selected connector can run, even though MRTS is not selected.

The Parent Sonar bootstraps also retain loader/contract identities from an older
Framework. Their complete workflow reference hashes must follow the reviewed
six-value correction. A new source-bound test checks all three actual
bootstraps against the canonical loader and diagnostic contract, and rejects
mutated identities. The closed workflow comparison remains exact.

## Affected components and security boundaries

Framework owns the two profile actions, reusable regression tests and their
generated source bindings. Parent owns the revision helper and Sonar callers.
MRTS remains uninitialized and unchanged; scanner credentials and source
admission remain under their existing exact contracts.

## Acceptance criteria

Both runtime and aggregate actions request the explicit no-MRTS revision mode.
Exact Parent/Framework identities, committed lock and both gitlinks remain
verified. An absent MRTS checkout is accepted only in the explicit mode; a
present but wrong checkout is rejected in both modes. Normal callers still
require an initialized independent MRTS repository.

## Alternatives considered

Explicitly describe the unused-checkout case in the existing provenance
reader. Initializing MRTS would add an unused dependency to this profile;
removing recorded identity checks would invalidate its evidence contract.

## Implementation decision

Use the Parent-owned revision reader's `--no-mrts-runtime` option in the two
profile actions. Reusable tests cover the absent checkout, wrong recorded
gitlink, unselected materialized checkout, Parent/Framework HEAD mismatches and
the actual fixed-root CLI's output/failure behavior. No MRTS source is changed
or executed. Default test selection is unchanged; derived source bindings are
renewed through their owner.

## Changed files and tests

The two with-CRS/no-MRTS actions, revision and CI-workflow contract tests,
owner-generated inventory/archive bindings, and this paired record.

Hosted lint also requires exact current-source amendments for the two changed
actions. The follow-up renews these digests under their unchanged immutable
migration anchors, adds the aggregate amendment and tests exact revision
checks, rejected flag removal and the historical source reconstruction.

## Commands and results

The private native follow-up passes the complete revision module (22 methods),
the complete CI-workflow module (51 methods), and all three extracted actual
Sonar support bootstraps. The normal CLI rejects the absent MRTS checkout;
the explicit no-MRTS CLI succeeds. Each old support identity fails before
materialization and each corrected identity succeeds with a source-bound
receipt. Owner metadata synchronization/check and exact fixture whitespace
pass with unchanged automatic selection. Documentation checks use each
repository's native owner. Current-head hosted gates remain pending;
logs, full commands and receipts stay outside Git.

## Security impact

Exact committed provenance checks remain enforced. The explicit no-MRTS mode
does not authorize MRTS execution or relax its recorded identity. No scanner,
query, gate, permission, token boundary or protected runtime policy changes.

## Documentation and runtime evidence

This paired record documents source contracts and actual preflight validation.
No connector runtime evidence was collected or claimed. Connector runtime and
release acceptance remain separate.

## Checks not run

Hosted current-head CI and Sonar have not run for this unpublished follow-up.
Connector host campaigns and release checks are outside this bounded change.

## Limitations and residual risk

The Parent helper change must be available before selecting these action
revisions. Parent adoption is a separate authorized handoff. Later runtime
steps can expose independent failures after preflight succeeds.

## Final diff and review status

The scoped implementation and focused native preflight are reviewed. Delivery
uses a separate Framework PR; exact-head hosted checks must pass before
integration. No Parent gitlink or MRTS source change is included.
