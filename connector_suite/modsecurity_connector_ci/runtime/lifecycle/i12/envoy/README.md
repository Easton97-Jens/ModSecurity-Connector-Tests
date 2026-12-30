# Envoy I12 host evidence

**Language:** English | [Deutsch](README.de.md)

For the current source-checkout commands below, select both checkouts, a
compatible interpreter and existing approved external storage explicitly.
Replace these illustrative paths with actual physical paths; source preparation
still requires the stated independent admission and does not authorize a host run.

```sh
export CONNECTOR_ROOT="/absolute/product/checkout"
export CONNECTOR_REVISION="$(git -C "$CONNECTOR_ROOT" rev-parse HEAD)"
export TEST_ROOT="/absolute/framework/checkout"
export FRAMEWORK_ROOT="$TEST_ROOT"
export FRAMEWORK_PYTHON="/absolute/framework-venv/bin/python"
export CODEX_TEMP_ROOT="/absolute/approved/external/storage"
export I12_TEST_ROOT="$CODEX_TEMP_ROOT"
export CONNECTOR_TEST_OUTPUT_ROOT="$CODEX_TEMP_ROOT"
export PYTHONSAFEPATH=1
export PYTHONPATH="$TEST_ROOT:$TEST_ROOT/connector_suite"
```

This Envoy-only test extension reuses the existing `envoy` capture variant and
common native observer. It preserves the original 284 case IDs and the 125
original-oracle definitions. Fixture-bound source proposals remain separate
from canonical resolution and host acceptance. Synthetic host scenarios do not
automatically qualify original IDs. Current qualification results and retake
measurements belong outside the repository.

## Maintained parser and publication boundary

Current consumers import the maintained `host_log_observations.py` and
`grpc_stream_observations.py` modules from this directory. `--helpers` selects
retained provenance data only: both historical helper hashes must match the
capture manifest, and no helper directory is added to Python's import path.
The object store retains the exact historical helper bytes as lossless JSON
line data. New physical reviews use `current_parser_sha256` for the maintained
modules and `helper_sha256` for historical provenance. New original-case packets
use `current_parser_sha256` and `historical_helper_sha256`; both identities are
rechecked during reproduction. A historical helper identity cannot substitute
for current parser identity. Existing archived reviews, packets and results
retain their original revision binding and are not refreshed by this change.

The maintained host parser uses one unambiguous tag-content scan, including for
unterminated tags. Output publication for transport, physical reviews,
current-base supplements and reconciliation uses create-new descriptor-backed
files inside configured runtime roots. The runner validates matrix labels and
all distinct log destinations before launching a controller, creates private
logs once, and replaces only its admitted checkpoint atomically. Source roots,
traversal, symlinked parents and foreign destinations are rejected by the shared
`ci/lib/i12_path_safety.py` boundary. The normal CLI options remain unchanged;
an output outside configured runtime storage is an error.

The source observer adapter additionally accepts the explicit C successor
`5038d0068cef52f7cf4f2013355cf1b828648061993dd89c51d14f5439cfe387`
under `i12.envoy.preserve-source-observer.v2`. Its receipt records the actual
archived C hash; the existing `0d903fc5…` path retains its original v1 contract
and proof metadata. The historical Envoy capture profile and result identities
remain unchanged. Accepting an input identity supplies no runtime evidence.

## Original-case acceptance boundary

Original-case qualification requires its exact source, fixture and fresh
physical proof. Configuration-only or source-only validation cannot become
lifecycle acceptance. Authorization trailers and Process status must bind the
corresponding stream; missing remote gRPC status is not successful completion.
Multiple client writes do not establish multiple native callbacks. Existing
original identities and their oracle requirements remain unchanged.

## Producers

| Producer | Evidence boundary |
| --- | --- |
| `reconcile.py` | Revalidates original oracle sources and physical ledger; preserves all 284 exact Envoy IDs |
| `prepare_native.py` | Git-free current source copy, unchanged capture overlays, native/CGo build, Go/race/vet and observer controls |
| `source_inventory.py` | Reconstructs every build input from the hash-bound Git archive and explicit capture additions |
| `evidence_io.py` | Bounds physical reads to approved owned paths; rejects symlinks, private configuration and changes during reads |
| `validate_oracles.py` | Verifies all 125 original-ID reviews and physical references; preserves canonical results |
| `host_scenarios.py` | Sealed independent fixtures, TLS inputs, binary/source binding and private controller; does not start hosts |
| `fault_scenarios.py` | Sealed Response-EOS fault fixture with a separate test proxy; injected observations require independent qualification |
| `bind_originals.py` | Seals fresh exact-original-ID retakes of reviewed fixtures with all inputs inside the current private run |
| `run_host.py` | Bounded launches using the existing nonroot controller; exit codes remain observations |
| `review_runs.py` | Physical hashes, loaded images, client/backend bytes, native/host callbacks, cleanup and transport facts |
| `current_base_evidence.py` | Binds the separate current-Base native/host supplement, rejected and superseded attempts; adds no original-ID qualification |
| `transport.py` | Distinguishes actual local HTTP/2 reset from explicit remote gRPC success |
| `host_log_observations.py` | Maintained extraction of actual nonce-scoped host logger rows |
| `grpc_stream_observations.py` | Maintained extraction of uniquely scoped Process reset and HTTP/2 closure facts |
| `qualify_originals.py` | Stages selected original cases; individual approval requires exact fixture equality, fresh reproduction of all 35 proof fields and the shared validator |
| `write_report.py` | Generates only this task's EN/DE report and exact-ID JSON; does not update shared generators or ledger |

A fresh companion NEED-allow retake binds a separate supplemental source review before execution. Its early backend request-line capture proves exactly one target and one neighbor request; old lower-bound receipts remain unchanged.

## Validation

Run with the explicit source-checkout environment above:

```sh
ON_DEMAND_TESTS=1 "$FRAMEWORK_PYTHON" -P -B -m unittest discover -s "$TEST_ROOT/connector_suite/modsecurity_connector_ci/runtime/lifecycle/i12/envoy" -p 'test_*.py' -v
"$FRAMEWORK_PYTHON" -P -B "$TEST_ROOT/connector_suite/modsecurity_connector_ci/runtime/lifecycle/i12/capture_sources.py" verify
```

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

Each producer exposes `--help`. Native preparation requires a fresh registered
external run root, the current checkout, the existing offline module cache,
the selected real SDK and patched Go toolchain. `--validate-existing` retains
failed setup evidence and reruns checks without silently rebuilding binaries.
Use a short, private, physical temporary path for UDS tests.

Host preparation additionally requires the explicitly hash-bound retained v5
controller/template inputs and the matching native build receipt. These are
external prerequisites, not bundled binaries or permission to install tools.
The controller removes capabilities, enters private namespaces and admits
UID/GID 65534 with NoNewPrivs before running capture programs. The Envoy copy
pins its positively identified PID namespace until after cleanup to prevent
inode reuse from misattributing another run's processes. All original gates
remain active; failed ownership checks remain errors.


Historical source profiles retain their exact toolchain and dependency
identities, including Go 1.27.2, x/net 0.61.0, ModSecurity 3.0.14 and Envoy
1.39.1. The separate Go 1.27.3 host-environment label cannot replace the
source-selected build toolchain. Select the matching reviewed source and
toolchain ledger for each reproduction; these version labels are not execution
or qualification results.

Native and host receipts, retakes, fault measurements, cleanup observations and
original-ID decisions belong in external run storage. They must retain their
own source binding and cannot promote another revision or original case.
Authorization and Process statuses, HTTP framing, EOS, Finish and cleanup
remain distinct proof fields under the original validators.

## Claim limits

`max_request_bytes` is Envoy's host buffer limit. Authorization samples,
native limits and technical gRPC errors require separate observations.
Started/aborted backend requests are counted independently of completed receipts.
Multiple client writes alone do not prove multiple native body callbacks.
Complete HTTP framing, TCP reset, gRPC status, EOS, Finish and Free are separate
facts. Missing remote gRPC status is never successful completion.

Read the task report and exact-ID JSON for remaining gaps. Do not change the
shared manifest, original catalog, other connectors or product sources through
this extension. Retain raw artifacts externally; version only reviewed metadata.
