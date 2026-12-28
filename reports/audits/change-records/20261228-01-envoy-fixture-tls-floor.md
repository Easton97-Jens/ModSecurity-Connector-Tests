# Change record: explicit Envoy fixture TLS floor

**Language:** English | [Deutsch](20261228-01-envoy-fixture-tls-floor.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | 20261228-01-envoy-fixture-tls-floor |
| UTC date | 2026-12-28 |
| Framework base revision | `b47be2547801ee20c8ba59546936dcd22611cc28` |

## Motivation and problem statement

The Envoy HTTP/2 acceptance fixture should state its minimum TLS protocol explicitly. Relying on interpreter defaults leaves the fixture policy implicit.

## Affected components and security boundaries

The Framework-owned loopback fixture server constructs its TLS context through `fixture_tls_context`. Its existing certificate material and listener remain the inputs. Parent connector code, the Parent gitlink and MRTS are outside this change.

## Acceptance criteria

Require TLS 1.2 or newer in the actual context used by `start_fixture`. Preserve modern negotiation, certificate verification and every existing TLS regression method and legacy negative control.

## Alternatives considered

An explicit context policy makes the admission boundary reviewable across supported Python runtimes. Query exclusions and weakened regression controls would not establish that policy.

## Implementation decision

Set `minimum_version = ssl.TLSVersion.TLSv1_2` before loading the certificate chain and wrapping the socket. Keep the existing maximum-version behavior. Add the actual fixture context to the shared TLS regression contexts.

## Changed files and tests

`connector_suite/adapters/envoy/harness/envoy_h2_acceptance.py` owns the context factory and call site. `tests/security_regression/test_tls_protocol_floor.py` exercises that factory through real in-memory TLS peers.

## Commands and results

Validation command: `python -B -m unittest tests.security_regression.test_tls_protocol_floor -v`. Execution results, logs and measurements are retained in external task storage and the delivery review.

## Security impact

This states an explicit protocol floor. Runtime defaults can already enforce that floor; the change does not establish an exploitable legacy-protocol path or assert an affected release.

## Documentation and runtime evidence

This paired record describes the source contract. Unit-level TLS negotiation does not qualify an Envoy host, connector protocol support or production readiness.

## Checks not run

The focused TLS regression command is not an Envoy host, load or historical I12 campaign.

## Limitations and residual risk

The context policy covers the fixture server. Certificate generation and all other contexts retain their own contracts. Integration into the default branch and its subsequent analysis are separate delivery steps.

## Final diff and review status

Scope: the context factory/call site, its existing regression suite, this language pair and source-generated metadata when required. Maintainer approval was obtained through the private review before public delivery. The delivery endpoint is a draft PR; Parent pointer changes and merge require their own authorization.
