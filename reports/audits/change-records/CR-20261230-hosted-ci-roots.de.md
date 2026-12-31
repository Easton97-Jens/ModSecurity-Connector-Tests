# Change Record: CR-20261230-hosted-ci-roots

**Sprache:** [English](CR-20261230-hosted-ci-roots.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | CR-20261230-hosted-ci-roots |
| Datum (UTC) | 2026-12-30 |
| Basisrevision | `4e90a870c623d4a6eaf14947ad3e870d812ab782` |

## Motivation und Problemstellung

Frische Hosted-Jobs wählen Ausgabeverzeichnisse, bevor diese bestehen. Ein absichtlich nur durchsuchbarer Vorfahr verhindert außerdem die bisherige lesende Metadatenprüfung. Einige Regressionserwartungen prüfen noch das frühere Parent-eigene Layout. Die Sonar-Scope-Prüfung erwartet ausführbare Konfiguration im inzwischen ausschließlich dokumentierenden config-Verzeichnis.

## Betroffene Komponenten und Sicherheitsgrenzen

Framework-eigene Ausgabeanlage, deskriptorbasierte Pfadprüfung, Snapshot-Verträge, die feste Fünf-Connector-Action und workflowgebundene Sonar-Scope-Unterstützung ändern sich. Parent-Workflow-Aufrufer und deren CodeQL-Konfiguration sind getrennte Abhängigkeiten. MRTS bleibt schreibgeschützt im organisatorischen Umfang und nicht initialisiert.

## Akzeptanzkriterien

Explizit gewählte private Ausgabeverzeichnisse vor ihrer Verwendung anlegen. Quelltrennung, exakten Eigentümer, privaten Blattmodus, nicht folgende Pfadprüfung und Inode-Kontrollen erhalten. Das aktuelle Besitzerlayout prüfen und notwendige Analyseabdeckung sowie automatische Testauswahl bewahren.

## Untersuchte Alternativen

Den vorhandenen abgesicherten Runtime-Verzeichnisschreiber wiederverwenden und den strengen Leser bestehender Verzeichnisse erhalten. Auflistbare Vorfahren, reparierte Bestandsrechte, zugelassene Symlinks oder ausgeschlossene config-Dokumentation würden die beabsichtigten Grenzen verändern.

## Implementierungsentscheidung

Auf unterstützten POSIX-Hosts ausschließlich Metadaten benötigende Verzeichnisdeskriptoren verwenden. Dem bestehenden Schreiber einen expliziten privaten Anlagemodus hinzufügen, den gewählten Ort vor der Anlage prüfen und Snapshots darüber reservieren. Den Report-Root der Fünf-Connector-Action explizit binden. Eine ausschließlich dokumentierende config-Komponente bei vollständiger Klassifizierung aller versionierten Pfade und unveränderten Scanner-Ausschlüssen zulassen. Exakte Payload-Identitäten und aktuelle besitzerbezogene Regressionserwartungen gemeinsam aktualisieren.

## Geänderte Dateien und Tests

Den exakten aktuellen Quellprüfwert der ergänzten Connector-Action erneuern, ohne ihren unveränderlichen Migrationsanker oder Action-Pins zu ändern. Negative Kontrollen erhalten die Ablehnung entfernter Diagnostik, entfernter Verzeichnisanlage und eines Ausgabepfads im Quellbaum.

Betroffen sind Ausgabe- und Runtime-Pfadhelfer, Snapshot-Reservierung und Regressionen, die Fünf-Connector-Action, workflowgebundene Scope-Daten und deren exakte Consumer. CI-Verträge erhalten alle vier CodeQL-Sprachen, die vollständige Go-Modulabdeckung und direkte Framework-Checkouts. Inventar- und Archivbindungen müssen vor der Lieferung über ihren Besitzer erneuert werden. Dieser Record wird als EN/DE-Paar gepflegt.

## Befehle und Ergebnisse

Ausgabepfad- und echte Non-root-Berechtigungsregressionen sowie die vollständigen Snapshot-, Kandidaten-Factory-, CI-Security-, Sonar- und Workflow-Quellmodule bestehen im privaten nativen Prüfbereich ohne Skips. Der echte Ausgabepfad-Aufrufer besteht positive und bestehende Zellen zurückweisende Kontrollen. Besitzererzeugte Bindungen erhalten die automatische Auswahl; exakte committed Kandidaten- und Policy-Export-Prüfungen, eingefrorene Updater-Tests, Dokumentation und Source-Secrets bestehen. Die korrigierten Snapshot-Zeilenenden erhalten den vollständigen Python-AST. Eine gezielte Testimport-Korrektur entfernt die neu eingeführte Lint-Diagnose. Die lokale Windows-Ausführung ersetzt keine POSIX-Deskriptorprüfungen. Logs und Belege bleiben außerhalb von Git.

## Sicherheitsauswirkung

Bestehende Eigentümer-, Modus-, Symlink-, Provenienz- und Quellgrenzen bleiben verbindlich. Die Verzeichnisanlage repariert keinen unsicheren bestehenden Blattpfad. Scanner-Zugangsdaten, Projektidentitäten, vollständige Quellklassifizierung und unabhängige Quality Gates bleiben an ihre geprüften Verträge gebunden.

## Dokumentation und Runtime-Evidenz

Dieser Quellrecord beschreibt CI-Verhalten und Prüfumfang. Er enthält keine Host-Messwerte und belegt weder Connector-Runtime noch Produktionsreife. Parent-CodeQL-Anleitungen werden getrennt in beiden Sprachen gepflegt.

## Nicht ausgeführte Prüfungen

Vollständige Hosted-CI und Sonar für den aktuellen Head benötigen den veröffentlichten Commit und stehen noch aus. Connector-Transport-, Sanitizer- und Release-Prüfungen bleiben eigene Anforderungen. Übersprungene oder nicht verfügbare Prüfungen gelten nicht als bestanden.

## Einschränkungen und Restrisiko

Der Parent muss die offizielle Framework-Revision nach bestandenem Review über seine separate Übergabe übernehmen. Eine Workflow-Quelländerung allein löst GitHubs Konflikt zwischen gleichzeitigem Standard- und erweitertem CodeQL-Setup nicht.

## Finaler Diff- und Review-Status

Das abgegrenzte Quellreview und die native Qualifikation bestehen. Die Lieferung erfolgt über einen eigenen Framework-PR; vor der Integration müssen die Hosted-Prüfungen des exakten Heads bestehen. Weder ein Parent-Gitlink noch MRTS-Quelländerungen sind enthalten.
