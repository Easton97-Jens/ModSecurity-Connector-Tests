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

Historische Ausführungsbelege gehören in den externen Lieferspeicher. Dieser Quellnachweis erhält den Befehlsausführungs- und Repository-Grenzvertrag ohne gespeicherte Laufergebnisse.

## Sicherheitsauswirkung

Die historische Lieferung nutzte bei nicht verfügbarem Scanner eine vom Nutzer freigegebene einmalige Ausnahme. Diese frühere Ausnahme autorisiert keine Ausnahmen für spätere Arbeit. Dauerhafte Sicherheits- und CI-Kontrollen unterliegen ihren aktuellen Ownern.

## Dokumentation und Runtime-Evidenz

Keine neue Host-Ausführung oder Runtime-Abnahme dieses exakten Commits.

## Nicht ausgeführte Prüfungen

Für diesen Upload keine neue Secrets-Prüfung, Tests, Builds, Lint- oder CI-/Quality-Gate-Verifikation gemäß ausdrücklicher aktueller Nutzeranweisung.

## Einschränkungen und Restrisiko

MRTS bleibt schreibgeschützt. Historische Quell-Capture-Objekte behalten ihre Herkunftsbindung. Strukturkonfiguration und geerbte Digestprüfungen bleiben unabhängige Abnahmeanforderungen; Ausführungsbeobachtungen gehören in den externen Lieferspeicher.

Die Lieferung ist ungeprüft; weder Merge noch integrierte Parent-/Framework-Abnahme werden behauptet.

## Finaler Diff- und Review-Status

Auftragsbezogene Änderungen in einem separaten Liefer-Worktree isoliert. Vorhandene sachfremde Änderungen bleiben im ursprünglichen Checkout. Upload auf einen neuen Aufgabenbranch; kein Merge autorisiert.

