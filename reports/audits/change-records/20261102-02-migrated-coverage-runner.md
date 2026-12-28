# Change record

**Language:** English | [Deutsch](20261102-02-migrated-coverage-runner.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | 20261102-02-migrated-coverage-runner |
| UTC date | 2026-11-02 |
| Framework base revision | `91145b7ba721bdec4e89af754cf40bf496fd2a08`; source context included uncommitted task changes |
| Issue or pull request | Task reconciliation; no PR created at record authoring |

## Motivation and problem statement

After test ownership migration, the coverage runner still invoked removed Parent
paths and expected same-package Go tests in product trees. Evidence-security
fixtures patched pre-migration module aliases and replaced the Python `-P`
argument instead of the script path. These failures obstructed measurement and
validation without demonstrating a product defect.

## Affected components and security boundaries

Framework owns the runner, test overlays, case admission and safety fixtures.
Parent owns product sources and its coverage report. Framework execution data
must not be relabelled as Parent Python coverage. Exact test-source admission,
private external artifacts and non-following evidence reads remain required.

## Acceptance criteria

Resolve migrated helpers through the source map; admit existing Go test sources
through the existing reviewed overlay; preserve exact selectors and all default
build packages in the coverage denominator; report only real Parent Python
files; select the explicit `offline-unit` assessment without implicitly adding
other specialist/native catalogs. Preserve safe Python invocation and evidence
input defenses. Keep the default selection of 100 cases unchanged.

## Alternatives considered
Copying tests back into Parent would violate ownership. Broad discovery would
change the selected assessment. Counting Framework files as Parent sources
would misstate coverage.

## Implementation decision

Resolve the scope checker, active-test launcher and Common helper checker through
`source_path`. Generate the existing `sonar-coverage` on-demand Go overlay and
supply the same exact overlay to test listing and measurement; retain missing
selector rejection, `-mod=readonly`, `-count=1` and `-coverpkg=./...`.

Collect branch-capable Python data with the child execution witness, omit the
Framework tree from Parent XML and validate reported files against the physical
Parent tree. Ignore unrelated Framework files when finding the admitted witness.
Admit `offline-unit` explicitly and keep timing-sensitive executions in their
separate unmeasured partition. Patch canonical evidence module names and preserve
`-P` when replacing the emitted postprocess script path.

## Changed files and tests

- `connector_suite/modsecurity_connector_ci/checks/analysis/run-sonar-coverage.py`
- `connector_suite/modsecurity_connector_tests/test_sonar_coverage.py`
- `connector_suite/modsecurity_connector_tests/test_evidence_input_security.py`
- `connector_suite/modsecurity_connector_tests/test_nginx_root_broker.py` and its inert historical caller fixture.
- Reviewed source-map/inventory metadata for the fixture and explicit on-demand incompatibility regression.
- This English/German Change Record pair.

Regression coverage checks Parent/Framework attribution, exact Go overlay use in
both commands, offline admission, unrelated witness sources and existing evidence
path safety. Inventory bindings and generated archive synchronization are tracked
with the combined task; no specialist selection is added to the default 100.
The separate `.codex/inheritance-manifest.toml` metadata review updates three
inherited digests after content review; it does not change these runtime contracts.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

Existing command examples without recorded outcomes:

```sh
env ON_DEMAND_TESTS=1 CONNECTOR_ROOT="$CONNECTOR_ROOT" CONNECTOR_REVISION=430d3194fa04ca4aafcdaef6aeb256d21dc18f0c TEST_ROOT="$TEST_ROOT" FRAMEWORK_ROOT="$TEST_ROOT" PYTHONPATH="$TEST_ROOT:$TEST_ROOT/connector_suite" TMPDIR="$TMP_ROOT" "$PYTHON" -m unittest -v modsecurity_connector_tests.test_sonar_coverage modsecurity_connector_tests.test_evidence_input_security
```

Native union uses source/line/gcov-branch identity and excludes generated
harnesses and Framework test helpers. Go reports statements, not branch coverage.
`summary.json` and `provenance.json` must bind external measurements to
Framework source hashes and the selected Parent input.

The focused historical caller repair uses exact bytes from Parent commit
`f5523da040bd6325b369269ada074be6ba069c4f`, path
`.github/workflows/run-protected-nginx-root-broker.yml`: fixture SHA-256
`d34b01b67d9f88552353186a3c78605b6d99d827541479207efe174bc994b341`.
It retains the selected immutable broker `8ae707d72f1a8acb25d239e55e28a73cbc7522b1`
and Framework `99a7985c1be92a2297b1b59208f64df6768f2cbf` tuple.
Unchanged permission assertions and explicit rejection of the current delegated
caller remain test requirements. This test-only repair does not restore protected
runtime admission; the incompatibility case is explicit on-demand and the default
100 cases remain unchanged.

The historical external Parent source base for this coverage contract is
`430d3194fa04ca4aafcdaef6aeb256d21dc18f0c`. This input identity is not a
measurement result and does not qualify a later merged pair.

## Security impact

No product vulnerability remediation is claimed. Existing evidence-input safety
checks and Python safe-path invocation remain; canonical fixture names restore
checks against the actual implementation. No security, workflow or admission
check is disabled to obtain a pass.

## Documentation and runtime evidence

This paired record documents Framework behavior and selected measurement evidence.
No fresh connector-host lifecycle qualification or H2/H3 campaign was performed.
The existing Sonar coverage exception remains; local measurement is not analyzer
import or a Sonar Quality Gate result. No new percentage target is introduced.

## Checks not run

The full Python assessment did not finish. Execution
`offline.nginx-broker-parser.caller-top-level-permissions-remain-exactly-deny-default`
was rejected for an unexpected fixture key set before the expected deny-default
permissions diagnostic. The focused historical fixture repair described above
fixes that test input while preserving the permission invariant; the subsequent
timing partition is unmeasured. The original full-run failure is retained;
the broad assessment has not been rerun at current head. Separately, the
coordinator's source analysis found incompatibility between the current thin
Parent wrapper and the immutable historical broker at actual runtime admission.
That runtime blocker is distinct from fixture repair and remains open. Do not turn selected Python
publication into a full-runner PASS. Final integrated-pair and remote CI evidence
remain the delivery coordinator's separate checks.

Lokale Sonar-Secrets-Prüfung aufgrund ausdrücklicher Benutzeranweisung nicht ausgeführt.

## Limitations and residual risk

Measurement covers the selected product paths and tests only. Framework source
was dirty at measurement; exact source hashes are retained. Additional source or
inventory changes require rechecking applicability. No Sonar exception was removed,
no required CI checks were weakened and no connector promotion follows.

## Final diff and review status
Runner and fixture diffs, source provenance and this language pair were reviewed.
No credential values, raw sensitive bodies or environment dumps are recorded.
No commit, push or merge is performed by this documentation task.
