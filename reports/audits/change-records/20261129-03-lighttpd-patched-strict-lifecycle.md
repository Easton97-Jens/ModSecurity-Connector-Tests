# Lighttpd patched Strict lifecycle

**Language:** English | [Deutsch](20261129-03-lighttpd-patched-strict-lifecycle.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | 20261129-03-lighttpd-patched-strict-lifecycle |
| UTC date | 2026-11-29 |
| Framework base revision | `ed2de63098effb27933506a043cc7c55b7620568` |
| Issue or pull request | Pre-publication review on `codex/lighttpd-h1-framing-strict-20261129` |

## Motivation and problem statement

The patched Lighttpd lifecycle runner covered Safe P4 but lacked a canonical Strict postcommit case. The collector also omitted the existing Strict case ID from the guard that rejects later technical failures.

## Affected components and security boundaries

Framework patched lifecycle runner, probe, result writer, profile resolver and collector. Parent H1 abort implementation is an external dependency. Preserve trusted namespace admission, source/run/transaction binding and raw host-event validation. Parent gitlink unchanged; MRTS read-only.

## Acceptance criteria

Select the existing Strict catalog case without verified capability promotion; observe a client prefix before upstream completion, incomplete declared entity followed by EOF, correlated host abort, and healthy follow-up. Reject missing/mismatched evidence and later technical faults. Retain the existing Safe case.

## Alternatives considered

A bounded connector diagnostic alone does not integrate canonical Framework selection. Marking capabilities verified without the canonical host run would overstate evidence. Bypassing namespace admission was rejected.

## Implementation decision

Run a separately configured Strict host after the Safe host inside the admitted namespace, using a bounded synchronized upstream/client probe and fail-closed writer. Make late_intervention_abort selectable as implemented_not_asserted. Carry the explicit Strict result row through generic collector ingestion and apply normal-outcome technical-fault precedence to the Strict case ID.

## Changed files and tests

`run_patched_full_lifecycle.sh`, `write_patched_lifecycle_results.py`, new `patched_strict_probe.py` and `test_patched_strict_probe.py`; lifecycle `resolve-full-lifecycle-profile.py` and `test_full_lifecycle_profiles.py`; `collect-no-crs-source.py` and `test_collect_no_crs_source.py`. `connector_suite/adapters/lighttpd/tests/test_patched_host_contract.py`: corrected Framework path resolution and Strict source-contract expectations.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

- `make check-change-records check-bilingual-docs check-doc-links PYTHON="${PYTHON}" PYTHON_ENV_AUTO=0`

The Common adoption check requires the matched H1 abort export and recorded
host action; `late_intervention_abort` and `abort_connection` remain exactly
`implemented_not_asserted`. Negative tests reject missing module/core APIs
and capability promotion.

## Security impact
Legitimate abort alone remains eligible; later faults cannot preserve PASS. Namespace and event-binding gates remain required. No new Sonar pass is claimed under the user suspension.

## Documentation and runtime evidence
This EN/DE pair and `connector_suite/adapters/lighttpd/harness/README.md` with `README.de.md` document Framework integration. Strict transport, independent follow-up, original raw technical events, EOS and cleanup remain separate proofs. An HTTP status alone cannot override contradictory transaction events. this documentation claims no canonical qualification.

## Checks not run
Canonical full-lifecycle host execution remains unavailable in that namespace environment. Full CI/current-head Quality Gate has not run.

## Limitations and residual risk

H1 selection only; H2/H3 remain unavailable. implemented_not_asserted is not verified. Three collector tests require a clean trusted tree/regular common.sh and were skipped in this modified checkout. Parent abort behavior still requires exact-source canonical host evidence.

## Final diff and review status
Pre-publication review snapshot: the candidate is locally committed and rebased onto trusted Framework master `ed2de63098effb27933506a043cc7c55b7620568`; the integration follow-up is locally validated. The coordinator reviewed the source, pin and validation changes. Publication, current PR checks and merge have not been established by this record. Parent gitlink and MRTS are unchanged. No raw payloads, credentials or sensitive logs are recorded.

**Current delivery candidate.**

The user selected delivery of candidate corrections while canonical acceptance remains open. The initial delivery validation used Framework base `e69e60b36fd754f64388b8c631f6492853a19dbe`; the post-bootstrap stage below supersedes that base. The Framework capability validator requires exactly `implemented_not_asserted` for the 14 implemented H1/P4 candidate capabilities; its regression rejects `verified` and `not_implemented`. Inventory source bindings and the specialist archive were refreshed through the native generator; active selection and offline exceptions are unchanged. Log `framework-patched.log`. Canonical Stock attestation, the canonical patched host run and genuine engine API failure evidence remain open.

After the separate trusted bootstrap PR, the unpublished candidate was transferred onto Framework master `ed2de63098effb27933506a043cc7c55b7620568`. Hosted analysis uses immutable Parent `ad4b6b62073a647a1d9497525224836b8f06affa`; the token-bearing workflow references only the already merged private action at `ed2de63098effb27933506a043cc7c55b7620568`. Source contract, native pin synchronizer and generated lock remain exactly bound. `late_intervention_abort` and `abort_connection` remain exactly `implemented_not_asserted`. Negative tests reject missing module/core APIs and capability promotion. Workflow/security contracts and offline diagnostics require external run artifacts.

The additional Common adoption regression passes, including negative API and promotion mutations.

The canonical action-provenance negative test must mutate the current reviewed SHA. The mutation now uses the exact reviewed `COMMIT` constant and first requires its presence in the source. Corrupted provenance remains rejected; no workflow gate is weakened.

The subsequent hosted archive check detected the changed source digest of this negative test. The specialist archive was refreshed through the native generator; exactly one source digest changed, with active selection and test definitions unchanged.

`write_optional_late_event`, `is_optional_late_event` and `record_event_failure` are now extracted as exact productive definitions before `write_event`. Product code, warnings and host stubs were unchanged. This repairs the dependency closure of the Product fixture transition required for Lighttpd.

After publication of the helper-closure fix, PR workflows were absent because the meanwhile merged Framework PR #197 introduced conflicts in the two generated test metadata files. Master `4a8f645ccfcabf57b0e51492d798ee67f3c947a4` was integrated without rewriting published history. Its active executions and offline exceptions are fully preserved; task source digests and the specialist archive were regenerated natively from this combined tree. Independent collector changes from both tasks are retained. An earlier green CI result does not verify the new merge head.

The harness correction extracts the unchanged prefix, acknowledgement and EOF read steps from the Strict probe and the identity check from the writer. Deadlines, byte bounds, technical-failure rejection and raw EOS metadata are preserved. The pause filename is centralized and an unused binding is removed. The shared transaction-ID pattern uses `\d` with `re.ASCII`; regressions reject Arabic-Indic and fullwidth decimal digits in the probe and both writer identities. A new hosted analysis proving zero issues remains pending for this follow-up. Canonical Stock and patched acceptance remain open.

After the Cloud corrections, Framework master `5dd49e2443fb9bac4bac8e4654eec3eaa325107d` from PR #203 was also integrated without rewriting published task history. Conflicts again affected only generated test metadata; the new master active executions and offline exceptions were retained and task source digests regenerated natively. The collector retains both the new NGINX invocation-receipt checks and Lighttpd Strict failure precedence. CI and Cloud acceptance must verify the resulting new PR head.

The smallest follow-up extracts only the existing expected fixture-field check, including exact type comparison and identical error text, into a helper. Target/follow-up fault precedence, identity binding, event selection and raw EOS projection are preserved. A new hosted analysis proving zero issues remains pending; canonical Lighttpd acceptance remains open.

Normal merge integration preserves the B1 native entry with exact `RUNTIME_SOURCE` binding, 80 default execution definitions and 1,150 offline exceptions including five AWK staging entries and expanded Python staging fixtures. Lighttpd and HAProxy extraction closures remain intact. The B1 fixture requires the independent `independent_overlap` property and separate Parent B1 runtime implementation. Source, test and gate contracts remain unchanged; actual compilation, runtime and hosted outcomes are retained externally.

The two subsequently merged Framework changes #199 and #206 were integrated together from master `2eb250a3ec35d80df5380ff9aea09701864ff535` through a normal merge; their Envoy/H2 sources are unchanged. Conflicts were limited to generated test metadata, regenerated natively from the complete current selection. The combined new PR head requires its own fresh CI and Cloud evidence; canonical Lighttpd host acceptance remains open.
