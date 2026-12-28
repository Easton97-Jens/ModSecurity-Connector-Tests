# Change record

**Language:** English | [Deutsch](20261211-01-haproxy-spop-h1-admission.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | 20261211-01-haproxy-spop-h1-admission |
| UTC date | 2026-12-11 |
| Framework base revision | `c6f4ad2eca003a369eba798b6d0f293dae9592e7` |
| Issue or pull request | Framework PR #247 (draft). |

## Motivation and problem statement

SPOP-H1 needs evidence admission for the complete original host case set and
its retained replay. The Framework must preserve the distinction between
passing protocol tests and an admitted host result. An absent, incomplete or
contradictory receipt cannot establish a canonical PASS.

## Affected components and security boundaries

The change affects the combined SPOP/HTX H1 observer, admission and dispatch,
retention validation, canonical obligation descriptors, output schemas and
their tests. The evidence boundary joins original observations, retained
artifacts and source/run identities. Connector runtime implementation remains
owned by the Parent repository.

## Acceptance criteria

The observer describes seven original cases, including Strict and Reject;
admission accounts for eight canonical obligations. Positive receipts and
legitimate follow-up behavior must be backed by the required observations.
Missing, mismatched and contradictory material must fail admission. Original
and retained artifacts must preserve the required source and run identities.
Protocol and cleanup regressions must pass focused tests. Host qualification
and canonical promotion remain outstanding until actual evidence is admitted.

## Alternatives considered

Replacing an unexecuted status with PASS would remove the evidence boundary.
Admitting only the earlier five-case set would omit required Strict/Reject
coverage. The selected approach extends the original-case and canonical
contracts while retaining explicit outcomes for missing evidence.

## Implementation decision

Extend observation, dispatch and admission to the complete H1 set. Validate
original, source, host and client facts together with retained material. Map
Allow only to its legitimate follow-up P1 POST obligation. Preserve negative
and partial outcomes where proof is absent. Extend the MRC1 v3 C fixtures and
executable HTX/native-owner tests to exercise typed Reject, contradictory
metadata, terminal cleanup and native P2 counters.

## Changed files and tests

Changes cover the H1 observer, lifecycle dispatcher and admission/retention
logic, obligation catalog, three schemas and paired H1 documentation. Focused
Python tests cover observer, admission, dispatch and retention. Additional
regressions exercise HTX terminal cleanup and native owner conversion and P2
events. `response_companion_client_test.c` and
`response_companion_transport_test.c` cover the protocol boundary, including
Reject and duplicate/contradictory outcomes. The transport fixture uses an
explicit bounded `uint16_t` conversion for its zero-or-one header count.
The new v3 client and transport mutation exchanges compile only against
Parent MRC1 v3; existing v2 tests remain active for Framework CI against
Parent master.
The named lifecycle version probe now initializes a ModSecurity instance,
queries it through the declared C API and always releases the instance.

Admission now requires
exactly these two cleanup/detach pairs in order and rejects missing, extra or
contradictory events. Inventory source
digests, the shrinking unused-import baseline and the generated test archive
were refreshed with their repository tools after the Framework source changes.
The declared clean terminal path uses a bound P4/403 owner EOS and typed native
host abort without an OUTCOME row. Admission
now checks those original witnesses and does not project P2 request counters
as P4 response events.

The version probe must call `msc_who_am_i` with the required ModSecurity instance. A corrected isolated version probe does not replace the complete named lifecycle and cleanup checks; their results are retained externally.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

The English/German H1 observer documents must describe the same seven original
cases, eight canonical obligations, Strict/Reject and admission prerequisites.
Unit checks and native compilation do not admit a host receipt.

## Security impact

Evidence admission rejects missing or contradictory proof instead of granting
a passing result. Regression coverage exercises malformed terminal metadata
and its alternate acceptance paths. This checkpoint makes no connector
security-remediation or production-runtime claim.

## Documentation and runtime evidence

The version probe must call `msc_who_am_i` with the required ModSecurity instance. A corrected isolated version probe does not replace the complete named lifecycle and cleanup checks; their results are retained externally.

## Checks not run
Current-head CI and SonarQubeCloud quality gates remain pending. A fresh named host run and retained-original admission require committed matching artifacts.

## Limitations and residual risk

The focused tests establish the tested Framework contracts. They do not prove
physical client behavior, host cleanup or stream isolation in an actual
HAProxy run. Delivery depends on real host evidence and the required current
revision CI and review gates. No missing runtime obligation is claimed as
complete.

## Final diff and review status
Independent read-only review found no concrete false-PASS defect in the changed Framework H1 admission path. This record covers component evidence; native host and canonical qualification, current-head CI and delivery gates are tracked separately. No raw logs, bodies, credentials or sensitive material are recorded.
