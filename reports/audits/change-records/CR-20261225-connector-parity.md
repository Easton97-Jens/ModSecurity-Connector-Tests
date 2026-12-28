# Compare connectors with one behavior contract

**Language:** English | [Deutsch](CR-20261225-connector-parity.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | CR-20261225-connector-parity |
| Date (UTC) | 2026-12-25 |
| Base revision | 6e59c96982bc70762449f26f5a32d9731c0d2843 |

## Motivation and problem statement

All connectors should answer the same request in the same way. So far, differences were
measured with local scripts that are not in the repository, so nobody could repeat the
comparison or see when a connector meets the target.

## Affected components and security boundaries

The change adds a contract, a command-line tool, its tests, a make target, and
documentation. The tool accepts only loopback addresses, starts its backend on 127.0.0.1,
and writes no request or response bodies into its result. No trust boundary changes.

## Acceptance criteria

- One command runs the same cases against any connector.
- A blocked request that reaches the application is a failure.
- A shortened response counts as an abort only if the client can recognize it.
- A limited profile is reported as `LIMITED` and never as `PASS`.
- The Phase 4 log of the connector can be checked in the same run.

## Alternatives considered

New YAML cases for the existing runners would need a harness for each host and would not
cover parallel requests or aborted transfers. Extending `protocol_client.py` would mix its
evidence contract with a developer check.

## Implementation decision

- `connector-parity-contract.json` contains 19 cases for `off`, `safe`, and `strict`, and
  the exceptions of `envoy-ext-authz` and `traefik-forwardauth`.
- `connector_parity.py` starts a small backend, sends the requests with Curl, and compares
  status, redirect target, completeness, and the number of requests at the backend.
- The rules are the existing `tests/rules/no-crs-baseline.conf`.
- The result states that it is no canonical evidence.

## Changed files and tests

- `ci/checks/protocol/connector-parity-contract.json`
- `ci/checks/protocol/connector_parity.py`
- `tests/protocol_client/test_connector_parity.py`
- `Makefile`
- `docs/testing-and-evidence.md`, `docs/reference/variables.md`, and their German versions

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

- `make check-documentation`
- `make lint`

## Security impact

None on a product. The check makes a request visible that reaches the application although
a rule blocked it.

## Documentation and runtime evidence

English and German documentation describe the target and its variables. The host runs are
developer checks and no canonical evidence.

## Checks not run

HAProxy, Envoy, Traefik, and lighttpd were not started. HTTP/3 was not run, because the
installed Curl does not support it.

## Limitations and residual risk

The check of the log needs a separate log file with JSON lines. It does not check a match in
the general log of the host. The status for a request above a size limit is not part of the
contract.

## Final diff and review status

The complete diff was reviewed. The change is delivered as a draft pull request.
