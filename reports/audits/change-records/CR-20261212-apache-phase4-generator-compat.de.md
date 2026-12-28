# Change Record: CR-20261212-apache-phase4-generator-compat

**Sprache:** [English](CR-20261212-apache-phase4-generator-compat.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | CR-20261212-apache-phase4-generator-compat |
| UTC-Datum | 2026-12-12; Validierung läuft |
| Ursprüngliche Framework-Basisrevision | `fce679af0f968067d039a8a519848a27289d8415` |
| Issue oder Pull Request | [PR #264](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/264), Fortsetzung des integrierten [PR #256](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/256) |

## Motivation und Problemstellung

Der Konfigurationsreferenzgenerator beschrieb den neuen Apache-Phase-4-Ausgabepfad bedingungslos. Der externe Parent-Submodulworkflow `48960087250` wies deshalb drei generierte Referenzen auf dem bestehenden Parent-Master als veraltet zurück und verhinderte die vorgeschriebene Integration der Abhängigkeit vor der Produktänderung. Der Generator muss die Implementierung im ausgewählten Parent-Quellcheckout beschreiben.

## Betroffene Komponenten und Sicherheitsgrenzen

Framework-eigene Dateien sind `connector_suite/modsecurity_connector_ci/checks/documentation/connector_config_reference.py`, `connector_suite/modsecurity_connector_tests/test_connector_config_reference.py`, das generierte `connector_suite/reports/testing/test-selection-archive.generated.json` und dieses englische/deutsche Berichtspaar. Die Grenze ist die quellbasierte Dokumentation: Erkannter Quellcode muss die zugehörige Beschreibung auswählen; unbekannter Quellcode muss abgewiesen werden. Parent- und MRTS-Änderungen liegen außerhalb dieses Framework-Commits.

## Akzeptanzkriterien

Die ursprüngliche Generatorprüfung muss sowohl für den bestehenden externen Parent-Master als auch für den Apache-Produktkandidaten bestehen und deren jeweilige generierte Referenzen erhalten. Tests müssen englische/deutsche Beschreibungen, wechselnde Quellwurzeln ohne Mutation gemeinsamer Metadaten und die Ablehnung unbekannter, unvollständiger, doppelter oder umgeordneter Ausgabepfade abdecken. Vollständige Framework-Prüfungen, PR-CI, Secrets-Review und eine abgeschlossene SonarQube-Cloud-Analyse mit null neuen PR-Issues und grünem Quality Gate müssen vor der Integration bestehen.

## Untersuchte Alternativen

Eine Aktualisierung generierter Parent-Referenzen vor der Implementierungsänderung würde im Quellcode fehlendes Verhalten beschreiben. Eine Lockerung der Generatorprüfung würde die Abhängigkeitsvalidierung entfernen. Die Auswahl anhand des vollständig erkannten Quellabschnitts erhält die Validierung und unterstützt beide Integrationsstufen.

## Implementierungsentscheidung

Der Generator entfernt C-Kommentare unter Erhalt der Literale, erkennt genau eine Apache-Ausgabefilterfunktion und vergleicht deren vollständigen Abschnitt von Vorbereitung bis Abschluss mit der alten und neuen unterstützten Form. Die neue Form benötigt sowohl die Prüfung auf leere Brigaden als auch den Precommit-Abschlusszweig in der erwarteten Reihenfolge. Unbekannte Formen lösen einen Fehler aus. Jede Extraktion überschreibt ausschließlich ihre lokalen Optionsfelder und erhält globale Metadaten sowie beide deutschen Übersetzungen.

## Geänderte Dateien und Tests

Der Generator ergänzt die Quellauswahl und stellt die bisherige deutsche Übersetzung wieder her. Tests prüfen beide Beschreibungen in beiden Sprachen bei wechselnden Wurzeln und weisen fehlerhafte Pfade ab, einschließlich ausschließlich kommentierter Zweige und doppelter Filter. Der ursprüngliche Archivgenerator aktualisierte das generierte Testauswahlarchiv für die zwei neuen Tests; dessen unveränderte Prüfung besteht.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

- `python -m unittest modsecurity_connector_tests.test_connector_config_reference -v`
- `make check-connector-config-reference`
- `make check-documentation`
- `make quick-check`
- `make lint`
- `make -o lint quick-check`

## Sicherheitsauswirkung

Die Änderung erhält die Ablehnung nicht unterstützter Quellformen und ändert weder Connector-Ausführung noch Abnahmekriterien. Es wird keine Security-Remediation behauptet. Negative Tests decken eine falsche Auswahl durch Kommentare, unvollständige Änderungen und umgeordnete Ausgabe ab.

## Dokumentation und Runtime-Evidenz

Dieser Bericht besitzt ein abgestimmtes englisches Gegenstück. Der Generator wählt den zum ausgewählten Quellcode passenden bestehenden englischen/deutschen Referenztext. Für diese abgegrenzte Framework-Fortsetzung wurde keine Runtime-Evidenz erhoben; Generator- und Unittest-Ergebnisse belegen ausschließlich ihre jeweilige Ebene.

## Nicht ausgeführte Prüfungen
Dieser Fehler bleibt als lokale Ausführungsgrenze dokumentiert und wird nicht als PASS gezählt. Nach der Änderung dieses Records müssen CI und die abgeschlossene SonarQube-Cloud-PR-Analyse für den dann neuen exakten Commit erneut geprüft werden. Parent-Pin und Hostabnahme gehören zum koordinierenden Auftrag.

## Einschränkungen und Restrisiko

Die erkannten Quellabschnitte sind absichtlich geschlossen. Künftige Ausgabefilteränderungen erfordern eine Anpassung dieses Dokumentationsvertrags und seiner Regressionstests. Hostabnahme und Prüfung des integrierten Masters gehören zum koordinierten Apache-Abschluss und bleiben eigenständige Anforderungen.

## Finaler Diff- und Review-Status

Der Koordinator prüfte den fünf Dateien umfassenden PR-Diff, die gezielten Ergebnisse, das generierte Archiv und die abgeschlossene CI auf `7c0ccf7b`. Diese Record-Aktualisierung erfordert einen neuen Secrets-Scan, Dokumentationsprüfung, finale CI und Cloud-Prüfung des exakten Heads. Eine Integration des Folge-PRs oder des Parents wird hier nicht behauptet.
