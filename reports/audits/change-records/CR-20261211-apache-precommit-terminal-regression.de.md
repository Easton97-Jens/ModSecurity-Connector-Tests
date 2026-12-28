# Change Record: CR-20261211-apache-precommit-terminal-regression

**Sprache:** [English](CR-20261211-apache-precommit-terminal-regression.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | CR-20261211-apache-precommit-terminal-regression |
| UTC-Datum | 2026-12-11; Validierung läuft |
| Framework-Basisrevision | `2dd0f9498c9bcd31431f84bd4a6e7d180d317527` |
| Issue oder Pull Request | [PR #256](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/256) |

## Motivation und Problemstellung

Die Apache-Phase-4-Terminalregression benötigt einen Producer, der den Connector erreicht, bevor Antwortbytes committed wurden. Der ursprüngliche progressive Producer sendet Präfix und Flush vor dem terminalen Marker und belegt damit nicht die Precommit-Voraussetzung des HTTP-403-Prüfkriteriums. Die bekannte HTTP/2-ErrorDocument-Regression bleibt Bestandteil der vorgeschriebenen Hostabnahme.

## Betroffene Komponenten und Sicherheitsgrenzen

Das Framework besitzt den Apache-Rogue-Producer, Smoke-Harness, Lifecycle-Regressionsauswahl, kanonische Event-Erfassung, Source-Wiring-Tests, Konfigurationsreferenzgenerator und Inventarmetadaten. Geprüft wird die Connector-Entscheidung vor der Hostausgabe einschließlich ErrorDocument-Verarbeitung, verworfener Rogue-Bytes und Folgeanfragen. Connector-Implementierungsänderungen gehören in das separate Parent-Repository. MRTS liegt außerhalb dieser Änderung.

## Akzeptanzkriterien

Die Precommit-Variante muss Phase 3 mit einer leeren Brigade aufrufen und danach Präfix, blockierenden Marker und EOS gemeinsam in der terminalen Brigade liefern. Ihre Trace muss die gewählte Variante ausweisen. Die H1- und H2-ErrorDocument-Regressionen müssen ihre Prüfungen zu HTTP-Status, Byteoffenlegung, Eventidentität und Verbindungswiederverwendung erhalten. Die bestehende progressive Abdeckung muss verfügbar bleiben. Sourcetests, Inventarbindungen, Dokumentationsgenerierung und vorgeschriebene Hostabnahme müssen auf der ausgelieferten Revision bestehen; CI- und SonarQube-Cloud-Ergebnisse müssen diese Revision binden.

## Untersuchte Alternativen

Die Wiederverwendung des progressiven Producers würde eine bereits committete Antwort beibehalten und zugleich eine Precommit-Ablehnung behaupten. Die benannte Precommit-Variante macht diese Voraussetzung beobachtbar. Framework-Fixtures und Validatoren bleiben in ihrem zuständigen Repository; der Parent liefert die zugehörige Apache-Output-Filter-Änderung.

## Implementierungsentscheidung

`phase4-terminal-rogue-precommit` wird über `APACHE_PHASE4_ROGUE_PRECOMMIT` gewählt. Ein NULL-Payload erzeugt den leeren ersten Callback. Die spätere Brigade enthält Präfix, Marker und EOS, gefolgt vom Rogue-Suffix für die Terminal-Verwerfungsprüfungen. Der ursprüngliche Producer bedient weiterhin progressive Szenarien. Der Lifecycle-Runner wählt den Precommit-Modus für die H1/H2-Deny- und ErrorDocument-Fälle. Die Validatoren behalten die ursprünglichen Prüfungen auf Ablehnung, fehlende Offenlegung, Regelidentität, Precommit-Event und Folgeanfrage.

Native Test-Fixtures werden an das aktuelle Parent-Wiring angepasst: Die Event-Sink-Fixture erhält sofort abbrechende Stubs für Apache-Transportsymbole ohne Host; die Response-Limit-Fixture behält die echte APR-Bucket-Auswertung; der effektive Phase4-Modus-Prädikat wird lokalisiert; und die Parent-Make-Delegation sowie Framework-Target und Lint-Wiring werden geprüft. Das isolierte Autotools-Kontrollverzeichnis für Transaktions-IDs wird für seinen Apache-Worker durchquerbar. Die Runtime-Prüfkriterien bleiben erhalten.

Der EN/DE-Konfigurationsreferenzgenerator wird aktualisiert; Inventarbindungen und Testauswahlarchiv werden aus ihren Quellverträgen neu erzeugt.

Die Auditprüfung des Smoke-Harness bindet die Rogue-Anfrage an den tatsächlichen Fixture-Pfad `/__phase4_rogue`. Der offizielle Generator für die Unused-Import-Baseline entfernt genau zwei veraltete F401-Einträge für `test_root` aus den Cleanup-Fixtures. Prüfkriterien und Validatoren bleiben erhalten.

Die von der vorgeschriebenen Suite aufgedeckten gemeinsamen nativen Fixtures werden korrigiert: Transportpfade verwenden eine kurze private externe Speicherwurzel und weisen Pfadabschneidung ausdrücklich zurück. Die Envoy-Profil-Fixture wird an die aktuelle Fähigkeitsdeklaration angepasst: Sie prüft erfolgreiche Zulassung für das unterstützte Profil und behält die Ablehnung bei deaktivierter Postcommit-Fähigkeit.

Ein kanonisches Apache-Ereignis wird erst nach der Transaktionsfilterung und Validierung der vollständigen Ergebnisbindung dem ausgewählten Lauf zugeordnet. Das Ereignis muss die native Apache-HTTPD-Integration und genau die gebundene Transaktion ausweisen. Eine fehlende `run_id` wird in einer Kopie ergänzt; widersprüchliche vorhandene Identitäten werden zurückgewiesen, unvollständige Bindungen bleiben ungebunden. Rohlog und Hashnachweise bleiben unverändert. Damit wird die von den separaten H1-Evidenzgates aufgedeckte fehlende Laufidentität korrigiert.

## Geänderte Dateien und Tests

- `connector_suite/adapters/apache/harness/mod_phase4_terminal_rogue.c` und `run_apache_smoke.sh`: benannte Producer-Variante, ausdrückliche Auswahl und Trace-Validierung.
- `connector_suite/modsecurity_connector_ci/runtime/lifecycle/run-apache-phase4-response-regression.sh`: Precommit-Deny- und ErrorDocument-Auswahl.
- `connector_suite/modsecurity_connector_tests/test_apache_phase4_response_regression_wiring.py`: Producer-, Filterreihenfolge- und zweisprachige Dokumentationsprüfungen.
- `connector_suite/modsecurity_connector_tests/test_apache_event_sink_failures.py`, `test_apache_native_response_limit.py`, `test_apache_intervention_cleanup.py` und `test_apache_rules_set_cleanup.py`: native Fixtures und Prüfungen delegierter Targets.
- `connector_suite/modsecurity_connector_ci/checks/connectors/apache/check-apache-autotools-bootstrap.sh`: isolierter Workerzugriff auf die Allow-Kontrolle für Transaktions-IDs.
- `connector_suite/modsecurity_connector_ci/checks/documentation/connector_config_reference.py`: aktuelle EN/DE-Semantik terminaler Brigaden.
- `connector_suite/config/testing/active-cases.json` und `connector_suite/reports/testing/test-selection-archive.generated.json`: Aktualisierung generierter Metadaten.
- `connector_suite/modsecurity_connector_tests/response_companion_transport_test.c` und `transaction_phase_runtime_companion_test.c`: kurze Transportpfade mit Zurückweisung abgeschnittener Pfade, aktuelle positive Envoy-Zulassung und negative Prüfungen bei deaktivierter Fähigkeit.
- `ci/checks/analysis/unused-imports.baseline.json`: genau zwei veraltete F401-Einträge durch den offiziellen Generator entfernt.
- `connector_suite/modsecurity_connector_ci/runtime/lifecycle/collect-no-crs-source.py` und `connector_suite/modsecurity_connector_tests/test_collect_no_crs_source_helpers.py`: transaktionsgebundene Apache-Laufidentität und vier Regressionstests für gültige Projektion, unveränderte Rohlogs, unvollständige Bindungen, fremde Transaktionen und widersprüchliche Identitäten.
- Dieses EN/DE-Change-Record-Paar.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

- `make check-active-inventory`
- `make check-documentation`
- `make check-connector-config-reference`
- `make check-bilingual-docs`
- `make check-apache-autotools-bootstrap`
- `make check-native-engine-body-inspection`
- `make build-apache`
- `make check-config-apache`
- `make start-smoke-apache`
- `make smoke-apache`
- `make -k`
- `make quick-check`

## Sicherheitsauswirkung

Die Änderung liefert explizite adversariale Precommit- und Terminalbyte-Fixtures für die getrennte Parent-Korrektur und erhält die Transaktionsidentität bei der Projektion von Apache-Ereignissen. Ursprüngliche H1/H2-ErrorDocument-Ablehnungskriterien und alle Identitätsgates bleiben erforderlich. Kein Validator oder Ablehnungskriterium wird gelockert.

## Dokumentation und Runtime-Evidenz

Der Generator hält die Apache-Konfigurationsreferenzen in beiden Sprachen zusammen. Dieses Record-Paar dokumentiert den Framework-Vertrag. H1/H2-ErrorDocument, SDK-Fehler, Ereignisidentität und alle ursprünglichen Gates behalten ihre getrennten Akzeptanzbedingungen. Tatsächliche Build-, Host-, CI- und Cloudresultate werden außerhalb des Repositories an ihren Quellrevisionen geführt. Dieses Dokument behauptet keine Lieferung, Integration oder aktuelle Hostabnahme.

## Nicht ausgeführte Prüfungen

Die Validierung läuft. Der Koordinator muss den vollständigen H1-Lifecycle und alle ursprünglichen Gates auf der Collector-Korrektur wiederholen, das gesamte Framework-`quick-check` mit ausdrücklich ausgewähltem Framework-Root erneut ausführen, die Parent-Vollsuiten und H2-SDK-Fehlergruppe abschließen, die drei pinabhängigen Tests nach dedizierter Pin-Integration ausführen und den unabhängigen Schlussaudit abschließen. CI und eine abgeschlossene SonarQube-Cloud-Analyse mit null neuen PR-Issues und grünem Quality Gate müssen den ausgelieferten Head belegen. Merge und Abnahme des integrierten Masters stehen aus.

## Einschränkungen und Restrisiko
Statische Wiring-Prüfungen belegen Fixture-Struktur und Quellverträge, nicht das tatsächliche HTTP/2-Transportverhalten oder die Byteunterdrückung. Die früheren Native-Engine-Fehler bleiben als Diagnosehistorie erhalten; Ein erfolgreicher Build allein belegt keine Konfigurations-, Traffic- oder Lifecycle-Abnahme. Dieser Bericht behauptet weder Auslieferung, Merge, finale Hostabnahme noch ein Cloud-Qualitätsergebnis.

## Finaler Diff- und Review-Status

Die Collector-Identitätskorrektur, die offizielle Entfernung veralteter F401-Baseline-Einträge und die Dokumentation bleiben getrennte Quelländerungen. Finaler Diff-Review, Secrets-Prüfung sowie CI-/Cloud- und Hostnachweise gehören zur jeweiligen Übergabe. Aufgezeichnete Prüfresultate werden extern geführt; Integration wird hier nicht behauptet.
