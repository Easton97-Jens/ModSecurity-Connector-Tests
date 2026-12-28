# Change Record: 20261114-01-cross-connector-review-regressions

**Language:** English | [Deutsch](20261114-01-cross-connector-review-regressions.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | 20261114-01-cross-connector-review-regressions |
| UTC date | 2026-11-14 |
| Framework base revision | `6e2c433a9c4e63df0634442b2bb63f151917dac5` |
| Issue or pull request | [Framework PR 171](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/171) |

## Motivation and problem statement

Framework regressions must distinguish the corrected connector behaviors from source-only assertions and preserve honest source/host evidence boundaries.

## Affected components and security boundaries

Framework owns reusable tests/checker/runner; Parent owns product behavior. MRTS remains unchanged. The ten logical profiles are Apache native; NGINX native; HAProxy HTX; HAProxy SPOE/SPOP with native response companion; Envoy ext_proc; Envoy ext_authz with response companion; Traefik native middleware; Traefik forwardAuth with response companion; Lighttpd Stock sidecar; and Lighttpd patched native.

## Acceptance criteria

Response observation cannot impose a duplicate body limit; append Reject and EOS rule outcomes remain distinct; optional event failure cannot relax native enforcement or Strict abort. Runner rejection precedes execution, admitted argv remains literal, path grammar is tested, and failures clean up child processes. Tests and documentation must preserve the Parent/Framework ownership boundary and describe outstanding evidence explicitly.

## Alternatives considered

Source-pattern-only checks cannot prove causal append/EOS behavior or executable runner boundaries. Existing compiled product seams, native Engine fixtures and actual helper/process tests were extended instead of weakening admission or substituting a fixed system binary.

## Implementation decision

Common response observation uses saturating `uint64_t` counters at `UINT64_MAX`, without a second response inspection/delivery limit at `SIZE_MAX` or 4 GiB. Native API chunk lengths remain `size_t`; request overflow guards and separate memory, storage, chunk, frame and timeout controls remain. Runtime body-progress ABI consumers must rebuild against matching headers. Go response-summary byte fields remain `int64` and saturate at `MaxInt64`; `uint64` chunk counters saturate at `MaxUint64`. Both continue to the actual Engine/EOS path after saturation and preserve request and transport guards.

A native response-body Reject requires a valid accepted append before EOS plus actual intervention metadata: RESPONSE_BODY, disruptive 1, status 403, raw redirect URL NULL and no rule ID. Exact English log prose and the SDK logged-ID list are not causal authority. A genuine EOS rule intervention stays distinct; malformed/API/technical errors remain errors. Apache post-commit native Reject seals/aborts in every mode and preserves native status/first cause without a second response.

The optional Safe event exception is restricted to healthy, completed, committed phase 4 with an actual causally correlated rule intervention. It never covers native body-limit Reject, API/processing/native-audit errors or an earlier mandatory event failure. Event-only sink/short-write/serialization/allocation failure warns without changing response or required native audit/cleanup. Strict abort remains effective even if event emission fails. Lighttpd patched-native Reject is terminal in every mode; Common rejects body-limit LOG_ONLY host actions in phase 4 as well as phase 2. Traefik preserves physical Wire-DENY 403 before commit and reports a typed native-Reject error after commit; Envoy preserves the typed error before generic Deny/Continue can discard its cause.

Runner admission now returns typed validated binary/module/output values consumed at execution sinks. Literal argv handling preserves legitimate admitted binary names; NGINX and SecAuditLog paths have separate grammar-aware representations and explicit rejection of unsupported syntax. PID handling accepts positive integers before process-file access. Cohesive helpers reduce the main function complexity while preserving source/manifest admission, credentials, worker, audit and cleanup assertions.

## Changed files and tests

Changed reusable fixtures and selections under `connector_suite/modsecurity_connector_tests`: native intervention normalization and Engine limit C fixtures; companion transport/runtime fixtures; Apache lifecycle, native-limit and event-sink tests; HAProxy native/host/physical-event/Engine-limit tests; NGINX logging/error-page tests; runtime event/observation, companion-counter and rule-ID tests; runner and its new behavioral regression file. The NGINX adoption checker and its complete mutation suite preserve evidence checks after context grouping. Runner tests exercise real path admission, symlink/ownership/manifest rejection before execution, literal process argv, malformed PID rejection, configuration grammar boundaries, scenario orchestration and child cleanup. Final Envoy/Traefik response-observation and Lighttpd/Traefik/Envoy native-Reject regressions exercise actual Engine/EOS paths and physical bridge fixtures, preserving request overflow guards and distinguishing precommit denial from postcommit errors.

The CI compatibility follow-up changes `connector_suite/modsecurity_connector_tests/test_haproxy_binding_refactor.py`: its C stub accepts the five intervention arguments and rejects nonzero response append/EOS context in the one-shot request evaluator. Positive rule-ID cases use complete Engine metadata; bare bracket IDs and `id:42` remain negative provenance controls, alongside malformed and out-of-range metadata. Product, Parent pin, CI and gates are unchanged.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

- `make check-common-helpers ON_DEMAND_TESTS=1 FRAMEWORK_ROOT=$F PYTHON=$PY BUILD_ROOT=$E/sonar-followup/common-helpers`
- `make check-nginx-common-adoption FRAMEWORK_ROOT=$F PYTHON=$PY`
- `make check-bilingual-docs check-doc-links FRAMEWORK_ROOT=$F PYTHON=$PY`

## Security impact

These changes preserve enforcement and distinguish native limits, genuine rule decisions and technical failures. The runner review did not demonstrate four command/path-injection vulnerabilities in the pre-existing admitted argv flow; the fixes make admission-to-sink authority explicit and correct a reproduced configuration-path serialization defect. Source/binary admission, canonical-path, symlink, ownership, single-link, manifest, worker, audit and cleanup controls remain. No suppression, gate weakening, dependency installation or MRTS change is part of this followup.

## Documentation and runtime evidence

Parent EN/DE phase, ABI and profile documentation is coordinated in `CR-20261114-cross-connector-review-followup`. This Framework pair records reusable regression evidence. Fresh rebuilt native host execution and remote current-head Sonar analysis were not run at this record commit: native artifact admission requires the clean product commit, and CI/Sonar delivery analysis requires push. Subsequent receipts are tracked on [Parent PR 448](https://github.com/Easton97-Jens/ModSecurity-conector/pull/448) and [Framework PR 171](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/171). Earlier native results belong to their original source identities. Compiled seams and real Engine fixtures do not establish all-host runtime behavior. No native 32-bit execution, all-profile host matrix, all-Go validation or new Sonar-zero claim is made. These omitted delivery checks remain required; this record does not exempt them.

## Checks not run

Fresh native execution and post-commit/push CI/Sonar analysis remain required; reasons and tracking PRs are documented under “Documentation and runtime evidence”.

## Limitations and residual risk

The source/host evidence boundaries documented above remain. Selected regressions replace neither a host matrix nor native 32-bit execution; final delivery checks are still required.

## Final diff and review status
Record pair prepared for coordinator review; no commit, push or merge by this author. Framework uses its documented paired-template alternative because no Framework scaffold generator was found. Final source review, exact-head evidence reconciliation and PR delivery remain with the coordinator.

### Second-wave review and verification

The second wave addresses Parent maintenance work in private Common/Apache/HAProxy helpers and callback-address spelling, and Framework maintenance work through cohesive fixture helpers, flat case matrices and exception checks scoped to one call. All 97 C-fixture assertions and existing Go Fatal assertions are preserved. Stale HAProxy five-argument/request/bare-ID controls and five Runtime extractor lists were updated for the six-argument contract and const mock boundaries. The phase-2/phase-4 host-action guard remains byte-identical to `d0bc8b51c8a07582b4554574c2fb55aa30ca88e1`.

Execution counts, timings and CI/Cloud results remain in external run artifacts with their exact source binding. Overlapping selections are not added. The final audit check separates failure and success: only a caught `FixtureFailure` sets failure status and is re-raised; successful validation sets success status. Observed final counts are stored before validation. No scanner or Quality-Gate contract is suppressed; the corresponding handoff requires fresh matching evidence.

`$PY -m unittest -v modsecurity_connector_tests.test_runtime_host_action_validation modsecurity_connector_tests.test_lighttpd_i10_adapter_errors modsecurity_connector_tests.test_traefik_i10_dispatcher modsecurity_connector_tests.test_envoy_bridge_failures modsecurity_connector_tests.test_runtime_event_sink_failures modsecurity_connector_tests.test_runtime_response_observation_policy modsecurity_connector_tests.test_native_result_event_protocol modsecurity_connector_tests.test_i09_native_decision`

### Final native-audit completion check

Final review found that the runner parsed the audit after shutdown but discarded that snapshot, so a late duplicate could escape the earlier per-request ownership check. The new `verify_final_audit` reads the final audit once, revalidates every scenario through `validate_audit_result`, and refreshes receipt counts/rule IDs from those final records. Admission, artifact/source identity, credentials, managed shutdown and listener checks remain intact.

These are real parser/validator tests with controlled HTTP/storage/socket I/O; each exception assertion contains one invocation. The native fixture module and artifact admission contract are unchanged. Fresh execution of all nine native scenarios with the newly committed Framework identity and subsequent CI remain required before delivery; this unit result does not claim them.
