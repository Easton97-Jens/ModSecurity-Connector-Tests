# Change record: CR-20261211-apache-precommit-terminal-regression

**Language:** English | [Deutsch](CR-20261211-apache-precommit-terminal-regression.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | CR-20261211-apache-precommit-terminal-regression |
| UTC date | 2026-12-11; validation in progress |
| Framework base revision | `2dd0f9498c9bcd31431f84bd4a6e7d180d317527` |
| Issue or pull request | [PR #256](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/256) |

## Motivation and problem statement

The Apache Phase-4 terminal regression needs a producer that reaches the connector before any response bytes have been committed. The original progressive producer sends a prefix and flush before the terminal marker, which cannot establish the precommit premise of the HTTP 403 oracle. The known HTTP/2 ErrorDocument regression remains part of the required host acceptance.

## Affected components and security boundaries

The Framework owns the Apache rogue producer, smoke harness, lifecycle regression selection, canonical event collection, source wiring tests, configuration-reference generator and inventory metadata. The boundary under test is the connector's decision before host output, including ErrorDocument handling, discarded rogue bytes and subsequent requests. Connector implementation changes belong to the separate Parent repository. MRTS is outside this change.

## Acceptance criteria

The precommit variant must invoke Phase 3 with an empty brigade, then supply prefix, blocking marker and EOS together in the terminal brigade. Its trace must identify the selected variant. H1 and H2 ErrorDocument regressions must retain their HTTP status, byte-disclosure, event-identity and connection-reuse assertions. Existing progressive coverage must remain available. Source tests, inventory bindings, documentation generation and required host acceptance must pass on the delivered revision; CI and SonarQube Cloud results must bind that revision.

## Alternatives considered

Reusing the progressive producer would retain an already committed response while claiming precommit denial. The named precommit variant makes that premise observable. Framework fixtures and validators remain in their owning repository; the Parent supplies the corresponding Apache output-filter change.

## Implementation decision

Add `phase4-terminal-rogue-precommit`, selected through `APACHE_PHASE4_ROGUE_PRECOMMIT`. A NULL payload produces the empty first callback. The later brigade carries prefix, marker and EOS, followed by the rogue suffix used by the terminal-discard checks. The original producer continues to serve progressive scenarios. The lifecycle runner selects precommit mode for the H1/H2 deny and ErrorDocument cases. Validators retain the original denial, no-leak, rule-identity, precommit-event and follow-up checks.

Repair native test fixtures against current Parent wiring: supply fail-fast stubs for unhosted Apache transport symbols in the event-sink fixture; retain real APR-bucket evaluation in the response-limit fixture; locate the effective phase4-mode predicate; and verify Parent Make delegation plus the Framework target and lint wiring. Make the isolated Autotools transaction-ID control directory traversable by its Apache worker. These changes preserve the runtime assertions.

Update the EN/DE configuration-reference generator and regenerate inventory bindings and the test-selection archive from their source contracts.

Bind the smoke harness audit check for the rogue request to its actual fixture path `/__phase4_rogue`. The official unused-import baseline generator removes exactly two stale F401 entries for `test_root` from the cleanup fixtures. The check criteria and validators remain intact.

Repair the shared native fixtures discovered by the required suite: use a short private external storage root for transport paths and reject path truncation explicitly. Align the Envoy profile fixture with the current capability declaration: assert successful admission for the supported profile and retain rejection when the postcommit capability is disabled.

Bind a canonical Apache event to the selected run only after the collector has filtered it by transaction and validated the complete result binding. The event must identify Apache native HTTPD integration and the exact bound transaction. Add a missing `run_id` to a copied event; reject conflicting existing identities and leave incomplete bindings unbound. The raw event log and its hash evidence remain unchanged. This repairs the missing run identity exposed by the separate H1 evidence gates.

## Changed files and tests

- `connector_suite/adapters/apache/harness/mod_phase4_terminal_rogue.c` and `run_apache_smoke.sh`: named producer variant, explicit selection and trace validation.
- `connector_suite/modsecurity_connector_ci/runtime/lifecycle/run-apache-phase4-response-regression.sh`: precommit deny and ErrorDocument selection.
- `connector_suite/modsecurity_connector_tests/test_apache_phase4_response_regression_wiring.py`: producer, filter-order and paired documentation assertions.
- `connector_suite/modsecurity_connector_tests/test_apache_event_sink_failures.py`, `test_apache_native_response_limit.py`, `test_apache_intervention_cleanup.py` and `test_apache_rules_set_cleanup.py`: native fixture and delegated-target checks.
- `connector_suite/modsecurity_connector_ci/checks/connectors/apache/check-apache-autotools-bootstrap.sh`: isolated worker access to the transaction-ID allow control.
- `connector_suite/modsecurity_connector_ci/checks/documentation/connector_config_reference.py`: current EN/DE terminal-brigade semantics.
- `connector_suite/config/testing/active-cases.json` and `connector_suite/reports/testing/test-selection-archive.generated.json`: generated metadata refresh.
- `connector_suite/modsecurity_connector_tests/response_companion_transport_test.c` and `transaction_phase_runtime_companion_test.c`: short transport paths with truncation rejection, current Envoy positive admission and capability-disabled negative assertions.
- `ci/checks/analysis/unused-imports.baseline.json`: exactly two stale F401 entries removed by the official generator.
- `connector_suite/modsecurity_connector_ci/runtime/lifecycle/collect-no-crs-source.py` and `connector_suite/modsecurity_connector_tests/test_collect_no_crs_source_helpers.py`: transaction-bound Apache run identity and four regression tests covering valid projection, raw-log preservation, incomplete bindings, foreign transactions and conflicting identities.
- This EN/DE Change Record pair.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

- `make check-active-inventory`
- `make check-documentation`
- `make check-connector-config-reference`
- `make check-bilingual-docs`
- `make check-apache-autotools-bootstrap`
- `make check-native-engine-body-inspection`
- `make build-apache`
- `make check-config-apache`
- `make start-smoke-apache`
- `make smoke-apache`
- `make -k`
- `make quick-check`

## Security impact

The change supplies explicit adversarial precommit and terminal-byte fixtures for the separate Parent correction and preserves transaction identity when projecting Apache events. Original H1/H2 ErrorDocument denial criteria and all identity gates remain required. No validator or denial criterion is relaxed.

## Documentation and runtime evidence

The generator keeps both Apache configuration-reference languages together. This paired record documents the Framework contract. H1/H2 ErrorDocument, SDK-error, event identity and every original gate retain their separate acceptance conditions. Actual build, host, CI and Cloud outcomes are retained outside the repository against their source revisions. This document claims no delivery, integration or current host acceptance.

## Checks not run
Validation continues. The coordinator must repeat the complete H1 lifecycle and all original gates on the collector correction, rerun full Framework `quick-check` with the explicit selected Framework root, complete Parent full suites and the H2 SDK error group, execute the three pin-dependent tests after dedicated pin integration, and finish the independent audit. Merge and integrated-master acceptance remain pending.

## Limitations and residual risk
Static wiring checks establish fixture structure and source contracts, not actual HTTP/2 transport behavior or byte suppression. The earlier native-engine failures remain diagnostic history; build success alone does not establish configuration, traffic or lifecycle acceptance. This record does not claim delivery, merge, final host acceptance or a Cloud quality result.

## Final diff and review status

The collector identity correction, official removal of stale F401 baseline entries and documentation remain separate source changes. Final diff review, Secrets checks and CI/Cloud/host evidence belong to the corresponding handoff. Recorded check outcomes are retained externally; this document does not claim integration.
