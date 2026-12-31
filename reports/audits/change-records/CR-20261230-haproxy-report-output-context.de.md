# Change Record: CR-20261230-haproxy-report-output-context

**Sprache:** [English](CR-20261230-haproxy-report-output-context.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | CR-20261230-haproxy-report-output-context |
| Datum (UTC) | 2026-12-30 |
| Basisrevision | `a8590baf47076afab54a75e929594466d04a8f45` |

## Motivation und Problemstellung

Der HAProxy-Aufruf mit CRS ohne MRTS startet mit bereinigter Umgebung. Sein
gewähltes externes Berichtverzeichnis muss danach für die vorhandene
Runtime-Vorprüfung des Berichtroots verfügbar bleiben.

## Betroffene Komponenten und Sicherheitsgrenzen

Dem Framework gehören Profil-Action, aktuelle Quellzulassung und ihre
Regressionstests. Dem Parent gehören Connectorcode und getrennte
Framework-Übergabe. MRTS bleibt uninitialisiert und unverändert.

## Akzeptanzkriterien

Das Berichtverzeichnis aus dem bereits gebundenen Buildroot ableiten, die
äußere Auswahl damit vergleichen und exakt dieses Verzeichnis in die
bereinigte Umgebung übertragen. Fehlende, abweichende, quellinterne und
Symlink-Roots müssen scheitern. Vorhandene Eigentümer-, Modus- und
nichtfolgenden Pfadprüfungen erhalten.

## Untersuchte Alternativen

Den vorhandenen ausdrücklichen Vertrag für externe Roots verwenden.
Umgebungsvererbung oder eine Änderung des Ausgabevalidators sind unnötig.

## Implementierungsentscheidung

Das abgeleitete Verzeichnis `runtime-component-reports` durch die bestehende
HAProxy-Umgebungsfreigabeliste übertragen. Namespace-, Identitäts-,
Capability-, Interpreter- und Revisionsgrenzen erhalten. Die exakte aktuelle
Action-Prüfsumme unter dem unveränderten eingefrorenen Migrationsanker erneuern.

## Geänderte Dateien und Tests

Profil-Action, aktueller Quellnachtrag, vorhandenes Pin-Regressionsmodul,
dieses Record-Paar und generatorgeführte Quellbindungen. Transportregressionen
führen die tatsächlichen Umgebungszuweisungen mit dem unveränderten
Ausgabevalidator aus. Die automatische Testauswahl bleibt gleich.

## Befehle und Ergebnisse

Erforderlich sind das vollständige Modul
`tests.ci_security.test_connector_action_pins`, der Profilvertrag, native
Dokumentationsprüfungen, Quell-Lint sowie
`ci/tools/sync-maintenance-test-views.py --write` mit anschließendem `--check`.
Ausführungsbelege und Ergebnisse bleiben außerhalb von Git. Vor Integration
müssen Hosted-Prüfungen den veröffentlichten Head bestätigen.

## Sicherheitsauswirkung

Der gewählte Pfad wird über die bestehende bereinigte Umgebung ausdrücklicher
gebunden. Validator, Berechtigungen, Quellumfang, Scanner-Gates und
Zugangsdaten-Grenzen bleiben gleich.

## Dokumentation und Runtime-Evidenz

Dieser gepaarte Record beschreibt die Umgebungsübergabe. Die fokussierten
Transportprüfungen qualifizieren weder Privilegientrennung noch Hostlaufzeit
oder Produktionseinsatz.

## Nicht ausgeführte Prüfungen

Vollständige Connector-Host- und Releasekampagnen bleiben eigenständige
Anforderungen. Nach Lieferung sind aktuelle Head-CI und Sonar erforderlich.

## Einschränkungen und Restrisiko

Der Parent muss die geprüfte offizielle Framework-Revision getrennt übernehmen.
Nachfolgende Runtime-Schritte behalten ihre eigenen Akzeptanzanforderungen.

## Finaler Diff- und Review-Status

Nur Framework-eigene Dateien liegen im Umfang. Eingefrorene Quellautorität
und alle Validierungsfunktionen erhalten; abgeleitete Bindungen durch ihren
zuständigen Generator erneuern. Kein Parent-Gitlink und kein MRTS-Quellcode
werden geändert.
