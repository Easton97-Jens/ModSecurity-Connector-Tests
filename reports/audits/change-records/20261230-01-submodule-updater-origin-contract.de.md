# Repository-Identitätsvertrag des Submodul-Updaters

**Sprache:** [English](20261230-01-submodule-updater-origin-contract.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | 20261230-01-submodule-updater-origin-contract |
| UTC-Datum | 2026-12-30 |
| Framework-Basisrevision | `f21c9332719d2fad3d697850e3bfbcb27e1c66fa` |
| Issue oder Pull Request | `codex/submodule-origin-contract-v19` |

## Motivation und Problemstellung

Der wiederverwendbare Updater-Vertrag und die lokalen Git-Fixtures setzten den ursprünglichen Repositorybranch voraus. Die unabhängigen Repositories benötigen ihre eigene feste Identität bei erhaltener Kompatibilität der ursprünglichen Caller.

## Betroffene Komponenten und Sicherheitsgrenzen

Framework-Workflowvalidierung und Aufbau lokaler Git-Fixtures ändern sich. Parent-Workflowlieferung, dessen Framework-Gitlink und MRTS bleiben getrennte Eigentumsgrenzen.

## Akzeptanzkriterien

Nur die vollständige ursprüngliche oder unabhängige Repository-Identität annehmen. Gemischte oder fremde Identitätswerte ablehnen. Fixturebranches und Refs aus konfiguriertem `DEFAULT_BRANCH` und `SUBMODULE_REF` ableiten; bestehende Ablehnungsfälle für Autoren, Abstammung und PR-Zustand erhalten. Defaultauswahl beibehalten.

## Untersuchte Alternativen

Eine einzelne umbenannte Identität und ein wiederverwendbares geschlossenes Register wurden geprüft. Das geschlossene Register erhält die ursprünglichen Caller und bildet den unabhängigen Ursprung ausdrücklich ab.

## Implementierungsentscheidung

Erwartete exakte Guardausdrücke aus einem festen Identitätsregister ableiten. Kandidatentext prüfen, ohne ihn umzuschreiben. Lokale Git-Historien und PR-Fixtures mit ihrem konfigurierten Branch aufbauen. Bestehende Testidentitäten erhalten und die neue Repositorypaar-Regression auf Abruf belassen.

## Geänderte Dateien und Tests

- `connector_suite/modsecurity_connector_tests/test_ci_security_workflows.py`
- `connector_suite/modsecurity_connector_tests/test_update_submodules_local_git.py`
- `connector_suite/config/testing/active-cases.json`
- `connector_suite/reports/testing/test-selection-archive.generated.json`
- `reports/audits/change-records/20261230-01-submodule-updater-origin-contract.md`
- `reports/audits/change-records/20261230-01-submodule-updater-origin-contract.de.md`

## Befehle und Ergebnisse

Mit expliziten Parent-/Framework-Checkouts führte Framework-eigenes Python die folgenden Regressionen für beide Workflow-Identitäten erfolgreich aus. Native Owner erneuerten nur bestehende Digestplätze und das erhaltene Definitionsarchiv; Auswahlfelder blieben identisch. Secret-Scan ausgewählter Quellen und Whitespaceprüfungen wurden erfolgreich abgeschlossen. Ausgaben bleiben außerhalb des Repositorys.

```sh
ON_DEMAND_TESTS=1 python -m unittest -v \
  modsecurity_connector_tests.test_ci_security_workflows.CiSecurityWorkflowTest.test_submodule_updater_keeps_complete_repository_identity_pairs \
  modsecurity_connector_tests.test_ci_security_workflows.CiSecurityWorkflowTest.test_update_submodules_separates_validation_from_publishing \
  modsecurity_connector_tests.test_update_submodules_local_git
```

```sh
python connector_suite/modsecurity_connector_ci/tools/update-inventory-bindings.py --apply
python connector_suite/modsecurity_connector_ci/tools/update-inventory-bindings.py --check
python connector_suite/modsecurity_connector_ci/tools/update-test-archive.py
python connector_suite/modsecurity_connector_ci/tools/update-test-archive.py --check
git diff --check
```

## Sicherheitsauswirkung

Der feste Repository-Zulassungsvertrag bleibt geschlossen. Falsche Refs, fremde Repositories, veränderte PR-Autoren, ungültige Abstammung und Publisherzustandsänderungen werden in den bestehenden Regressionen weiter abgelehnt. Echte GitHub-Veröffentlichung wurde nicht ausgeführt.

## Dokumentation und Runtime-Evidenz

Dieses zweisprachige Recordpaar beschreibt die Framework-Validierungsänderung. Es fügt keine Connector-Host-, Leistungs- oder Produktionsnachweise hinzu. Ausführungsdaten bleiben außerhalb der Versionsverwaltung.

## Nicht ausgeführte Prüfungen

Gehostete CI und Sonar dieses privaten Kandidaten benötigen die freigegebene Veröffentlichung. Echte GitHub-App-Veröffentlichung und Parent-Submodulintegration wurden nicht durchgeführt.

## Einschränkungen und Restrisiko

Lokale Fixtures qualifizieren das geprüfte Validierungsverhalten. Ein echter Updater benötigt weiterhin seinen geprüften exakten Kandidaten und eine getrennte Parent-Lieferung. Diese Framework-Änderung erlaubt weder Merge noch Änderung eines Parent-Gitlinks.

Das Standardprofil von Ruff behält bestehende `E402`- und `E702`-Diagnosen auf unveränderten Quellzeilen. Ein Basisvergleich bestätigt keine neuen Diagnosen; die getrennten Namens-/Importprüfungen bestehen. Die Stilbereinigung der Basis bleibt von dieser Identitätsmigration getrennt.

## Finaler Diff- und Review-Status

Begrenzte Quellen und native Metadaten werden privat geprüft; Quell-/Basishashes wurden vor der Übernahme verifiziert. Die aktive Auswahl bleibt unverändert. Veröffentlichung und Integration bleiben getrennt freizugebende Aktionen.
