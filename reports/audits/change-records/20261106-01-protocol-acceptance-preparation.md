# Protocol acceptance preparation change record

**Language:** English | [Deutsch](20261106-01-protocol-acceptance-preparation.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | 20261106-01-protocol-acceptance-preparation |
| UTC date | 2026-11-06 |
| Framework follow-up base revision | `b5d8d9442d7751c04ee84f478f594fc84a236e3b` |
| Issue or pull request | [Framework PR #169](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/169); final delivery identities and CI receipts remain external |

## Motivation and problem statement
Prepare real modern-protocol qualification without changing the 100 standard
cases or existing assertions. Request-local H2 resets require the matching
NGINX dependency wiring and a client that independently checks actual reset
delivery. The follow-up includes the corresponding dependency correction,
client/evidence controls and separate Apache, local HTX, SPOP/HTX-companion
and Envoy H2 preparation paths. Comprehensive acceptance remains **NOT_RUN**;
global preparation readiness is not declared.

## Affected components and security boundaries

Framework owns opt-in registries, runners, clients, rules, readers, provisioning
helpers, tests, compile inventory and paired documentation. External Parent
dependencies own connector product changes, profile metadata and gitlink
delivery. MRTS remains read-only. Native test observers add lifecycle metadata
to private verified source copies; they do not replace cleanup or decisions.
Artifacts and evidence remain bounded, source-bound and external to the checkout.

## Acceptance criteria

Preserve all 25 NGINX IDs and the standard 100-case selection; register 32
additional IDs as eight scenarios for each of four distinct H2 profiles. Require
actual TLS/ALPN or explicit h2c, independent native/wire identity, real P2 POST
bodies, phase/rule correlation, first bytes before EOS, isolated termination,
healthy peer/follow-up and target cleanup before peer release or physical
connection close. Reject missing, contradictory, stale or corrupted evidence
and writer failures. Final committed-pair reruns and current-head CI remain
separate completion requirements.

## Alternatives considered

Timeout increases, weakened reset expectations, unsupported relabeling and
mock-only qualification would hide required behavior. Extending the default
inventory would change its contract. Separate opt-in adapters preserve existing
selection and expose each native profile's observable lifecycle.

## Implementation decision

The NGINX source path queues RST output while another stream remains active.
The versioned patch posts the connection write event on that return path. The
native preparer applies it with zero fuzz after archive verification and binds
patch bytes into provenance/cache identity for H2 and H3 builds. Actual TLS/ALPN
raw-frame observations and timing measurements remain external.

The NGINX libcurl client retains checked TLS 1.3 minimum, peer/host verification
and CA setup. Loopback h2c is explicit. Callback ABI and numeric JSON fields
remain typed. New non-NGINX adapters use a verified TLS 1.3 raw H2 frame client
with HPACK status decoding and an actual bounded P2 POST. Native cleanup,
Common engine decisions, actual host actions and wire outcomes remain distinct.
Native manifests admit the closed product input map, exact observer transform,
verified archive bytes, library and binary. Reuse requires fresh byte admission.

External Parent product fixes include Envoy's native Strict late response path
and profile policy. SPOP request phases and the HTX response companion keep
separate ownership witnesses; an early SPOP deny must not invent an HTX claim.
Empty SPOP test requests use explicit `Content-Length: 0`, documenting the
current NOTIFY ABI boundary rather than proving every H2 body framing.

## Changed files and tests

The failure-upload source has a separate exact Framework-owned current amendment
anchored to its immutable migration hash. The historical 24-source lock and all
action pins remain unchanged. Only the reviewed replacement bytes are admitted;
rollback without diagnostics, broader upload paths, wrong baseline anchors and
changed security conditions remain rejected.

Each is reviewed by
occurrence and source boundary. Adapter validation/traffic/cleanup functions are
split without removing predicates; repeated evidence filenames are constants.
Runtime-root admission explicitly rejects lexical traversal and uses the native
no-follow descriptor/ownership checks. The Apache observer receives an inherited
owned append-only descriptor rather than an environment pathname. These are
source changes, not scanner exclusions or server FALSE_POSITIVE decisions.
Final hosted analysis and the required Quality Gate remain independent evidence.

The canonical Apache CRS launcher now runs a fresh native execution-context
preflight before starting the host.  the three canonical
CRS result files, real 403/rule942270 audit and cleanup requirements are retained.

- NGINX lifecycle runner, protocol acceptance contract/client/rules and negative
  controls under `connector_suite/` and `tests/`.
- `ci/provisioning/patches/nginx/h2-close-stream-flush.patch`, native NGINX build
  helper and source/cache admission in runtime provisioning.
- `tests/runners/native_h2_probe.py` and `non_nginx_h2_acceptance.py`; separate
  Apache, HAProxy HTX, HAProxy SPOP/HTX and Envoy harnesses and focused tests.
- Apache and HAProxy native observer build helpers and verified source admission.
- CFamily compile recipes/inventory and native generated archive projections;
  the standard case selection and offline exception contract remain preserved.
- The paired [protocol guide](../../../docs/protocol-acceptance-preparation.md)
  and this record. Parent product/docs changes are external dependencies.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

## Security impact

The NGINX dependency fix restores timely request-local reset delivery without
weakening isolation or changing required errors. Native provenance rejects stale
or foreign source/artifacts. Client TLS setup fails closed; TLS-1.2-only controls
exercise actual rejection. No authentication, compiler warning, assertion,
capability or analysis gate is relaxed. No Sonar suppression or server issue
disposition is applied. Evidence excludes credentials, private keys and raw
response handles; SPOP/HTX correlation uses hashed handles.

## Documentation and runtime evidence
The EN/DE guide and record describe the separate 25/32 registries, commands,
observable boundaries and retained candidate evidence. The follow-up's independent causal
experiment and unchanged targeted reruns close that specific dependency defect.
Historical and candidate evidence are not relabeled as final committed-head
qualification. Absolute local paths and full source/artifact identities remain
in external receipts.

Scanner occurrences retain individually reviewed technical assessments in external analysis artifacts. Canonical ABI and TLS contracts remain separate from server disposition or a current Quality Gate; this documentation applies no `FALSE_POSITIVE` status.

## Checks not run

Comprehensive acceptance: **NOT_RUN**, explicitly deferred. Local Sonar scan,
installation, service startup and login: not performed. Final committed-pair
25+8 NGINX repetition, complete final non-NGINX qualification, Apache native
host/CRS evidence and authoritative current-head GitHub/Sonar/CodeQL outcomes
remain pending. No merge is authorized or performed by this preparation work.

## Limitations and residual risk

Candidate passes apply only to admitted source bytes/artifacts and selected
profiles. Apache completion remains open. The SPOP MRC1 boundary does not carry
the response rule ID or a distinct Strict outcome; an independent owner-side
observer joins that decision to handle/lease, native host action and wire.
All ten logical profiles retain separate capability claims; stock/patched
lighttpd keep their existing H1 contract. No global readiness or capability
promotion follows from build, registry, unit or candidate host evidence.

## Final diff and review status

The existing Framework [PR #169](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/169)
and external Parent [PR #445](https://github.com/Easton97-Jens/ModSecurity-conector/pull/445)
remain separate delivery boundaries. The explicitly authorized original pushes
and draft PRs do not imply a merge. This record replaces the stale incremental
appendices with the follow-up scope. Final source freeze, generator checks,
review, committed-pair qualification and exact-head CI receipts remain required;
their outcomes must be recorded before declaring preparation complete.
