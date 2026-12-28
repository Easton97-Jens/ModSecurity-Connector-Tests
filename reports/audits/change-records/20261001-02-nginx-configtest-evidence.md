# Change Record: bounded NGINX configuration-test evidence

**Language:** English | [Deutsch](20261001-02-nginx-configtest-evidence.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | `20261001-02-nginx-configtest-evidence` |
| UTC date | `2026-10-01` |
| Framework base revision | `896e4bd71fa3b1a07dd0109e2e8c7b7991d40d19` |
| Issue or pull request | Local Framework slice; external Parent PR #396 remains Draft |

## Motivation and problem statement

The selected required phase-0 `invalid_boolean` record had no concrete NGINX
configuration operation. Its public expectation represented `config_rejected`
as an event. Parser acceptance/rejection is not HTTP or a rule/event alias;
asserted exits alone cannot prove execution.

## Affected components and security boundaries

Framework owns catalog, public API, canonical normalization and validation.
The actual Parent host invocation/collector are separate external dependencies.
MRTS, connector source, Common event production and Parent gitlinks are unchanged.

## Acceptance criteria

Only the explicit NGINX `configtest` for `modsecurity maybe;` may use this
contract. PASS requires exact exit `1`, `invalid_boolean`, both diagnostics,
case/run/source/component identity and the authorized five-file bundle.
Missing, foreign, symlinked or changed artifacts fail. Signed execution
failures remain failure evidence, never PASS; HTTP cases remain strict.

## Alternatives considered

Synthetic events, borrowed HTTP 200, blanket nonzero-exit PASS, excluding
required records or trusting receipt assertions alone would conceal the gap.

## Implementation decision

Declare only the concrete NGINX realization. Preserve selection/applicability
and other expectations. Finalization derives authority from the explicit
source file's parent and securely retains `nginx-binary`, `nginx-module.so`,
`nginx.conf`, `stdout.log`, `stderr.log` under
`inventory/configtests/invalid_boolean`. Rehash the files and validate the
closed nonsecret template and exact captured diagnostic. Config-only evidence
needs no HTTP/native event and cannot claim daemon start, listener, workers,
reload or request. The public `configuration` type matches bounded observations,
not actual execution proof. The global full-lifecycle PASS gate is unchanged.

## Changed files and tests

- `ci/checks/catalog/no_crs_baseline.py`, catalog, case-result and configtest-receipt schemas.
- Four `tests/no_crs/test_configtest_*` modules covering receipts, artifacts, signed exits and runtime facts.
- `modsecurity_test_framework/contracts.py`, public catalog generator/resource and API tests.
- Paired testing guide, this record and archive indexes.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

- `make test-contract-api`
- `make test-no-crs-contract`
- `make lint`
- `make check-documentation`

## Security impact

No validator weakening, synthetic runtime evidence, native event, payload,
secret or global path authority. Negative controls cover wrong exits,
directives/diagnostics, foreign identity, altered files and symlinks.

## Documentation and runtime evidence

Guide and record have matching language companions. Unit and public-contract checks remain distinct from a real configuration-test invocation. The collector and canonical finalizer must recheck original files and process status. A configuration test does not establish HTTP requests or lifecycle acceptance; actual results and diagnostics belong in external run artifacts.

## Checks not run

No full E2E, remote CI, push, PR mutation, merge or Parent gitlink update.
Optional Ruff was unavailable; no package was installed.

## Limitations and residual risk

The other nine configuration-related required records remain unimplemented.
Selection/required scope is not reduced. Protocol, fault, startup and reload
obligations are not fulfilled by this configtest. Global promotion still
requires all selected required cases and genuine lifecycle evidence.

## Final diff and review status
At the original handoff checkpoint, the Framework changes were uncommitted
and the final scoped diff review and local commit were pending. That local
handoff was subsequently committed as
`c4f53e1` (`fix(no-crs): require retained nginx configtest receipts`).
The commands, nine remaining configuration records and runtime observations
above describe that historical checkpoint; the later
[size configtest record](20261003-01-nginx-size-configtest.md) records its own
subsequent source change. Independent review remains a separate requirement.
This record does not attest remote delivery, a Parent pointer change or global
lifecycle success. Sensitive runtime artifacts remain outside versioned
documentation.
