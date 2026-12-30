# CI-Kompatibilität auf der Sonar-Migrationsbasis

**Sprache:** Deutsch | [English](20261229-01-ci-compatibility-on-sonar.md)

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | 20261229-01-ci-compatibility-on-sonar |
| UTC-Datum | 2026-12-29 |
| Framework-Basisrevision | fb73036cf66b0389609fbe83144a3196de47a819 |
| Issue oder Pull Request | Framework-Lieferbranch `codex/framework-ci-compatible-sonar` |

## Motivation und Problemstellung

Die Korrekturen für Repository-Ursprünge und vollständige Go-Modulversionen
entstanden auf einer anderen Basis als die Sonar-Migration. Diese Zusammenführung
stellt beide Verhaltensweisen zusammen bereit und erhält den migrierten Scanner.

## Betroffene Komponenten und Sicherheitsgrenzen

Geändert werden die Framework-Komposition von Workflow-Quellen und die Tests des
Abhängigkeitsvertrags. Parent-Implementierungen, Parent-Gitlink und MRTS bleiben
getrennte Liefereinheiten. Unveränderliche Sonar-Payload, Scannerzulassung und
Runtime-Vertrag bleiben exakt erhalten.

## Akzeptanzkriterien

Beide benannten Framework-Ursprünge lösen dieselbe gepinnte gewöhnliche Testquelle
auf. Falsche Revisionen, fremde Pfade sowie Änderungen von Ausführung oder
Berechtigungen werden weiterhin abgelehnt. Go-Anforderungen behalten ihre
vollständige Versionsidentität. Automatische Testauswahl und bestehende
Quellbindungen bleiben konsistent.

## Untersuchte Alternativen

Ein Ersetzen des Sonar-Branches durch den älteren Kompatibilitätsbranch würde die
Migration verlieren. Eine Änderung des Parent-Gitlinks würde Liefereinheiten
vermischen. Die begrenzte Framework-Zusammenführung erhält die geprüften
Verhaltensweisen beider Quellstände.

## Implementierungsentscheidung

Das aktuelle Repository bleibt der primäre Ursprung; das frühere Repository wird
als geschlossener Alias für gewöhnliche Action- und Reusable-Workflow-Komposition
ergänzt. Die exakten Sonar-Rollenprüfungen bleiben erhalten. Go-Modulversionen
werden einschließlich Prerelease-Anteilen verglichen; Sicherheitsuntergrenzen
verlangen weiterhin stabile Versionen.

Die Zulassung von Runtime-Schritten bleibt in einem eigenen kleinen Helfer,
damit die Komposition gewöhnlicher Action-Schritte lesbar bleibt. Die exakte
Owner-Zuordnung, Workflow-Identität und der geprüfte Runtime-Vertrag bleiben
erhalten. Der Aufruf erfolgt vor der Action-Erweiterung, auch bei Jobs ohne
Framework-Action-Aufruf.
Eine Konstante vereinheitlicht den unveränderten Sonar-Workflow-Dateinamen
beim Laden der Payload und bei den Zulassungsprüfungen.

## Geänderte Dateien und Tests

`modsecurity_test_framework/workflow_sources.py` erkennt beide expliziten Ursprünge.
`tests/connector_adapter/test_workflow_sources.py` prüft den früheren Ursprung
einschließlich Ablehnung geänderter Pins, Pfade, Ausführung und Berechtigungen.
`connector_suite/modsecurity_connector_tests/test_ci_security_workflows.py`
erhält vollständige Modulidentitäten. Native Owner-Werkzeuge erzeugen bestehende
Inventarbindungen und das Definitionsarchiv neu, ohne Definitionen zu aktivieren.
Eine On-Demand-Regression lehnt falsch platzierte Runtime-Marker und
tokenführende Schritte mit falschen Workflow-/Job-Identitäten sowie
unvollständigen geprüften Runtime-Strukturen ab.

## Befehle und Ergebnisse

Die Framework-eigene Python-Umgebung führte Workflow-Quellregressionen und gezielte
Go-Anforderungsprüfungen erfolgreich aus. Der vollständige aktuelle Framework-
Sonar-Vertrag und gezielte Negativmutationen bestanden ebenfalls. Repositoryweite
Prüfungen undefinierter Namen und unbenutzter Importe, native Inventar-/Archivchecks
und `git diff --check` bestanden. Ausgaben liegen außerhalb des Repositories.
Die Parent-Integration bleibt eine getrennte Voraussetzung dieser Lieferung.
Die gezielten Workflow-Quell- und vollständigen Runtime-Vertragsprüfungen decken
auch die Auslagerung des Zulassungshelfers und seine unveränderte Ablehnung ab.

## Sicherheitsauswirkung

Bereits veröffentlichte Kompatibilitätskorrekturen werden zusammengeführt. Es
werden keine Scannerunterdrückung, erweiterten Berechtigungen, Änderungen des
Secret-Transports oder neuen Sicherheitsbehebungen eingeführt. Bestehende Prüfungen
unveränderlicher Quellen und der Ausführung bleiben wirksam. Die Runtime-Sicherheit
der Connectoren ist nicht Teil dieser reinen Framework-Änderung.

## Dokumentation und Runtime-Evidenz

Dieser zweisprachige Change Record beschreibt Zusammenführung und Liefergrenze.
Es werden keine Connector-Runtime-, Leistungs- oder Produktionsnachweise abgelegt.

## Nicht ausgeführte Prüfungen

Zusammenführung und Auslagerung des Zulassungshelfers werden in Framework-PR #6
verfolgt. Eine entfernte CI-/Sonar-Analyse der anschließenden Bereinigung der
Dateinamenskonstante benötigt noch ihre Veröffentlichung. Connector-Hostabnahme und Parent-Submodulintegration
erfordern getrennte Arbeit.

## Einschränkungen und Restrisiko

Gezielte Framework-Prüfungen bestätigen weder Parent-Workflows noch Connector-
Verhalten. Parent-Migration und dedizierte Submodulübergabe bleiben unabhängige
Lieferabhängigkeiten. Die Zusammenführung erlaubt keine Integration oder Freigabe.

## Finaler Diff- und Review-Status

Begrenzter Quell-Diff und nativ erzeugte Metadaten wurden privat geprüft. Die aktive
Auswahl ist unverändert. Eine Integration benötigt eine gesonderte Freigabe;
Lieferrevision und entfernte Prüfungen werden im Framework-Pull-Request verfolgt.
