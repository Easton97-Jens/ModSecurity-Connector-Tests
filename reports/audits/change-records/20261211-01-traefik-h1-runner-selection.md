# Admit Traefik H1 selections and verify mode and closure evidence

**Language:** English | [Deutsch](20261211-01-traefik-h1-runner-selection.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | 20261211-01-traefik-h1-runner-selection |
| UTC date | 2026-12-11 |
| Framework base revision | `c6f4ad2eca003a369eba798b6d0f293dae9592e7` |
| Issue or pull request | Framework PR #246; current delivery state is tracked in GitHub and the task handoff |

## Motivation and problem statement

The No-CRS catalog and later shell dispatch already defined `traefik_native_h1_v1` and `traefik_mrc1_h1_v1`. Two earlier closed selection checks, in the outer runner and inner host stage, rejected both before a canonical host run could start. This prevented a current Native or classic MRC1 H1 Safe host retake.

## Affected components and security boundaries

The Framework change covers the No-CRS shell runner and inner host stage, archived regression fixtures, inventory bindings, the generated archive, generated unused-import baseline corrections, Native and MRC1 mode diagnostics, process-terminal receipts, bounded Native configuration snapshots, and closure-evidence readers and adapters. The closed selector boundary continues to reject unknown names. Parent connector changes and its Framework gitlink have separate delivery boundaries; MRTS remains read-only.

## Acceptance criteria

- Both reviewed Traefik H1 selectors pass the real outer shell entrypoint and inner host-stage selection check.
- Unknown selectors and selectors paired with the wrong connector, artifact profile, or stage stop before runtime setup.
- Catalog, inventory binding, generated archive, shell syntax, the focused regression tests and the complete archived runner module pass.
- Mode diagnostics reject missing, duplicate or contradictory host actions and preserve the distinction between diagnostic results and canonical evidence.
- Process-terminal and configuration receipts retain their actual scope; unverified build provenance or configuration loading cannot close a required proof.
- No selected case or host result is promoted by this wiring change alone.

## Alternatives considered

A broad selector wildcard would admit unreviewed profiles. A direct call to the Python catalog would bypass the shell entrypoint that caused the failure. The closed list is extended by the two already reviewed names and tested at that entrypoint.

## Implementation decision

Both early `NO_CRS_SELECTION_PROFILE` cases now include the two Traefik H1 names. The existing downstream guard still binds them to `traefik:full_lifecycle:no_crs_baseline` and HTTP/1. That initial selector repair did not change mode, capability or result mappings. Subsequent mode producers are described below and require their own host and evidence validation. The repository generator refreshed the shell source digest in the inventory and the archive derived from the inventory and retained test definitions.

## Changed files and tests

`run-no-crs-baseline.sh` and `run-connector-stage.sh` contain the two allowlist changes. `test_no_crs_selected_runner_wiring.py` adds hermetic outer and inner shell-entry regressions for both accepted selectors and the rejected combinations. `active-cases.json` and `test-selection-archive.generated.json` were updated with their checked-in generators. The tests are retained on demand; the default active selection budget is unchanged. Existing archived fixtures now provide explicit `TEST_ROOT`, use the current Framework dispatch path and a private socket parent, and validate the canonical manifest against the actual selected checkout. Native/engine recipe expectations follow the current Framework launchers; the Lighttpd check verifies the explicit Connector-root failure path. All hostile Make/Python/socket input assertions remain.

The root-Make regression additionally executes both Framework launch targets with a real interpreter fixture whose path contains command substitution, backticks, quotes and a semicolon. Environment and command-line inputs must preserve exact launcher arguments and produce no shell side effect; a caller-supplied executable snapshot must not override the selected interpreter. Within task `t07-resume-20261211`, the artifact-relative logs are `framework-tests/root-recipe/targeted.log`, `framework-tests/root-recipe/selected-full.log`, `framework-tests/root-recipe/archive-generate.log`, and `final-local-current/archive-check.log`. These were earlier local checks;

Framework master `6da25bf4` was merged with conflicts confined to generated inventory and archive files. Both were regenerated from the combined sources.

The closure groundwork from local commit `81b64e20` was integrated as `04887d370dfe5b1673d0100e4fccbac546c99602`. `chat07_closure.py` now reads original bytes under the bounded no-follow artifact root and verifies SHA-256 before parsing. JSON readers require UTF-8 without BOM, reject duplicate keys and nonfinite constants, and limit nesting to 64 containers. Parser resource errors become `ClosureError`. The narrow Native H1 normal-cleanup helper requires exact phase and message identities, P1–P4 in order, and terminal normal cleanup with explicit false failure flags. It cannot attest process reaping, socket ownership, aborts or ACKs. One narrow Native H1 Safe allow client receipt is now checked against digest-bound producer artifacts; all other proof kinds remain rejected.

Test logs and receipts are retained exclusively under the external task root.
Their context, selection and source status require separate checks; this source
document contains no run outcomes.

Framework master `526f5ed8` and then `2dd0f949` were merged into the isolated PR branch. Each merge conflicted only in the generated inventory and archive; The second merge is `68e24f3f`.

A separate closure commit `7e6c88d4` was integrated as `12edd73b`. Its schema-v2 adapter accepts only the Native H1 Safe `allow_without_marker` client proof after checking manifest, source-result, rules and event bytes, revisions, clean provenance, the HTTP outcome, unique transaction identity and P1–P4 normal trace. The other 13 proof kinds, other cases and all 456 unresolved producer mappings remain blocked. These checks precede the final integrated-head retest and Cloud analysis. Logs and receipts are under task `t07-resume-20261211/closure-client-adapter/` with the `phase-` prefix.

The subsequent integrated source extends `runtime_native_smoke.py` with explicit Off/Safe/Strict P1–P4 diagnostics and mode-bound terminal host-action checks. Strict accepts the actual Common host outcome: `MSCONN_EVENT_RESPONSE_BLOCKED`, requested `deny`, actual `abort_connection`, and the matching run, transaction, rule, mode, committed response and incomplete client framing. Off requires the actual Off/log-only outcome; duplicate or contradictory outcomes fail. These explicit mode probes remain noncanonical until the shared selection and evidence contracts admit them.

Native process receipts retain process identity, start observations, requested termination, wait status and terminal cleanup. Crashes, timeouts, forced kills, identity changes and missing child receipts cannot become successful cleanup. A bounded `traefik_native_config_snapshot.py` module renders fixed configuration roles, captures their exact bytes before process start, and checks them after interaction. The artifact stager preserves and relocates that snapshot. Its `config_loaded_attested=false` field remains explicit. The fixed snapshot now appears in the canonical manifest; actual configuration loading still needs independent validation.

The MRC1 runner adds an Off diagnostic and a separate Strict admission probe using actual Safe/Strict/Safe configuration checks. Configuration materialization rejects duplicate or disguised authority keys, alternative rule sources and rebound event paths. P4 validation first correlates every event by transaction and rule, then requires exactly one consistent terminal host action. The Strict admission receipt retains `admission_attested=false` and `build_provenance_verified=false` until an independent build receipt binds the tested binary to its sources.

The closure validator adds source/admission checks for exactly four Apache-only Safe-H1-No-CRS catalog identities. It binds the current catalog bytes and replays the fixed named profile, host profile and actual case selection; foreign or rehashed contradictions remain rejected. The three reported S3776 functions were split into smaller helpers. This source refactoring requires fresh Cloud analysis. Four Apache-only registry mappings are now reviewed and 452 remain unresolved; the new checks do not promote other cases or proof kinds.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

- `make check-no-crs-catalog`

## Security impact

The closed selector boundary rejects unknown profiles. Bounded closure readers, mode and action correlation, configuration authority checks, and terminal process receipts reject incomplete or contradictory evidence. The Native H1 Safe allow client/collector adapters and four Apache-only structural checks have explicit narrow scopes; other proof obligations remain blocked. No validation, authentication or evidence gate was weakened.

## Documentation and runtime evidence

This language pair records Framework selection, source and proof contracts. Actual candidate runs, clean-worktree checks, timestamps, HTTP/stream observations, process outcomes and cleanup receipts are retained externally against their own revisions. They cannot qualify another revision.

The Native H1 Safe allow adapter admits only `allow_without_marker` after reopening manifest, source-result, rules and event bytes and checking revisions, provenance, HTTP outcome, unique transaction identity and P1–P4 normal trace. Its collector reconciles the producer's sanitized projection, source-case identities, terminal events and digests. Other proof kinds retain separate admission requirements.

Mode diagnostics cover Off/Safe/Strict P1–P4. Strict binds actual Common `MSCONN_EVENT_RESPONSE_BLOCKED`, requested `deny`, actual `abort_connection`, run, transaction, rule, mode, commitment and incomplete client framing. Off requires Off/log-only; duplicate or contradictory outcomes reject. Such diagnostics remain noncanonical until the shared selection/evidence contract admits them.

The Native loaded-process receipt reads bounded `/proc/<pid>/cmdline` bytes from both live children and compares them to exact spawn vectors while checking process/executable identity. A second live executable check rejects a same-PID executable replacement. The receipt binds the bounded configuration snapshot digest and selected paths. This does not attest Traefik provider configuration or Engine rule loading: `config_loaded_attested=false` remains explicit.

The structural adapter covers 18 catalog-admission rows: nine NGINX-only Phase-0 configuration cases for each Native and Classic H1 role. It replays exclusion from closed Traefik selections without claiming that generic `select_catalog_case()` returns NOT_APPLICABLE. Rehashed contradictions, foreign profiles and variants reject. The source registry declares 458 obligations and 3,356 proof instances, with 22 reviewed mappings (four Apache structural plus 18 NGINX admission) and 436 unresolved mappings. These are registry definitions/status declarations, not executed or passing counts. The Classic H1 Off selector brings the declared catalog to 170 cases.

The cleanup bundle requires bound client, collector, upstream, process-terminal and filesystem proofs. Its narrow adapter covers Safe H1 allow only. Full host, effective-configuration and Engine proofs remain separate. MRC1 CRS request controls do not establish full P4 CRS verification or canonical evidence. Safe fixture assertions reject minimal, Off and Strict evidence.

The Native constructor receipt producer clears inherited constructor selections and sets the three launch variables for run identity, normalized configuration digest and a fresh private receipt path. The O_EXCL-created 0600 receipt must match actual child PID, run and independently reconstructed digest. A separate bounded receipt records actual Engine scalars from owned stdout. The envelope/stager binds fixed paths, ownership, nofollow reads, revisions and digests before and after transfer. Directory ancestors admit only root or the launcher's UID. The six broader envelope claims stay false: canonical evidence, comparison to expected Engine values, full effective configuration, loaded rules, host protocol and terminal status.

The Native streaming contract permits previously allowed body chunks and upstream contact before P2 EOS. The bounded producer forbids P1 upstream contact and records actual P2 transaction, fixture-prefix digest, terminal reason, client status and correlated Engine decision. `deny_order_attested=false` explicitly avoids claiming post-deny withholding. The shared validator checks exact process-start, terminal-receipt and staged-snapshot-reference fields, independently binds run and both revisions, recomputes terminal/cleanup consistency and projects a compact collector view without mutating raw staged source. Snapshot bytes remain under the stager's independent digest check.

Existing selectors, negative controls, provenance, configuration authority, original mode semantics, output privacy and current-head CI/Cloud gates remain required. Source/refactoring records and partial proof adapters do not establish a complete closure bundle, host qualification, CRS completeness or delivery.

## Checks not run
A complete Framework suite after the latest adapter and CRS additions, final clean-head Native/MRC1 H1 and H2 Off/Safe/Strict/CRS/Composite host retakes, a complete closure bundle with zero unexecuted obligations, exact-head Framework and Parent CI/Cloud zero findings, the ordered Framework/Parent/Gitlink merges, and master checks are still required. the changed source has not yet been freshly analyzed. The external Parent dependency also still requires final CI and Cloud zero findings on its final head.

## Limitations and residual risk

Run receipts apply only to their own revisions. Native and Classic CRS request controls do not replace full P4 CRS qualification. Parent consumes a Framework delivery only through the separate prescribed submodule update path. Complete tests and matching current Cloud/CI requirements remain delivery conditions.

## Final diff and review status

Source, generated files and this EN/DE record pair require final integrated diff, Secrets, documentation and CI review. This record makes no full Chat 07 completion claim.
