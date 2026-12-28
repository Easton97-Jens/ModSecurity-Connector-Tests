# NGINX mapper status fixture dependency repair

**Language:** English | [Deutsch](20261102-01-nginx-mapper-status-fixture.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | 20261102-01-nginx-mapper-status-fixture |
| UTC date | 2026-11-02 |
| Framework base revision | `bc08ee7ca413012da189902b8b9c61c98151e76b` |
| Issue or pull request | Framework PR #153; external Connector PR #348; see the separately authorized integration checkpoint below |

## Motivation and problem statement
The real request mapper now calls `ngx_http_modsecurity_http3_authority`.
The standalone fixture extracted the mapper but omitted this header-defined
dependency. Reproduction uses the current Framework
base above and external Connector input `97dfcaddb698d5b95c3f78531eb81803699ffbe1`.

## Affected components and security boundaries

Only Framework test construction and native generated descriptions change.
No Connector product code, runtime decision, dependency version or MRTS file
changes. Preserve genuine allocation/internal-error failures and strict warnings;
a compiler setup failure must not masquerade as executed passing tests.

## Acceptance criteria

The existing five methods compile with `-std=c17 -Wall -Wextra -Werror`,
execute without skips, and retain all assertions. Actual valid mapping remains
accepted, both pointer faults and eight pool failures remain HTTP500, header
overflow remains HTTP400, and the zero-limit behavior remains accepted.
Preserve default selection and independently review actual-helper extraction.

## Alternatives considered

Do not stub authority, duplicate its implementation, remove `-Werror`, change
product code, remove negative cases or select away the failing fixture.
Extract the actual header bodies through the existing source extractor.

## Implementation decision

Extract the real `ngx_http_modsecurity_next_header` before its real authority
caller, preserving the `static ngx_inline ngx_table_elt_t *` and
`static ngx_inline ngx_str_t` signatures omitted by the line-based extractor.
Supply host fields, null-string/inline/version macros and the host
case-insensitive comparison primitive. The unchanged HTTP/1.1 fixture request
initializes the added host fields to NULL. HTTP/3 defaults enabled for compilation;
explicit `CC='cc -DNGX_HTTP_V3=0'` verifies the existing disabled branch too.
This is conditional fixture compilation, not a new protocol qualification test.

## Changed files and tests

Change only `connector_suite/modsecurity_connector_tests/test_nginx_request_mapper_status.py`,
the native selection archive, migration baseline and test map, plus this paired
record. No new methods/selectors/cases. All five method ASTs and `probe` are
byte-for-byte AST-equivalent to the base. Fourteen probes and ten named subtests
remain: 1 valid, 2 pointer faults, 8 allocation failures, 2 header boundaries,
1 zero-limit probe. Existing inventory bytes are unchanged: 100/80 default
cases/executions, 2586/1140 on-demand, 528 fixed Framework source bindings,
235 revision-bound Product paths and 1993 preserved baseline IDs.
The native migration generator also refreshes existing external Envoy Makefile
caller line locations for the explicitly selected Connector revision; no selector
or product source is changed.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

Existing command examples without recorded outcomes:

```text
ON_DEMAND_TESTS=1
TEST_ROOT=$FRAMEWORK_ROOT
FRAMEWORK_ROOT=<explicit selected Framework checkout>
FRAMEWORK_REVISION=bc08ee7ca413012da189902b8b9c61c98151e76b
CONNECTOR_ROOT=<explicit selected Connector checkout>
CONNECTOR_REVISION=97dfcaddb698d5b95c3f78531eb81803699ffbe1
CONNECTOR_TEST_PROFILE=protocol-integrity
CONNECTOR_TEST_OUTPUT_ROOT=$EXTERNAL_RUN
RUNNER_TEMP=$EXTERNAL_RUN/after
TMPDIR=$EXTERNAL_TMP
PYTHONPATH=$FRAMEWORK_ROOT:$FRAMEWORK_ROOT/connector_suite
PYTHONDONTWRITEBYTECODE=1
PYTHONNOUSERSITE=1
```

- `modsecurity_connector_tests.test_nginx_request_mapper_status.NginxRequestMapperStatusTests.`

## Security impact

Test-integrity repair, not remediation of a validated product vulnerability.
No success stub, warning suppression, selection exemption, collector exception,
gate weakening or manual digest editing. Existing error controls remain.

## Documentation and runtime evidence

This English/German Change Record is the only maintained prose change.
These results establish standalone C compilation and existing focused contracts,
not hosted NGINX/TLS/H2/H3 behavior. No live host campaign or MRTS execution.

## Checks not run

Full default/historical suites and H2/H3 qualification are outside this bounded
task. Fresh documentation/secrets checks, final committed-pair validation and
new-head hosted CI/CodeQL/Sonar remain delivery steps at this preparation point;
old-head greens are not evidence for the new commits.

## Limitations and residual risk

The Framework fix still needs its own published exact commit and independent
hosted checks. Connector #348 may provisionally pin that published PR SHA under
its dependent-PR contract; Framework must be integrated before eventual Connector
merge. No merge is authorized here. External Connector and MRTS ownership remain
separate; local uninitialized MRTS must not be reported as verified provenance.

## Final diff and review status

Fixture review must preserve real function bodies, signatures and order without
changing assertions or probes. Scoped staged/generated/documentation/secrets
review and delivery evidence are separate requirements with external records.
No credentials, inherited environment, request bodies or unrestricted logs are included.

### Final local preparation checks

Portable examples follow the unchanged checker. Exact expanded local paths remain
only in approved external receipts. EN/DE parity, hosted checks and the final
Parent pin require separate review and delivery evidence; no rerun is implied.

### Separately authorized integration checkpoint

The preceding preparation results and no-merge restriction belong to the
original repair task. The current user separately authorizes regular integration
of Framework #153, then repinning and integrating Connector #348, only after
fresh exact-head checks. Squash is the only enabled repository merge method.
No direct master push, force push, administrative bypass, weakened check, MRTS
modification or separate Connector #436 integration is authorized.

Framework master advanced to `2a723ef05c85f8eaa85299826a9ec8f41c373736`
(#152). Its independent Traefik/Lighttpd CodeQL corrections and Lighttpd source
binding are preserved through a normal additive base merge. The only content
conflict was the generated migration baseline; the archive was regenerated too.
Native archive/map generators completed: 100/80 standard cases/executions,
2586/1140 on-demand and 1993 preserved IDs. No manual digest or selector change.
The fixture and all five method/probe bodies remain unchanged from the fix.

Integration run ID: `nginx-mapper-integration-20261102`. Use the Framework-owned
interpreter and explicit external context above, selecting external Connector
source `b93f2fb2113824e200b41a87ad90918e1eb98e8f` and freshly resolved revisions.
Fresh committed-head methods in both V3 configurations, adjacent contracts,
generators/archive/bindings, documentation/secrets, CI/CodeQL/Sonar including
issues/hotspots, repository rules and post-merge tree/master checks remain
mandatory. Observed receipts and exact final/merge SHAs are retained externally
and in PR metadata. No old PASS is transferred to a new revision or live protocol
qualification. MRTS is unchanged; no branch/worktree/evidence deletion requested.

The checkpoint heading follows the existing subheading convention without changing
the checker. Exact committed heads, adjacent contracts, generators, documentation,
secrets and post-merge gates require separate external delivery receipts.