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

# Generierte Phasenabdeckung

**Sprache:** [English](phase-coverage.generated.md) | Deutsch

| phase | case_count | top_variables | status_distribution |
|---|---:|---|---|
| 1 | 38 | REQUEST_URI(7), REQUEST_HEADERS_NAMES(5), ARGS:a(4), REQUEST_COOKIES_NAMES(4), ARGS:param1(2) | active:2, imported:36 |
| 2 | 77 | ARGS:q(18), REQUEST_BODY(10), ARGS_NAMES(6), ARGS:test(6), MULTIPART_FILENAME(4) | active:4, imported:73 |
| 3 | 12 | RESPONSE_HEADERS:Set-Cookie(4), RESPONSE_HEADERS:Location(2), RESPONSE_HEADERS:Last-Modified(1), RESPONSE_HEADERS:Content-Type(1), RESPONSE_HEADERS:X-Missing(1) | active:1, imported:11 |
| 4 | 28 | RESPONSE_BODY(28) | future:1, imported:20, pending:7 |

## Data Sources

| Value | Source | Source Hash | Verified Run ID | Status |
|---|---|---|---|---|
| Declared input | `connector_suite/config/testing/import-status.json` | `a1e93de8010a9f2a0da3e312ed88dd1c5bc7d9acf6164ef09323f09363dab04b` | `not-applicable` | present |

## Data Availability / Missing Information

| Input | Status | Notes |
|---|---|---|
| `connector_suite/config/testing/import-status.json` | present | input file available |
