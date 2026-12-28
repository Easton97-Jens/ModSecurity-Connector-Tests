# Change Record: CR-20261030-test-ownership-migration

**Language:** English | [Deutsch](CR-20261030-test-ownership-migration.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | CR-20261030-test-ownership-migration |
| Date (UTC) | 2026-10-30 |
| Base revision | `3a4f2281568139d94fda6b51dc2e07bb8fc06c67` |

## Motivation and problem statement

### N35 complete artifact-name consolidation

The N34 analysis removed its 8 preceding findings but exposed 1 further
repeated `sequence-observation.json` literal on another changed first occurrence.
The reader now shares all remaining 25 repeated artifact/source basenames,
36 names in total. Each new constant has its original string value; inlining
only these additions and removing their declarations reconstructs the entire
preceding module AST exactly. No non-exempt string of at least 5 characters
remains repeated 3 times; identifier-only strings retain the rule's documented
exception. Selection, assertions, execution order and byte validation are
unchanged. Fresh current-head CI/Sonar and final pin acceptance remain required.
The following checkpoints retain their historical evidence.

### N34 literal consolidation after hosted analysis

The correction adds
8 same-value artifact-name constants; their previous occurrence counts
(8, 5, 6, 3, 3, 3, 3, 3) each become 1. Together with the N32 constants there
are 11 shared artifact names. Inlining only these 8 additions reconstructs the
entire preceding module AST exactly. Test expectations, reader control flow,
raw artifact names, allowlists, limits and error bytes remain equivalent.
No finding is suppressed or accepted; fresh current-head analysis and final
integration checks remain required. The N32 results below describe that earlier
checkpoint.

### N32 native receipt reader follow-up

The follow-up addresses increased literal occurrences (6→7, 7→8, 3→4) and the expanded `read_invocation` dispatcher. Earlier Cloud measurements and issue inventories are retained externally.

In `tests/runners/nginx_native_operation_bundle.py`, 3 same-value constants
replace those duplicated artifact names, and 5 focused helpers separate receipt
identity, sequence reads, input reads and worker self-map validation. Independent
constant/helper inlining reconstructs the entire original dispatcher AST exactly;
all 41 other functions/classes and original module globals remain equivalent.
Limits, ownership, sealed bytes, exact numeric types, read/validation order and
final source/build checks remain enforced.

Controlled internal NULL-pointer faults require HTTP 500 and `connector_error`. Malformed-client HTTP 400 remains separately covered. The two corrected expectations preserve all 11 methods and 53 assertion/subtest calls in the module. These are fixture and source contracts, not host or UID qualification.

Source bindings and generated inventory/archive/map views are refreshed through
their generators. Selection remains 100 standard cases / 80 executions and
2551 optional cases / 1133 executions. Exact new-head hosted Sonar, integration
and final Connector pin acceptance remain required. All following checkpoints
are historical and retain their recorded revisions and evidence limits.

### N30 canonical-inventory owner capability checkpoint

This records implementation and local verification at the N30 checkpoint; all following N29 sections are historical.
Current-head delivery, pins, hosted checks and pair facts belong to Framework
PR #142 and Connector PR #434 and must be reread for the selected revision.

The hosted Traefik sudo invocation rejected its canonical inventory. Source
review identified the owner whitelist `{0, euid}` as too narrow for the selected
runner-owned Framework checkout across that identity boundary. The hosted
owner's numeric UID was not captured by stat; identifying it as 1001 is inference.

The narrow correction derives a canonical-input capability from the independently
selected, validated Framework root, a real directory without group/other write
access. Only canonical reads may admit `{0, euid, selected_root_uid}` throughout
the held-descriptor walk. Alternate inventory authorities and their descendant
inputs remain restricted to the effective user; the selected checkout's owner
cannot authorize an alternate. Nofollow, type/size limits, source-root exclusions
and predeclared alternate-root requirements remain. The correction is applied and preserves all 62 previous method ASTs. One shared message constant replaces 3 identical literals while preserving exact error bytes; the C fixture adds only pointer constness and retains its body semantics.

New explicit methods / cases: **4 / 16**.
The standard cap remains **100 cases / 80 executions**; the final optional catalog
contains **2551 cases / 1133 executions**,
with **522 Framework bindings / 235 Product paths**.
Raw JSON / expanded UTF-8 path bytes: **1144468 / 1099374**;
both retain the **2097152-byte (2 MiB)** bound. Inventory SHA-256:
`242cacd401596e95a9f462755f0bfe60afcff205b5be1b2e4c0ec66d04840453`. actual UID 65534 execution was NOT_EXECUTED.

Separate DEV acceptance selected Framework
`78461314f5b1df294de02e1cb7c8a3fa00910bbb`. These receipts
retain that pair's scope and do not qualify a future N30 revision. Actual UID 1001
execution remains **NOT_EXECUTED**; an owner-policy model is not that runtime proof.

The historical Lighttpd path-flow classification remains an individually reviewed disposition with its own guard and parser context. It establishes neither a blanket dismissal nor a Quality-Gate result for another head. Recorded status readbacks are retained externally.

The Parent-owned 2% duplication bound remains an acceptance criterion. The separate cleanup removes six unreachable validation lines under existing `Path.parts`, absolute-path and no-`..` preconditions. FD, nofollow, hash, size, tool, exit-77 and gate controls remain intact. Actual duplication results belong in external analysis artifacts.

### N29 follow-up and publication status (2026-11-01)

This is the recorded preparation checkpoint before publication of the N29
follow-up. Publication, pin, scanner and pair statuses in this section refer to
that checkpoint. read them again for the selected
revision.

This section supersedes earlier current-status statements. The N28 quantities,
old pair receipts and scanner inventories below remain historical snapshots;
they do not describe the final N29 catalog or qualify its unpublished sources.
Framework PR #142 and Connector PR #434 remain Draft. Publication of the new
Framework follow-up, its exact Parent pin and their fresh head-bound checks are
pending. No merge eligibility is claimed.

The final schema-5 catalog contains **100 standard cases / 80 executions**,
**2535 on-demand cases / 1129 executions**,
**522 Framework bindings / 235 Product paths**,
and **2635 total cases / 1209 executions**.
Its raw JSON occupies **1139659 bytes**; expanded UTF-8 source paths
occupy **1097778 bytes**. Both retain the unchanged
**2097152-byte (2 MiB)** bound. The final inventory SHA-256 is
`04233fe7c0f6d5f885f8a6666e6d08352efbb7c9430e54bf566f7671fe780184`. All 757 ordered source-pool entries are used. The extension contains 142 explicit
methods: 133 pure controls, with 157 process-bearing rows across 13 allowlisted
modules retained. The 22 new methods / 92 cases are pure additions; default
selection remains 100 cases.

#### Input and executable authority

The canonical inventory selected by the Framework remains independent of
`RUNNER_TEMP`, `TMP_ROOT` and `CONNECTOR_TEST_OUTPUT_ROOT`. An alternate inventory
is an admission-only fixture: it must be below the union of these independently
supplied application roots and outside the actual Product and Framework
checkouts. `TMPDIR` and freely selected CLI `--output-root` do not grant input
read authority. Standalone alternates without a declared application root now
fail closed. Synthetic isolated fixture roots retain their existing interface;
the mapped real-checkout fixture places its alternate in its already declared
output root. POSIX `//` paths are normalized to the held-descriptor walk's `/`
anchor before containment checks or output effects. Alternate input admission
walks owned trusted directories through held nofollow descriptors and reads an
owned bounded regular non-shared-writable leaf before strict JSON parsing.
Canonical source ownership may also be root-owned; an unprivileged reader is not
required to own that checkout. No file creation or test execution is added to
inventory admission. Same-UID deliberate namespace mutation and replacement of
the trusted application environment remain outside this boundary.

Lighttpd native-context preparation admits its exact output-root string before
runtime policy, directory creation or subprocess invocation. Supported names use
Unicode alphanumeric or combining characters and `/._-+@`; whitespace, control
characters, parser punctuation and a leading `//` reject early. Supported literal component names and Unicode sequences remain intact; existing
pathlib lexical path handling remains in place. The check covers paths subsequently interpreted by
configure, generated config.status and Make during dependency-file setup; one
subprocess argv element alone is not the downstream parser proof. Existing
source pins, ownership/freshness checks and return-code requirements remain.
No configure/build runtime was executed for these new path regressions.

`--shellcheck` selects one existing executable pathname, fully resolved before
passing it to actionlint. Existing paths containing spaces or command-shaped
literal text remain one literal executable. Unresolved command strings reject
before actionlint; the admitted file is checked again immediately before use.
This trusts the selected tool file and its parent policy; it does not provide
atomic descriptor-based tool execution or protect against deliberate same-UID
replacement.

The eight quality corrections preserve the old assertions and selection
semantics. Two NGINX fixture runners correct six moved-fixture
references: 3 configure references and 3 hashing references. Their 2 version
metadata fields now derive from the existing validated pin `nginx-1.31.6`,
replacing stale `1.31.4` metadata without a dependency upgrade or host campaign. All 32 old method ASTs remain exact. Actual content reads cover the 3 C fixtures and 3 configure files; the new trace binds 17 Framework source files and 0 Product files. These are source/path proofs, without a new native host run.

#### Evidence and remaining delivery work

The extension declares 22 new pure methods / 92 cases. The aggregate missing-CLI-opt-in control must require expected exit status 2 even with `ON_DEMAND_TESTS=1`. Separate selections and receipts must not be relabeled as one combined run.

Individually reviewed dispositions do not replace a complete current server readback. Uncertain findings remain open. Scanner rules, exclusions, warnings, tests, Quality Gates and merge protection remain intact. A new Framework head and later Parent pin require their own matching analysis and pair acceptance; earlier run values are retained externally.

All Connector tests and test infrastructure must move into the independent
Framework. Connector retains productive code/build/delivery and small pinned
integration calls. Separate worktrees preserve the original working checkouts.

## Affected components and security boundaries

Explicit `TEST_ROOT` and `CONNECTOR_ROOT` separate test mechanics from the
product under test. The Schema 4 contract, retained by Schema 5, fixes Framework source hashes while binding
product-source snapshots to the selected exact revision. Scoped product-source
imports replace a global Connector import path. Protected execution authenticates
the protected Parent Git object chain and pinned Framework source before code
selection. Required gate checks, host isolation and source authenticity must not
be bypassed. No customer payloads or credentials belong in versioned evidence.

Upstream [Framework PR #139](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/139)
and [Connector PR #432](https://github.com/Easton97-Jens/ModSecurity-conector/pull/432)
are already merged. The task incorporated Framework upstream base
`1d1e73fb069598e0f0f809d0bf16b5e59047ff88`, preserving task edits and backups
through three-way reconciliation. This upstream integration is separate from
delivery of the migration and MRTS-focused Framework packets.

## Acceptance criteria

The retained selection baseline is 100 standard cases / 80 executions and
1893 on-demand cases / 839 executions. New migration regressions remain on
demand; the standard cap stays 100. Test identities, assertions and distinct-case
counting must survive relocation. Product builds must not acquire a Framework
runtime dependency. Framework delivery must precede the dependent Connector pin;
the current user authorization permits merge only after clean Sonar analysis,
no new open findings and all required gates pass.

## Alternatives considered

Leaving connector-specific tests in Parent or adding a reverse Connector
submodule would preserve the unwanted split ownership. Global product import
paths allow candidate files to shadow trusted modules. Explicit source-checkout
interfaces, source-domain admission and external overlays avoid those choices.

## Implementation decision

Framework owns migrated `connector_suite/`, `connector_native_tests/`, shared
public adapter/source interfaces, result correlation and exact-pinned CI actions.
The map preserves legacy source identities while physical package namespaces are
unique. Product code is an explicit revision-bound input, not a Framework runtime
dependency or submodule.

Native/component results above do not establish host request traffic or
product promotion. Apache duplicate headers are adapted explicitly to observed
merged values while retaining HTTP 200, rule `1100504` and audit assertions.
NGINX internal pointer-fault tests require HTTP 500 / `phase1_error` /
`MSCONN_EVENT_CONNECTOR_ERROR` / `reason=connector_error`; malformed client input
retains HTTP 400. These correct stale test contracts without product weakening.

## Changed files and tests

`connector_suite/` contains migrated tests, adapters, fixtures, inventory,
provisioning, evidence/report tooling and path/case maps. `connector_native_tests/`
contains extracted native programs and their source manifest.
`modsecurity_test_framework/`, `tests/runners/`, `tests/normalizers/`, `ci/`,
`.github/actions/` and `.github/workflows/` integrate explicit roots, safe imports,
correlation and authenticated orchestration. New regressions remain on demand.

Documentation pairs: `docs/connector-test-suite`, `docs/connector-integration`,
`connector_suite/modsecurity_connector_ci/README`,
`connector_suite/modsecurity_connector_tests/README` and this record
(`.md` / `.de.md`). The final Git diff is the complete file list.

The requested work is accounted for as follows; pending verification and
delivery remain explicit rather than inferred from file relocation.

| Requested area | Implementation or disposition |
| --- | --- |
| Baseline and mapping | Source/case maps retain original identities, purposes, selectors and old callers alongside current Framework paths and public callers; availability remains distinct from selection and execution. |
| Complete test ownership | Test implementations, fixtures, orchestration, provisioning, collectors and reports moved to Framework; productive code/build/delivery remain in Connector with small pinned entrypoints and two authenticated broker shims. |
| Repository interface | Explicit roots, revision, profile and external output; public unique Python namespaces and scoped imports; one-way Connector → Framework dependency and unchanged protected trust boundaries. |
| Result defects | Request-local identity rejects foreign/ambiguous enrichment; Envoy retains executed traffic after assertion failure; mandatory writes and empty required result sets fail; retries do not add unique cases. |
| Runtime deviations | Apache merged duplicate headers require explicit native rule adaptation, retaining rule `1100504` and audit assertion; injected NGINX internal faults require HTTP 500 and connector-error semantics while malformed client input remains HTTP 400. Final committed-pair and complete lifecycle qualification remain separate. |
| Parallel topics | HTTP/2, HTTP/3, Coverage and full dependency assessment remain outside scope except required path/caller adaptation. MRTS package/import corrections belong to the separate Framework followup packet and shared integration check. |
| Shared mechanics and code size | Native extraction is relocation; repeated loader consolidation removes caller implementation with shared-helper overhead. No equal total code reduction or complete mechanical equivalence is inferred. |
| Verification and delivery | Next-pin pair acceptance, installed-gate proof and hosted final-head gates remain pending. Merge remains conditional on the current user authorization and all required gates. |
| Extension classification and privacy | A closed reviewed process-bearing set uses migration-integration; pure controls retain offline audit, with original baseline groups/guard ASTs preserved. Private external output and exclusion of customer payloads/credentials remain required. |

## Commands and results

The authenticated Parent bridge exposes the standalone `connector-context`
CLI through `ci/run-trusted-framework.py --tool connector-context`. It replaces
22 local context-action uses in 9 workflows while retaining authentication and
privilege guards. Four newly registered guarded pure methods cover 15 expanded
cases; source closure follows actual imports and public entrypoints. This adds
no default case and no global Product import path.

The current working bridge delegates raw Git object identity to fixed,
unprivileged `git hash-object --no-filters`. The selected Git build retains its own source identity. This does not establish every host's cryptographic build or
SHA-256 Git identity. Immutable byte checks retain SHA-256. A sealed, owned JSON
memfd carries the source filename and exact argv; the fixed interpreter command
contains only owned descriptors. Exact main/exit-status behavior, UID guards and
the cells API remain intact. Two separately registered process methods cover
six exact-argv round trips and eight named invalid-descriptor/envelope cases.
The Product component-basename identity guard and dead-branch specialization
preserve the authentication walk and digest checks. Updater CLI bootstraps use
one fixed eight-name compatibility export registry, and the workflow updater
uses one Framework-path constant.
ASCII JSON escaping preserves valid POSIX surrogate-escaped arguments;
the sixth argv case is separately registered. Collector metadata uses
exact binding pairs separately from payload arguments; one new pure method
declares five cases without adding a snapshot helper.

The native capture closure uses actual SDK `ALL_INCS` and mapped header inputs. The original 18 method ASTs, four precise Framework source owners and eight direct, two semantic and two public-entry dependencies remain. The sixth surrogate-escaped argv case is separately registered. The quality follow-up covers 66 source files: 23 S1192 literals in 13 files become constants; 24 unused parameter slots in 23 files change declarations only. Six API complexity refactors preserve guards and signatures. Seven Go helper extractions in five files preserve 210 original function ASTs after inlining and 112 test definitions. The 17 YAML guards and actionlint/zizmor contracts remain. The callee default is removed with dispatch/call interfaces intact. Execution results, equivalence logs and compiler outcomes are retained externally. Existing opt-ins `--on-demand` and `ON_DEMAND_TESTS=1` remain required; the revision environment must not impersonate a future committed pair.

The migration repairs preserve the trusted Run ID across the second `sudo`/`env -i` boundary, remove duplicate Envoy CRS `run_id` without weakening the parser and select the Framework owner for import-status reads and fingerprints. The source manifest declares 80 `former_xfail` and 10 `mapped_only` entries. Common helpers retain three test heredocs and 679 assertions; HAProxy standards helpers remain C17. Framework Make scans the moved shell/Python sources and manifest and exports the selected Framework revision. The C++ collector admits only the exact tracked, regular, revision-bound Framework evaluator. The required Lighttpd `on_demand` input has no redundant callee default; the Parent dispatch default stays false, with explicit same-name forwarding and intact type, permission, pin and trigger checks. Eight invalid interfaces remain negative fixtures. Capability collection resolves mapped paths in Framework and productive unmapped paths in Parent; a missing mapped target must not admit a Product decoy. These are source contracts, not host capability proofs.

The Parent `%` dispatcher starts a separate submake for each requested target. Make preserves quoted relative Framework Python forwarding and invokes installed workflow lint through `-m modsecurity_connector_ci.tools.lint_installed_workflows`. This wiring waives no source, pair or hosted gate.

Native acquisition uses at most three attempts for transient transport failures only. HTTPS/TLS and digests remain required; permanent failures are not retried and existing destinations are not overwritten. This adds no further retry to the runtime path.

Four Traefik source-owner repairs preserve all 62 test-method ASTs; the two
standalone modules retain their complete original ASTs apart from restored
imports.
These are scoped local/source proofs, not public host qualification. Fresh
default-suite, next-committed-pair and hosted new-head acceptance remain separate.

Relocating 1295 source paths is distinct from deduplication. The scoped loader
consolidation replaced 326 blocks and removed 1067 net loader lines, with 29
new shared-loader lines recorded separately. These are loader metrics, not a
claim about total repository code reduction.

At the N28 checkpoint, the registered schema-5 inventory contained **100 standard cases /
80 executions**, **2443 on-demand cases / 1107 executions**, **515 fixed Framework
test-source bindings** and **235 product-source snapshots**. The catalog declares
**1187 execution definitions / 2543 cases**; these are selection quantities,
not executed or passing counts. Its compact JSON is **1112077 bytes** and its expanded UTF-8 source paths occupy
**1086696 bytes**, both below the unchanged **2097152-byte (2 MiB)** bound. All prior binding
identities remain and all 750 ordered source-pool entries are used. The original
1993 case dictionaries and standard IDs remain unchanged. Admission still checks
the expanded UTF-8 source-path bound before materialization.

At the N28 checkpoint, the extension contained **120 explicit on-demand methods**, including 37 new
methods / 79 cases in N28: 5 argument-admission methods / 15 cases, 2 native
fixture methods / 6 cases, 12 Go-capture methods / 31 cases and 18 archive-snapshot
methods / 27 cases. Every new method has its own registered selection and
explicit variants. the 2 native methods use the
explicit process boundary. There are 111 pure extension controls and 157
process-bearing rows across 13 explicitly allowlisted modules. Standard selection
remains capped at 100.
The aggregate missing-CLI-opt-in control requires exit status 2 even with `ON_DEMAND_TESTS=1`. Paired commit/push
and hosted exact-head CI/Sonar verification remain pending.

The five new source bindings come from observed canonical read closures. Two
existing NGINX rows also gain the actual eager P3-runner import in their closure;
this changes source accounting without adding or concealing independent cases.
No archive is selected automatically and no standard case is added.
The new native fixture module uses the existing full Framework-prefix source
binding form. The historical source map remains byte-identical to `cb129a45`;
no fictional prior Product path is introduced. One new unpublished case ID was
deterministically shortened to the unchanged 128-character bound; original and
standard IDs remain intact.

These local results do not establish hosted current-head gates.

Standard selection, host prerequisites and source revisions remain separate contracts. Execution ledgers are retained externally; partial selections across revisions do not establish one complete standard run.

Result integrity, source isolation and source-domain admission use Python `-P`, `PYTHONSAFEPATH=1` and Framework-only `PYTHONPATH`. Native specialist tests and their failures remain separate from hosted H1 and final-head qualification; actual results stay outside the repository.

The source-preservation audit examined 5886 baseline Python test method
definitions, including the four upstream MRTS methods, and found no missing
methods or reduced `self.assert*` counts at that audit point. This syntactic audit does not prove semantic equivalence.
The initial native extraction preserved 69 functions / 2011 lines byte-for-byte according
to its source manifest. Loader consolidation replaced 326 repeated blocks and
removed 1067 caller lines; shared helper overhead remains, so this is not a
claim of an equal total code reduction.

It is not a full security scan,
privileged host run or installed-gate qualification.

The unchanged original Parent creator/checker API, loaded from the original
checkout with explicit task-root output/check scope, created and validated the
Parent archive because the in-migration creator's old checker path was absent.
No original checkout file was changed. This scoped check does not replace the
full repository bilingual/link Make targets or factual review.

The frozen inventory
counts above describe selection and source admission, not execution claims.

The final reader-link repair repointed 40 links in 32 Connector Markdown
files through the exact migration source map, without changing historical prose. Two exact historical JSON byte identities
and two exact negative-fixture lines have a closed provenance-bound policy;
changed bytes, stale guards and additional active paths remain errors.
Historical evidence and negative-input bytes were preserved.

The hash contract is preserved: the reviewed manifest expects
`89ff282b7287ab30a4194bc06c04835f104b8037442e89b35a68fd1253dcfcfc`, while both
the original Connector `ec18f9e92286379a2410e917f76e6a5502675804` bytes and the
byte-identical migrated input hash to
`a220539856ea8164302f7b427fe72c829f035541387aebce620aebae0fa1310e`.
No registry hash or historical object was weakened or rewritten. A separate
broader specialist control rejects loading an external captured controller from
an unselected source; that fail-closed rejection remains a non-PASS positive
control.

Checksum-verified Ruff `0.16.10` was fetched as an approved isolated native CI
tool. Formatting seven files preserved
their ASTs;

## Security impact

Explicit `TEST_ROOT` and `CONNECTOR_ROOT` separate test mechanics from the
product under test. The Schema 4 contract, retained by Schema 5, fixes Framework source hashes while binding
product-source snapshots to the selected exact revision. Scoped product-source
imports replace a global Connector import path. Protected execution authenticates
the protected Parent Git object chain and pinned Framework source before code
selection. Required gate checks, host isolation and source authenticity must not
be bypassed. No customer payloads or credentials belong in versioned evidence.

## Documentation and runtime evidence
The allow control used the client-only
`request_bound` observation; it does not prove a host capability.
These observations do
not qualify a complete H1 lifecycle or an installed protected-host gate.

Live case evidence binds run, case, request and source revision; host evidence
additionally requires an unambiguous host transaction. A request-local receipt
bounds log capture; a foreign or ambiguous transaction cannot enrich the case.
A completed request with a valid closed receipt may produce a typed client-only
`request_bound` observation with `transaction_id: null` and
`promotion_allowed: false`. This records the client response without inventing
a host transaction or promoting host capability. Observed client status stays
separate from intervention status. Write failures, missing mandatory rows and
empty required result sets fail the run. Executed Envoy traffic survives
assertion failure, including probes before the first catalog case, without
inventing case PASS.

Native/component results above do not establish host request traffic or
product promotion. Apache duplicate headers are adapted explicitly to observed
merged values while retaining HTTP 200, rule `1100504` and audit assertions.
NGINX internal pointer-fault tests require HTTP 500 / `phase1_error` /
`MSCONN_EVENT_CONNECTOR_ERROR` / `reason=connector_error`; malformed client input
retains HTTP 400. These correct stale test contracts without product weakening.

## Checks not run
HTTP/2, HTTP/3, Coverage feature work and a complete
dependency audit are outside scope apart from necessary path changes.
The public adapter is a source-checkout interface; installable package contents
are a separate contract. MRTS remains read-only. No migration merge is claimed.

## Limitations and residual risk
HTTP/2, HTTP/3, Coverage feature work and a complete
dependency audit are outside scope apart from necessary path changes.
The public adapter is a source-checkout interface; installable package contents
are a separate contract. MRTS remains read-only. No migration merge is claimed.

The migration-map generator now emits schema 3 with a per-Test-ID
`prerequisites` reference to an execution catalog. The TSV retains its original
seven columns and appends machine prerequisites plus readable tool, SDK, host,
profile, privilege, dependency, checkout and external-output columns. SDK/tool/host/privilege declarations retain
source locations and conditional or unresolved status; availability is not
inferred. Case-profile metadata is distinct from the runtime `--profile` input.

The same artifact maps five stable requirement IDs to current file ownership:
`migration.test-ownership`, `migration.shared-test-mechanics`,
`migration.mrts-separate-packet`, `migration.connector-thin-integration` and
`migration.clean-pair-integration`. The MRTS package packet belongs to a separate
Framework followup worktree/PR; `tools/MRTS` remains pinned and read-only. Its
nested-definition and validation-source guards, regression preservation and
Framework integration are traced separately from the tool repository. The
latest four-method context-closure registration is a separate source receipt.

The clean-pair CLI verifies a committed Connector revision against its recorded
Framework gitlink by default. Both source repositories must contain the selected
Git objects. It creates clean local checkouts from those objects, verifies required
entrypoints and interfaces, invokes the actual Parent Make target
`test-framework-integration-probe`, and validates the exact admitted Common
header test result. The probe requires installed Git, Make, a compatible Python
and `cc`, plus existing private external output storage. Uncommitted source edits
are not copied into the pair.

```sh
PYTHONSAFEPATH=1 PYTHONPATH="$FRAMEWORK_ROOT:$FRAMEWORK_ROOT/connector_suite" \
"$FRAMEWORK_PYTHON" -P -m modsecurity_test_framework.connector_integration \
  --connector-source "$CONNECTOR_ROOT" --framework-source "$FRAMEWORK_ROOT" \
  --connector-revision "$CONNECTOR_REVISION" --output-root "$EXTERNAL_OUTPUT" \
  --python "$FRAMEWORK_PYTHON" --profile h1
```

A separately selected development revision uses the following explicit option.
Its receipt records `mode: development` and `standard_combination: false`; it is
separate from verification of the recorded-pin standard combination.

```sh
PYTHONSAFEPATH=1 PYTHONPATH="$FRAMEWORK_ROOT:$FRAMEWORK_ROOT/connector_suite" \
"$FRAMEWORK_PYTHON" -P -m modsecurity_test_framework.connector_integration \
  --connector-source "$CONNECTOR_ROOT" --framework-source "$FRAMEWORK_ROOT" \
  --connector-revision "$CONNECTOR_REVISION" --output-root "$EXTERNAL_OUTPUT" \
  --python "$FRAMEWORK_PYTHON" --profile h1 \
  --development-framework-revision "$(git -C "$FRAMEWORK_ROOT" rev-parse HEAD)"
```

A successful probe establishes repository-interface behavior for the actual Common case.
Hosted H1 and installed-gate qualifications require their own evidence.

Current integration also incorporates Connector master `ee134` from
[Connector PR #433](https://github.com/Easton97-Jens/ModSecurity-conector/pull/433)
through the ordinary merge `8c7e8c44`. All 1993 latest-master baseline case
objects exactly match their Framework counterparts. Initial immutable baseline
identities remain separate from this later integration.

This changes Framework packaging and guards, with `tools/MRTS`
pinned and read-only. These are separate suites;
their counts are not added to unique inventory case totals.

Runtime-root, run-ID and namespace contracts and all method IDs and assertion counts remain intact. Make recipe variants cover default, `MS` fallback, explicit `RULES` precedence and conflicting companion `RULES`/`MS`. Structural change-record validation does not establish runtime or CI qualification.

The SDK correction uses `BUILD_ROOT` with explicit include/library paths. Build/configuration validation and runtime lifecycle remain separate. The source profile contains 76 C17, four C++17 and one original smoke C99 translation units; compiler commands retain `-Wall -Wextra -Werror` without `-Wno`. Generated HAProxy/Lighttpd includes use maintained original units and exact Product extractions. All 28 existing builder test-method ASTs and native function bodies remain; five former comment markers become real includes. Actual capture and compilation outcomes belong in external artifacts.

The historical combined Sonar analysis contract selects compatible published Product input `cfd5e49cada3fc793ef50993147e3796a0907443`; pre-migration `ee134` contains duplicate test helpers. Selection uses neither a Product submodule nor a reverse Framework pin. Six namespace-repair modules preserve 71 existing methods and 234 assertion ASTs. These source roles are not current analysis authorization. Hosted gates and pair acceptance remain bound to the corresponding actual revision.

Gitleaks baseline observations and reviewed false-positive classification are
distinct. The current configuration has two `generic-api-key` allowlists, each
requiring both its exact public SHA and its reviewed path to match (AND scope).
Actual scan and control receipts remain external. Earlier unsuppressed baseline scans do not
mean the current configuration has no allowlists. Actual remote CI verification
of this configuration remains pending; no credentials or customer payloads are
permitted in versioned evidence.

The separately selected pure backend-isolation regression is
`offline.migration.prepared-backend-imports-are-isolated-and-reject-tampering`
(`DiagnosticTests.test_prepared_backend_imports_are_isolated_and_reject_tampering`). The original declared-case method AST was restored exactly; the new logic
has its own five on-demand case IDs and does not extend an old selected loop.

The NGINX Product observability repair in commit `1c1` records only a known
400..599 request-error status, otherwise zero, before the existing timeout 504
override. It preserves unobservable transport, visible status zero and empty
actual action. Canonical internal pointer faults require
`connector_error`, `MSCONN_EVENT_CONNECTOR_ERROR`, typed `request_headers` and
HTTP500; malformed client framing remains HTTP400/protocol error. The
additional existing-helper artifact-reader repair now permits strict reopening
of both fresh fault bundles, followed by projection and contract derivation.
The selected development-chain proof below does not establish a full lifecycle
or a final committed-pair gate PASS.

The user's current merge authorization is conditional on clean Sonar analysis,
no new open findings and every required gate passing. A current-head cloud gate
or migration merge result is not claimed here.

The two new pure selectors
therefore declare five and seven subcases separately. Removing only the redundant
`Migration regression: ` prefix from 360 new-case purposes preserves the 2 MiB
inventory bound; all 1993 original baseline case dictionaries remain unchanged.

The NGINX development contract separates baseline HTTP 200 from internal pointer faults with HTTP 500, `connector_error` and typed `request_headers`. Strict reopening, source binding, projection and contract derivation remain required. Layer proof must not fabricate canonical result promotion and establishes neither the full native case catalog nor final committed-pair acceptance.

The MRTS followup [Framework PR #141](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/141)
was merged under the conditional user authorization: exact head `197df49` was
squashed as `f5a0940c56edbb94d55d309636ce3d6f501e31a2`. All 16 Actions checks were
terminal (13 success, 3 intentional advisory skips); The merged master has 9 terminal checks: 8 success and one
existing event-dependent skip.
The published Framework normal master merge
`5a827f3db670588febebd29fa6115142da198c6f` retained the reviewed tree `8037cff4`.
This establishes neither the migration PR's current-head gate nor acceptance
after subsequent pin changes.

Formatting existing CI test files preserves their ASTs. Private candidate outputs use an exact private external root and child `CONNECTOR_TEST_OUTPUT_ROOT`; existing assertions and evidence retention remain intact. Pyright retains its hosted type gate. Actual local and hosted check results are retained externally.

## Final diff and review status
Migration delivery uses separate task worktrees and published Framework PR #142 /
Connector PR #434. the
next pins, repeated committed-pair acceptance, hosted current-head checks remain open;
private candidate cleanup now has the separate passing observations above.
Pyright requires its hosted gate. A migration merge result is not claimed.

**Historical N28 source changes and evidence limits**

N28 extracts bounded helpers for migration-map generation, inventory admission,
maintenance, native capture, observations and result projection while preserving
old selectors and assertions. Argument admission prevents Make-active interpreter
paths and archive response-file/option operands from reaching their downstream
parsers. Existing custom Unicode interpreter paths remain supported.

The private native event fixture holds admitted directory descriptors and cleans
relative to its opened root. The repaired
root-owned parent/leaf branch uses a held working-directory descriptor before
dropping identity and fixed relative event paths. The full UID 65534 branch was
**NOT_EXECUTED** locally because the required UID mapping/capabilities were absent;
static review and current-identity path controls do not substitute for that branch.
The process-module allowlist grows explicitly from 12 to 13.

Go capture admits private source/output roots before invoking the compiler,
rejects response files and ambiguous/overriding output arguments, and retains
bytes through owned descriptors. Descriptor ownership also survives stream-wrapper
construction failures. Failure handling does not unlink a replacement namespace
entry; private incomplete artifacts may remain and require explicit inspection.
Consumers must require successful producer status as well as artifact integrity.
The 12 new methods / 31 cases cover this bounded behavior. The separate `_7KV`
question about authority to select the tool remains OPEN; this data-path repair
does not authorize arbitrary compiler selection.

Both NGINX fixture callers now open the source through a trusted nofollow
ancestor-FD walk, copy at most **67108864 bytes (64 MiB)** into a private
`BytesIO`, hash the copied bytes and extract that same object. A source pathname
replacement after hashing cannot change the extracted bytes. The actual pinned
`nginx-1.31.6` archive is **1373124 bytes**. The compressed-input cap is new; it
bounds archive content, not total RAM or extracted/uncompressed size. Python
buffer/copy overhead is additional. No new `O_TMPFILE` or filesystem support is
required. Existing member-count, traversal, link and device checks remain.
Archive admission failure can retain the deterministic task root, so a same-root
retry fails closed; no unsafe automatic cleanup is added. The 18 new methods /
27 cases never execute an untrusted fixture `configure` script.

Six preexisting collector tests also required migration reconciliation. Four
synthetic source rows omitted the transaction ID already present in their event;
the unchanged collector correctly rejected borrowing those events. The fixtures
now supply their matching IDs. The other two tests assert the Framework-owned
artifact-stager path and read selected `connector_suite/connector.mk` for the
existing protocol-client assertions. All 44 methods, 190 assertions and 3 subtest
call sites remain. Copied fixture snapshots changed six RED outcomes to six
GREEN outcomes. the method is not claimed pure. No provenance,
runtime or audit/scrubbing guard was weakened.

Result-runner prerequisites, fixture repairs and selected source closures remain separate. An independent hash update outside selected closures cannot replace a test execution or convert earlier skips to PASS. Exact input/revision bindings and actual results are retained externally.

FIPS/build-ID fixtures retain their 32-byte input contract and explicit values `development_only=true` and `import_eligible=false`. This establishes no FIPS certification, host acceptance or hosted Sonar qualification. The historical input remains immutable Product input `cfd5e49cada3fc793ef50993147e3796a0907443`; comparison with another tree must not relabel an original compilation. Observed hash parity and test outcomes are retained externally.

All 25
and 112 original function ASTs in the respective modules remain exact; no report
was generated. No active row is affected; the one indirectly bound test hash
has been refreshed. The 37 public source closures are unchanged by these
unrelated corrections. Staging/Gitleaks,
paired commit/push and hosted exact-head CI/Sonar remain pending. These local results do not establish hosted exact-head
gates or merge eligibility.

Complete issue inventories, individual disposition readbacks and Quality-Gate results belong in external analysis artifacts. Uncertain findings remain open. Conditional integration requires matching current Sonar analysis, no new open findings and every required CI/review condition. Rules and gates remain unchanged; current merge eligibility is not claimed here.
