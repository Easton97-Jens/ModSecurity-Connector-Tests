# Change record

**Language:** English | [Deutsch](20261102-01-parent-python-bootstrap-contracts.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | 20261102-01-parent-python-bootstrap-contracts |
| UTC date | 2026-11-02 |
| Framework base revision | `91145b7ba721bdec4e89af754cf40bf496fd2a08` |
| Issue or pull request | Requested repair of Parent runs `41412784227` and `41412832386`; Framework PR #158; initial record preceded PR creation |

## Motivation and problem statement

Current Parent Python updater checks reject Framework composite bootstrap order,
stale job inventories, and unsupported protected/historical workflow composition.
The context binder previously executed Python before setup and interpreter
verification. This Framework change repairs reusable contracts; Parent-native
workflow changes remain a separate delivery.

## Affected components and security boundaries

The 18 `.github/actions/connector-ci/` implementations, Framework-owned Python
workflow checker, and `modsecurity_test_framework/workflow_sources.py` preserve
the boundary between the Parent Gitlink, checked-out Framework code, immutable
remote actions, and authenticated protected execution. MRTS is unchanged.

## Acceptance criteria

Shell-only source proof precedes the checked-out interpreter verifier; setup and
verification precede context binding. Normal inventory matches 47 current jobs.
Protected jobs retain their exact authenticated verifier. Historical composition
accepts only its reviewed immutable shape. Existing bypass negatives pass.

## Alternatives considered

A blanket first-use/context exemption would accept unverified Python. Replacing
the protected wrapper with a direct verifier would lose authentication. Treating
the historical reusable caller as a local ordinary job would invent execution.
Each alternative was rejected.

## Implementation decision

Use shell Gitlink/HEAD equality, exact setup/verifier/context ordering, separate
closed inventory classes, and a closed historical workflow-call mapping. Its six
required string inputs, same-name forwarding, deny-default permissions,
`contents: read`, single immutable nested call at
`8ae707d72f1a8acb25d239e55e28a73cbc7522b1`, and absence of concurrency overrides
are verified. Only two protected broker jobs admit the exact authenticated
`ci/run-trusted-framework.py --tool python-interpreter` verifier.

## Changed files and tests

18 composite action definitions; the connector Python workflow checker and its
`test_python_version_contract.py`; `workflow_sources.py` and
`tests/connector_adapter/test_workflow_sources.py`; paired connector integration
documentation and this record. Tests execute source-gate positive/negative cases,
reject unproven context exemptions, mutate historical grants/pins/inputs/jobs,
and reject direct verifier substitution in protected jobs.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

- `connector_suite/modsecurity_connector_tests/test_framework_workflow_pin_projection.py`
- `make check-canonical-common-pins PYTHON="$FRAMEWORK_PYTHON"`
- `tests.ci_security.test_connector_action_pins`

## Security impact

This repairs bootstrap/source-contract correctness while retaining immutable
references, permissions, authenticated protected entrypoints, and failure gates.
Original ordering failures and alternate unproven-context/direct-protected
verifier bypasses are covered by negative tests. It is not a connector security
assessment.

## Documentation and runtime evidence

`docs/connector-integration.md` and its German companion describe the new
bootstrap and bounded composition contract. Tests provide static source and
local shell evidence. No successful current-head CI, connector-host runtime, merge, or Parent pin
update is established by this record.

## Checks not run
The source repairs use no suppressions; current-head analysis requires its own external record. Connector runtime
matrices are outside this workflow-contract change. Full default inventory was
not expanded or weakened.

## Limitations and residual risk

Parent-native ordering repairs and consumption of this Framework revision are
separate prerequisites for combined CI compatibility. The old Parent Framework
pin cannot supply these new contracts. Historical nested workflow contents stay
immutable; composing their interface does not execute them.

## Final diff and review status

Implementation diff and whitespace reviewed; no secrets or raw logs recorded.
Independent review found no open blocker; hosted checks remain pending before final delivery.

Regenerated `connector_suite/reports/testing/test-selection-archive.generated.json` with the existing `update-test-archive.py`. Its prior inventory and source digests matched the last archive baseline exactly. Changes describe the new inventory digest, 16 existing source records and one new source record, with 35 additional on-demand definitions. Native sources, Framework case catalogues and extracted native definitions are unchanged. This is declarative availability, not extra automatic selection or execution evidence.

Durable updater follow-up: a normal Python patch or canonical component update
would otherwise change whole-source-bound `common.sh` without refreshing the
inventory/archive. Added the exact `sync-maintenance-test-views.py` entrypoint,
ordered native derivation and exactly those two generated paths to common
maintenance's candidate, publisher and rollback profiles. Python publication
retains the single assignment and four exact paths; prior to Draft checkout,
trusted code verifies fixed regular Git blobs, unchanged modes, strict ASCII
Python selector and byte-exact base-derived metadata. Oversized blobs are
rejected before capture; foreign Git/context selection and extra metadata
changes are rejected. No full-source derivation is run in the workflow-tool
validator's intentionally minimal snapshot. Standalone writes are fail-closed;
common-maintenance restores its snapshot on a generator failure.

Exact reviewed program
hashes and the closed metadata path sets changed together. The metadata
projections are regenerated only after these source/test changes settle.

An offline synthetic `3.15.2` to `3.15.3` pin transition exercised the real native
Python-pin and test-view generators: exactly four output files changed, with
only the existing common-source SHA in inventory and its derived SHA in the
archive. No selection changed. All four task file contents were restored byte
for byte; this does not assert an upstream release.
The final archive retains 8,021 on-demand definitions; this is distinct from
2,686 selectable catalog cases and the unchanged 100 automatic default cases.

An explicit runtime guard rejects a missing module specification or loader before
import. Type checking requires its own environment and external run record;
the source archive digest remains owned by the native helper.

The final Sonar review identified a remaining CLI-to-Git argument path in candidate verification. The helper now accepts no CLI revision arguments: candidate mode uses only the fixed `origin/master` and `origin/automation/update-framework-python-315` references. After validating the requested checkout, root selection returns the trusted tool-root constant. Two regression cases verify those fixed references and reject reference overrides before starting a process. Git option boundaries, bounded blobs, mode checks and byte-exact companion checks remain enforced.

Native regeneration retained the unchanged automatic selection and added only the two new on-demand test definitions, for 8,023 archived definitions.

The current default branch advanced to `ea442cf90861ddc6d555e67352d053d4ad95f731` through the maintenance-import/diagnostic repair. It was integrated into this feature branch, preserving safe diagnostics and retained failure artifacts. The combined resolver run is bound to SHA-256 `99d1d2f4bd3416cdf82dab590c2dee5bdf1937570a2c4a94fdd91e76ce06a98a`. OSV adds one exact current default-branch compatibility tuple with its verified `3.14.10` selector; both earlier exact tuples remain supported.

One explicit filename is added. Three regression tests cover registry completeness, real native workflow projection and apply/rollback with neighboring-path rejection. No component updates were published by this replay.

The nested CRS runner preserves an explicitly selected external `PYTHONPYCACHEPREFIX`, disabled bytecode writes and its closed environment. The existing two-second readiness bound, FIFO deadline, rejection assertion, reader control and CLI timeout remain unchanged. Actual import timings and probe outcomes are retained externally.

The user additionally requested the versions listed in the open dependency-review issues: #161 (CPython 3.15.2) is covered by the interpreter migration; #160 is implemented by advancing Ruff from 0.16.10 to 0.17.3. The [official Ruff 0.17.3 release](https://github.com/astral-sh/ruff/releases/tag/0.17.3) is the latest stable release and is neither draft nor prerelease. Its immutable tag commit is `ba65abf8ba7bfbcc059f7fb9712be5ba9cab6abc`; the Linux x64 GNU artifact SHA-256 `2b0890f5a55900af741f133918c2656919bbf18c2ab7741b4ca8403a90e647a9` matches both the official checksum and GitHub asset digest. The existing native checksum-locked fetcher installed the reviewed binary into external task storage. No rule, formatting configuration or source-style changes were required. Only the three changing Ruff pin fields and their generated lock record are advanced; unrelated compatible updates from the archived 43-update plan are outside this additional issue scope.

The default branch subsequently advanced to `68ca7b411db12ed96ee6208aa792b43e8043470c` through an independent MRTS gitlink update. The unpublished maintenance compatibility tuple now names that exact base with the independently verified `3.14.10` selector. The feature branch integrates the maintenance-code repair from `ea442cf`; it does not change or initialize MRTS. The existing Framework and Parent MRTS revision remains selected in the tested integration.

The intervening non-MRTS default-branch commit `ff7cae78e085e179950c4b871bbf1d5327c69069` (PR #159) is also integrated. Both generated-view merge conflicts were resolved by retaining the incoming generated baselines and running the existing native generators against the combined sources. Relative to that incoming inventory, exactly ten source SHA leaves change; all selection fields and lists are identical. All archive native/extraction/case fields are retained, with 8,034 on-demand definitions after native derivation. it is not connector runtime or historical qualification. The MRTS gitlink is unchanged by this feature branch.

The first hosted OSV check of `3d84ad30` rejected the actual pull-request snapshot base `ff7cae78e085e179950c4b871bbf1d5327c69069`, although current default `68ca7b4` was already reviewed. Its exact `3.14.10` selector and reviewed CP314 PyYAML wheel were independently verified. A separate canonical tooling-base SHA adds only that exact snapshot alongside the existing current/default and two historical tuples. Both OSV steps bind the same four identities; the reviewed bootstrap run now has SHA-256 `9db6116f3f62bf6b7ba498619cc994320c76f57012fb3ad567df1ce61d39b147`. The new field remains manual-only with no automatic update authority. This is a closed additional identity, not general CP314 acceptance.
