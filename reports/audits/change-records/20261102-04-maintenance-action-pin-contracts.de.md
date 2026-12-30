# Kanonische Action-Pins in Maintenance-Vertragstests

**Sprache:** [English](20261102-04-maintenance-action-pin-contracts.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | 20261102-04-maintenance-action-pin-contracts |
| UTC-Datum | 2026-11-02 |
| Framework-Basisrevision | 92bd63630e0593e51b7a248bcfe1dd37fcefc518 |
| Issue oder Pull Request | Folgeänderung zu Actions-Run 41453911536, Job 125307348645; bei Dokumentationsübergabe noch kein neuer PR zugewiesen |

## Motivation und Problemstellung
Der Maintenance-Kandidat wandte alle 43 kanonischen Updates erfolgreich an; Die vorherige Maintenance-Reparatur war
an dieser Basis bereits gemergt. Diese Folgeänderung korrigiert den Testvertrag
für legitime, geprüfte Aktualisierungen kanonischer Pins.

## Betroffene Komponenten und Sicherheitsgrenzen

Framework-CI-Vertragstests validieren Identitäten und unveränderliche Commits von
`actions/upload-artifact`, `actions/download-artifact`, `actions/checkout` und
`actions/setup-python`. Diese Änderung verändert keine kanonischen Pins,
Workflows, Abhängigkeitsversionen, Berechtigungen, Artefaktbindungen oder
Runtime-Verhalten. Parent-Quellcode und dessen Framework-Gitlink bleiben
unverändert; MRTS bleibt unverändert und wurde für den Replay nicht initialisiert.

## Akzeptanzkriterien

Kanonische alte und aktualisierte Commits bestehen ohne Anpassung erwarteter
SHA-Literale. Veränderliche, fehlerhafte, fremde oder nichtkanonische Referenzen
scheitern. Eine gleichzeitige fremde Repository-Identität in kanonischen Daten
und Workflow muss scheitern. Portable Workflow-Prüfungen wählen genau einen
erwarteten benannten Schritt in `portable-contract`. Der exakte ursprüngliche
Update-Plan wird offline angewandt, die beiden ursprünglichen Fehler werden vor
dem Fix reproduziert und alle vier ursprünglichen Kandidaten-Testmodule bestehen
danach. Generierte Ansichten bleiben über ihren nativen Generator synchron.

## Untersuchte Alternativen

Die vier Literale durch heutige Commits zu ersetzen würde den Fehler beim
nächsten Update wiederholen. Jede 40-stellige SHA zu akzeptieren würde die
kanonische Gleichheit aufgeben. Erwartetes Repository und Commit aus derselben
veränderlichen Quelle zu lesen würde einem fremden Repository die Prüfung
erlauben. Der gewählte Helper behält feste Repository-Identitäten bei und liest
den kanonischen Commit unabhängig davon.

## Implementierungsentscheidung

`assert_canonical_action_pin` verwendet den vorhandenen, nicht ausführenden
Reader `load_canonical_ci_pins`, prüft das feste erwartete Repository, verlangt
einen kleingeschriebenen 40-Hex-Commit und vergleicht den vollständigen
`uses`-Wert mit `repository@commit`. YAML-Parsing bindet checkout/setup-python
an ihre exakt benannten Schritte im vorgesehenen Job. Bestehende
Sicherheits-Assertions, Berechtigungen, aufrufergebundene Artefaktnamen, Pfade
und nachgelagerte Kontrollen bleiben erhalten.

## Geänderte Dateien und Tests

- `tests/ci_security/workflow_contract_test_support.py`: gemeinsame Assertion für kanonische Pins.
- `tests/ci_security/test_unified_common_maintenance_workflow.py`: upload/download-Assertions und drei Regressionsmethoden mit 19 Unterfällen: zwei legitime Commits, neun ungültige Workflow-Referenzen und acht ungültige kanonische Tupel einschließlich gleichzeitiger fremder Quell-/Workflow-Identität.
- `tests/ci_security/test_five_connector_with_crs_no_mrts_contract.py`: YAML-basierte checkout/setup-python-Assertions mit Prüfung eindeutiger benannter Schritte.
- `connector_suite/reports/testing/test-selection-archive.generated.json`: native Aktualisierung des generierten Archivs: zwei betroffene Testquell-Hashes, drei neue On-demand-Test-IDs und Anzahl 8034 → 8037; source/evidence/native/extraction/case-Flags bleiben unverändert. `active-cases.json` ist byteidentisch.
- Dieses englisch/deutsche Change-Record-Paar.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

Vorhandene Befehlsbeispiele ohne aufgezeichnete Resultate:

```sh
env ON_DEMAND_TESTS=1 FRAMEWORK_ROOT="$FRAMEWORK_ROOT" TEST_ROOT="$FRAMEWORK_ROOT" PYTHONPATH="$FRAMEWORK_ROOT:$FRAMEWORK_ROOT/connector_suite" PYTHONPYCACHEPREFIX="$EXTERNAL_CACHE" TMPDIR="$EXTERNAL_TMP" "$FRAMEWORK_PYTHON" -m unittest tests.ci_security.test_unified_common_maintenance_workflow.CanonicalActionPinAssertionTests tests.ci_security.test_unified_common_maintenance_workflow.UnifiedCommonMaintenanceWorkflowTests.test_caller_bound_plan_artifact_is_uploaded_once_and_consumed_by_downstream_jobs tests.ci_security.test_five_connector_with_crs_no_mrts_contract.FiveConnectorWorkflowSecurityContractTest.test_workflow_is_a_read_only_portable_contract_gate -v
```

```sh
"$FRAMEWORK_PYTHON" -m unittest -v tests.ci_security.test_unified_common_maintenance_workflow tests.security_regression.test_common_version_descriptor_series tests.security_regression.test_runtime_component_lock tests.ci_security.test_five_connector_with_crs_no_mrts_contract
```

## Sicherheitsauswirkung

Dies repariert die Aktualität der Maintenance-Tests unter Erhalt der
Supply-Chain-Kontrollen; es wird keine neu behobene ausnutzbare Schwachstelle
behauptet. Negative Abdeckung verwirft veränderliche Tags,
kurze/nichthexadezimale/großgeschriebene/abweichende Commits, fremde/verschachtelte
Repositories, nachgestellte Zeilenumbrüche, fehlende Werte und ungültige
kanonische Identitäten. Der gleichzeitige fremde Quell-/Workflow-Fall verhindert,
dass passende nicht vertrauenswürdige Identitäten einander validieren. Bestehende
Artefakt- und Workflow-Sicherheitsbindungen bleiben unverändert.

## Dokumentation und Runtime-Evidenz

Nur dieses leserorientierte Change-Record-Paar wird ergänzt. Native generierte
Ausgabe wurde über ihren Generator aktualisiert. Die Evidenz umfasst statische
Verträge und lokale Offline-Subprozesse. Kein live veröffentlichender Workflow
wurde ausgelöst; kein Connector-Host-, I12-, Runtime-Matrix- oder gehosteter
Veröffentlichungserfolg wird behauptet.

## Nicht ausgeführte Prüfungen

Gehostete PR-Prüfungen und anwendbare Quality Gates einschließlich Sonar
benötigen separate Delivery-Evidenz; hier wird kein Remote-Ergebnis behauptet.
Connector-Builds/Runtime-Matrizen liegen außerhalb dieser reinen Testkorrektur;
live Veröffentlichung wurde bewusst nicht ausgeführt.

## Einschränkungen und Restrisiko

Der Offline-Replay belegt weder Upstream-Verfügbarkeit noch Timing gehosteter
Runner oder Veröffentlichungserfolg. Das FIFO-Ergebnis hing von der belegten
lokalen Cachekorrektur ab; aufbewahrte ursprüngliche Fehler machen diese
Umgebungsbedingung sichtbar. Die Prüfung kanonischer Pins bleibt eine separate
Voraussetzung. Keine Validierung oder Sicherheitskontrolle wurde gelockert.

## Finaler Diff- und Review-Status
Ein unabhängiges Read-only-Review der drei Codedateien ergab keine Findings.
Der Diff des generierten Archivs wurde gegen sein Quellinventar geprüft; nur
die erwarteten Hashes, neuen IDs und die Anzahl änderten sich.
Keine Secrets, sensiblen Rohlogs, Zugangsdaten oder vollständigen
Umgebungswerte sind enthalten.
Dieses Record behauptet keinen neuen Commit, Push, PR, Merge oder
gehosteten Erfolg.
