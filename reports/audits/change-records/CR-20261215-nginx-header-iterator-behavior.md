# NGINX header behavior and Framework test repairs

**Language:** English | [Deutsch](CR-20261215-nginx-header-iterator-behavior.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | CR-20261215-nginx-header-iterator-behavior |
| UTC date | 2026-12-15 |
| Framework base revision | `0bf377f873acc405d290f980dbb99421777a33d5` |
| Issue or pull request | Framework PR #305 supporting Parent PR #564 |

## Motivation and problem statement

The former source assertions checked the spelling of the NGINX shared header iterator and its callers without exercising list traversal. The replacement fixture extracts the selected productive `ngx_http_modsecurity_next_header` function and exercises controlled NGINX list representations. The accompanying Framework fixture repairs account for the Parent thin-dispatcher and release-pin migrations.

## Affected components and security boundaries

The Framework owns the test module and generated specialist archive. The Parent supplies the selected productive function through the explicit connector source context. No runtime enforcement boundary changes.

## Acceptance criteria

The compiled iterator must return the original header pointers once and in order, skip empty leading/intermediate/trailing parts, retain duplicate header names as separate entries, and terminate consistently after all headers. The specialist methods define these controlled scenarios.

## Alternatives considered

Keeping source substrings would continue coupling tests to spelling. Compiling a copied iterator would permit the fixture to diverge from the product. The selected fixture extracts the function from the explicit current Parent checkout using the existing C-source helper.

## Implementation decision

Compile the extracted function with minimal list/header types under C17 and `-Wall -Wextra -Werror`. Each method invokes one named scenario with a bounded timeout. Temporary sources and binary live below the external `RUNNER_TEMP` and are removed by class cleanup. Existing active-case admission remains intact; these specialist cases stay on demand.

## Changed components and test contracts

- `connector_suite/modsecurity_connector_tests/test_nginx_header_iteration_contract.py`: replaces source-spelling assertions with compiled behavior scenarios.
- `connector_suite/modsecurity_connector_ci/lib/focused_analysis_utils.py`: restore the existing safe JSON/text helper API as aliases of path-checked functions; use explicit module-attribute assignments so the repository-wide unused-import gate recognizes the compatibility exports.
- `connector_suite/modsecurity_connector_tests/{header_driver_test_support,test_apache_i12_control_review,test_apache_i12_package,test_optional_prerequisite_status,test_focused_analysis_utils,test_report_presentation_literals}.py`: repair wire-test stubs, renamed fixtures, isolated Git availability, current Framework target ownership, consumed helper assertions, and the canonical NGINX release fixture.
- `connector_suite/adapters/apache/harness/apache_h2_acceptance.py` and `connector_suite/modsecurity_connector_tests/test_apache_h2_acceptance.py`: separate read-only Framework source hashing from external artifact hashing and define focused regression cases.
- `connector_suite/modsecurity_connector_ci/checks/documentation/check-no-crs-doc-consistency.py` and `connector_suite/modsecurity_connector_tests/test_readiness_core_evidence.py`: admit a compact core-readiness table without an unevidenced extended-catalog result cell. Both languages must name the scope boundary, every selected-core evidence cell must equal the normative acceptance value `PASS`.
- `connector_suite/config/testing/active-cases.json` and `connector_suite/reports/testing/test-selection-archive.generated.json`: refresh source digests and the specialist archive through their checked-in generators.
- `connector_suite/adapters/apache/harness/run_apache_smoke.sh` and `connector_suite/modsecurity_connector_tests/test_apache_process_guard.py`: wait for the supervisor PID with a bounded monotonic deadline and clean up a supervisor that exits before publishing its child PID; regression scenarios cover delayed publication and timeout.
- `tests/runners/synchronized_upstream.py` and `tests/security_regression/test_synchronized_upstream_security_boundaries.py`: start one bounded release window when the first byte is actually paused; regression scenarios cover a delayed request, a missing release, and repeated polling.
- `connector_suite/adapters/envoy/harness/envoy_h1_phase2_lifecycle.py` and `connector_suite/modsecurity_connector_tests/test_envoy_h1_phase2_lifecycle.py`: accept one complete request-body callback in the selected BUFFERED mode while retaining the two-part wire, 26-byte and Phase-2 deny checks; STREAMED mode still requires multiple callbacks. Regression scenarios cover both modes and failure paths.
- `connector_suite/modsecurity_connector_tests/{test_ci_security_workflows,test_nginx_exact_head_gate_contract,framework_sha_fixture}.py` and `connector_suite/modsecurity_connector_tests/ci_security/test_update_workflow_tools.py`: align CI contract fixtures with current Parent workflow pins and the narrowly scoped sealed document projection. Negative tests retain the trust boundary.
- `ci/checks/catalog/no_crs_baseline.py` and `tests/no_crs/test_no_crs_baseline.py`: admit and test only the fixed Traefik native Phase-2 streaming-rejection receipt shape; backend contact remains diagnostic and cannot promote a capability.
- `connector_suite/modsecurity_connector_tests/test_collect_no_crs_source_helpers.py`: read the Traefik hostruntime field sets from their current owner module instead of a stale collector alias.
- `connector_suite/modsecurity_connector_ci/checks/analysis/sonar-native-security/build-target.py`: update the reviewed stock lighttpd producer hash after Parent #563 and link runtime objects in the product shell glob's lexical order; retain the hash gate and binary comparison.
- `connector_suite/modsecurity_connector_ci/runtime/lifecycle/run-nginx-p2-limit-cases.py` and `tests/runners/nginx_native_limit_evidence.py`: accept the expected bounded 16-byte engine prefix for a rejected 17-byte request at limit 16, while retaining HTTP 403, backend exclusion, native-event, and cleanup checks.
- `connector_suite/modsecurity_connector_ci/runtime/lifecycle/chat07_closure.py` and `tests/no_crs/test_chat07_closure.py`: accept only owner-private `0600`/`0700` native Unix sockets during cleanup replay, and replay the now-valid NGINX plus Envoy catalog invocation for `unsafe_event_path` without a Traefik invocation. Socket and catalog-admission regressions cover both contracts.
- `connector_suite/adapters/traefik/harness/i12/native/{acceptance_packet,acceptance_prepare}.py` and `connector_suite/modsecurity_connector_tests/test_traefik_i12_native_acceptance.py`: import the physical file parser through the checked package loader, instrument the current trusted-run-ID branch at native begin exactly, and set isolated fixture roots correctly. The Go probe invokes the compiler directly.
- `connector_suite/modsecurity_connector_ci/runtime/lifecycle/i12/lighttpd/stock_link_variant.py` and `connector_suite/modsecurity_connector_tests/test_i12_metadata_recipe_boundaries.py`: resolve relative Common runtime source paths exactly once and provide the historical source as a private inert fixture. Preserve the negative cases and exact path assertion.
- This equivalent EN/DE Change Record pair.

## Validation and evidence handling

Actual validation evidence, execution counts, CI results and host observations belong outside the repository in explicitly selected external run locations. This Change Record retains the technical decisions, normative acceptance values and scope boundaries.

## Security impact

No WAF security behavior was changed. The restored helper names alias the existing path-safe reader and writer functions. Apache source hashing remains read-only within the exact Framework root; artifact writes remain external. The compact readiness contract refuses unproved extended-catalog results and retains all selected-core acceptance gates.

The new timeout bounds supervisor startup and first-byte release without bypassing a deny or delivering a request to the backend after a failed gate. The Envoy validator remains mode-aware and checks the sealed host configuration before accepting a single BUFFERED callback. CI fixture repairs preserve negative trust-boundary cases.

The Traefik receipt validator remains closed to any other streaming case. Its required fields cover the fixed Phase-2 identity, bounded body-prefix digest, 403 deny confirmation, absence of an upstream response, event and connection integrity, and cleanup. A receipt containing backend contact or an unattested deny order remains diagnostic and cannot serve as proof of zero backend delivery or Hold acceptance.

The NGINX Phase-2 correction changes an expected retained-byte count only. The validator must still reject a missing deny or extra backend delivery and require cleanup.

The Traefik cleanup contract keeps group and other socket access rejected. Catalog admission must validate the exact case and configuration contract, prohibit a Traefik invocation, and preserve the boundary against host-capability promotion. Focused H1 fixture validation does not establish the six-route Parent core or the chunked Hold receipt.

## Documentation and runtime-evidence scope

This Change Record has an equivalent German companion. The NGINX fixture tests the selected productive helper behavior only. Apache H2 fixtures address selected TLS/ALPN and stream contracts; those contracts alone supply no current Parent-pin H2 evidence, source-built-libcurl Phase-2 case, or canonical six-route lifecycle acceptance.

## Separate validation responsibilities

Framework fixture checks and Parent build/runtime acceptance remain separate responsibilities. Their actual evidence is handled outside the repository. This document defines no observed CI or host status.

## Limitations and residual risk

The fixture models NGINX list layout with minimal types and does not prove that every caller uses the helper correctly. The former caller-spelling assertions are intentionally removed; caller/adoption checks and real host acceptance require separate evidence. Parent use of the compact readiness form remains subject to Framework integration and the required six-route core acceptance. The Apache H2 fixture scope excludes the libcurl-dependent request-body Phase-2 scenario.

## Integration conditions

Parent integration must use the dedicated submodule-update workflow and its own acceptance process. Existing owner generators govern source bindings and the specialist archive. This source record retains no execution report or merge-status claim.

