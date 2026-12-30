# Change Record: CR-20261230-ci-origin-contracts

**Sprache:** [English](CR-20261230-ci-origin-contracts.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | CR-20261230-ci-origin-contracts |
| Datum (UTC) | 2026-12-30 |
| Basisrevision | `df014d3b0c6da8a3a06de2eaffbe4319b67fc59a` |

## Motivation und Problemstellung

Der unabhängige Parent verwendet seine neue Repository-Identität, workflowgebundene Analyseunterstützung und `main`. Bestehende CI-Verträge beschreiben noch das frühere Quelllayout. Generierten deutschen Quelldokumenten fehlt außerdem der Begleithinweis für die vorhandene Zweisprachigkeitsprüfung.

## Betroffene Komponenten und Sicherheitsgrenzen

Framework-eigene Workflow-Inspektion, kopierte Pin-Fixtures, CI-Regressionsverträge und die Erzeugung von Quelldokumentation ändern sich. Der Parent-Synchronisierer ist eine getrennte Abhängigkeit. MRTS bleibt schreibgeschützt im organisatorischen Umfang und nicht initialisiert.

## Akzeptanzkriterien

Die beiden vollständigen festen Repository-Identitäten erkennen, exakte unveränderliche Pins und geschlossene Workflow-Zulassung erhalten sowie aktuelle Analyseprojektbindungen und Tokengrenzen prüfen. Den erforderlichen deutschen Hinweis über den Generator ergänzen. Automatische Testauswahl und unabhängige Analysegates erhalten.

## Untersuchte Alternativen

Bestehende Validatoren erhalten und deren Quellmodelle aktualisieren. Ein vollständiger älterer Testsnapshot würde spätere Regressionen für Go-Versionen und Repository-Identitäten verlieren. Deaktivierte Tokenprüfungen oder beliebige Actions desselben Eigentümers würden die beabsichtigte Grenze aufheben.

## Implementierungsentscheidung

Vorbereitete Sonar-Kontrollen selektiv übernehmen. Vollständige normalisierte Workflows erst nach semantischen Kontrollen und einem unabhängigen eigentümergeführten Quellvergleich binden. Die native Scannerzulassung verlangt den vollständigen festen Schritt im exakten nativen Workflow und Job; andere tokenführende Rollen behalten den bestehenden eingefrorenen Vertrag. Kopierte Support-Pins folgen gewöhnlichen Integrationsrevisionen, während eingefrorene Anbieter-Pins getrennt bleiben. Den deutschen Begleithinweis als Lesertext erzeugen, damit bestehende Ausgaben bei fehlendem Hinweis erneuert werden.

## Geänderte Dateien und Tests

Betroffen sind `workflow_sources.py`, dessen Adapterregressionen, CI-Sicherheits- und Pin-Synchronisierungsverträge, die kopierte SHA-Fixture, der Fallmatrixgenerator und seine Regressionen. Betroffene eigentümergenerierte Quelldokumente und Inventar-/Archivbindungen werden erneuert. Dieser Record wird als EN/DE-Paar gepflegt.

## Befehle und Ergebnisse

Fokussierte Sonar- und Wartungsverträge, vollständige CI-Sicherheitsverträge, sämtliche Pin-Synchronisierermethoden, Workflow-Quellregressionen, Generatorregressionen, die vollständige Parent-Link-/EN/DE-Prüfung und Framework-Records bestehen im privaten nativen Prüfbereich. Die Pin-Methoden behalten den aktiven globalen Secrets-Hook; nur abgebrochene Fixture-Commits erhalten ein größeres begrenztes Zeitfenster. Quelldokumente und Inventar-/Archivbindungen entstehen eigentümergeführt bei unveränderter automatischer Auswahl. Abschließende Source-Secrets-, Record-/Link- und Working-Diff-Prüfungen bestehen. Gepinntes Ruff fügt keine Diagnosen hinzu; unveränderte Bestandsdiagnosen bleiben ausgewiesen. Aktuelle Hosted-Prüfungen sind nach der Veröffentlichung erforderlich. Logs und Belege bleiben extern.

## Sicherheitsauswirkung

Der native Scanner wird als exakt geprüfter Datensatz zugelassen, einschließlich Anbieter, Umgebung, Konfigurationsquelle, Projekt- und SCM-Argumenten. Doppelte Scanner, andere Anbieter, zusätzliche Umgebungsfelder, geänderte Argumente sowie falsche Workflow-/Job-Identitäten werden abgelehnt. Projektfreigaben, Same-Repository-Guards, späte Zugangsdaten, Quellumfang und Quality Gates bleiben erforderlich.

## Dokumentation und Runtime-Evidenz

Generierte Dokumentation beschreibt ausschließlich Quelldefinitionen. Sie enthält keine gemessenen Laufresultate und belegt keine Connector-Hostunterstützung. Parent-Dokumentation und dessen eigene Framework-Übergabe bleiben getrennte Lieferungen.

## Nicht ausgeführte Prüfungen

Hosted-Prüfungen benötigen den veröffentlichten Commit und laufen für dessen exakten Head. Connector-Laufzeit-, Transport-, Sanitizer- und Release-Prüfungen liegen außerhalb dieser Framework-Wartung.

## Einschränkungen und Restrisiko

Die Parent-Integration benötigt die separat geprüfte Synchronisiererkorrektur, die offizielle Framework-main-Auswahl und exakte Kandidatenprüfungen. Bestandene statische Workflow-Inspektion belegt weder die Ausführung aller nativen Analyseziele noch Produktionsreife.

## Finaler Diff- und Review-Status

Der abgegrenzte Quellstand und die generierten Ausgaben bestehen die native abschließende Zulassung. Die Lieferung erfolgt als getrennte Framework-PR; exakte aktuelle Hosted-Prüfungen müssen vor der Integration bestehen. Dieser Framework-Commit enthält keine Parent-Gitlink- oder MRTS-Änderung.
