# Importe und Diagnosen der Komponentenwartung reparieren

**Sprache:** [English](20261102-03-component-maintenance-repair.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | 20261102-03-component-maintenance-repair |
| UTC-Datum | 2026-11-02 |
| Framework-Basisrevision | 67483d5140b531e77c12f8a32252f72bc889f8ee |
| Issue oder Pull Request | Folgearbeit zu Actions-Run 41403875624; Task-Branch codex/component-maintenance-repair-20261102 |

## Motivation und Problemstellung

Der gemeinsame Maintenance-Resolver startet den CRS-View-Synchronizer direkt.
Ohne einen vom Caller gesetzten Importpfad konnte das Skript das Framework-Paket
nicht importieren und blockierte den gesamten Plan. Fehlerdetails fehlten im
Bericht; nach einem fehlgeschlagenen Schritt wurde das Plan-Artefakt übersprungen.

## Betroffene Komponenten und Sicherheitsgrenzen

Framework-eigene Generator-Importe, kanonische Maintenance-Diagnosen und die
Artefaktgrenze des vertrauenswürdigen Workflows. Parent-Quellcode, dessen
Framework-Gitlink und MRTS bleiben unverändert. Upstream-Diagnosetext darf nicht
zu Markdown-Markup oder GitHub-Runner-Kommandos werden.

## Akzeptanzkriterien

Direkte CRS-Prüfungen und Schreibvorgänge funktionieren ohne `PYTHONPATH` aus
einem getrennten Datenverzeichnis. Fehlgeschlagene generierte Prüfungen bewahren
die abschließende Fehlerursache. Berichte enthalten begrenzte, escapte Gründe;
Logs deaktivieren bei deren Ausgabe die Kommandointerpretation. Fehlgeschlagene
Resolver-/Reconciliation-Jobs bewahren ihren Plan desselben Runs, ohne eine
Downstream-Veröffentlichung zu erlauben.

## Untersuchte Alternativen

`PYTHONPATH` ausschließlich im ersten Job zu setzen lässt andere direkte Caller
weiter betroffen. Eine Paketinstallation ergänzt eine unnötige Voraussetzung.
Fehler generierter Prüfungen zu ignorieren würde den bestehenden Vertrag
abschwächen und wurde verworfen.

## Implementierungsentscheidung

Den vertrauenswürdigen Paketpfad unabhängig von `--root` aus dem aufgelösten
Skriptpfad einrichten. Bei fehlgeschlagenen Generatoren die letzte nichtleere
Fehlerzeile bewahren. Begrenzten Diagnosetext escapen und den Bericht zwischen
unvorhersehbaren Stop-/Resume-Markern des Runners ausgeben. Den an Run und Attempt
gebundenen Plan mit `!cancelled()` hochladen; Resolver-Exitcodes, Digest-Prüfungen,
Berechtigungen und Downstream-Gates bleiben erhalten.
Der Security-Checker verlangt den exakten geprüften Resolver-Body-Digest und die
exakte Bedingung zur Fehleraufbewahrung; entfernte Kommandosperren oder geänderte
Artefaktbedingungen bleiben Vertragsverletzungen.

## Geänderte Dateien und Tests

- `ci/tools/sync-crs-contract-views.py` und seine bestehenden Tests mit echten Unterprozessen.
- `ci/tools/canonical_maintenance.py` und `tests/ci_security/test_canonical_maintenance.py`.
- `.github/workflows/check-common-versions.yml` und `tests/ci_security/test_unified_common_maintenance_workflow.py`.
- `ci/checks/security/check-ci-security-contract.py` und `tests/ci_security/test_ci_security_contract.py` binden das geprüfte Workflow-Profil und weisen veränderte Aufbewahrungs-/Kommandosperren ab.
- `docs/github-actions-workflow-security.md` / `docs/github-actions-workflow-security.de.md` und dieses Record-Paar.

Die Importregression entfernt `PYTHONPATH` und läuft aus dem Fixture-Verzeichnis.
Die Diagnoseabdeckung umfasst einen langen Traceback, HTML-/Markdown-/Steuertext
und die Ausführung des Workflow-Berichtsblocks mit fatalem Exit und kommandoartigem Text.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

## Sicherheitsauswirkung

Die Importquelle ist der vertrauenswürdige Skript-Checkout statt der vom Caller
ausgewählten Vertragsdaten. Neu angezeigte Gründe sind begrenzt und escapet; die
Verarbeitung von Log-Kommandos ist während des Berichts deaktiviert. Es wurden
keine Secret-Werte, vollständigen Logs, Credentials oder Payloads ergänzt.
Aufbewahrte Artefakte machen aus einem fehlgeschlagenen Plan keine Erlaubnis
zur Anwendung oder Veröffentlichung.

## Dokumentation und Runtime-Evidenz

Den gepaarten Workflow-Security-Leitfaden und dieses Record-Paar aktualisiert.
Echte lokale Unterprozesse belegen die Importkorrektur. Es wird keine
Connector-Runtime- oder Hosted-Maintenance-Publikationsevidenz behauptet;
ursprünglicher Checkout und Gitlinks bleiben unverändert.

## Nicht ausgeführte Prüfungen

Kein live veröffentlichender Maintenance-Workflow wurde gestartet. Vollständige
Connector-Builds und historische Runtime-Matrizen liegen außerhalb dieser
CI-Helper-Änderung. Hosted-PR-Prüfungen und anwendbare Quality Gates sind
getrennte Delivery-Evidenz.

## Einschränkungen und Restrisiko

Die Verfügbarkeit der Upstream-APIs kann einen Plan weiterhin blockieren. Eine
frühere anonyme Online-Prüfung erreichte ein GitHub-Ratenlimit; deterministische
lokale Prüfungen belegen keine Live-Upstream-Verfügbarkeit oder erfolgreiche
Veröffentlichung. Abgebrochene Runs garantieren keinen Artefakt-Upload.

## Finaler Diff- und Review-Status
Dokumentations-
und Remote-Delivery-Prüfungen werden separat im Task-Plan und PR festgehalten.
Dieser Record behauptet weder Merge, Hosted-Qualifikation noch automatische Veröffentlichung.
