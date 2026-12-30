# Lighttpd-Stock-Framing-Regressionen

**Sprache:** [English](20261129-02-lighttpd-stock-framing.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | 20261129-02-lighttpd-stock-framing |
| UTC-Datum | 2026-11-29 |
| Framework-Basisrevision | `ed2de63098effb27933506a043cc7c55b7620568` |
| Issue oder Pull Request | Review vor Veröffentlichung auf `codex/lighttpd-h1-framing-strict-20261129` |

## Motivation und Problemstellung

Der externe Parent-Sidecar akzeptierte Content-Length mit Vorzeichen und lehnte Close-delimited-Backendantworten ab. Die Framework-Abdeckung muss sauberes EOF von Timeout/Reset unterscheiden und den Stock-Strict-P4-Vertrag prüfen.

## Betroffene Komponenten und Sicherheitsgrenzen

Framework-eigene Stock-Sidecar-Tests und Echt-Backend-Katalog. Externe Abhängigkeit: Parent-Parser-/EOF-Korrektur. Unabhängige Betreiber-Artefaktattestierung, echte Hostherkunft, Transaktions-/Ereignisbindung und privater Dienstkontext bleiben erhalten. Parent-Gitlink unverändert; MRTS read-only.

## Akzeptanzkriterien

Vorzeichen/Überlauf vor Weiterleitung ablehnen, optionalen HTTP-Whitespace akzeptieren, Close-delimited-P4 nur bei sauberem EOF abschließen, No-Body-/Framingverhalten erhalten und Deadline-/Resetfehler beibehalten. Der offizielle Stock-Strict-Fall muss beobachteten Abbruch und gesunde Folgeanfrage prüfen, ohne nach Content-Length-Abschluss zurückgehaltene Bytes zu behaupten.

## Untersuchte Alternativen

Alle fehlenden Längen als Fehler zu behandeln verwirft gültige Close-delimited-Antworten. Chunked-Unterstützung würde den Transportvertrag erweitern; der Nutzer wählte zuerst Close-delimited. Ein selbst ausgestellter Ersatz für externe Attestierung wurde verworfen.

## Implementierungsentscheidung

Echten C-Sidecar gegen begrenzte synthetische HTTP-Backends prüfen. Vorzeichen/Überlauf, Whitespace, sauberes/leeres Close-delimited, stehende/fortlaufend lesbare Deadline und synchronisierten Reset abdecken. Standalone-C-Harnesses mit der echten Common-Headers-Implementierung linken. Den offiziellen Stock-Katalog bei erhaltenen Zulassungsgates um `p4_strict_abort` erweitern: volle deklarierte Bytes, korreliertes abort_connection/connection_aborted mit connection_aborted=true und Folgeanfrage prüfen.

## Geänderte Dateien und Tests

`connector_suite/adapters/lighttpd/tests/test_stock_sidecar_contract.py`: acht Verhaltensregressionen und Common-Linkage. `connector_suite/adapters/lighttpd/harness/run_stock_sidecar_real_backend.py` und neue `connector_suite/adapters/lighttpd/tests/test_stock_strict_real_backend_catalog.py`: Strict-Katalog, Abbruchevidenz und Folgeanfrage.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

- `make check-change-records check-bilingual-docs check-doc-links PYTHON="${PYTHON}" PYTHON_ENV_AUTO=0`

## Sicherheitsauswirkung

Tests erzwingen numerische/Framing-Konsistenz und verhindern erfolgreiches EOS bei Timeout/Reset. Transferkodierungsablehnung und Zulassungsgates bleiben erhalten. Kein Request-Smuggling-Exploit oder neuer Sonar-Scan-Pass wird behauptet; lokales Sonar ist auf aktuelle Nutzeranweisung ausgesetzt.

## Dokumentation und Runtime-Evidenz

Dieses englische/deutsche Paar beschreibt Framework-Änderungen. Komponententests
verwenden den echten C-Sidecar; die P4-Fixture verlangt ihre vollständigen
15 deklarierten Bytes. Der statische Backend-Vertrag setzt Content-Length.
Close-delimited-Verhalten benötigt einen eigenen Komponenten- und Hostnachweis;
tatsächliche Laufartefakte werden ausschließlich extern geführt.

## Nicht ausgeführte Prüfungen
Offizielle Stock-Qualifikation bleibt ohne unabhängige Betreiberattestierung aus. Vollständige CI und Current-Head-Quality-Gate liefen nicht.

## Einschränkungen und Restrisiko

Chunked, H2 und Connection-Reuse liegen außerhalb dieser Änderung. Sauberes Close-delimited-EOF beweist nicht die beabsichtigte Origin-Bytemenge. Strict bei EOS kann gesendete Bytes nicht zurücknehmen. Komponenten- und begrenzte Hostresultate promoten die offizielle Stock-Route nicht.

## Finaler Diff- und Review-Status
Reviewstand vor Veröffentlichung: Der Kandidat besitzt einen lokalen Commit auf dem vertrauenswürdigen Framework-Master `ed2de63098effb27933506a043cc7c55b7620568`; die Integrationsfolgekorrektur ist lokal validiert. Veröffentlichung, aktuelle PR-Prüfungen und Merge sind durch diesen Record nicht belegt. Parent-Gitlink und MRTS sind unverändert. Keine rohen Payloads, Zugangsdaten oder sensiblen Logs sind aufgenommen.

Die reale C-Loopback-Suite wurde mit vorhandenen SDK-Headern und -Bibliotheken ausgeführt.

Beim erneuten Gesamtlauf änderte ein koordinierter Parent-Commit den HEAD während des Tests. Fünf Unterprozess-Provenienzprüfungen lehnten daraufhin die veraltete `CONNECTOR_REVISION` ab; `framework-stock-race.log`). Der unterbrochene Gesamtlauf wird nicht als einheitlicher PASS dargestellt.
