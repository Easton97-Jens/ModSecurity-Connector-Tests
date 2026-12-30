# Änderungsnachweis

**Sprache:** [English](20261101-01-host-execution-context.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | 20261101-01-host-execution-context |
| UTC-Datum | 2026-11-01 |
| Framework-Basisrevision | d503ddbea1a3b6df7766edc247b0a9886ff10668 |
| Issue oder Pull Request | Record des Implementierungsstands; separate PR-Lieferung und reguläre Master-Integration sind im Folgeauftrag autorisiert. Der Repository-PR enthält den aktuellen Lieferstand. |

## Motivation und Problemstellung

Die Connector-Runtime-Vorbereitung kann UID 0 in einer Sandbox sehen, ohne die für einen realen Root-Master-/Worker-Wechsel nötigen Abbildungen oder Capabilities. Ein Voraussetzungsmangel muss vor dem gewählten Host-Runtime-Start von Connector-Verhalten unterschieden werden.

## Betroffene Komponenten und Sicherheitsgrenzen

Framework-eigener Hostruntime-Preflight, begrenzte Kontextproben, NGINX-Smoke-/Lifecycle- und Envoy-Start-/Runtime-Harness-Einstiegspunkte. Parent-Connector-Implementierung und Promotion bleiben externe Abhängigkeiten. Geschützte Broker-Namespace-/Vertrauensverträge bleiben unverändert. MRTS bleibt schreibgeschützt; ein Parent-Gitlink-Update ist nicht Teil dieser Framework-Änderung.

## Akzeptanzkriterien

Explizite Profilanforderungen erzeugen begrenzte Evidenz je Prüfung; reale Kindprozess-Credentials bestimmen Worker-Datei-/UDS-Proben; fehlende Abbildungen/Capabilities ergeben einen Umgebungsblocker; bestehende Preflight-Evidenz bleibt `runtime_status=NOT_RUN`. EN/DE-Anleitungen beschreiben frische Sitzungsprüfungen und Genehmigungsgrenzen. Runtime-Abschluss benötigt separat beobachtete Host-Evidenz.

## Untersuchte Alternativen

Aus UID 0 abgeleitete Berechtigung, Worker-Zugriffsprüfungen im Elternprozess, fehlende Pfade als belegte Verweigerung, stillschweigende Herabstufung von Root-Master-Profilen und automatisches Verlassen der Sandbox würden den Vertrag schwächen. Der gewählte Ansatz prüft explizite Anforderungen und stoppt, wenn sie fehlen.

## Implementierungsentscheidung

Die bestehende Framework-CLI erhält einen Kontextmodus und explizite Worker-/Root-/chown-/Pfad-/UDS-Anforderungen. Binary-Preflight und Runtime-Aussagen bleiben getrennt. Kindprozesslaufzeit und Metadaten begrenzen, nicht vertrauenswürdige Pfade ablehnen, Zusatzgruppen verifizieren und nur selbst erzeugte Probenartefakte entfernen. Host-Genehmigung pro Befehl bleibt außerhalb des Codes; dauerhafte Dienstkonfiguration bleibt unverändert.

## Geänderte Dateien und Tests

Die Lieferprüfung verlangt außerdem null neue SonarQube-Cloud-Issues und Security Hotspots am endgültigen Head. Der Folgecommit trennt Worker-Auflösung, Pfadoperationen, Kindprozess-Berichtstransport und Anforderungsprüfungen in begrenzte Helper und kombiniert Kontextmanager; Identitäts-, Deny-, Timeout- und Cleanup-Verhalten bleiben erhalten. Befunde werden nicht unterdrückt und Analyseregeln nicht geändert. Die endgültigen Serverzahlen werden anhand der aktuellen PR-Analyse geprüft.

`connector_suite/modsecurity_connector_ci/runtime/common/execution_context.py`, `hostruntime_preflight.py`, `connector_suite/modsecurity_connector_tests/test_execution_context_preflight.py`, NGINX-Smoke-/Lifecycle-Einstiegspunkte und Envoy-Start-/Runtime-Harnesses. Tests prüfen Kindprozessidentität, Schreiben, UDS, realen Worker-Wechsel bei verfügbaren Voraussetzungen, fehlende Capabilities/Abbildungen, Symlinks, Verweigerung, vorhandene Sockets, Timeout/Abholen, geerbten Daemon-Kontext mit setpriv-Launcher und CLI-Evidenzsemantik. Quellenbindung: `connector_suite/config/testing/active-cases.json` behält dieselben Selektoren/Fälle (100 aktive Standardfälle), aktualisiert drei Harness-Digests mit `update-inventory-bindings.py --apply` und bindet die zwei Preflight-Module an fünf betroffene Ausführungen. Die daemon-Launcher-Fixture legt Evidenz nun unter ihrem ausgewählten Testroot statt einem datierten Taskverzeichnis ab. Dokumentation: `docs/host-execution-context.md` und deutsche Begleitdatei sowie dieses Nachweispaar.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

- `make check-bilingual-docs check-doc-links check-change-records PYTHON=<Framework-interpreter> BUILD_ROOT=<task>/private/docs-checks TMP_ROOT=<task>/private/docs-checks/tmp LOG_ROOT=<task>/private/docs-checks/logs`

## Sicherheitsauswirkung

Die Änderung stärkt Voraussetzungenprüfung und Evidenzklassifizierung; sie ist keine Behebung einer validierten Schwachstelle. Sie gewährt keine Host-Privilegien, verändert kein geschütztes Broker-Vertrauen und schwächt keine Isolation privater Pfade. Geheimnisse, Rohpayloads und Umgebungsdumps sind nicht enthalten.

## Dokumentation und Runtime-Evidenz

Die Leitfäden sind über die Framework- und Parent-`.codex/context/index.md` eingebunden. Der Ausführungskontext muss tatsächliche Launcher-/Daemonidentitäten, Readiness, Requestsequenz und Cleanup an denselben ausgewählten Quellen binden. Root und Nonroot bleiben getrennte Rollen. Wiederverwendete Builds benötigen den Abgleich der zugehörigen Produktquellhashes; Hashparität allein belegt weder einen Exact-Head-Neubau noch eine Brokerattestierung. Tatsächliche UID-/Host-/Nachlaufergebnisse gehören in externe Laufartefakte.

## Nicht ausgeführte Prüfungen

Keine gehostete Envoy-Runtime: Es war kein Envoy-Programm verfügbar. Die Hooks erhielten Quell-/Syntaxprüfungen und gemeinsame UDS-Grenzregressionen. Vollständiges Lint/CI, historische Gesamtmatrizen, geschützte Broker und MRTS wurden nicht ausgeführt. Ruff fehlt in der Framework-Umgebung; es wurden keine Pakete installiert. Parent-/Framework-Inheritance meldet weiterhin bestehende unabhängige veraltete Digests/nicht registrierte lokale Policy; der Framework-Konfigurationsprüfung fehlt bereits zuvor `.codex/config.toml`. Die geänderten Parent-Index-/Preflight-Digests wurden aktualisiert und unabhängig geprüft, ohne MRTS-Pins zu verändern.

## Einschränkungen und Restrisiko

Ein Profillabel leitet keine Anforderungen ab. Frische Proben bleiben je tatsächlichem Launcher und Sitzung erforderlich. Der ursprüngliche historische Prozess ist nicht verfügbar; derselbe Namespace-/Capability-Blocker mit nur einer Identität wurde jetzt reproduziert und mit einem genehmigten Hostkontext verglichen. `systemd-detect-virt` meldet in beiden Kontexten KVM und Containerisolation nur in der Befehlssandbox. UDS-Clientproben nutzen nach Fixierung des Serververzeichnisses den tatsächlichen Pfad; ein Preflight belegt weiterhin nicht die pfadspezifische Policy jedes Connector-Programms. Die unabhängige Prüfung entdeckte Traversierungs- und separate UDS-Root-Probleme; diese wurden korrigiert und gezielt getestet. Die abschließende Read-only-Prüfung fand keinen verbleibenden wesentlichen Befund.

## Finaler Diff- und Review-Status
die Änderungen waren uncommittet. Der Folgeauftrag autorisiert Framework-PR-Lieferung und reguläre Integration des exakt geprüften Heads vor einem separaten Connector-Pin-PR. Aktuelle PR-/Head-/CI-/Merge-Fakten stehen in den Repository-PR-Metadaten; historische lokale Beobachtungen oben sind keine CI-Aussagen zum aktuellen Head. MRTS bleibt unverändert und private Runtime-Artefakte sind von der Lieferung ausgeschlossen.
