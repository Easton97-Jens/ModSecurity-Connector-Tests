# Change record for Apache response-phase evidence

**Language:** English | [Deutsch](20261129-04-apache-phase4-host-evidence.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | `20261129-04-apache-phase4-host-evidence` |
| UTC date | 2026-11-29 |
| Framework delivery base revision | `2eb250a3ec35d80df5380ff9aea09701864ff535` |
| Isolated diagnostic base revision | `aaf9eee82a78381c1b17ac7fd54705d059934e86` |

## Motivation and problem statement

Apache forwards body data before its P4 decision at EOS. The custom MIME fixture expected a 403 before sending the visible prefix. The Apache H2 reader also rejected valid detached libcurl completions and depended on diagnostic wording for reset direction.

The H2 ordering oracle must allow equal first-DATA and completion timestamps
when both describe the same received DATA frame carrying END_STREAM. Target
cleanup, peer release and follow-up retain their strict ordering requirements.

The H1 raw-proof contract must reject pre-projected input and substitute audit
paths. It binds the target request line and rule to the same audit block and
requires the independently fixed `ready\n` follow-up entity and a bounded
transaction ID unchanged by the sanitizer. The final verifier accepts only
collector-produced redacted projections; raw-artifact, source and identity
checks remain required.

Its First-Byte child used an output authority that excluded sibling runtime and result paths; the Off fixtures used parent traversal in catalogue paths; and the main stage omitted the synchronized upstream control authority. The strict path rejection exposed these Framework integration errors.

## Affected components and security boundaries

The changes cover the Apache smoke harness, custom MIME fixture, Apache TLS H2 adapter and its opt-in register entry. Tests use benign body markers on loopback. Product source and the standard test selection retain their existing contracts.

## Acceptance criteria

The MIME fixture requires a measured prefix before EOS, the complete HTTP 200 entity and a committed P4 rule 2190404 decision with action `log_only`. H2 requires verified TLS with ALPN `h2`, client-observed stream endings, received bytes and SHA-256, and healthy peer and follow-up streams on the same connection. The `off` case requires P4 body-rule evidence. Strict requires a received target `RST_STREAM`.

## Alternatives considered

The Apache progress and commit contract determines the fixture expectations. The Framework already provides a TLS frame reader for the independent stream measurements.

## Implementation decision

Load engine MIME clearing with an inline Apache directive before the separate rules-file load selects the custom MIME type. With the pinned libmodsecurity 3.0.17, combining clear and selection in one load drops the selected types during the merge. Preserve the synchronized upstream barrier and correlate the committed decision with rule, action and EOS. Reuse the common libcurl lifetime validator for the remaining H2 cases. Use one verified TLS socket with direct frame observation for response-phase and upstream-reset cases.

## Changed files and tests

- Apache H1 smoke harness and custom MIME fixture, with focused oracle corruption controls.
- Apache H2 adapter and frame reader, with detached completion and wire receipt tests.
- Apache H2 opt-in register and register test for `apache_h2_phase4_off`.
- Apache-only canonical off catalog rows, synchronized H1 proof, redacted collector projections and negative validation tests.
- Canonical H1 child environment, catalogue-contained Apache fixtures and narrowly scoped Apache case discovery, with boundary regression tests.
- Native response-limit fixtures and an independent engine/debug/client witness verifier with corruption controls.
- Shared request-window publication for synchronized Apache requests, and an Apache Strict native-to-canonical collector alias with complete-decision negative tests.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

## Security impact

Client evidence persists status, frame metadata, lengths and digests. Synthetic response bytes remain in the fixture. The reader verifies the rule, request, stream, cleanup and artifact provenance before reporting a pass.

## Documentation and runtime evidence

This language pair describes Framework contracts. Actual artifact admission, build identities, native host execution, protocol results and cleanup are retained in external run artifacts with exact source binding.

## Checks not run
Hosted CI and SonarQube Cloud have not yet run on the combined integration head. Hosted scaffold lint also found a stale generated framework contract catalog. The local integration now includes the regenerated catalog, corrected API count assertions and focused source remediations. The combined commit has not yet been pushed; current-head Cloud and hosted CI results remain pending. Local Sonar checks remain suspended by explicit user instruction.

## Limitations and residual risk
Unit and preflight results establish their own layers.

## Final diff and review status
The changes are local to the task delivery branch based on Framework master `2eb250a3ec35d80df5380ff9aea09701864ff535`. their results apply to that recorded source combination. Final host validation on a clean delivery commit remains pending.

The Apache H1 selection maps current safe/minimal and strict catalogue aliases to existing native fixtures. It also appends two distinct opt-in off companions: a non-disruptive body sentinel (1100399) with the canonical deny removed and a late native deny (1100301). Both measure a prefix before EOS and probe an allowed follow-up on the same running host. The deny requires an interrupted client transfer containing an exact prefix of the expected entity, including at least the prefix observed before EOS; the sentinel requires the complete body. Acceptance by the canonical collector remains a host-run validation gate. Empty-body deny is a separate possible precommit control; the progressive nonempty fixture is not a precommit proof.

The progressive host can release every data bucket before the final EOS decision. Off/Strict therefore accept 17 through 44 exact entity bytes with curl partial-transfer or peer-reset termination. The synchronized proof records actual and expected entity lengths and digests, whether the full entity arrived, and the incomplete transport. New observations bind original chunked response headers and the matching client diagnostic; the independent verifier reopens these artifacts and rejects changed bytes, extra bytes, successful completion and inconsistent measurements. A full entity followed by an interrupted transport proves no truncation or prevented disclosure. a successful source row still requires its original proof.

The H1 Safe/Strict fixtures enforce the synchronized client-prefix-before-EOS barrier. Validation compares the retained prefix byte for byte and the follow-up response with the readiness entity. The audit rule and target URI must belong to one audit transaction; the connector event is checked separately by URI, rule, commit, EOS and reason. Audit and connector IDs are not assumed equal.

Off-Deny additionally retains a closed native request witness from the completed case-isolated request window, including its original source digest, request nonce, window digest and observed native transaction. Raw admission reopens the anchored window and requires exactly one native target event; collector admission also matches the independently captured raw-row transaction and request nonce. The redacted proof retains this witness and the separately verified audit transaction. Missing or duplicate target audit blocks, missing windows, changed event transactions and mismatched raw-row identities are rejected without equating the two ID namespaces.

The P4 event oracle additionally requires the actual action and effective mode. Executable Safe/Strict negative cases corrupt action, mode, target URI and follow-up response entity and must be rejected.

The H1 synchronization helper now persists a per-case prefix snapshot and a pause receipt before upstream release. The final proof binds original client status/exit, response bytes, pause/release, audit and follow-up artifacts by SHA-256; the expected follow-up digest comes from the host readiness entity. Negative tests reject a prior release, EOS, wrong prefix, changed pause record, changed identity and artifacts outside the authority root. Catalog paths are deduplicated by fixture basename.

The canonical collector validates the original audit and P4 files before its normal redaction. The retained canonical proof uses a target-specific audit witness and a whitelisted P4 event projection for those logs; the remaining file bindings continue to reference the original client, pause, release and follow-up artifacts.

The raw collector rejects pre-projected input and substitute audit paths. It requires the exact target request line in the same audit block as the rule, an independently fixed `ready\n` follow-up entity, and a bounded transaction ID unchanged by the existing sanitizer. These controls were added after an independent false-pass review; the final validator accepts only collector-produced redacted projections.

Raw and projected proof objects now have closed top-level and artifact-name sets. The collector rebuilds the canonical proof from allowed fields, and the case-result schema rejects extras. This prevents an unreviewed payload field from surviving the normal source-log redaction.

The H2 live-order oracle admits equal first-data and completion timestamps only when both describe the same received DATA+END_STREAM frame. Target cleanup, peer release and follow-up ordering remain strict. A reset alone establishes neither truncation nor prevented body disclosure. Canonical H1 host lifecycle remains a separate runtime gate.

In this record’s technical context, the progressive output filter forwards preceding DATA/FLUSH brigades before EOS. The progressive nonempty fixture is therefore not a precommit proof. The described Product contract does not promise reliable precommit P4 HTTP denial for ordinary responses. An EOS-only path without a preceding brigade remains theoretical here without a supported host fixture; native limit rejection is a different condition. This documentation adds no current source or host assessment.

The canonical First-Byte child now receives the raw-run authority covering its runtime, logs and result siblings. The main stage receives the explicit synchronized control root already used by the separate First-Byte child. Both Off fixtures are catalogue descendants with safe relative paths. Case discovery recognizes the exact nested Apache layout and preserves Apache-only applicability; the collector continues to reject parent traversal.

Historical fixture inputs are MIME `text/html`, an eight-byte inspection prefix,
a complete 44-byte entity and separate seven-byte/eight-byte controls below and
at the limit. The verifier binds effective rules, one native engine transaction,
the exact prefix, client completion and phase events. Reject requires the known
native error entity; ProcessPartial rejects duplicate or contradictory rule
evaluations. Connector offered-byte counters and actual engine-inspected bytes
remain distinct. Actual HTTP, match and forwarding observations remain external.

Synchronized Apache requests now publish the same source- and run-bound request-window receipt as ordinary requests. The window begins before the target client starts and closes after its completion, before mode-specific follow-up requests. Behavioral regressions reject missing begin/end and changed run identity, and verify that prior and follow-up phase events remain outside the target interval.

The collector maps Apache's native `phase4_deny_after_commit_abort` case to the selected canonical `phase4_deny_after_commit_abort_strict` case only when one target intervention carries the full Strict contract: rule 1100301, committed headers/body, EOS, late strict mode, abort action, original/visible 200 and intended 403. A missing transaction ID, missing or contradictory field, duplicate intervention or another connector prevents the alias. The observation retains its native status, transaction and artifact evidence, and the existing pass gate still applies.

The current Framework master already includes the native case-identity dependency from [Framework PR #197](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/197). Registered runner paths resolve to their catalog ID through request windows, case results and child forwarding; the historical YAML name remains unchanged. This is required by the P3 redirect fixture, whose declared name differs from its catalog ID. Uncatalogued copies retain their declared name, ambiguous catalog identities are rejected, and an explicitly wrong case ID still fails. The Apache change builds on that merged dependency; its PR delta does not include those identity files or the separate NGINX changes from that PR.

documentation checks covered 476 language pairs. Inventory and archive were regenerated and checked on that final source. These checks do not replace the final clean-head Apache host lifecycle.

The delivery port resolves P3 redirect identity between YAML name and catalog ID and enables rule auditing in both Safe/Strict fixtures. This preserves source and collector conditions; actual host and collector results are retained externally.

The Off-Sentinel proof now requires the canonical completed request window and its source revision, begin anchor and log digests. A retained metadata witness proves the absence of target interventions after raw-log scrubbing, including events written after the request interval. Raw ingress, collector projection and finalization reject target-URI or audited-target-transaction interventions and changed windows, witnesses or revisions.

The delivery base was subsequently refreshed to Framework master 5dd49e2 after merged PR #203. Its NGINX runtime-evidence changes are preserved; only the Apache task delta is carried forward. The active inventory and specialist archive were regenerated from the combined source and checked. Final Apache H1/H2 host validation on the clean delivery commit remains pending.

The local delivery branch also incorporates Framework master `2eb250a3ec35d80df5380ff9aea09701864ff535`. Its Envoy H2 registry additions retain the nine Apache H2 cases alongside ten cases for each Envoy profile; its shared reset-validation refactor preserves the received-frame and positive-reset-code contract. The combined source still requires fresh current-head CI, Cloud and host validation.

Apache also registers `phase4_off`, `phase1_header`, `phase2_allow`,
`limit_reject`, `limit_partial`, `limit_at` and `limit_under` (15 cases).
The original URI-based `phase1` remains separate from header rule `1100001`.
The legitimate POST uses the same rule set as P2 deny and binds the complete
upstream request entity by byte count, SHA-256 and request completion. P1/P3
peer and follow-up controls use the same configuration and reject disruptive
rule matches. Native limit cases select `SecResponseBodyLimit 8` with explicit
Reject or ProcessPartial, retain native engine debug provenance, and measure
client bytes and stream completion. Reject after a seven-byte committed prefix
requires a positive target reset; partial forwarding requires the complete
synthetic entity with exactly eight engine-inspected bytes. At/under controls
forward eight/seven bytes. All cases preserve the healthy peer and follow-up
on the original TLS connection and independent native cleanup.

These new cases require fresh host qualification. The progressive Apache path
has no supported fixture that withholds original output until P4 EOS, so a
precommit P4 deny remains unqualified. A real API fault is a separate outstanding
H2 obligation: the existing `apache-i12/acceptance/fault_boundary.c` and
`build_observed_module.py` provide an instrumented test-module path with its own
source/build/capture receipts. Such a module cannot be substituted for the
native component-record module used by this adapter. Upstream reset, native
limit rejection and a rule deny retain distinct causes.

The canonical no-CRS event, case-result and aggregate P4 schemas now retain
explicit `off` alongside historical `minimal`, `safe` and `strict`. The case
CLI preserves this mode from native metadata. Unknown modes remain rejected;
the schema change does not qualify a host intervention or infer an action.
Canonical case normalization also retains explicit `off` from that metadata.

Canonical Off proofs name the original response artifact `client_entity_artifact`
in their file and digest maps. Raw ingress retains its native `body` key; the
collector verifies it before projection. The projected verifier requires the
alias in both maps, rejects duplicate or missing names, and reopens the original
entity for digest and expected-byte verification. The source publisher's payload
filter remains unchanged. Sentinel and deny regression fixtures must admit valid source payload and reject altered original bytes or claimed digests.
