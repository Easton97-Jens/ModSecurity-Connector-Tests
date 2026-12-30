# Change record for Apache H1 collector and proof binding

**Language:** English | [Deutsch](20261202-04-apache-h1-collector-proof-followup.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | `20261202-04-apache-h1-collector-proof-followup` |
| UTC date | 2026-12-02 |
| Framework delivery base revision | `8d5e7025f1ab0c07d91f58c61a69b5eca29a6654` |
| Retained follow-up revision | `2fb505234ef1ef9c0d45de9ea0cce9f361e7fbb0` |
| Issue or pull request | [Framework PR #223](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/223), following merged [Framework PR #209](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/209) |

## Motivation and problem statement

The Apache H1 smoke summary expected YAML basenames although two Phase 4 fixtures publish different runtime case IDs. The additional FirstByte child inherited the launcher's output channel and could lose its diagnostics when that channel closed. Its error could also replace an earlier stage failure.

The generic protocol gate required an intervention event for the Off sentinel, whose dedicated original proof intentionally establishes the absence of that event. Event-bound Off deny evidence also needed a source field that the generic client-identity gate rejected. Review then reproduced false acceptance through alternate case-ID fields, a mismatched canonical source, and canonical decision or catalog metadata that contradicted an otherwise valid original proof.

The invocation contract must distinguish the Framework helper call from the
connector MIME decision; source checks do not measure that decision.

## Affected components and security boundaries

This Framework change covers `connector_suite/adapters/apache/harness/run_apache_smoke.sh`, `connector_suite/modsecurity_connector_ci/runtime/lifecycle/run-no-crs-baseline.sh`, `connector_suite/modsecurity_connector_ci/runtime/lifecycle/apache_phase4_content_type_synchronized_upstream.py`, `ci/checks/catalog/no_crs_baseline.py`, their focused tests, and generated inventory/archive bindings. The boundary is evidence identity and publication: case, run, source, request, protocol, decision, original artifact authority and digests must agree before a PASS is retained. The change does not modify connector product source, the Parent gitlink or MRTS.

## Acceptance criteria

- The selected runtime IDs reach the strict summary completeness guard; missing, duplicate and unexpected results still fail.
- FirstByte output is retained through the existing sanitizer, and a previous stage error survives a later child failure.
- Valid Off sentinel and deny proofs pass their dedicated HTTP/1 checks; wrong source/run, identity aliases, catalog values, decision fields and transactions fail consistently during final validation.
- Every actual Framework case writer receives exactly one explicit validated output authority; misplaced copies and missing, wrong or duplicate arguments fail the regression test.
- The MIME helper accepts the two registered body markers, preserves the omitted-marker default, forwards the selected bytes after the synchronization barrier, and rejects an unknown marker before publishing a listener.

## Alternatives considered

Dropping the summary completeness guard, fabricating an Off sentinel event, omitting source binding or relaxing payload redaction would weaken the evidence contract. Changing a global literal count from four to three would preserve a brittle test. The selected approach uses runtime metadata, the existing original-proof verifier and captured arguments from the three actual writers.

## Implementation decision

Resolve selected IDs with `runtime_case_id(load_case(...))`. Capture FirstByte stdout/stderr in run-local files, append them to the existing raw stage logs for sanitization, and preserve the first nonzero stage status. Route only the dedicated Apache Off contracts through their original-proof validator. Resolve accepted `case_id`, `case` and `name` inputs before the source check; repeat run/source binding in final consistency validation. Bind Off deny action, mode, commit and transaction metadata to the reopened, hash-checked native event, and bind phase/rule metadata to the catalog. Admit the event-bound source field only when that dedicated proof validates.

The current Framework master is integrated as a dependency. Generated source bindings are refreshed through the native inventory and archive tools. The stable inventory-selected completeness-test name is retained with its expanded missing/duplicate/unexpected assertions.

The MIME CLI admits only `no-crs-response-body-marker` and `no-crs-phase4-exec-sentinel` through `--body-marker`; omission retains `no-crs-response-body-marker`. The selected UTF-8 bytes become the synchronized upstream's later chunk. Existing MIME, timeout, control-root, pause/release, EOS and evidence rules remain in force.

## Changed files and tests

Focused coverage includes `test_apache_smoke_case_output_root.py`, `test_native_first_byte_shell_environment.py`, `test_result_identity_contract.py` and `test_apache_off_proof.py`. The writer test executes `case-info`, `request-window` and `materialize` with argument capture. Nine mutations remove, change or duplicate each writer's authority; a copy elsewhere cannot satisfy that writer's contract. Off regressions exercise accepted identity aliases, canonical source/run mismatch, modified decisions/transactions, catalog phase/rule mismatch, and legitimate eventless sentinel/event-bound deny controls.

`test_apache_phase4_content_type_synchronized_upstream.py` starts the real helper CLI and reads its original chunked HTTP/1 wire output for omitted/default/sentinel marker inputs. It checks the custom MIME header, 17-byte prefix while paused before EOS, marker absence before release, exact final chunk bytes, completed server evidence without persisted payload, and closed listener. Unknown input exits 2 without publishing control files.

The Apache example-guidance regression now follows the current EN/DE configuration table and generated-reference links. It checks progressive bucket forwarding and Safe log-only behavior in the concise examples, and retains the stricter no-wait-for-EOS and terminal-EOS-only retention assertions in the generated references. Whitespace normalization avoids coupling semantic guidance to Markdown line wrapping.

`test_apache_phase4_config_defaults.py` compiles `apache_phase4_config_probe.c` against the selected external Parent resolver and Common configuration/status sources. The five primitive contracts are: an unmerged unset mode resolves to Off, explicit modes, Safe/Strict inheritance through an unset child, explicit child Off and merged default Off. Byte snapshots must preserve inputs. A wrong-default header mutation must fail the default check while retaining the compilation path. These are configuration contracts, not host acceptance.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

- `test_apache_phase4_config_defaults.py`

Canonical status readback requires Apache Off run/source binding for a claimed PASS, live execution, or a retained Off proof. Unexecuted catalog placeholders without proof do not claim that evidence and therefore need no run/source fields. Regression checks retain rejection of missing or foreign bindings for all three evidence claims, preserve inactive rows, and exercise completed client-observation finalization and readback.

## Security impact

The repaired paths prevent inconsistent evidence from being promoted to canonical PASS. Originalproof replay covers the source-alias bypass and the alternative metadata-mutation paths, with legitimate controls. Artifact authority, digest verification, request windows, payload redaction and the sentinel's negative event witness remain enforced. The findings concern Framework evidence integrity; they do not establish an exploitable HTTP product vulnerability.

## Documentation and runtime evidence

This language pair describes Framework changes. Native results, CI/Cloud checks and independent audits belong in external run artifacts with exact Parent/Framework revisions and original bundles. They do not qualify another revision. The source keeps HTTP/stream, disclosure, identity, request-window, ACL and cleanup requirements separate; this document adds no host finding and claims no current acceptance.

The repeated lowercase revision shape remains centrally defined as `SOURCE_REVISION_HEX_PATTERN`; string conversion, `re.fullmatch` and failure paths remain intact. Diagnostic action, frozen implementation and workflow/lock generator bindings must be checked as one source role. The generator may migrate only from its explicitly previous role; foreign and older roles remain rejected. Inventory and archive are produced by their maintained generators. Normative Cloud/Quality-Gate requirements remain conditions of the corresponding handoff.

## Checks not run

Historical host, CI, Cloud and diagnostic artifacts are maintained outside the
repository. Every subsequent PR head requires its applicable CI, Cloud and
native evidence independently; this record predicts no results and claims no
Framework sanitizer build.

## Limitations and residual risk

**Latest source synchronization:** Parent candidate `1985ee990150e25d638ac3bb05c1249c47d3f0d8` integrates master `70bec7f0ec53da41ae81e6096a376e7fe4208359`. Its new Common run-only provenance API is outside the Apache APXS source list; the task's four Apache source changes remain intact. Framework master `1b8a0905ea503240e471d5acece7e90890d4cfdf` remains integrated with its shared status/collector additions, and the generated inventory/archive were regenerated. The selected Apache H1 contract still contains 21 required cases; missing selected cases remain failures, with no `NOT_EXECUTED` suppression. The private Action fixture, workflow and oracle now bind the exact Parent candidate and reject retired `b75bce10cd96229a02223517d8d92e6f48f7680e` and earlier revisions. Local Secrets scanning has resumed. Fresh current-head CI, Cloud and host acceptance remain required.

`full-lifecycle-apache`, canonical evidence validation and TLS-ALPN H2 original-bundle validation are distinct evidence layers requiring independently bound external artifacts. A historical PASS or local test does not qualify another revision. Strict reset evidence retains actual received bytes and same-connection peer/follow-up observations; no general prevented-disclosure or precommit-deny claim follows. Controlled engine-error probes use separately instrumented modules. Retained sanitized projections and client artifacts preserve their documented evidence boundary.

## Final diff and review status

This EN/DE record follows Framework PR #223 through source, generated metadata and Product-binding changes. External run artifacts remain bound to their original revisions;
subsequent exact heads require independent evidence. Local source checks and independent Action implementation review precede each immutable pin. No merge or Parent gitlink update is implied. Documentation, whitespace checks and original receipts are retained in external task evidence; no secrets, raw payloads or unreviewed logs are copied into the record. The synchronization entries below retain the revision history and their preparation-time requirements.

**Historical master integration:**

Merge Framework master `3d7ac0666e924a1cb36118b3efa6a1e93e48c3be` into this PR without rewriting its history. Preserve the upstream inventory scenario attestations and parser fuzzers, then regenerate the active source bindings and archive. The combined native capture contract contains 89 sources: the Apache configuration probe and all three new upstream parser fuzzers remain included. Pin the Product fixture to `361cdfca9b96a093cd7dbe2474de2b18ba26b199`, which incorporates current Parent master and preserves the Apache resolver. Update the private diagnostic action guard and reject the retired Product fixture explicitly. Fresh CI, Cloud 0-new-Issue/Quality-Gate and exact-pair host acceptance remain required for the resulting heads.

**Product metadata synchronization:** Parent master advanced through metadata-only submodule update `e6006ddb5e086ef9d2e89e923cf5f04c795db94e` and documentation/policy update `4a3b358723a26f18ee67f11ecc1800019f7fc68d`. Their integration into the Product PR produces `d4d06a833d710fc15ebf01095945474f8bd49864`; the Apache and Common source trees remain byte-identical to `361cdfca9b96a093cd7dbe2474de2b18ba26b199`. Bind the exact Product fixture, private diagnostic guard, workflow oracle and generated immutable action role to this successor, rejecting the retired Product fixture. This metadata synchronization does not extend prior runtime claims to a new revision; fresh current-head CI, Cloud and host qualification remain required.

**Product source synchronization:** Parent master subsequently added a Common capacity-test formatting assertion and SPDX/upstream comment headers across Apache and Common, with an additional lint check. The Product candidate `9fb3b786949cb0be92cdec9b49c2dfba3ae34d01` incorporates master `d53dff08949dcf5e73bbd01fad951eea8438b589`. Its source hashes differ from the earlier pair; its runtime, CI and Cloud acceptance is not transferred.

**Product report synchronization:** Product successor `6150f1825d34bb9c9d108df29e87aaa5c276d144` integrates master `7c498c19b16e280bb7973491a25339b2e3f56f49`, which updates report retention, generated-output ignores and one lint prerequisite. Bind the exact fixture, diagnostic guard and workflow oracle to this successor; explicitly reject retired `9fb3b786949cb0be92cdec9b49c2dfba3ae34d01` in the offline test. Preserve all argument, warning, deadline and source-identity controls. External runtime, CI or Cloud artifacts must not be relabeled for this successor. Fresh qualification remains required for the resulting exact heads.

**Subsequent master synchronization:** Framework master `5e2dfc171db9b382b40ca764aff9ff19c7bcd256` is integrated, retaining its HAProxy runtime-source reader; the two conflicting inventory/archive outputs were regenerated from combined sources. The execution graph remains unchanged. Product candidate `050b50b7a5bf163738ce8ba652b3a4d0a6f0c08a` incorporates Parent master `5e2199dc84c2848bf05251307acdb6b2c4b9a441` and a documentation follow-up that clarifies revision-bound acceptance. Bind the exact fixture, diagnostic guard and workflow oracle to it and reject retired `8b668a00b5567fec1b86222e5283a3ea7da3227d`. Preserve the existing diagnostic controls and separate immutable Action review/pin sequence. Earlier native, CI and Cloud acceptance remains revision-bound; the resulting exact heads require fresh qualification.
