# Change record

**Language:** English | [Deutsch](20261102-01-framework-python315-source-bootstrap.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | 20261102-01-framework-python315-source-bootstrap |
| UTC date | 2026-11-02 |
| Framework base revision | `91145b7ba721bdec4e89af754cf40bf496fd2a08` |
| Issue or pull request | Local implementation handoff; no migration PR created at record preparation |

## Motivation and problem statement
Move the Framework interpreter and scheduled patch updater from CPython 3.14 to
3.15 while preserving the trusted-base OSV bootstrap. Official PyYAML 6.0.3 has
no reviewed CP315 wheel; The user authorized
building its verified official source instead of selecting an unofficial wheel.

## Affected components and security boundaries

Framework canonical Python/PyYAML pins, generated selector/lock views,
installer, build-tool lock, updater workflows, exact security contracts,
validation snapshots, analysis baselines, and paired documentation are affected.
Build backend execution remains separated from runtime installation and inherited
credentials. OSV executes trusted-base bootstrap code only. Parent gitlink and
connector runtime behavior are outside this record; MRTS remains read-only.

## Acceptance criteria

The canonical selector and updater accept stable ASCII CPython 3.15 patch
versions only. Candidate/runtime and fixed publisher identity agree. A source
installation verifies official source and four exact build wheels, builds offline
without LibYAML, installs only PyYAML, and passes dependency checks. OSV permits
historical binary bootstrapping only for the exact pinned SHA/version pairs;
current bases use their trusted helper. Snapshot validation includes every newly
hash-bound installer input. Documentation distinguishes local checks, actual
3.15 source builds, advisory snapshots, and unperformed hosted validation.

## Alternatives considered

Keeping 3.14 would not satisfy the requested migration. Floating versions,
unofficial CP315 wheels, unpinned build tools, index-based build isolation, or
fetching bootstrap code from the PR head would weaken provenance. A verified
source build with explicit isolated build dependencies meets the selected scope.

## Implementation decision

The no-argument shell installer delegates to a standard-library Python helper.
The official source archive and four reviewed pure-Python build-tool wheels are
SHA-256 verified before use. A disposable venv builds a pure PyYAML wheel with
no LibYAML; build and installation run with scrubbed environment, no index, and
no dependency resolution. The locally built wheel receives a hash lock before
runtime installation. Build tools stay outside the runtime. Targets must be a
venv or the verified GitHub Actions setup-python prefix. Temporary outputs and
wheel/hash locks stay under external runner/build temporary storage and are
removed on exit. Existing historical wheel installations remain supported.

OSV preserves `f73f8842f45318e2df8aff1d31855eeb7c20a22f` / `3.13.14` and
`91145b7ba721bdec4e89af754cf40bf496fd2a08` / `3.14.10` and `68ca7b411db12ed96ee6208aa792b43e8043470c` / `3.14.10` and `ff7cae78e085e179950c4b871bbf1d5327c69069` / `3.14.10` only. A missing file
fallback belongs solely to the former tuple. Other bases require strict 3.15
and their checked-out central helper; missing helpers never trigger fallback.
Both historical env mappings and the conditional program are review-bound.

## Changed files and tests

Implementation includes `ci/lib/common.sh`, `.python-version`,
`requirements-ci.lock`, `ci/pyyaml-build-tools.lock.json`, the central shell and
Python installers, canonical Python/workflow synchronizers, Python updater,
workflow-tool snapshot inputs, CI workflows/security checkers, and analysis
configuration. Tests cover strict version grammar, metadata/readiness handling,
source/hash/build isolation, target admission, independently tampered bootstrap
inputs, historical routing, malicious workflow changes, and proposed-tree checks.
The two maintained English/German security guides are updated together.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

## Security impact

No vulnerability-remediation claim is made. The migration retains immutable
pins, checksums, restricted publication paths/permissions, and trusted-base
execution. Source builds add backend execution; verified artifacts, isolated
build tools, scrubbed environment, and offline build/install constrain that
surface. Tests reject altered hashes, historical identities, helper commands,
and bootstrap ordering rather than relaxing the gate.

## Documentation and runtime evidence

Both `docs/security/ci-security-tooling` and
`docs/github-actions-workflow-security` language pairs document 3.15, source
build boundaries, historical exceptions, and scan coverage. Actual 3.15.2
source build evidence is separate from the 3.14 contract-test evidence. No
connector host-runtime or production-readiness evidence was collected.

## Checks not run
Hosted CI, published migration PR checks, and Quality Gates had not run at this
record's local handoff. No connector
runtime suite or MRTS execution was required by this Framework change.

Local Pyright execution was unavailable because no Node executable is installed; the unchanged pinned hosted Node/Pyright path remains required. An optional full provenance regression module exposed an existing ModSecurity release-list fixture mismatch outside this Python migration;

the child still rejected the FIFO. This timing limitation is retained explicitly; timeout and rejection requirements were not relaxed. Fresh hosted checks remain required.

## Limitations and residual risk

OSV's workflow currently scans two named manifests; it does not automatically
recognize the custom JSON build-tool lock. The manual exact-version query is a
point-in-time advisory snapshot, not ongoing workflow scan coverage. Building
from reviewed source is additional code execution and does not establish
future artifact availability or vulnerability absence. Actual hosted Actions
setup-python execution and publisher behavior require subsequent CI evidence.

## Final diff and review status

Unstaged implementation diff and whitespace were reviewed locally; no broad
staging or Git delivery was performed by the documentation/contracts worker.
No credentials or raw sensitive logs are recorded. This record is a local
handoff, not a declaration of PR/CI/merge completion. The coordinator owns final
integrated review, documentation checks, and delivery status.
