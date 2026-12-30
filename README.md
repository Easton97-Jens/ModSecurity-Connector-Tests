# ModSecurity Connector Tests

**Language:** English | [Deutsch](README.de.md)

Shared tests, host-test orchestration and evidence contracts for ModSecurity
connectors. This repository helps answer which behavior a selected connector
actually demonstrated, with which source revision, host, profile and inputs.
It does not implement a production web-server or proxy connector.

**Development status:** `main` is an integration and development snapshot.
Checks, generated inventories and CI integration are still being reconciled.
Existing results do not certify the combined snapshot or production readiness.
Neither a successful build nor a green unit test establishes complete Phase 4,
HTTP/2, HTTP/3 or CRS support. Generated views may lag their source inputs.

## Repositories and responsibilities

| Repository | Purpose |
| --- | --- |
| [ModSecurity-Connector-Tests](https://github.com/Easton97-Jens/ModSecurity-Connector-Tests) | This Framework: tests, test adapters, harnesses, provisioning, normalization and evidence validation. |
| [ModSecurity-Connectors](https://github.com/Easton97-Jens/ModSecurity-Connectors) | Productive connector code, build, runtime configuration, installation and delivery. |
| [ModSecurity-test-Framework](https://github.com/Easton97-Jens/ModSecurity-test-Framework) | Origin of the shared Framework continued here. |

The product repository consumes a pinned Framework revision; the Framework has
no product-repository submodule. Capability declarations and product promotion
remain connector-owned decisions backed by the applicable observed evidence.
The [ownership and integration contract](docs/connector-test-suite.md) explains
the boundary in detail.

The new repository name does not rename `modsecurity_test_framework`, the
`modsecurity-test-framework` distribution, `modsecurity_connector_tests`,
`modsecurity_connector_ci`, `connector_suite.adapters` or existing profile IDs.
The Parent submodule directory remains `modules/ModSecurity-test-Framework`.

## Documentation map

| You want to… | Start here |
| --- | --- |
| Find the maintained guides | [Documentation index](docs/README.md) |
| Understand responsibilities and dependencies | [Architecture](docs/architecture.md) |
| Define, classify or select cases | [Catalog and cases](docs/catalog-and-cases.md) |
| Use the public inventory and result API | [Framework contract API](docs/framework-contract-api.md) |
| Integrate a product checkout | [Test interface](docs/connector-test-suite.md) and [connector integration](docs/connector-integration.md) |
| Prepare the real host execution context | [Host execution context](docs/host-execution-context.md) |
| Interpret results, parity and promotion | [Testing and evidence](docs/testing-and-evidence.md) |
| Test standalone upstream NGINX | [Upstream NGINX integration](docs/nginx-upstream.md) |
| Exercise Phase 1 to Phase 4 combinations | [Lifecycle matrix](docs/testing/lifecycle-matrix.md) |
| Contribute or maintain the project | [Development](docs/development.md) and [change traceability](docs/change-traceability.md) |
| Look up a path, input or status | [Variables](docs/reference/variables.md) and [glossary](docs/reference/glossary.md) |

## From a YAML case to evidence

1. A case defines request and response fixtures, rules, expectations and scope.
   Catalogs provide stable identities and preserve cases that need another
   connector, profile, dependency or observation mechanism.
2. Selection combines those definitions with the explicit connector context
   and capability manifest. A definition, a selected case and an execution are
   different things; a retry is another attempt at the same case.
3. The selected harness prepares its declared components, checks prerequisites
   and starts the real host with the intended connector and configuration.
   A mock, model host or engine-only probe proves only its own bounded scope.
4. A runner sends the selected requests and collects the relevant host,
   protocol and lifecycle observations. The adapter owns the actual host hooks
   and ordering; common YAML does not make all connectors behave alike.
5. Normalizers and assertions turn observations into bounded results. Missing
   required observations remain visible instead of becoming successful cases.
6. Validators bind the applicable source, selection and run inputs to evidence.
   Generators render reports from those inputs; reporting does not itself
   promote a capability or establish production acceptance.

`PASS` and `FAIL` describe the observed check. `BLOCKED`, `NOT_EXECUTABLE`,
`NOT EXECUTED` and `NOT APPLICABLE` retain their separate meanings. A process
exit code or coverage percentage must be read with its scope and prerequisites.
See [testing and evidence](docs/testing-and-evidence.md) for the full model.

## Repository layout

| Path | Role |
| --- | --- |
| `modsecurity_test_framework/` | Public contract package and source-checkout entrypoints. |
| `connector_suite/` | Migrated connector tests, CI checks, host-test harnesses, selection configuration and source maps. |
| `connector_native_tests/` | Native test translation units and their invocation support. |
| `tests/cases/` | Shared YAML corpus and No-CRS case definitions. |
| `tests/runners/` | Validation, materialization, selection, assertions and host drivers. |
| `tests/normalizers/` | Bounded normalization of collected observations. |
| `tests/upstream_nginx/` | Regression tests for the standalone upstream integration. |
| `ci/lib/` | Shared shell and Python support. |
| `ci/provisioning/` and `ci/runtime/` | Explicit component preparation and runtime entrypoints. |
| `ci/checks/` and `ci/reporting/` | Contract checks, evidence validation and report generation. |
| `docs/` | Paired English/German guides and generated views. |
| `tools/MRTS/` | Separately pinned external test source with its own integration boundary. |
| `Makefile` | Maintained local entrypoints and their prerequisites. |

The [test interface](docs/connector-test-suite.md) documents source mapping and
selection authority. Do not copy migrated tests back into productive connector
code or use private file paths as a replacement for a supported public API.

## Environment and toolchain

Use Linux/POSIX for host integration. Make entrypoints rely on a POSIX shell,
Git and ordinary Unix tools; runtime tests may require signals, permissions,
Unix sockets and the execution context declared by the selected profile.
A container or UID alone does not establish those prerequisites.

The package's Python minimum is declared in [pyproject.toml](pyproject.toml).
The maintained CI environment is narrower: use the canonical pins, not a
separate version list copied into this README.

- [ci/lib/common.sh](ci/lib/common.sh) owns the reviewed component and CI tuples.
- [.python-version](.python-version) and [requirements-ci.lock](requirements-ci.lock)
  are generated views of the canonical Python and PyYAML pins.
- [requirements-dev.txt](requirements-dev.txt) supplies the development environment.
- [Runtime component lock](ci/provisioning/runtime-component-lock.json) records
  the checked component view; matching a version string alone is insufficient.

Host runs additionally need the selected SDKs, host binary, connector module,
engine libraries and protocol-capable client. Dependency acquisition and builds
are explicit operations. Follow [development](docs/development.md) and the
[dependency procedure](docs/security/ci-security-tooling.md) for the chosen lane.

## Clone and prepare

For independent Framework development:

```sh
git clone https://github.com/Easton97-Jens/ModSecurity-Connector-Tests.git
cd ModSecurity-Connector-Tests
make setup-dev
```

Have the repository-selected Python available before setup. `setup-dev` invokes
[bootstrap-python.sh](ci/tools/bootstrap-python.sh), creates `.venv` and installs
the development requirements. It accesses the dependency index; it does not
build or qualify a connector. Make uses `.venv/bin/python` when available.

Set `TMPDIR` to an existing private directory outside both checkouts before checks
that produce scratch data. Create a separate run root below that directory:

```sh
umask 077
export TEST_STORAGE_ROOT="$(mktemp -d "${TMPDIR:?Set TMPDIR to a private external temporary directory}/modsecurity-tests.XXXXXX")"
export BUILD_ROOT="$TEST_STORAGE_ROOT/build"
export SOURCE_ROOT="$TEST_STORAGE_ROOT/src"
export TMP_ROOT="$BUILD_ROOT/tmp"
export LOG_ROOT="$BUILD_ROOT/logs"
export EVIDENCE_ROOT="$BUILD_ROOT/evidence"
export RUNTIME_REPORT_OUTPUT_ROOT="$TEST_STORAGE_ROOT/reports"
mkdir -p "$SOURCE_ROOT" "$TMP_ROOT" "$LOG_ROOT" "$EVIDENCE_ROOT" "$RUNTIME_REPORT_OUTPUT_ROOT"
```

These are temporary runtime locations, not required host defaults. Keep them
outside both checkouts. Use absolute paths and follow the ownership, ancestry
and naming rules in [variables](docs/reference/variables.md).

`EVIDENCE_ROOT` selects raw evidence; `RUNTIME_REPORT_OUTPUT_ROOT` selects the
generated runtime reports. Keep the report root private with mode `0700` and
pass the same root to producers and validators for the selected run.

## Choose the check you need

Run repository checks from the Framework root:

```sh
make quick-check
make check-documentation
make test-upstream-nginx
make test-live-matrix-contract
```

`quick-check` includes the aggregated `lint` prerequisites, focused contract
regressions and source checks; its name does not mean a host smoke. The two
focused test targets above exercise the upstream adapter and lifecycle-matrix
infrastructure. Their simulated processes and model observations are unit
proof, not successful transactions through a production connector.

| Target | Scope |
| --- | --- |
| `make check-no-crs-catalog` | Validate the No-CRS catalog. |
| `make test-contract-api` | Check the public catalog and contract API. |
| `make test-protocol-client` | Test managed protocol tooling, including model-host behavior. |
| `make check-documentation` | Validate links, paired documentation, records and generated-summary freshness. |
| `make smoke-nginx` | Explicit NGINX runtime-smoke entrypoint with its host prerequisites. |
| `make test-no-crs` and `make test-with-crs` | Explicit runtime lanes with different rule inputs. |

Read the target and guide before launching a host lane. Missing prerequisites
remain blockers. A Framework-only check does not validate the product checkout.

## Host integration entrypoints

### Standalone upstream NGINX

The `nginx-upstream` interface targets a standalone upstream connector checkout,
not the Parent's source layout or active inventory. Inspect its selection first:

```sh
PYTHONPATH="$PWD" .venv/bin/python -P -m modsecurity_test_framework.upstream_nginx inventory
```

The [NGINX guide](docs/nginx-upstream.md) defines exact connector revision,
built-in/dynamic module inputs, private output, PyYAML and exit statuses.
`--suite http` is an explicit portable HTTP scope; `--suite all` also exposes
required entries without an executor and can remain incomplete. Neither
selection establishes full-corpus parity, CRS coverage or production readiness.
A source checkout is required; the lightweight contract wheel is insufficient.

### Connector parity

`make check-connector-parity` compares an already running loopback host with the
shared behavior contract. The caller configures and starts the host; the tool
starts its own backend. Supply `PARITY_PROFILE`, `PARITY_URL` and
`PARITY_BACKEND_PORT`, plus the appropriate mode, protocol and event-log inputs.
Follow [the parity guide](docs/testing-and-evidence.md#connector-parity-check).
A local parity result is not canonical evidence and promotes no capability.

### Lifecycle and protocol evidence

`make test-live-matrix-contract` checks matrix mechanics. `make live-matrix`
runs an explicitly supplied built host with `LIVE_MATRIX_ARGS`; consult the
[lifecycle guide](docs/testing/lifecycle-matrix.md) for supported hosts,
protocols, clients and external output. A selected matrix run describes its
actual combinations and does not qualify every host or protocol.

The separate `make protocol-client`, `make check-protocol-evidence` and
`make check-full-lifecycle-promotion` targets have distinct input contracts.
Use [testing and evidence](docs/testing-and-evidence.md) and
[protocol preparation](docs/protocol-acceptance-preparation.md) before treating
client observations as run-correlated evidence. HTTP/2 or HTTP/3 support must
be observed on the relevant path; it cannot be inferred from compilation.

## Product integration and external roots

Clone the companion product with its recorded submodule revisions:

```sh
git clone --recurse-submodules https://github.com/Easton97-Jens/ModSecurity-Connectors.git
cd ModSecurity-Connectors
```

Use the Framework gitlink selected by that product checkout, rather than moving
the submodule to the latest branch tip. A Framework update and its dependent
product integration need separate review and matching evidence.

For independent checkouts, explicitly provide `FRAMEWORK_ROOT` or `TEST_ROOT`,
`CONNECTOR_ROOT`, the exact `CONNECTOR_REVISION`, `CONNECTOR_TEST_PROFILE` and
an existing external `CONNECTOR_TEST_OUTPUT_ROOT` where the interface requires
them. Only the selected Framework root and its `connector_suite/` belong in
`PYTHONPATH` for connector source-checkout tests. The
[invocation guide](docs/connector-test-suite.md#invocation) provides the complete
command and distinguishes inventory checking from execution.

`BUILD_ROOT`, `SOURCE_ROOT`, `TMP_ROOT`, `LOG_ROOT` and `EVIDENCE_ROOT` select
different writable resources; none grants permission to replace a checkout or
reuse an unrelated run. Keep source identity, actual dirty state, selection and
run identity in the resulting evidence. Earlier runs do not qualify new inputs.

## External artifacts, contributions and license

Generate runtime, protocol and measurement artifacts only under the explicit
external run root. Validators consume the selected run there. Keep measured
values, benchmark results and runtime-result snapshots out of this repository.

The root [source-coverage summary](TEST-COVERAGE-SUMMARY.md) is a supported
generated exception consumed by Framework and connector checks. Refresh
source-derived views through their owning generator, rather than hand-editing
them. `make refresh-framework-reports` and `make check-test-matrix` can write
tracked generated views; check their output policy before use. They are not
read-only documentation validation commands.

Contribute focused changes with the paired documentation and the applicable
[Change Record](docs/change-traceability.md). Preserve stable case/profile IDs,
source provenance, prerequisite failures and evidence boundaries. State which
checks ran, what failed or was blocked, and what was not executed. Keep secrets,
raw traffic and unreviewed host logs out of commits and public reports.
See [development](docs/development.md) for validation and review expectations.

Project-owned material is licensed under the [Apache License, Version 2.0](LICENSE).
Third-party sources and submodules retain their applicable license terms.
