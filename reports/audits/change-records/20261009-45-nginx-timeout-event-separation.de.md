# Change Record

**Sprache:** [English](20261009-45-nginx-timeout-event-separation.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | 20261009-45-nginx-timeout-event-separation |
| UTC-Datum | 2026-10-09 |
| Framework-Basisrevision | 567d36acc010a68882462b5ffe23b9e94bff5d73 |
| Issue oder Pull Request | Draft-Framework-PR #137 Follow-up |

## Motivation und Problemstellung

Frühe Engine-Rückgabetelemetrie und die spätere terminale Hostaktion haben unterschiedliche Emissionspunkte. Der Validator muss beide gegen die jeweils dafür verfügbaren Felder prüfen.

## Betroffene Komponenten und Sicherheitsgrenzen

Der wiederverwendbare NGINX-Lifecycle-Sequenzvalidator und seine
Engine-Budget-Tests. Die Required-Selection bleibt 97. Source-Authority,
Receipts, Event-Identität, monotone Zeitmessung, Wire-Evidence,
Root/nobody-Rollen und Cleanup bleiben erforderlich. Parent-Produktcode und
MRTS werden durch diese Framework-Änderung nicht verändert.

## Akzeptanzkriterien

Frühe Zeitmessungstelemetrie und spätere terminale Host-Aktion entsprechend
ihren jeweiligen Emissionszeitpunkten prüfen. In beiden Events dieselbe
Phase, Transaktion, URI, technische Timeout-Klassifikation und leere
Rule-Identität verlangen. Fehlende, doppelte, fremde oder widersprüchliche
Events, ungültige Budgetmessungen sowie falsche terminale Stage-,
Commitment-, Status- oder Abbruchfakten ablehnen.

## Untersuchte Alternativen

Das Kopieren terminaler Host-Aktionsfelder in die frühe Messung würde Fakten
erfinden, die bei deren Emission nicht verfügbar waren. Das Entfernen von
Event-Identitäts- oder terminalen Aktionsprüfungen würde Widersprüche
verdecken. Keiner dieser Ansätze wird verwendet.

## Implementierungsentscheidung

Gemeinsame Identitäts- und Klassifikationsprüfungen für beide Events erhalten.
Die Messung gegen ihre initialisierten Transport-Defaults und die tatsächlich
gemessene Engine-Rückkehr prüfen. Das terminale Timeout-Event separat auf
seine erforderliche Stage und finale Host-Aktion prüfen. Phase 1 behält eine
vollständige HTTP-504-Antwort; Phase 4 behält das bereits sichtbare HTTP 200
und den Verbindungsabbruch nach Commit. Die gemessene Engine-Rückkehr bleibt
1 und die abgelehnte Phase bleibt unvollständig.

## Geänderte Dateien und Tests

`tests/runners/nginx_lifecycle_sequence.py`,
`tests/no_crs/test_nginx_engine_budget_sequence.py` und dieses Record-Paar.
Regressions-Fixtures bilden die beobachtete Trennung der beiden Events ab.
Negativkontrollen verändern gemeinsame Identität, frühe Transport-Defaults
und erforderliche terminale Felder unabhängig voneinander in beiden Phasen.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

Vorhandene Befehlsbeispiele ohne aufgezeichnete Resultate:

```text
env PYTHONDONTWRITEBYTECODE=1 "${FRAMEWORK_PYTHON}" -m unittest tests.no_crs.test_nginx_engine_budget_sequence -v
```

```text
env PYTHONDONTWRITEBYTECODE=1 "${FRAMEWORK_PYTHON}" -m unittest tests.no_crs.test_nginx_engine_budget_sequence tests.no_crs.test_nginx_native_operation_projection tests.no_crs.test_nginx_native_operation_bundle tests.no_crs.test_nginx_lifecycle_sequence -q
```

```text
make lint PYTHON="${FRAMEWORK_PYTHON}" FRAMEWORK_ROOT="${FRAMEWORK_WORKTREE}" CONNECTOR_ROOT="${FRAMEWORK_WORKTREE}" OUTPUT_ROOT="${FRAMEWORK_WORKTREE}" BUILD_ROOT="${TASK_ROOT}/build" TMP_ROOT="${TASK_ROOT}/tmp" LOG_ROOT="${TASK_ROOT}/logs" MRTS_BUILD_ROOT="${TASK_ROOT}/mrts" SOURCE_ROOT="${TASK_ROOT}/source" EVIDENCE_ROOT="${TASK_ROOT}/evidence" CI_ROOT="${FRAMEWORK_WORKTREE}/ci"
```

```text
make test-no-crs-contract PYTHON="${FRAMEWORK_PYTHON}" FRAMEWORK_ROOT="${FRAMEWORK_WORKTREE}" CONNECTOR_ROOT="${FRAMEWORK_WORKTREE}" OUTPUT_ROOT="${FRAMEWORK_WORKTREE}" BUILD_ROOT="${TASK_ROOT}/build" TMP_ROOT="${TASK_ROOT}/tmp" LOG_ROOT="${TASK_ROOT}/logs" MRTS_BUILD_ROOT="${TASK_ROOT}/mrts" SOURCE_ROOT="${TASK_ROOT}/source" EVIDENCE_ROOT="${TASK_ROOT}/evidence" CI_ROOT="${FRAMEWORK_WORKTREE}/ci"
```

- `make check-documentation PYTHON="${FRAMEWORK_PYTHON}"`

## Sicherheitsauswirkung

Kein Validator oder Authority-Guard wird deaktiviert. Frühe Telemetrie darf
keine spätere terminale Aktion behaupten, und terminale Evidence muss
weiterhin das erforderliche Host-Ergebnis beweisen. Required-Records
benötigen weiterhin echte Runtime-Evidence.

## Dokumentation und Runtime-Evidenz

Dieses englisch/deutsche Change-Record-Paar dokumentiert den Event-Vertrag.
Keine Runtime-Evidence wird synthetisiert oder umetikettiert. Das originale
R11 bleibt terminale FAIL-Evidence; die Akzeptanz durch den geänderten Helper
belegt kein frisches source-gebundenes Lifecycle-Ergebnis.

## Nicht ausgeführte Prüfungen

Frische Runtime, Canonical-Finalisierung, Remote-CI/Sonar und
Parent-Gitlink-Integration stehen aus.

## Einschränkungen und Restrisiko

Unit-Fixtures und lesende Nachprüfungen ersetzen keinen frischen
Root/nobody-Lauf. Der unabhängige Phase-4-Body-Reject-Fehler bleibt außerhalb
dieser Änderung. Die fokussierten Tests belegen keinen Gesamt-E2E-PASS.

## Finaler Diff- und Review-Status

Die technischen Ereignisgrenzen und ursprünglichen Negativkontrollen bleiben erhalten. Tatsächliche RED/GREEN-, Vertrags-, Lint-, Dokumentations- und Whitespace-Ergebnisse werden extern geführt. Kein Merge, History-Rewrite oder MRTS-Eingriff folgt aus dieser Dokumentation; Secrets, Requestbodys und sensible Rohpayloads gehören nicht hierher.
