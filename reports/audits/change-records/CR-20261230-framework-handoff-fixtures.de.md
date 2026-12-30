# Change Record: CR-20261230-framework-handoff-fixtures

**Sprache:** [English](CR-20261230-framework-handoff-fixtures.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | CR-20261230-framework-handoff-fixtures |
| Datum (UTC) | 2026-12-30 |
| Basis-Revision | `bd97f4710bf45357bc7b377cf7c0c536a54e7b10` |

## Motivation und Problemstellung

Kopierte Parent-Fixtures enthalten noch den ursprünglichen Repository-Präfix und lassen die aktuelle passive Workflow-Datei aus. Dadurch erreichen die Regressionen für unveränderliche Kontexte bei neuem Ursprung und workflowgebundenem Vertrag ihre beabsichtigte Kontrolle nicht.

## Betroffene Komponenten und Sicherheitsgrenzen

Nur temporäre Parent-Git-Fixtures und deren kopierte Workflow-Referenzen ändern sich. Parent-Produktcode, produktiver Quellzugriff und MRTS liegen außerhalb dieses Framework-Patches.

## Akzeptanzkriterien

Gewöhnliche kopierte Referenzen für beide festen Repository-Identitäten projizieren, separat geprüfte eingefrorene Referenzen erhalten und die aktuelle passive Workflow-Fixture aufnehmen. Tests ungültiger Loader müssen zunächst den aktivierten Vertrag anfordern. Sämtliche Assertions und Negativkontrollen bleiben erhalten.

## Untersuchte Alternativen

Der alte Pfad verhindert die beabsichtigten Negativkontrollen. Schwächere Assertions oder übersprungene Kontrollen wurden verworfen. Stattdessen werden aktuelle Daten bereitgestellt und identische unveränderliche Auswahlen erhalten.

## Implementierungsentscheidung

Nur das Referenzmuster kopierter Fixtures und das Git-Fixture-Dateninventar erweitern. Der synthetische Wrapper verwendet das ausgewählte aktuelle Repository; die negative Loader-Fixture den Aktivierungshash des Verifiers. Produktparser, Runtime-Verträge und Zulassungsprüfungen bleiben unverändert. Wiederholte identische Git-Auswahlen erhalten die bereits committed Parent-Identität, statt einen leeren Commit anzufordern.

## Geänderte Dateien und Tests

connector_suite/modsecurity_connector_tests/framework_sha_fixture.py, connector_suite/modsecurity_connector_tests/test_verify_framework_candidate_contract.py, erforderlichenfalls eigentümergeführte Inventar-/Archivbindungen und dieser gepaarte Record.

## Befehle und Ergebnisse

Die gezielte zuvor fehlgeschlagene Kontrolle und das vollständige native Modul für unveränderliche Kontexte bestehen. Standard-Secrets, Inventar-Apply/Check und Definitionsarchiv-Generate/Check bestehen; die automatische Auswahl bleibt unverändert. Ausgaben liegen extern. Aktuelle Hosted-CI und Sonar bleiben nach Veröffentlichung erforderlich.

## Sicherheitsauswirkung

Die Änderung betrifft nur synthetische temporäre Repositories. Produktive Quellloader, Importbeschränkungen, Pinprüfung, öffentlicher Projektscope und Tokengrenzen bleiben unverändert. Vorhandene Kontrollen für Poisoning, fehlerhafte Eingaben, Symlinks, Herkunft und Exception-Identität bleiben aktiv.

## Dokumentation und Runtime-Evidenz

Connector-Hostausführung gehört nicht zu dieser Fixture-Reparatur. Ein bestandener Test würde nur seine ausgewiesene Validierungsgrenze qualifizieren.

## Nicht ausgeführte Prüfungen

Standard-Ruff meldet unveränderte E701/E702-Diagnosen sowohl in der exakten Basis als auch in den Kandidaten-Fixtures. Der Vergleich findet keine neuen Diagnosen. Die konfigurierten Repository-Qualitätsprüfungen bleiben in der aktuellen Head-CI erforderlich.

Aktuelle Hosted-CI und Sonar sind für diesen unveröffentlichten Commit noch nicht ausgeführt. Connector-Laufzeit-, Sanitizer- und Release-Prüfungen gehören nicht zu dieser Fixture-Reparatur.

## Einschränkungen und Restrisiko

Abschließende native und Hosted-Prüfungen stehen aus. Parent-Verbraucher werden in einem getrennten Repository geliefert und benötigen eine eigene offizielle Framework-Übergabe.

Der Fixture-Aufbau muss weiterhin die beabsichtigte negative Grenze erreichen. Frühere Fixture-Fehler dürfen weder durch schwächere Assertions verdeckt noch durch Default-Auswahl als vollständige On-Demand-Ausführung ausgegeben werden.

## Finaler Diff- und Review-Status

Der abgegrenzte Quelldiff und der lokale gepaarte Record sind unter der aktuellen Veröffentlichungs- und Mergefreigabe vorbereitet. Native Regressionen und Eigentümer-Metadatenprüfungen bestehen. Nach Veröffentlichung folgen genaue Hosted-Headprüfungen; Integration setzt deren Erfolg voraus. Dieser Framework-Patch ändert weder Parent-Gitlink noch MRTS.
