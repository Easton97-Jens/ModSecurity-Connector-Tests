# CR-20261227-remove-rtk-integration

**Sprache:** Deutsch | [English](CR-20261227-remove-rtk-integration.md)

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | CR-20261227-remove-rtk-integration |
| Datum (UTC) | 2026-12-27 |
| Basis-Revision | a91e1bcb4744e4f5f9f289d21a73c4a3e1c1780a |

## Motivation und Problemstellung

Den verpflichtenden lokalen Befehlsproxy auf Nutzerwunsch entfernen.

## Betroffene Komponenten und Sicherheitsgrenzen

Framework-lokale Befehlsausführung und die unter geänderten Dateien und Tests aufgeführten Pfade. Die Implementierung erhält die Parent- und MRTS-Gitlink-Grenzen.

## Akzeptanzkriterien

Keine aktive Wrapper-Pflicht oder Befehlsabhängigkeit in den geänderten Dateien; Repository-Grenzen erhalten.

## Untersuchte Alternativen

Im ursprünglichen Lieferrecord nicht gesondert dokumentiert.

## Implementierungsentscheidung

Native Befehle direkt starten, Argumentindizes und PID-Erwartungen für direkte Prozesse anpassen, aktuell erzeugte Traefik-Treiberkopien normalisieren und originale Capture-Objekte erhalten; den exakten Helper-Digest aktualisieren. Ohne Parent- oder MRTS-Gitlink-Änderungen liefern.

## Geänderte Dateien und Tests

`AGENTS.md`, `.codex/`, `connector_suite/`, `modsecurity_test_framework/haproxy_h2_bundle.py`, `docs/`.

## Befehle und Ergebnisse

Frühere Entwicklungsprüfungen: Python-Syntax, Diff-Hygiene und Parent-Strukturprüfung bestanden; gezielte Framework-Tests im ursprünglichen Worktree bestanden. Für diesen Upload keine Prüfungen wiederholt.

## Sicherheitsauswirkung

Der Nutzer hat den Upload ausdrücklich ohne Prüfungen autorisiert, nachdem der SSH-Secrets-Scanner nicht erreichbar war (Exit 255). Lokale Commit-/Push-Hooks werden nur für diese Lieferbefehle ausgelassen; dauerhafte Sicherheits- und CI-Konfiguration bleibt unverändert.

## Dokumentation und Runtime-Evidenz

Keine neue Host-Ausführung oder Runtime-Abnahme dieses exakten Commits.

## Nicht ausgeführte Prüfungen

Für diesen Upload keine neue Secrets-Prüfung, Tests, Builds, Lint- oder CI-/Quality-Gate-Verifikation gemäß ausdrücklicher aktueller Nutzeranweisung.

## Einschränkungen und Restrisiko

MRTS bleibt schreibgeschützt. Historische Capture-Objekte und frühere Berichte bleiben erhalten. Die Framework-Strukturprüfung ist durch fehlende lokale Konfiguration blockiert; die Parent-Vererbungsprüfung meldet eine bestehende sachfremde Phase-4-Digest-Abweichung.

Die Lieferung ist ungeprüft; weder Merge noch integrierte Parent-/Framework-Abnahme werden behauptet.

## Finaler Diff- und Review-Status

Auftragsbezogene Änderungen in einem separaten Liefer-Worktree isoliert. Vorhandene sachfremde Änderungen bleiben im ursprünglichen Checkout. Upload auf einen neuen Aufgabenbranch; kein Merge autorisiert.

