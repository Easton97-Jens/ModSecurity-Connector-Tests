# Change record

**Language:** English | [Deutsch](20261202-15-traefik-host-artifact-boundaries.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | 20261202-15-traefik-host-artifact-boundaries |
| UTC date | 2026-12-02 |
| Framework base revision | 23ff4cfc9ed124fefda80bc98ccf52cfcaa0c4f9 |
| Issue or pull request | [Framework #222](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/222) |

## Motivation and problem statement
The host-artifact contract must distinguish genuine MRC1 H1 observations from
generic synthetic fallback data. Source checks alone cannot admit a real-host
claim or establish canonical acceptance.

those preparation results did not establish a CRS host case. Exact retained attempts and receipts are under the external `t07-resume-20261202` run root.

## Affected components and security boundaries

Framework Traefik classic MRC1 first-byte evidence production, its controlled diagnostic upstream and H1 CRS rule-wrapper staging. Parent product source and gitlink are outside this implementation scope; MRTS remains read-only. Real host evidence, freshness, private roots, path confinement and canonical promotion remain independently enforced.

## Acceptance criteria

The MRC1 host path must produce actual first-byte/barrier observations with real-host identity and correlate them to the selected run and sentinel transaction. Synthetic fallback data must remain nonpromoting. The complete response must exceed the recorded first upstream chunk. The CRS wrapper must be staged inside the invocation's prepared and verified roots while preserving normal freshness, ownership, path and provenance checks. Missing, mismatched or synthetic host evidence must still refuse PASS. Focused positive/negative checks and fresh canonical retakes are distinct requirements.

## Alternatives considered

Marking generic fallback data as real-host evidence, skipping first-byte requirements, accepting an out-of-root wrapper or converting prehost preparation into a host PASS would weaken the evidence contract. These alternatives were rejected. Broadly relaxing include-root checks or buffering the entire response was unnecessary for these producer/staging fixes.

## Implementation decision

PR-branch commit `b8ec9e34` places the Traefik CRS engine-rule wrapper in the prepared CRS build directory; other connector paths retain their existing placement. The include-closure confinement check stays enforced.

Commit `db8350ca` records the actual controlled upstream pause before releasing EOS, joins the run/transaction-bound barrier to the completed native P4 sentinel and final counters, and publishes the fixed first-byte artifact only after successful host cleanup. The output must be fresh under the trusted mode0700 root and is created exclusively with no-follow semantics. Errors fail the source result instead of fabricating a host proof.

Follow-up `6bb12898` records the first upstream prefix size rather than the client's one-byte probe size, requires a positive integer chunk and a strictly larger final response, and adds negative coverage for an oversized prefix. Native generator commit `6589aaaa` subsequently refreshed two source-digest bindings and the generated archive in the integration branch. This documentation branch is based on 6bb12898; Root integrates this documentation after the generator commit. These implementation commits do not replace fresh host retakes.

## Changed files and tests

`connector_suite/modsecurity_connector_ci/runtime/lifecycle/run-with-crs-no-mrts.sh` and its runtime regression tests cover the CRS wrapper placement. `connector_suite/adapters/traefik/scripts/runtime_smoke.py`, MRC1 first-byte tests and diagnostic/provenance tests cover the actual barrier, final sentinel/counter correlation, safe artifact output and first-chunk contract. Paired records 14/15 and both indexes document the exact observations and limits.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

- `make check-documentation test-change-record-contract`

## Security impact

The fixes supply evidence through the existing trusted boundaries. They preserve real-host identity, first-byte causality, prepared-root confinement, private-path checks and canonical gates. A passing source stage or successful CRS preparation continues to prove only that layer. The MRC1 producer requires a real barrier and completed native sentinel; no generic fallback is relabeled as real-host evidence. The CRS change moves the producer's output inside the allowed boundary rather than expanding that boundary.

## Documentation and runtime evidence
See external `t07-resume-20261202/h2-batch-final-head/summary.json`, `h2-batch-final-head/independent-cleanup.json`, `msc2-final-head/verified-summary.json` and `msc2-final-head/build-receipt.json`. Those receipts retain their source revision and do not validate later source commits.

Canonical case acceptance and complete hostruntime attestation are separate.
A missing hostruntime evidence object must remain ineligible; a generic synthetic
fallback must not promote a real-host first-byte claim. MRC1-H1 and H1-CRS
acceptance require their own original artifacts and validators.

## Checks not run

Fresh MRC1-H1/CRS retakes on the integrated fix head and hosted Framework PR-head CI/SonarCloud results remain pending. The required hosted target remains successful current-head gates, zero new open/confirmed issues and zero new hotspots. Local Sonar CLI/hooks remain suspended by the user's instruction; no local Secrets PASS is claimed. This documentation task runs no host or scanner.

## Limitations and residual risk

Canonical MRC1 first-byte and H1 CRS host chains remain incomplete until the retakes and validators pass. Hostruntime attestation remains a separate evidence requirement. Full matrix coverage, H1 CRS attestation, direct terminal RELEASE/FINISH-ACK and production readiness remain separate evidence requirements. The selected forwardAuth-H2 profile is MSC2 Composite; no classic MRC1-H2 capability is inferred. Native progressive streaming still needs an actually supported holdback path for P4 denial before commit; these fixes introduce no whole-response buffering.

## Final diff and review status

Scoped paired documentation records the integrated code fixes and their focused tests without inventing post-fix host success. Root must reconcile final generated bindings, retake receipts and hosted gates before delivery. This task commits only records 14/15 and both indexes; it performs no remote update, Parent gitlink change or merge.
