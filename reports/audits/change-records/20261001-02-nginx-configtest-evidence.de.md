# Change Record: begrenzte NGINX-Konfigurationstest-Evidence

**Sprache:** [English](20261001-02-nginx-configtest-evidence.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | `20261001-02-nginx-configtest-evidence` |
| UTC-Datum | `2026-10-01` |
| Framework-Basisrevision | `896e4bd71fa3b1a07dd0109e2e8c7b7991d40d19` |
| Issue oder Pull Request | Lokaler Framework-Teil; externer Parent-PR #396 bleibt Draft |

## Motivation und Problemstellung

Der ausgewählte Phase-0-Pflichtrecord `invalid_boolean` hatte keine konkrete
NGINX-Konfigurationsoperation. Seine öffentliche Erwartung bildete
`config_rejected` als Event ab. Parserannahme/-ablehnung ist weder HTTP noch
Rule-/Event-Alias; behauptete Exits allein beweisen keine Ausführung.

## Betroffene Komponenten und Sicherheitsgrenzen

Framework besitzt Katalog, öffentliche API, kanonische Normalisierung und
Validierung. Echte Parent-Host-Ausführung und Collector sind separate externe
Abhängigkeiten. MRTS, Connector-Source, Common-Events und Parent-Gitlinks bleiben unverändert.

## Akzeptanzkriterien

Nur der explizite NGINX-`configtest` für `modsecurity maybe;` nutzt diesen
Vertrag. PASS verlangt exakt Exit `1`, `invalid_boolean`, beide Diagnosen,
Case-/Run-/Source-/Komponentenidentität und das autorisierte Fünf-Dateien-Bundle.
Fehlende, fremde, verlinkte oder veränderte Artefakte scheitern. Negative
Ausführungsfehler bleiben Fehlerevidence, niemals PASS; HTTP-Cases bleiben strikt.

## Untersuchte Alternativen

Synthetische Events, geliehenes HTTP 200, pauschaler Nichtnull-Exit-PASS,
ausgeschlossene Pflichtrecords oder vertrauensbasierte Receipt-Behauptungen
würden die Lücke verbergen.

## Implementierungsentscheidung

Nur die konkrete NGINX-Realisierung deklarieren. Auswahl/Anwendbarkeit und
weitere Erwartungen bleiben erhalten. Finalisierung gewinnt Authority aus dem
Parent-Verzeichnis der expliziten Quelldatei und bewahrt `nginx-binary`,
`nginx-module.so`, `nginx.conf`, `stdout.log`, `stderr.log` sicher unter
`inventory/configtests/invalid_boolean` auf. Dateien erneut hashen und das
geschlossene nichtgeheime Template sowie exakte erfasste Diagnose prüfen.
Config-only-Evidence benötigt kein HTTP/native Event und behauptet weder
Daemonstart, Listener, Worker, Reload noch Request. Der öffentliche Typ
`configuration` prüft begrenzte Beobachtungen, keine echte Ausführung. Die
globale Full-Lifecycle-PASS-Prüfung bleibt unverändert.

## Geänderte Dateien und Tests

- `ci/checks/catalog/no_crs_baseline.py`, Katalog, Case-Result- und Configtest-Receipt-Schemas.
- Vier Module `tests/no_crs/test_configtest_*` für Receipts, Artefakte, negative Exits und Runtime-Fakten.
- `modsecurity_test_framework/contracts.py`, öffentlicher Kataloggenerator/-ressource und API-Tests.
- Gepaarter Testing-Guide, dieser Record und Archivindizes.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

- `make test-contract-api`
- `make test-no-crs-contract`
- `make lint`
- `make check-documentation`

## Sicherheitsauswirkung

Keine Validatorabschwächung, synthetische Runtime-Evidence, nativen Events,
Payloads, Secrets oder globalen Pfadfreigaben. Negative Kontrollen umfassen
falsche Exits, Directives/Diagnosen, fremde Identitäten, veränderte Dateien und Symlinks.

## Dokumentation und Runtime-Evidenz

Guide und Record haben passende Sprachpaare. Unit- und öffentliche Vertragsprüfungen bleiben von einer echten Konfigurationstest-Invokation getrennt. Der Collector und der kanonische Finalizer müssen ursprüngliche Dateien und Prozessstatus erneut prüfen. Ein Konfigurationstest erzeugt keine HTTP-Requests oder Lifecycle-Abnahme; tatsächliche Resultate und Diagnosen gehören in externe Laufartefakte.

## Nicht ausgeführte Prüfungen

Kein Full-E2E, Remote-CI, Push, PR-Eingriff, Merge oder Parent-Gitlink-Update.
Optionales Ruff war nicht verfügbar; kein Paket wurde installiert.

## Einschränkungen und Restrisiko

Die weiteren neun konfigurationsbezogenen Pflichtrecords bleiben unimplementiert.
Auswahl-/Required-Scope wird nicht reduziert. Protokoll-, Fault-, Startup- und
Reload-Pflichten erfüllt dieser Configtest nicht. Globale Promotion verlangt
weiterhin sämtliche ausgewählten Pflichtcases und echte Lifecycle-Evidence.

## Finaler Diff- und Review-Status
Am ursprünglichen Übergabepunkt waren die Framework-Änderungen uncommittet;
finale begrenzte Diffprüfung und lokaler Commit standen noch aus. Diese lokale
Übergabe wurde anschließend als
`c4f53e1` (`fix(no-crs): require retained nginx configtest receipts`) committet.
Die obigen Befehle, neun verbleibenden Konfigurationsrecords und Runtime-
Beobachtungen beschreiben diesen historischen Stand; der spätere
[Size-Configtest-Record](20261003-01-nginx-size-configtest.de.md) dokumentiert
seine eigene Folgeänderung. eine unabhängige
Prüfung fand keinen verpflichtenden Blocker. Dieser Record attestiert keine
Remote-Delivery, Parent-Pointer-Änderung oder globalen Lifecycle-Erfolg.
Sensitive Runtime-Artefakte bleiben außerhalb versionierter Dokumentation.
