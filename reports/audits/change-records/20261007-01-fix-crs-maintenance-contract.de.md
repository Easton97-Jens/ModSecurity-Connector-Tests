# Change Record

**Sprache:** [English](20261007-01-fix-crs-maintenance-contract.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | `20261007-01-fix-crs-maintenance-contract` |
| UTC-Datum | 2026-10-07 |
| Framework-Basisrevision | `dd637f30b249e92274290df9c8507694a29874d9` |
| Issue oder Pull Request | [Framework PR #136](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/136) |

## Motivation und Problemstellung
Das CRS-Update auf v4.30.0 synchronisierte die kanonischen Pins, Fixture und
Schemas korrekt. Die Prüfung vor der
Veröffentlichung automatischer Wartungs-PRs führte diese Testsuite nicht aus.
Die native Gesamtprüfung zeigte danach eine zweite fehlende abgeleitete Ansicht:
Der öffentliche Paketkatalog enthielt noch die vorherige CRS-Provenienz.

## Betroffene Komponenten und Sicherheitsgrenzen

Framework-Vertragstests und die Kandidatenprüfung in
`.github/workflows/check-common-versions.yml` sowie deren exaktes geprüftes
Skriptprofil in `ci/checks/security/check-ci-security-contract.py`, die kanonische
Orchestrierung generierter Ansichten und der Paketkatalog. Provenienzprüfung,
Publisher-Permissions, Action-Pins und exakte Veröffentlichungspfadkontrollen
bleiben erhalten.
Parent-Gitlink und MRTS werden nicht geändert.

## Akzeptanzkriterien

- Der ursprüngliche Fehler wird reproduziert und durch den Testfix behoben.
- Ein weiterer synthetischer CRS-Wechsel besteht die gesamte portable Suite
  nach Synchronisierung; veraltete Fixture- und Schema-Daten werden abgewiesen.
- Der öffentliche Paketkatalog folgt der synchronisierten CRS-Fixture und wird
  mit den anderen generierten Ansichten geprüft, veröffentlicht und bei Fehlern
  wiederhergestellt.
- Fehler dieser Suite verhindern `validated=true` vor der Veröffentlichung.
- Relevante lokale Prüfungen und die CI des neuen PR-Heads werden dokumentiert.

## Untersuchte Alternativen

Neue historische Literale würden beim nächsten Update erneut veralten.
Das Entfernen der Provenienzprüfung würde eine gültige Kontrolle schwächen.

## Implementierungsentscheidung

Die Erwartungen folgen den geprüften Pins aus `ci/lib/common.sh`. Jede
vorhandene CRS-Schemakonstante wird dagegen geprüft. Der Offline-Regressionstest
ändert Tag, Commit und Prüfsumme in einer isolierten Kopie und verwendet den
echten Synchronisierer sowie alle 29 portablen Vertragstests. Zusätzliche
Negativkontrollen erkennen fehlende Synchronisierung und Schema-Drift.
Die Kandidatenprüfung führt die Suite unter `set -euo pipefail` vor
`validated=true` aus; ein Workflowtest prüft diese Reihenfolge.
Der CI-Sicherheitsvertrag vergleicht das Skript weiterhin exakt mit dem
geprüften Profil, das die zusätzliche Suite enthält.
Die kanonische Wartung erzeugt und prüft den öffentlichen Katalog nach der
CRS-Synchronisierung. Nur dessen exakter generierter Pfad wird in die bestehenden
Kandidaten- und Publisher-Allowlists sowie Transaktionssicherungen aufgenommen.
Die Regression weist einen veralteten Katalog ab und prüft die neue
Profilprovenienz. Der Rollback-Test prüft die Wiederherstellung, wenn eine
teilweise erzeugte Katalogansicht bei der Validierung scheitert.

## Geänderte Dateien und Tests

- `.github/workflows/check-common-versions.yml`
- `ci/checks/security/check-ci-security-contract.py`
- `ci/tools/canonical_maintenance.py`
- `modsecurity_test_framework/data/framework-contract-catalog.json`
- `docs/framework-contract-api.md` und die deutsche Begleitdatei
- `tests/ci_security/test_canonical_maintenance.py`
- `tests/ci_security/test_five_connector_with_crs_no_mrts_contract.py`
- `tests/ci_security/test_sync_crs_contract_views.py`
- `tests/ci_security/test_unified_common_maintenance_workflow.py`
- `tests/ci_security/test_ci_security_contract.py`
- dieser englisch/deutsche Change Record

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

## Sicherheitsauswirkung

Keine Security-Remediation; vorhandene Kontrollen bleiben aktiv. Die zusätzliche
Prüfung verhindert die Veröffentlichung eines fehlerhaften Kandidaten.

## Dokumentation und Runtime-Evidenz

Dieser gepaarte Record dokumentiert die Korrektur. Es wird keine neue
Connector- oder Lifecycle-Runtime-Evidenz erhoben oder daraus abgeleitet.

## Nicht ausgeführte Prüfungen

Lokales Pyright ist wegen fehlendem Node.js nicht ausführbar. Die CI führt
Pyright mit dem kanonischen Node.js aus. Lokales Python ist 3.14.7; die CI
prüft separat mit der kanonischen Version 3.14.8.

## Einschränkungen und Restrisiko
Nach Neuerzeugung bestehen das API-Target und die
fortgesetzten nativen Prüfungen; Die neue PR-Head-CI steht bei Commit-Vorbereitung
noch aus. Die Wartungs-Allowlist ergänzt nur den abgeleiteten
Katalog; manuelle Test-/Recordänderungen bleiben außerhalb. Kein Merge oder
Parent-Gitlink-Update ist autorisiert.

## Finaler Diff- und Review-Status
Der finale eingegrenzte Diff und die exakten geprüften Workflow-Hashes wurden
unabhängig ohne wesentliche Findings geprüft. Die Korrektur wird als normaler Folgecommit
für PR #136 vorbereitet; aktuelle Head-gebundene CI-Evidenz wird im PR und
Ausführungsplan ergänzt.
Dieser Change Record enthält keine Secrets oder sensiblen Rohdaten.
