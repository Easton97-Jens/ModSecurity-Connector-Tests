# Change record

**Language:** English | [Deutsch](20261212-01-nginx-upstream-profile.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | 20261212-01-nginx-upstream-profile |
| UTC date | 2026-12-12 |
| Framework base revision | 07e233d3a5ca555845e28dca8ef43596d1c8412a |
| Issue or pull request | [PR #281](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/281) |
| Published implementation head | c3c533d14e2e4931a6148b5f47cb28ef1389d454 |

## Motivation and problem statement

The user requests a Framework integration that can be called by the standalone
upstream ModSecurity-nginx repository. The existing Connector entry point
assumes a different product layout and active inventory. Its profile field
does not select a different adapter. The upstream CI also compiles the
connector into NGINX, while the existing smoke harness requires a dynamic
module.

## Affected components and security boundaries

The new source-checkout entry point, inventory classifier, local NGINX adapter,
focused tests, composite action and documentation are Framework-owned. The
upstream repository is an external consumer and is not modified in this
change. The existing Parent context and inventory retain their validation.
Parent gitlink disposition: unchanged. MRTS impact: default_read_only.

## Acceptance criteria

- Account for every canonical catalog identity and YAML source without claiming
  that an inventory entry was executed.
- Accept a standalone upstream checkout with an exact selected revision.
- Use a caller-supplied NGINX build with an explicit built-in or dynamic module
  mode.
- Distinguish failures, unmet prerequisites, unavailable execution and
  non-applicability. An incomplete required scope cannot pass.
- Keep native upstream checks separate and usable alongside the Framework
  action.
- Supply paired English/German integration instructions and a pinned-checkout
  example.

## Alternatives considered

Changing only the existing profile name would retain the incompatible product
layout. Broadening the Parent context and inventory rules would change existing
consumers. A separate entry point and adapter reuse shared case and assertion
code while keeping those contracts intact. Copying cases into the upstream
repository would create a second source of truth.

## Implementation decision

Use the `nginx-upstream` profile with an explicit caller-supplied source and
build. Inventory includes entries outside the executable HTTP scope with a
reason. The default `all` selection requires applicable required coverage;
`http` and explicit case selection are visibly scoped runs. Each run writes
its reports and case artifacts below a private external output parent.

HTTP execution requires the existing reviewed PyYAML dependency. The minimal
standard-library parser preserves the inventory metadata used by selection,
but it changes trailing line feeds in three admitted body fixtures. Those
fixtures therefore cannot be executed through that fallback. Missing PyYAML
produces an explicit blocker, and reports retain its observed version. The
existing lock selects PyYAML 6.0.3 at this implementation base; this feature
does not add an unpinned installation or another dependency authority.

Provenance records whether the Framework worktree is clean. Binary and module
hashes are checked before and after the run, and a change invalidates the run.
The Makefile adds `test-upstream-nginx` to the Framework's `lint` sequence.

Independent review identified an outcome-accounting error after a completed
response. A matching HTTP assertion must not hide a nonzero NGINX process exit
or a shutdown that requires forced termination.

The composite action contains no checkout, build or dependency-install steps.
It passes inputs through environment values and a shell argument array to the
fixed Python module. The documented consumer verifies a complete Framework
commit before invoking its source, preserves native-test results and retains
reports after failures.

## Changed files and tests

- `modsecurity_test_framework/upstream_nginx.py`,
  `modsecurity_test_framework/upstream_nginx_inventory.py` and
  `modsecurity_test_framework/upstream_nginx_runtime.py`.
- Focused upstream-profile tests under `tests/upstream_nginx/`.
- `connector_suite/reports/testing/test-selection-archive.generated.json`:
  canonical generator refresh to include the three new test source files.
- `Makefile`: dedicated upstream-profile test target and additive lint gate.
- `.github/actions/nginx-upstream/action.yml`.
- `docs/nginx-upstream.md`, its German counterpart and both documentation
  indexes.
- The paired central variable reference for the two environment values used
  by the consumer example.
- This paired Framework Change Record.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

- `make test-upstream-nginx`
- `make test-makefile-contract`
- `tests/upstream_nginx/test_cli.py`
- `tests/upstream_nginx/test_inventory.py`
- `tests/upstream_nginx/test_runtime.py`

## Security impact

This is a test-integration feature, not a vulnerability remediation. Source
revision, scope and output checks remain explicit. The new path does not relax
the existing Parent's checkout or inventory admission rules. No production
connector code, remote target or MRTS source is changed.

## Documentation and runtime evidence

The paired integration guide describes inputs, module modes, source-checkout
requirements, scoped success, incomplete execution and the downstream CI
steps. The 60 focused tests validate the implementation using harmless
fixtures and simulated host behavior. No real NGINX runtime or lifecycle
evidence has been collected. Static and self-test results cannot establish
that evidence.

## Checks not run

Complete hosted validation of the archive correction remains outstanding
after the recorded pre-lint failure. Real NGINX/libModSecurity execution and
downstream upstream-repository integration have not been run at this
checkpoint. The downstream workflow is a consumer example; it is not
installed into the upstream repository by this Framework-only change.

The maintained Python 3.15.2 environment and
its complete canonical CI dependency contract were not available for these
documentation/action checks.

## Limitations and residual risk

The complete catalog contains tests for other connectors, fork-specific
features and native instrumentation. The profile reports their applicability
or missing execution honestly. A successful scoped HTTP run does not qualify
the full catalog, HTTP/2, HTTP/3, native lifecycle or production readiness.
The caller remains responsible for building the supplied binary from the
selected connector revision and choosing a delivered Framework commit.

## Final diff and review status
The Framework-only implementation was published in PR #281 from
`codex/nginx-upstream-profile` at the head recorded above. The first hosted lint run exposed the stale
generated specialist archive before actual lint began. The canonical archive
refresh and this paired record update are prepared as a follow-up correction.
Complete hosted validation of that correction and real NGINX validation
remain outstanding. No merge, Parent gitlink update or MRTS change is claimed.
