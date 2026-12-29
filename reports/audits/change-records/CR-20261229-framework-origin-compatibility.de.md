# Kompatibilität der Framework-Workflow-Ursprünge

**Sprache:** Deutsch | [English](CR-20261229-framework-origin-compatibility.md)

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | CR-20261229-framework-origin-compatibility |
| UTC-Datum | 2026-12-29 |
| Framework-Basisrevision | `703716fb0c6e5404ff497bc813d6aeb67ab625d4` |
| Issue oder Pull Request | Eigenständiger Framework-Kandidat; Lieferung wird extern verfolgt |

## Motivation und Problemstellung

Connector-Aufrufer mit `Easton97-Jens/ModSecurity-Connector-Tests/` benötigen
dieselbe Offline-Quelltexterweiterung wie Aufrufer mit
`Easton97-Jens/ModSecurity-test-Framework/`. Andernfalls können Prüfungen nur
den dünnen Aufrufer ohne seine fixierte Action- oder Reusable-Workflow-
Implementierung betrachten.

## Betroffene Komponenten und Sicherheitsgrenzen

Der Framework-Workflow-Leser und seine bestehenden Connector-Adaptertests
verantworten diese Kompatibilitätsänderung. Repository-Namen, Action-Pfade,
Reusable-Workflow-Pfade, Revisionsidentität und Aufruferverträge bleiben
explizite Positivlisten. Die separat eingefrorene private Sonar-Rolle behält
ihre ursprüngliche exakte Identität.

## Akzeptanzkriterien

Beide gewöhnlichen Repository-Identitäten erzeugen dieselbe erweiterte Quelle.
Falsche Revisionen, fremde Pfade, Traversal, übersprungene Ausführung, ungültige
Eingabebindungen und geänderte Rechte geschützter Jobs werden weiter abgelehnt.
Bestehende Ausführungsselektoren und Falldefinitionen bleiben unverändert.

## Untersuchte Alternativen

Eine reine Aufruferänderung lässt Offline-Prüfungen den neuen Ursprung nicht
lesen. Ein beliebiger Owner-Parameter würde die zulässige Quellgrenze erweitern.
Die Übernahme der separaten Sonar-Migration würde unabhängige Lieferungen
koppeln. Zwei feste gewöhnliche Repository-Identitäten erhalten den Vertrag.

## Implementierungsentscheidung

Ein geschlossenes Tupel übernimmt die gewöhnliche Owner-Erkennung und den
Aufbau regulärer Ausdrücke. Exakte Revision und vollständige Aufruferprüfung
bleiben verbindlich. Die von der eingefrorenen Sonar-Rolle verwendete alte
Owner-Konstante bleibt erhalten.

## Geänderte Dateien und Tests

`modsecurity_test_framework/workflow_sources.py` liefert die Zuordnung.
`tests/connector_adapter/test_workflow_sources.py` ergänzt gleichwertige
Action-Erweiterung, abgelehnte Action-/Eingabevarianten, geschützte Erweiterung
und Rechte-Regressionen. Bestehende Tests bleiben erhalten.

Geänderte Aufrufereingaben werden vor dem Bereich der erwarteten Ausnahme
erzeugt, sodass dieser nur die geprüfte Workflow-Erweiterung enthält.

Der Inventar-Maintenance-Owner erneuert nur die zwei bestehenden
Quelldigest-Slots. Der Archivgenerator beschreibt die aktuellen erhaltenen
Definitionen einschließlich früherer Quelländerungen, die im eingecheckten
Archiv fehlten. Er aktiviert keine Spezialtests und protokolliert keinen Lauf.

## Befehle und Ergebnisse

Die Prüfung verwendet das bestehende Workflow-Quelltestmodul,
`update-inventory-bindings.py --check`, `update-test-archive.py --check`, die
Dokumentationsprüfungen des Repositories und `git diff --check`. Tatsächliche
Laufergebnisse, Logs, Messwerte und Lieferbelege bleiben gemäß der
Maintainer-Vorgabe außerhalb dieses Repositories.

## Sicherheitsauswirkung

Die Zuordnung erhält die geschlossenen Quell- und Rechteverträge. Der neue
Repository-Name erlaubt keine zusätzliche private Sonar-Rolle. Dieser Eintrag
behauptet keine Schwachstelle oder Sicherheitsqualifikation zur Laufzeit.

## Dokumentation und Runtime-Evidenz

Dieser englisch/deutsche Eintrag beschreibt den Quelllesevertrag. Connector-
Laufzeitnachweise und Produktionsfreigabe sind eigenständige Anforderungen.
Das Repository enthält hier keine Host-Laufzeitnachweise.

## Nicht ausgeführte Prüfungen

Historische I12-Hostkampagnen, MRTS-Aufgaben und produktive Connector-Abnahme
gehören nicht zu dieser Framework-Kompatibilitätsänderung. Öffentliche CI
wird erst nach separat freigegebener Veröffentlichung bewertet.

## Einschränkungen und Restrisiko

Die Unterstützung des neuen Namens verschiebt weder den Parent-Gitlink noch
veröffentlicht sie eine Callee-Revision oder wählt diese beim Aufrufer aus.
Diese unabhängigen Integrationsentscheidungen bleiben erforderlich. Statische
Archivpflege belegt weder Ausführung noch Bestehen einer Spezialdefinition.

## Finaler Diff- und Review-Status

Der Kandidat liegt auf einem eigenen Framework-Branch. Er integriert nicht
die separate Sonar-Migration. Commit-, Review- und Lieferstatus werden extern
verfolgt; Integration und Parent-Gitlinkänderungen benötigen eigene Befugnisse.
