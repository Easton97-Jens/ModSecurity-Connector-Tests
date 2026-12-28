> Generated file - do not edit manually.
>
> Generated at: `2026-12-27T22:33:13Z`
> Source scope: `case-definitions`
> Data source policy: `source-definitions-only`
> Generator: `framework:ci/reporting/generate-case-matrix.py`
> Make target: `generate-test-matrix`
> Owner: `source`
> Severity: `informational`
> Connector SHA: `2b6a6ca335d120ef0fe2184e2515ea52e7f66db1`
> Framework SHA: `b47be2547801ee20c8ba59546936dcd22611cc28`
> Input status: `complete`

> Source definitions and declared metadata; no recorded runtime measurements.

# Generated Coverage Summary

**Language:** English | [Deutsch](coverage-summary.generated.de.md)

- Total cases: 171
- RESPONSE_BODY cases: 37
- Source declarations with runtime_verified=true: 0
- Source declarations without runtime_verified=true: 171

## By scope
- common: 152
- apache: 2
- nginx: 17
- unknown: 0

## By source
- ModSecurity-apache PR: 4
- owasp-modsecurity/ModSecurity-apache#78: 3
- unknown: 164

## By status
- active: 8
- connector-gap: 15
- future: 1
- imported: 136
- pending: 11

## By variable/collection
- `RESPONSE_BODY`: 28
- `ARGS:q`: 18
- `REQUEST_BODY`: 10
- `REQUEST_URI`: 7
- `ARGS_NAMES`: 6
- `ARGS:test`: 6
- `REQUEST_HEADERS_NAMES`: 5
- `ARGS:a`: 4
- `REQUEST_COOKIES_NAMES`: 4
- `ARGS:param1`: 4
- `MULTIPART_FILENAME`: 4
- `ARGS`: 4
- `RESPONSE_HEADERS:Set-Cookie`: 4
- `ARGS:probe`: 4
- `ARGS:payload`: 3
- `ARGS:chain_a`: 3
- `ARGS:chain_b`: 3
- `XML`: 2
- `FILES_NAMES`: 2
- `REQUEST_HEADERS:Content-Type`: 2
- `XML:/*`: 2
- `TX:SCORE`: 2
- `REQUEST_COOKIES:USER_TOKEN`: 2
- `RESPONSE_HEADERS:Location`: 2
- `ARGS:audit`: 1
- `REQUEST_HEADERS:X-PR70-Phase`: 1
- `ARGS_POST:arg1`: 1
- `RESPONSE_HEADERS:Last-Modified`: 1
- `ARGS:foo`: 1
- `FILES`: 1
- `ARGS:name`: 1
- `FILES_COMBINED_SIZE`: 1
- `FILES:filedata1`: 1
- `REQBODY_ERROR`: 1
- `REQUEST_HEADERS:X-Missing`: 1
- `REQUEST_HEADERS:X-Phase`: 1
- `ARGS_COMBINED_SIZE`: 1
- `ARGS_GET`: 1
- `ARGS_POST_NAMES`: 1
- `ARGS_POST:test`: 1
- `REQUEST_HEADERS:User-Agent`: 1
- `REQUEST_HEADERS:X-Entity-Probe`: 1
- `RESPONSE_HEADERS:Content-Type`: 1
- `RESPONSE_HEADERS:X-Missing`: 1
- `RESPONSE_HEADERS:content-type`: 1
- `RESPONSE_HEADERS:Server`: 1

## By phase
- phase 1: 38
- phase 2: 77
- phase 3: 12
- phase 4: 28

## Verification note
- Generated summaries are reporting only and do not replace full runtime evidence from `make smoke-all`.
- RESPONSE_BODY remains non-verified/non-promoted until stable full-smoke runtime evidence exists.
- RESPONSE_BODY remains non-verified/non-promoted; legacy bounded samples and pass-through rows do not prove selected-host support.

## Data Sources

| Value | Source | Source Hash | Verified Run ID | Status |
|---|---|---|---|---|
| Declared input | `connector_suite/config/testing/import-status.json` | `a1e93de8010a9f2a0da3e312ed88dd1c5bc7d9acf6164ef09323f09363dab04b` | `not-applicable` | present |

## Data Availability / Missing Information

| Input | Status | Notes |
|---|---|---|
| `connector_suite/config/testing/import-status.json` | present | input file available |
