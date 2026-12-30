> Generated file - do not edit manually.
>
> Generated at: `2026-12-30T09:45:56Z`
> Source scope: `case-definitions`
> Data source policy: `source-definitions-only`
> Generator: `framework:ci/reporting/generate-case-matrix.py`
> Make target: `generate-test-matrix`
> Owner: `source`
> Severity: `informational`
> Connector SHA: `2b6a6ca335d120ef0fe2184e2515ea52e7f66db1`
> Framework SHA: `bd97f4710bf45357bc7b377cf7c0c536a54e7b10`
> Input status: `complete`

Diese deutsche Datei ist eine übersetzte Begleitdatei der generierten Quelldokumentation.


> Quelldefinitionen und deklarierte Metadaten; keine aufgezeichneten Laufmessungen.

# Generierte Quellabdeckung

**Sprache:** [English](coverage-summary.generated.md) | Deutsch

- Fallquellen insgesamt: 171
- Fälle mit RESPONSE_BODY: 37
- Quelldeklarationen mit runtime_verified=true: 0
- Quelldeklarationen ohne runtime_verified=true: 171

## Nach Umfang
- common: 152
- apache: 2
- nginx: 17
- unknown: 0

## Nach Quelle
- ModSecurity-apache PR: 4
- owasp-modsecurity/ModSecurity-apache#78: 3
- unknown: 164

## Nach Quellstatus
- active: 8
- connector-gap: 15
- future: 1
- imported: 136
- pending: 11

## Nach Variable/Sammlung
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

## Nach Phase
- phase 1: 38
- phase 2: 77
- phase 3: 12
- phase 4: 28

## Hinweis zur Verifikation
- Generierte Übersichten ersetzen keine vollständigen Laufzeitnachweise aus `make smoke-all`.
- RESPONSE_BODY bleibt ohne stabile vollständige Smoke-Laufzeitnachweise unverifiziert und nicht freigegeben.
- RESPONSE_BODY bleibt unverifiziert und nicht freigegeben; historische begrenzte Stichproben und Pass-through-Zeilen belegen keine Unterstützung des ausgewählten Hosts.

## Data Sources

| Value | Source | Source Hash | Verified Run ID | Status |
|---|---|---|---|---|
| Declared input | `connector_suite/config/testing/import-status.json` | `a1e93de8010a9f2a0da3e312ed88dd1c5bc7d9acf6164ef09323f09363dab04b` | `not-applicable` | present |

## Data Availability / Missing Information

| Input | Status | Notes |
|---|---|---|
| `connector_suite/config/testing/import-status.json` | present | input file available |
