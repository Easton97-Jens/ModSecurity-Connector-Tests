# Sonar-Vertrag für den Pull-Request-Kontext

**Sprache:** [English](20261108-01-sonar-pr-context.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | 20261108-01-sonar-pr-context |
| UTC-Datum | 2026-11-08 |
| Framework-Basisrevision | `d14937ce8fe7a534bb755cffa6597e62eadbb126` |
| Issue oder Pull Request | [Framework-Draft-PR #169](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/169) |

## Motivation und Problemstellung

Der Framework-Workflow-Vertrag verlangte für Parent-C++20-/C++23-Scans die
Branch-Überschreibung `master`, auch bei Pull Requests. Dadurch lieferten diese
Analysen nicht die vorgesehenen Pull-Request-Kontexte. Parent besitzt die
Workflow-Korrektur; Framework besitzt deren Prüfvertrag.

## Betroffene Komponenten und Sicherheitsgrenzen

Der Validator in `connector_suite/modsecurity_connector_tests/test_ci_security_workflows.py`,
seine On-Demand-Registrierung in `connector_suite/config/testing/active-cases.json`
und dieser englische/deutsche Record ändern sich. Exakte Projektschlüssel,
Standards, Advisory-Verhalten, Quellumfang, Scanner-Secret-Beschränkungen und
Quality Gates bleiben abgedeckt. MRTS bleibt schreibgeschützt behandelt.

## Akzeptanzkriterien

Der korrigierte Workflow besteht den Vertrag. Ein erneut eingefügtes
Matrix-Feld `branch_args` scheitert bei jeder der drei Varianten. Direkte
Scanner-Überschreibungen von `branch.name`, `branch.target`, `pullrequest.key`,
`pullrequest.branch` und `pullrequest.base` scheitern. Jede Negativmutation
muss ihre Eingabe tatsächlich ändern.

## Untersuchte Alternativen

Die bisherige `master`-Überschreibung würde den falschen Analysekontext erhalten.
Explizite Pull-Request-Argumente würden die GitHub-Ereigniserkennung duplizieren
und einen weiteren Weg für widersprüchliche Identitäten schaffen.

## Implementierungsentscheidung

`branch_args` entfällt in der exakt erwarteten Matrix. Direkte Scanner-Branch-
oder Pull-Request-Eigenschaften werden abgelehnt. Der vorhandene Scanner wählt
den Kontext aus dem tatsächlichen GitHub-Ereignis. Die bestehenden Tests für
vollen Quellumfang und Advisory-Verhalten bleiben erhalten.
Der neue Offline-Mutationstest liest das zugelassene Parent-YAML direkt, weil
er Scanner-/Matrix-Felder prüft und keine fremden Composite-Actions expandieren
muss. Offline-Prozess- und Netzwerksperren bleiben unverändert.

## Geänderte Dateien und Tests

Der Validator erhält eine Routing-Prüfung. Ein Regressionstest deckt den
korrigierten Workflow und acht Negativmutationen ab. Das Record-Paar beschreibt
den Framework-Vertrag und die externe Parent-Abhängigkeit.
Die neue On-Demand-Ausführung heißt
`offline.sonar-merged-contract.sonar-standard-matrix-rejects-context-overrides`,
mit acht erwarteten Subtests und expliziten Fällen. Die 80 Standardselektoren
und 100 Standardfälle bleiben unverändert. Native Binding-/Archivgeneratoren
führt der koordinierende Auftrag nach der Registrierung aus.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

## Sicherheitsauswirkung

Die Änderung korrigiert die Prüfung der Analyseidentität; sie behebt keine
Runtime-Sicherheitslücke. Scanner-Ausnahmen, Quellausschlüsse, Gate-Änderungen
oder Änderungen an Zugangsdaten werden nicht eingeführt.

## Dokumentation und Runtime-Evidenz

Dieser Record hat einen englischen/deutschen Partner. Die fokussierte
Vertragsänderung erfasst keine Host-Runtime-Evidenz. Neue gehostete Analysen
müssen PR-Kontexte und Gate-Ergebnisse am gelieferten Head separat nachweisen.

## Nicht ausgeführte Prüfungen

Die vollständige Abnahmekampagne bleibt **NOT_RUN**. Vollständige Regression
des Commit-Paars, generierte Inventar-/Archivprüfungen und gehostete CI gehören
zum koordinierenden Auftrag und werden durch diesen Record nicht bestätigt.

## Einschränkungen und Restrisiko

Ein lokaler Vertrags-PASS beweist weder einen erzeugten SonarCloud-PR-Kontext
noch eine gespeicherte Issue-Entscheidung. Bestehende Master-Branch-Befunde
bleiben bis zur unabhängigen Klärung von den korrigierten PR-Kontexten getrennt.

## Finaler Diff- und Review-Status
Die kanonische Git-Fixture des Kandidatenprüfers committet nun den tatsächlichen
Diagnosebegleiter zusammen mit dem vertrauenswürdigen Parser und versieht
Kandidaten-Parser, Begleiter und Paketinitialisierer mit Ausführungssperren.
Weitere Varianten mit echtem Git prüfen eine ausdrücklich minimale begleiterfreie
Loader-Fixture, fehlende oder ungültige Begleiter-Blobs, falsche Exporttypen,
ungeprüfte Imports und unveränderten umgebenden Importzustand. Getrennte lokale
Prüfungen luden die tatsächlichen historischen Parser `62b411` und `31531f` aus
unveränderlichem Git und expandierten deren tatsächliche Workflow-Daten ohne
Begleiter; CI-Fixtures benötigen diese historischen Objekte nicht. Weitere Quellsnapshots behalten getrennte
Wiederholungsbelege. Der Parent-Prüfer besitzt die Korrektur des geschlossenen
Loaders; geschützter Publisher und feste Diagnoseaktion bleiben unverändert. Alle 8319 vorhandenen archivierten Definitionen blieben erhalten;
vier ergänzte Methoden erhöhten die Zahl auf 8323. Die 100 Standardfälle und
80 Standardselektoren sind unverändert. Die Prüfung des endgültigen committeten
Paars und gehostete Analyse stehen aus; kein Laufzeitergebnis wird behauptet.

Die Wartungsabstimmung vom 2026-11-14 erhält die aktuellen Master-Toolupdates,
einschließlich der geprüften Sonar-v8.4.1-Action-Identität. Das private
Diagnoseprogramm bleibt auf seinen unveränderten geprüften Commit gepinnt.
Eine Git-Fixture-Regression deckt die atomare Veröffentlichung aus der exakt
bekannten vorherigen privaten v8.4.0-Basis, veraltete Arbeitskopie-Aufrufer und
veränderte frühere Eingaben ab. Die 100 Standardfälle und 80 Standardselektoren
bleiben der geforderte Inventarvertrag. Native Neugenerierung und fokussierte
Prüfergebnisse dokumentiert der koordinierende Auftrag; dieser Hinweis allein
behauptet weder ein Testergebnis noch ein Hosted-Analyseergebnis.

Die anschließende Korrektur des Common-Sicherheitsprüfers deckt das bereits
unterstützte externe Framework-Layout ab. Produktquellpfad-Bezeichnungen bleiben
unverändert; die vier zugeordneten Testresultat-Helfer behalten ihre nativen
Submodul-Bezeichnungen. Zwei Layoutmethoden mit echtem Git und CLI prüfen
unveränderte verschachtelte und externe Layouts, weisen verbotene
ModSecurity-Includes einzeln in allen vier Helfern sowie in Common außerhalb
seines Laufzeitverzeichnisses zurück und erhalten das erlaubte Laufzeit-Include. Die 100 Standardfälle und
80 Standardselektoren bleiben unverändert. Dies sind lokale Quellergebnisse;
die Prüfung des endgültigen committeten Paars und gehostete Analyse stehen aus,
und kein Host-Laufzeitergebnis wird behauptet.

Die Änderungen gehen zur begrenzten Diff-Prüfung, nativen Dokumentations- und
Generatorprüfung und regulären Auslieferung im bestehenden Draft-PR an den
koordinierenden Auftrag. Dieser Record erklärt den Gesamtauftrag nicht für
abgeschlossen.
