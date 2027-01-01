# Change Record: CR-20270101-phase4-native-dispatch

**Language:** English | [Deutsch](CR-20270101-phase4-native-dispatch.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | CR-20270101-phase4-native-dispatch |
| Date (UTC) | 2027-01-01 |
| Base revision | `fd8d75acac1e1bd9a38f77d023194cf476a64374` |

## Motivation and problem statement

The connectors will stop holding a response until Phase 4 has decided. They follow ModSecurity-nginx, extended only by the Phase 4 decision of its pull requests 464, 465 and 466: with unsent headers every mode answers with the rule, with sent headers `off` and `strict` end the response and `safe` completes it. The Framework checks still require the hold, and the Framework has to merge first.

## Affected components and security boundaries

Source contracts, the parity contract, the live matrix, C and Go test fixtures, the acceptance readers for Apache and Traefik, documentation, and the generated inventory. No product code changes.

## Acceptance criteria

- The checks accept connector `main` and the connector revision without the hold.
- In the new form, a remaining hold or a lost decision is rejected.
- The parity contract and the live matrix describe the new behavior of every mode.

## Alternatives considered

Removing the old form at once would turn the connector repository red between the two merges.

## Implementation decision

- The NGINX and Apache checkers have an additional contract for the direct form. The direct form is accepted only when no stored header or body state exists.
- The parity contract has no hold limit any more. For NGINX, the late abort of a response with `Content-Length` is a recorded limit, because its body can be delivered completely before its end is reported.
- The live matrix accepts for a short Phase 4 response the status of the rule or the result of a sent response. In `off` and `strict` it also accepts a closed connection without data, which NGINX produces while the headers still wait in its output buffer.
- Tests that read the product source detect which form the bound connector has.
- Late matches in `off` are accepted as an abort with the reason `response_committed_off`, in addition to the older Apache outcome.
- Go tests for a late log-only result select `safe` explicitly.

## Changed files and tests

`ci/checks/protocol/`, `connector_suite/modsecurity_connector_ci/checks/` (Apache, NGINX, option reference), `apache_off_proof.py`, the harnesses `run_apache_smoke.sh` and `traefik_native_h2_acceptance.py`, connector tests and fixtures for all hosts, `tests/runners/live_matrix*.py`, `tests/protocol_client/test_connector_parity.py`, six case comments, `docs/`, and the generated inventory and test archive.

## Commands and results

- All 125 `check-*` targets with connector `main` and with the new connector revision: same results.
- All 490 connector test modules, before (connector `main`) and after (new connector revision): the same failures, all of them caused by the local environment, except for one HAProxy test, which was adapted and passes now. One Traefik mutation module fails locally in both states because of old system headers.
- NGINX Common adoption on both revisions; the three remaining cases were adapted and run again.
- `live_matrix_run.py` with HTTP/1.1, h2c and h2 against the new connectors: NGINX 144 of 144, Apache 144 of 144.
- Go tests with the race detector for Envoy and Traefik on both revisions: same results. `TestConstructorReceiptSelectionMatchesIndependentGoldenVector` fails on both.

## Security impact

No check becomes weaker for the current connector. For the new form the checks reject a hold and a lost late decision.

## Documentation and runtime evidence

The lifecycle matrix, the catalog page and the evidence page are updated in both languages. The runs are developer checks, not canonical evidence.

## Checks not run

HTTP/3, and real Envoy and Traefik hosts.

## Limitations and residual risk

The old form can be removed after the connector repository uses the new one. The case ID `traefik_phase4_off_log_only` stays, because ForwardAuth can only log a late match.

## Final diff and review status

Reviewed as a complete diff. No secrets or payloads were added.
