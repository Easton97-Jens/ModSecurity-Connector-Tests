# NGINX-Header-Verhalten und Framework-Testreparaturen

**Sprache:** [English](CR-20261215-nginx-header-iterator-behavior.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | CR-20261215-nginx-header-iterator-behavior |
| UTC-Datum | 2026-12-15 |
| Framework-Basisrevision | `0bf377f873acc405d290f980dbb99421777a33d5` |
| Issue oder Pull Request | Framework-PR #305 für Parent-PR #564 |

## Motivation und Problemstellung

Die bisherigen Quelltext-Assertions prüften die Schreibweise des gemeinsamen NGINX-Header-Iterators und seiner Aufrufer, ohne die Listentraversierung auszuführen. Die Ersatzfixture extrahiert die ausgewählte produktive Funktion `ngx_http_modsecurity_next_header` und prüft kontrollierte NGINX-Listendarstellungen. Die begleitenden Framework-Fixture-Reparaturen berücksichtigen die Umstellung auf den dünnen Parent-Dispatcher und neue Release-Pins.

## Betroffene Komponenten und Sicherheitsgrenzen

Das Framework besitzt Testmodul und generiertes Spezialistenarchiv. Der Parent liefert die ausgewählte produktive Funktion über den expliziten Connector-Quellkontext. Keine Runtime-Sicherheitsgrenze wird geändert.

## Akzeptanzkriterien

Der kompilierte Iterator muss die ursprünglichen Header-Zeiger einmal und in Reihenfolge zurückgeben, leere führende/mittlere/abschließende Teile überspringen, gleiche Headernamen als eigenständige Einträge erhalten und nach dem letzten Header dauerhaft beendet bleiben. Die Spezialistenmethoden definieren diese kontrollierten Szenarien.

## Untersuchte Alternativen

Quelltextfragmente würden Tests weiterhin an die Schreibweise koppeln. Eine kopierte Iteratorfunktion könnte vom Produkt abweichen. Die gewählte Fixture extrahiert die Funktion mit dem vorhandenen C-Quelltexthelfer aus dem expliziten aktuellen Parent-Checkout.

## Implementierungsentscheidung

Die extrahierte Funktion wird mit minimalen Listen-/Headertypen unter C17 und `-Wall -Wextra -Werror` kompiliert. Jede Methode startet ein benanntes Szenario mit begrenzter Laufzeit. Temporäre Quellen und Binärdatei liegen unter dem externen `RUNNER_TEMP` und werden durch das Klassen-Cleanup entfernt. Die bestehende Auswahl aktiver Fälle bleibt erhalten; diese Spezialfälle bleiben auf Anforderung.

## Geänderte Komponenten und Testverträge

- `connector_suite/modsecurity_connector_tests/test_nginx_header_iteration_contract.py`: ersetzt Assertions zur Quelltext-Schreibweise durch kompilierte Verhaltensszenarien.
- `connector_suite/modsecurity_connector_ci/lib/focused_analysis_utils.py`: bestehende sichere JSON-/Text-Helfer als Aliase der pfadgeprüften Funktionen wiederherstellen; ausdrückliche Modul-Attributzuweisungen erhalten die Kompatibilität, ohne neue ungenutzte Importe zu erzeugen.
- `connector_suite/modsecurity_connector_tests/{header_driver_test_support,test_apache_i12_control_review,test_apache_i12_package,test_optional_prerequisite_status,test_focused_analysis_utils,test_report_presentation_literals}.py`: Wire-Fixture-Stubs, umbenannte Fixtures, isolierte Git-Verfügbarkeit, aktuelle Framework-Target-Zuständigkeit, Assertions zu tatsächlich verwendeten Helfern und kanonische NGINX-Release-Fixture korrigieren.
- `connector_suite/adapters/apache/harness/apache_h2_acceptance.py` und `connector_suite/modsecurity_connector_tests/test_apache_h2_acceptance.py`: reine Framework-Quellhashes von externen Artefakthashes trennen und gezielte Regressionsfälle definieren.
- `connector_suite/modsecurity_connector_ci/checks/documentation/check-no-crs-doc-consistency.py` und `connector_suite/modsecurity_connector_tests/test_readiness_core_evidence.py`: eine kompakte Kern-Readiness-Tabelle ohne unbelegte Ergebniszelle für den erweiterten Katalog zulassen. Beide Sprachen müssen die Geltungsgrenze nennen, jede ausgewählte Kern-Evidence-Zelle muss dem normativen Akzeptanzwert `PASS` entsprechen.
- `connector_suite/config/testing/active-cases.json` und `connector_suite/reports/testing/test-selection-archive.generated.json`: Quelldigests und Spezialistenarchiv mit den eingecheckten Generatoren erneuern.
- `connector_suite/adapters/apache/harness/run_apache_smoke.sh` und `connector_suite/modsecurity_connector_tests/test_apache_process_guard.py`: auf die Supervisor-PID mit begrenzter monotoner Frist warten und einen Supervisor bereinigen, der vor Veröffentlichung der Kind-PID endet; Regressionsszenarien decken Verzögerung und Timeout ab.
- `tests/runners/synchronized_upstream.py` und `tests/security_regression/test_synchronized_upstream_security_boundaries.py`: ein einziges begrenztes Freigabefenster beim tatsächlich pausierten ersten Byte starten; Regressionsszenarien decken eine verzögerte Anfrage, fehlende Freigabe und wiederholtes Polling ab.
- `connector_suite/adapters/envoy/harness/envoy_h1_phase2_lifecycle.py` und `connector_suite/modsecurity_connector_tests/test_envoy_h1_phase2_lifecycle.py`: im gewählten BUFFERED-Modus einen vollständigen Request-Body-Callback akzeptieren und weiterhin die zweiteilige Wire-Übertragung, 26 Bytes und den Phase-2-Deny prüfen; STREAMED verlangt weiterhin mehrere Callbacks. Regressionsszenarien decken beide Modi und Fehlerpfade ab.
- `connector_suite/modsecurity_connector_tests/{test_ci_security_workflows,test_nginx_exact_head_gate_contract,framework_sha_fixture}.py` und `connector_suite/modsecurity_connector_tests/ci_security/test_update_workflow_tools.py`: CI-Vertrags-Fixtures an aktuelle Parent-Workflow-Pins und die eng begrenzte versiegelte Dokumentprojektion anpassen. Negativtests erhalten die Vertrauensgrenze.
- `ci/checks/catalog/no_crs_baseline.py` und `tests/no_crs/test_no_crs_baseline.py`: ausschließlich das feste Traefik-Native-Phase-2-Streaming-Rejection-Receipt-Schema zulassen und prüfen; Backendkontakt bleibt diagnostisch und kann keine Capability hochstufen.
- `connector_suite/modsecurity_connector_tests/test_collect_no_crs_source_helpers.py`: Traefik-Hostruntime-Feldmengen aus ihrem aktuellen Eigentümermodul lesen, statt über einen veralteten Collector-Alias.
- `connector_suite/modsecurity_connector_ci/checks/analysis/sonar-native-security/build-target.py`: den geprüften Stock-lighttpd-Producerhash nach Parent #563 aktualisieren und die Runtime-Objekte wie der Produkt-Shellglob alphabetisch linken; Hash-Gate und Binärvergleich bleiben erhalten.
- `connector_suite/modsecurity_connector_ci/runtime/lifecycle/run-nginx-p2-limit-cases.py` und `tests/runners/nginx_native_limit_evidence.py`: den erwarteten begrenzten 16-Byte-Engine-Präfix für eine abgewiesene Anfrage mit 17 Bytes bei Limit 16 akzeptieren; HTTP 403, Backend-Ausschluss, Native-Events und Cleanup bleiben Pflicht.
- `connector_suite/modsecurity_connector_ci/runtime/lifecycle/chat07_closure.py` und `tests/no_crs/test_chat07_closure.py`: beim Cleanup-Replay nur eigentümerprivate Unix-Sockets mit Modus `0600`/`0700` akzeptieren und den inzwischen gültigen NGINX-plus-Envoy-Katalogvertrag für `unsafe_event_path` ohne Traefik-Aufruf wiedergeben. Socket- und Katalogadmission-Regressionen decken beide Verträge ab.
- `connector_suite/adapters/traefik/harness/i12/native/{acceptance_packet,acceptance_prepare}.py` und `connector_suite/modsecurity_connector_tests/test_traefik_i12_native_acceptance.py`: den physischen Datei-Parser über den geprüften Paketlader importieren, die aktuelle Trusted-Run-ID-Verzweigung beim Native-Begin exakt instrumentieren und isolierte Fixture-Wurzeln korrekt setzen. Die Go-Probe ruft den Compiler direkt auf.
- `connector_suite/modsecurity_connector_ci/runtime/lifecycle/i12/lighttpd/stock_link_variant.py` und `connector_suite/modsecurity_connector_tests/test_i12_metadata_recipe_boundaries.py`: Relative Common-Runtime-Quellpfade genau einmal auflösen und die historische Quelle als private inerte Fixture bereitstellen. Negativfälle und genaue Pfadprüfung bleiben erhalten.
- Dieses gleichwertige EN/DE-Change-Record-Paar.

## Validierung und Umgang mit Evidenz

Tatsächliche Validierungsevidenz, Ausführungszahlen, CI-Ergebnisse und Hostbeobachtungen gehören außerhalb des Repositories in ausdrücklich ausgewählte externe Laufverzeichnisse. Dieser Change Record erhält die technischen Entscheidungen, normativen Akzeptanzwerte und Geltungsgrenzen.

## Sicherheitsauswirkung

Das WAF-Sicherheitsverhalten wurde nicht verändert. Die wiederhergestellten Helfernamen sind Aliase der vorhandenen pfadsicheren Lese- und Schreibfunktionen. Apache-Quellhashes bleiben reine Lesezugriffe innerhalb der genauen Framework-Wurzel; Artefaktschreibzugriffe bleiben extern. Der kompakte Readiness-Vertrag weist unbelegte Ergebnisse für den erweiterten Katalog zurück und erhält alle Akzeptanzprüfungen des ausgewählten Kerns.

Die neuen Timeouts begrenzen Supervisor-Start und Freigabe des ersten Bytes, ohne einen Deny zu umgehen oder nach einem fehlgeschlagenen Gate eine Anfrage an das Backend zu liefern. Der Envoy-Validator prüft weiterhin modusspezifisch die versiegelte Hostkonfiguration, bevor er einen einzelnen BUFFERED-Callback akzeptiert. Die CI-Fixture-Reparaturen erhalten negative Fälle der Vertrauensgrenze.

Der Traefik-Receipt-Validator bleibt für alle anderen Streaming-Fälle geschlossen. Seine Pflichtfelder umfassen die feste Phase-2-Identität, den begrenzten Body-Präfix-Digest, die 403-Deny-Bestätigung, das Fehlen einer Upstream-Antwort sowie Ereignis-, Verbindungs- und Cleanup-Integrität. Ein Receipt mit Backendkontakt oder nicht attestierter Deny-Reihenfolge bleibt diagnostisch und kann keinen Beleg für null Backendzustellung oder eine Hold-Abnahme liefern.

Die NGINX-Phase-2-Korrektur ändert nur die erwartete Anzahl gespeicherter Bytes. Der Validator muss weiter einen fehlenden Deny oder zusätzliche Backendzustellung zurückweisen und Cleanup verlangen.

Der Traefik-Cleanup-Vertrag weist Gruppen- und Fremdzugriff auf den Socket weiter zurück. Die Katalogadmission muss den genauen Fall und Konfigurationsvertrag prüfen, einen Traefik-Aufruf verbieten und die Grenze gegen eine Hochstufung von Host-Capabilities erhalten. Die gezielte H1-Fixture-Validierung belegt weder den Parent-Kern aller sechs Routen noch den Chunked-Hold-Receipt.

## Dokumentation und Geltungsbereich der Runtime-Evidenz

Dieser Change Record hat eine gleichwertige englische Begleitdatei. Die NGINX-Fixture prüft ausschließlich das Verhalten des ausgewählten produktiven Helfers. Apache-H2-Fixtures behandeln ausgewählte TLS-/ALPN- und Stream-Verträge; diese Verträge allein liefern weder H2-Evidenz des aktuellen Parent-Pins noch einen Phase-2-Fall mit quellgebautem libcurl oder eine kanonische Sechs-Routen-Lifecycle-Akzeptanz.

## Getrennte Validierungszuständigkeiten

Framework-Fixture-Prüfungen und Parent-Build-/Runtime-Abnahme bleiben getrennte Zuständigkeiten. Ihre tatsächliche Evidenz wird außerhalb des Repositories geführt. Dieses Dokument legt keinen beobachteten CI- oder Hoststatus fest.

## Einschränkungen und Restrisiko

Die Fixture bildet das NGINX-Listenlayout mit minimalen Typen ab und beweist nicht, dass jeder Aufrufer den Helfer korrekt verwendet. Die früheren Prüfungen der Aufrufer-Schreibweise entfallen bewusst; Aufrufer-/Adoptionsprüfungen und echte Hostabnahme benötigen getrennte Evidenz. Die Nutzung der kompakten Readiness im Parent bleibt an die Framework-Integration und die erforderliche Abnahme des Sechs-Routen-Kerns gebunden. Der Geltungsbereich der Apache-H2-Fixture schließt das libcurl-abhängige Request-Body-Phase-2-Szenario aus.

## Integrationsbedingungen

Die Parent-Integration muss den vorgesehenen Submodule-Update-Workflow und ihren eigenen Abnahmeprozess verwenden. Bestehende Owner-Generatoren bestimmen Quellbindungen und Spezialistenarchiv. Dieser Quelldatensatz enthält weder einen Ausführungsbericht noch eine Aussage zum Merge-Status.

