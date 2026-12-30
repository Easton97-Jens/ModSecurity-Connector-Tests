# Change Record: eigenständig ausführbare Validierung

**Sprache:** [English](20261228-02-standalone-validation-inputs.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | 20261228-02-standalone-validation-inputs |
| UTC-Datum | 2026-12-28 |
| Framework-Basisrevision | `6b0c4799a9e879434b6ecedcdfcd2a7a2b9688e9` |
| Issue oder Pull Request | Framework-Draft-PR #2 |

## Motivation und Problemstellung

Der direkt aufgerufene Workflow-Prüfer muss sein Framework-Paket ohne geerbten `PYTHONPATH` finden. Die HTTP-Request-Stream-Fixture muss die Callback-Schnittstelle des ausgewählten Products implementieren, damit die native Analyse die gepflegte Testquelle kompilieren kann.

## Betroffene Komponenten und Sicherheitsgrenzen

Prüfer, Aufrufregression und nativer Callback-Adapter gehören dem Framework. Die Callback-Deklaration des Products bleibt maßgeblich. Workflow-Verträge, Quellinventar und Compiler-Warnvorgaben behalten ihre bestehenden Prüfungen.

## Akzeptanzkriterien

Den Prüfer aus einem fremden Arbeitsverzeichnis ohne `PYTHONPATH` mit aktiviertem Python-Safe-Path ausführen. Die native Fixture gegen die ausgewählten Product-Header kompilieren und ihre vorhandenen Request-Stream-Szenarien ausführen.

## Untersuchte Alternativen

Der Prüfer kann sein Paketverzeichnis aus dem eigenen Dateipfad ableiten. Damit benötigt der Aufrufer keine besondere Umgebungseinrichtung. Die Fixture folgt dem Adaptermuster der vorhandenen Companion-Fixtures.

## Implementierungsentscheidung

Das eigene Repository-Verzeichnis zum Importpfad des Prüfers hinzufügen. Die vorhandene Subprozessregression stärken. Den strukturbasierten Callback auf den bestehenden Fixture-Helfer abbilden, ohne Assertions oder Transaktionsbesitz zu ändern.

Die produktiven Funktionen für Modusnamen, Request-Eventvorbereitung und
Companion-Meldungen in die gepflegte HAProxy-Hostprojektion aufnehmen. Die native
P2-Eventgrenze der Fixture bleibt ausdrücklich erhalten: Ein unerwarteter Aufruf
schlägt fehl, statt ein Engine-Event zu erfinden. Den veralteten Helfer für private
Referenzen samt unerreichbaren Skip-Zweigen entfernen; aktive Action-/Quellprüfungen
bleiben verbindlich.

## Geänderte Dateien und Tests

`ci/checks/security/check-ci-security-contract.py`, `tests/ci_security/test_ci_security_contract.py` und `connector_suite/modsecurity_connector_tests/engine_http_request_stream_test.c`. Quellgebundene Metadaten werden durch ihre zuständigen Generatoren erneuert.

Die Folgekorrektur ändert außerdem `ci/checks/analysis/native-cfamily-recipes.py`
und `connector_suite/modsecurity_connector_tests/haproxy_i10_host_caller_test.c`.

## Befehle und Ergebnisse

Prüfbefehle: Workflow-Prüfer, `python -B -m unittest tests.ci_security.test_ci_security_contract -v` und die vorhandene Methode `test_genuine_http_service_large_request_before_companion_handoff` in `test_engine_response_limits`. Laufergebnisse und Compilerdiagnosen gehören in den externen Aufgabenbereich und die Lieferprüfungen.

Zusätzlich werden die vorhandene produktive HAProxy-Hostcaller-Methode, die
reguläre native C-Family-Kompilierung und die CI-Security-Suite ausgewählt. Diese
Prüfungen starten keine historische Hostkampagne.

## Sicherheitsauswirkung

Dies korrigiert den Validierungsaufruf und die API-Kompatibilität einer Fixture. Scannerregeln, Inventarmitglieder, Warnvorgaben und Product-Runtime-Implementierungen werden nicht geändert.

## Dokumentation und Runtime-Evidenz

Dieses Sprachpaar beschreibt Framework-Quelländerungen. Die nativen Fixture-Szenarien belegen keine Connector-Hostabnahme oder Produktionsreife.

## Nicht ausgeführte Prüfungen

Connector-Hostqualifikation und historische I12-Kampagnen liegen außerhalb dieser Korrektur.

## Einschränkungen und Restrisiko

Erfolgreiche Kompilierung ist eine Voraussetzung der nativen Analyse. Scannerabschluss und geltendes Quality Gate erfordern eigene Prüfungen des aktuellen PR-Stands.

## Finaler Diff- und Review-Status

Nach fokussierter Validierung als regulären Folgecommit im bestehenden Draft-PR liefern. Logs, beobachtete Ergebnisse und Buildartefakte außerhalb beider Produkt-Repositories halten. Der PR bleibt ungemergt.
