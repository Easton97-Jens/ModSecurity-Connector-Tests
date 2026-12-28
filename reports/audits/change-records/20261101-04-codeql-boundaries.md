# Change record: Framework CodeQL boundaries

**Language:** English | [Deutsch](20261101-04-codeql-boundaries.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | 20261101-04-codeql-boundaries |
| UTC date | 2026-11-01 |
| Framework base revision | `5ef57603a4933f18c988f1f9f32b93f478182440` |
| Integration base (normal merge into task branch) | `b85280278310f4034af78149ac13671438965c7b` (#150 independently merged; source changes preserved) |
| Issue or pull request | [#151](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/151), `codex/framework-codeql-remediation-20261101`; #147 already merged, independent #150 preserved |

## Motivation and problem statement

The listed GitHub CodeQL alerts (#3–#28) require individual flow assessment. Backend path traversal and unchecked header reflection are confirmed; real wildcard negative tests require demonstrated isolation. Scanner configuration, suppressions and alert status remain unchanged.

## Affected components and security boundaries

Framework-owned Traefik test-backend artifacts, Lighttpd probe headers, and NGINX/Lighttpd kernel negative tests. Parent gitlink remains unchanged; MRTS remains `default_read_only`. No connector product qualification.

## Acceptance criteria

Validate the complete request target before body/file/receipt access; preserve all 16 existing cases. Reproduce the original attack on base and recheck the fix and alternative bypasses. Reject header controls; preserve supervisor rejection of valid reflection. Execute wildcard binds only in a demonstrated private network namespace. Reconcile all 26 IDs separately, regular CI registration, native generators, EN/DE records and final checks.

## Alternatives considered

A 16-character limit breaks existing cases (maximum 23). Checking only self.path loses normalized leading slashes or whitespace. Decoding, truncation or sanitization is ambiguous. Wildcard mocks remove kernel counterevidence; global scanner exceptions are unjustified.

## Implementation decision

The raw request line and do_POST independently full-match the entire target against `/[a-z0-9-]{1,23}`; rejection is 400, including before 100-continue. The bounded grammar is not a finite case allowlist. Header reflection accepts only `[A-Za-z0-9._:-]{1,128}`. A shared namespace helper requires different namespace identity and exactly `lo`; missing prerequisites produce an explicit BLOCKED skip before any wildcard bind.

### Individual alert assessment

Lines refer to base or the named functions; edits may shift lines. Each row identifies source, transformation, sink, guard/reachability and verdict/counterevidence. A local verdict does not close a GitHub alert.

| ID | Source → transformation → sink | Guard, verdict and evidence |
| --- | --- | --- |
| #3 | `ci/checks/security/check-security-data-flow-cases.py:30–35` → boolean match `:72` → label diagnostic `:70,:122` | Only fixed pattern labels reach stderr; matched values are not interpolated. |
| #4 | `connector_suite/adapters/traefik/scripts/runtime_smoke.py:635–645` → fixed socket name `:686` → YAML `socketPath:448` → write `:738` | Private directory/socket location is serialized, not credential contents. |
| #5 | `connector_suite/modsecurity_connector_tests/test_go_version_contract.py:32–56` → static workflow text → temporary write `:60–63` | No GitHub-expression evaluation or credential lookup; fixture only. |
| #6 | `connector_suite/modsecurity_connector_tests/test_python_version_contract.py:182–190` → checked-in workflow text → temporary write `:187` → `parse_jobs:188` | Public interpreter-verification program, no secret resolution. |
| #7 | `connector_suite/modsecurity_connector_ci/runtime/lifecycle/i12/envoy/test_review_runs.py:137` → inert receipt fixture `:140–143` → `review_runs.client_summary:206`, `event_summary:399` | Closed output fields and enum filtering exclude synthetic marker; assertions :147–150. |
| #8 | `connector_suite/modsecurity_connector_tests/test_update_go_components.py:64–90` → `baseline_go_sum()` → fixture write `:207` | Fixed net/sys/text/grpc tokens or public Go integrity sums; no credential. |
| #9 | `connector_suite/modsecurity_connector_tests/test_update_go_components.py:64–90` → `baseline_go_sum()` → fixture write `:479` | Same public integrity-fixture provenance; no credential. |
| #10 | `connector_suite/modsecurity_connector_tests/test_update_go_components.py:64–90` → `baseline_go_sum()` → fixture write `:489` | Same public integrity-fixture provenance; no credential. |
| #11 | `connector_suite/modsecurity_connector_tests/test_update_go_components.py:64–90` → `baseline_go_sum()` → fixture write `:516` | Same public integrity-fixture provenance; no credential. |
| #12 | `connector_suite/modsecurity_connector_ci/checks/common/check-python-version-contract.py:2093` → `test_trusted_lighttpd_namespace_dispatch_workflow.py:82–105` forbidden-marker tuple → diagnostic `:110` → checker output | Literal secrets. marker is inspected, not resolved; fixed diagnostic. |
| #13 | `connector_suite/modsecurity_connector_ci/checks/common/check-python-version-contract.py:2093` → same fixed marker diagnostic → checker stderr `:2248` | No secret value enters stderr; source is the literal forbidden-marker tuple. |
| #14 | `connector_suite/modsecurity_connector_ci/runtime/common/hostruntime_preflight.py:103–122` → distinct `(Path, reason)` → unpack `:532` → reason-only `_check:534` → bounded JSON `:828` | Reported flow conflates tuple elements; output contains fixed reason/status codes. |
| #15 | `connector_suite/modsecurity_connector_ci/runtime/broker/nginx_root_broker.py:1884` → validated build root → bundle `:2315` → manifest check `:2371` → directory `:2376` → print `:5046` | Sink prints a directory Path, not credentials or file contents. |
| #16 | `connector_suite/modsecurity_connector_tests/test_trusted_lighttpd_runtime_supervisor.py` request header → parsed transaction ID → `send_header` | Full ASCII token [A-Za-z0-9._:-]{1,128}; invalid values reject with 400 before reflection. The source contract distinguishes header reflection from arbitrary new-header injection. Loopback regression remains required. |
| #17 | `connector_suite/adapters/haproxy/harness/i12_companion_host.py:176` default verified client → fixed loopback → `wrap_socket:182`, localhost | No later weakening; CERT_REQUIRED and hostname verification. Effective handshake results are platform-bound and retained externally; no universal TLS-minimum attribute. |
| #18 | `connector_suite/adapters/haproxy/harness/i12_native_sequences.py:129` default verified client → loopback `connect:80–82` with fixed hostname | No later weakening; CERT_REQUIRED and hostname verification. Effective handshake results are retained externally; counterevidence remains bounded. |
| #19 | `connector_suite/modsecurity_connector_tests/test_envoy_transport_hardening_contract.py:54` default server context → certificate → TLS socket `:56` | No later weakening. Server CERT_NONE is not a client-verification claim. Effective handshake results are retained externally. |
| #20 | `connector_suite/modsecurity_connector_tests/test_haproxy_htx_transaction_id.py:120` default server context → certificate `:121` → TLS socket `:122` | No later weakening. Effective handshake results are retained externally; no universal TLS-minimum attribute. |
| #21 | `connector_suite/modsecurity_connector_tests/test_haproxy_i12_companion_host.py:36` default server context → certificate `:37` → accepted-socket wrap `:41` | No later weakening. Effective handshake results are retained externally; counterevidence remains bounded. |
| #22 | `connector_suite/adapters/lighttpd/tests/test_backend_close_harness_contract.py` IPv6-wildcard negative test → real :: bind → Linux no-listener guard | Same namespace/interface guard; both IPV6_V6ONLY settings and post-close absence assertions remain. Actual kernel results are external. |
| #23 | `connector_suite/modsecurity_connector_tests/test_nginx_port_cleanup_probe.py` wildcard-listener negative test → real 0.0.0.0 bind → cleanup probe | Real wildcard behavior remains the regression subject; a verified different private network namespace with exactly lo gates the body. Actual kernel results are external. |
| #24 | `connector_suite/modsecurity_connector_tests/test_nginx_port_cleanup_probe.py` dual-stack negative test → real :: bind → reuseaddr/cleanup probe | Same fail-closed namespace/interface guard; EADDRINUSE and post-close release assertions remain. Actual kernel results are external. |
| #25 | `connector_suite/adapters/traefik/harness/i12_auth/backend.py` raw request target → self.path.lstrip('/') → request-body artifact write | The reported historical path boundary concerns writes outside the backend root. Raw-target/do_POST full-match guards precede body/file/receipt operations; negative fixtures retain original and alternative paths. |
| #26 | `connector_suite/adapters/traefik/harness/i12_auth/backend.py` raw request target → same name → response-body artifact write | Same path boundary and common guard; separate request/response sentinels remain part of the unchanged contract. Actual observations are retained externally. |
| #27 | `connector_suite/adapters/traefik/harness/i12_auth/auth_proxy.py:35` prefix/nonempty alphanumeric-hyphen validation → name `:37` → .sample.raw `:38` | No separators, dots or percent encoding; no later decoding. Validated identity confines the path; malformed suffixes remain negative fixtures. |
| #28 | `connector_suite/adapters/traefik/harness/i12_auth/auth_proxy.py:35–37` validated unchanged name → .receipt.json `:55` | Same path confinement; validation follows bounded body read, so no pre-body guarantee is claimed. |

## Changed files and tests

- `connector_suite/adapters/traefik/harness/i12_auth/backend.py`: two target-boundary guards.
- `tests/security_regression/test_traefik_auth_backend.py`: five methods cover 57 invalid direct-handler targets, one real outside-sentinel scenario, 16 raw-parser targets, all 16 legitimate catalog cases, and four actual loopback requests. Assertions preserve request/response artifacts, receipt hashes, status/headers, p3-deny, p4-safe, 40,019-byte large response and observer-abort length behavior.
- `connector_suite/modsecurity_connector_tests/test_trusted_lighttpd_runtime_supervisor.py`: bounded reflected token and real malformed-header regression; existing valid-reflection rejection retained.
- `modsecurity_test_framework/private_network_test.py`, `connector_suite/modsecurity_connector_tests/test_nginx_port_cleanup_probe.py`, `connector_suite/adapters/lighttpd/tests/test_backend_close_harness_contract.py`: isolation helper, real wildcard regressions and same-namespace/foreign-interface fail-closed controls.
- `.github/workflows/ci-findings-regressions.yml` registers five backend methods plus seven explicit selectors in the existing workflow: twelve methods/104 expanded scenarios for these regressions, including eight new methods. Any skip fails; default selection remains 100 cases/80 executions. The CI launcher maps an outer user namespace's UID/GID 0 to the checkout owner's host UID/GID. Nested private network namespaces retain that filesystem identity and can read private runner directories; namespace and interface guards remain required before wildcard binds.
- Native bindings refresh one backend source. Archive regeneration adds eight new task methods. Ten host-preflight definitions and one sequence method from #147 are now present in the integration base through independently merged #150 and remain preserved. Optional migration map: 2,586 cases/1,140 executions, 528 fixed/235 dynamic; 1,993 IDs preserved.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

- `make check-documentation check-canonical-common-pins check-canonical-python-pins check-canonical-workflow-pins check-canonical-crs-contract-pins PYTHON=${PYTHON} FRAMEWORK_ROOT=${FRAMEWORK_ROOT} BUILD_ROOT=${RUN_ROOT}/build`

## Security impact

Backend traversal could overwrite request and response artifacts outside the backend root. Common early target admission closes both sinks before body reads, including alternate normalized/raw targets and suffix/encoding variants. Header reflection of obsolete folding, SOH and DEL is distinct from arbitrary new-header injection. Invalid values now return 400 without reflection. Real wildcard tests preserve kernel behavior while restricting execution to verified isolated namespaces; unsupported contexts explicitly skip as BLOCKED.

The remaining alerts retain their individually stated counterevidence; they are not blanket dismissals. For TLS #17–#21, Python **3.14.4**, pin **3.14.8**, OpenSSL **3.5.5** and security level **2** remain version/context labels. The source values `minimum_version=MINIMUM_SUPPORTED` and `maximum_version=MAXIMUM_SUPPORTED` do not establish a universal TLSv1_2 minimum attribute. Effective handshake results and their platform binding belong in external run artifacts. [Official Python SSL documentation](https://docs.python.org/3.14/library/ssl.html#ssl.SSLContext) describes defaults and platform dependence. No speculative TLS changes were made.

## Documentation and runtime evidence

This complete English/German Change Record pair records Framework scope. Evidence is bounded unit/parser/loopback/kernel/TLS counterevidence under the external run root. No connector host/profile qualification or promotion evidence was collected. Parent pin unchanged; MRTS read-only. No GitHub alert-status writes, merge, or PR #150 changes.

## Checks not run

Actual CI/CodeQL/Sonar outcomes and platform/namespace probes are retained exclusively externally. The S5778 test correction constructs the decorated callable before `assertRaises` so only the real guard invocation can satisfy the exception assertion. Namespace root maps to the runner filesystem owner; import, isolation and host contexts remain separate. Hosted scanners and Quality Gates remain required; this historical record grants no current exception to Secrets-before-read.

## Limitations and residual risk
a pre-existing migration error resolves the central manifest beneath Parent instead of Framework. `prepare.py` was restored unchanged. A broader path correction encounters the sealed Traefik profile and remains outside this fix; no sealed hashes were refreshed and no guards weakened.

Real wildcard literals remain visible to CodeQL; isolation evidence does not prove automatic alert closure. TLS evidence depends on the actual interpreter/OpenSSL policy and does not validate the pinned interpreter. CI execution must retain explicit BLOCKED semantics when namespaces are unavailable. The bounded backend grammar admits safe names beyond the current finite catalog. No raw bodies, credentials, matched secrets or full logs are copied into this record.

## Final diff and review status

The EN/DE pair, 26 declared ID rows, generated artifacts and technical boundaries remain subject to source review. Actual documentation, unit, kernel and hosted check results are retained externally against their revision. This documentation implies no alert-status change, new blanket classification or merge.
