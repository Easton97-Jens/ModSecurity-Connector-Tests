# Stock-Lighttpd-Spool-Cleanup nach fehlgeschlagenem Wachstum prüfen

**Sprache:** [English](20261211-01-lighttpd-spool-failure-contract.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | 20261211-01-lighttpd-spool-failure-contract |
| UTC-Datum | 2026-12-11 |
| Framework-Basisrevision | `8ecfbf2a29608c8d28cf772dcf42b103e36a91b3` |
| Issue oder Pull Request | Framework-PR #252; Parent-Produktfix PR #521 |

## Motivation und Problemstellung

Der Stock-Sidecar im Parent konnte Spool-Blöcke außerhalb seines Plattenbudgets zurücklassen, wenn das Wachstum einer vorhandenen Spool-Datei gelang, die folgende Freiraumprüfung aber scheiterte. Der Parent-Fix braucht einen dauerhaften Framework-Regressionstest. Dieser Record betrifft nur den Framework-Test und seine Inventarbindungen.

## Betroffene Komponenten und Sicherheitsgrenzen

Der Stock-Sidecar-Quellvertragstest prüft die Freigabe eines privaten Spool-Deskriptors und des gemeinsamen Budgets. Das Framework ändert kein Connector-Laufzeitverhalten und behauptet keine Host-Abnahme.

## Akzeptanzkriterien

- Der neue Test scheitert auf Parent-Basis `b18ce3d185855ceac8e3848bed4550822034f95e` und besteht auf Parent-PR #521 `d7edd49c85f423bb259e3a4ae0bd39f1fe697374`.
- Nach fehlgeschlagenem Wachstum ist der betroffene Deskriptor geschlossen und seine Reservierung freigegeben; ein zweiter Austausch behält Deskriptor und Reservierung; späteres Cleanup zieht dessen Budget nicht doppelt ab.
- Der Quell-Digest im Inventar und das generierte Selektionsarchiv stimmen mit dem geänderten Test überein.

## Untersuchte Alternativen

Ein C-Harness nur im Laufverzeichnis fand den Fehler, schützt aber spätere Revisionen nicht. Ein Hosttest würde eine unabhängige Stock-Attestierung verlangen und die Host-Abnahme mit diesem lokalen Cleanup-Pfad vermischen. Der vorhandene Quellvertrag-Harness kompiliert die echte Sidecar-Funktion und isoliert den Fehler deterministisch.

## Implementierungsentscheidung

Der Test erzeugt zwei Spool-Dateien, vergrößert eine von 4096 auf 4097 Bytes und injiziert `ENOSPC` bei der Freiraumprüfung nach der Allokation. Er prüft den 503-Fehler, die Lebensdauer des Dateideskriptors, die Budgetzuordnung und erneutes Cleanup. Wie der bestehende Quellvertrag ist der Test an die Chunked-Implementierung im Parent gebunden.

## Geänderte Dateien und Tests

- `connector_suite/adapters/lighttpd/tests/test_stock_sidecar_contract.py`: ein Quellvertrag-Regressionstest.
- `connector_suite/config/testing/active-cases.json`: Quell-Digest aktualisiert, Aktivierung unverändert.
- `connector_suite/reports/testing/test-selection-archive.generated.json`: mit dem Quellwerkzeug neu erzeugt.
- Dieses englische/deutsche Record-Paar und seine Indexeinträge.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

## Sicherheitsauswirkung

Im Framework wurde kein Laufzeitfix umgesetzt. Dieser Test schützt die Spool-Ressourcengrenze des Parents und wurde gegen den ursprünglichen Fehlerpfad und den korrigierten Pfad ausgeführt. Er ersetzt keine unabhängige Host-Evidenz.

## Dokumentation und Runtime-Evidenz

Dieses zweisprachige Record-Paar dokumentiert den Framework-Test. Diese Framework-Änderung hat keine Host-Runtime- oder Lifecycle-Evidenz erhoben.

## Nicht ausgeführte Prüfungen
die beiden Fixture-Wurzeln behalten ihren unterschiedlichen Pfadschutz. Aktuelle PR-CI- und SonarCloud-Ergebnisse müssen vor dem Merge geprüft werden. Die kanonische Stock-Host-Abnahme bleibt separat und benötigt eine unabhängige Attestierung.

## Einschränkungen und Restrisiko
Der C-Test benötigt Compiler, ModSecurity-Header und OpenSSL-Bibliotheken. Er deckt einen Fehlerpfad nach der Allokation ab, nicht jedes Dateisystem-Rennen. dieser Komponententest ist kein unabhängig attestierter Stock-Hostlauf.

## Finaler Diff- und Review-Status

Das gezielte Rot/Grün-Ergebnis, der Retest auf Parent-master, Generatorprüfungen, das zweisprachige Record-Paar und der Whitespace-Check wurden geprüft. Aktuelle CI-, SonarCloud- und PR-Review-Zustände werden vor dem Merge geprüft.
