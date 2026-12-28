# Change Record: native Quellprofile und Workflow-eigene Sonar-Analyse

**Sprache:** [English](CR-20261227-native-cpp-source-profile.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | CR-20261227-native-cpp-source-profile |
| UTC-Datum | 2026-12-27 |
| Framework-Basisrevision | b47be2547801ee20c8ba59546936dcd22611cc28 |

Quellherkunft: [Upstream-PR #330](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/330), Delta bis `69ae009bf59514a70cc064af30a9536b59d7b157`.

## Motivation und Problemstellung

Ein nativer C/C++-Verbraucher entfernt bestimmte Parent-Dateien, die der gemeinsame Testkatalog weiterhin referenziert. Ein explizites Quellprofil unterstützt diesen Verbraucher, ohne fehlende Quellen allgemein optional zu machen.

Diese Lieferung verschiebt außerdem Sonar-Implementierungen in Workflow-eigene Payloads und aufgezeichnete Nachweise in ausdrücklich gewählte externe Laufverzeichnisse. Kanonisches Inventar und Definitionsarchiv müssen die Quellzuständigkeit beim Wechsel dieser Implementierungspfade erhalten.

Workflow-eigene Hilfsdateien werden als kanonisches literales JSON in begrenzten Umgebungsabschnitten eines Schritts transportiert. Dollarzeichen, öffnende Sammlungszeichen und Action-Referenztrenner innerhalb dieser Inhalte verwenden JSON-Unicode-Escapes. Der Runner stellt die ursprünglichen Dateibytes wieder her; GitHub erhält inerte Daten statt eingebetteter Workflow-Ausdrücke. Ausführbare Schritttexte bleiben innerhalb der Plattformgrenze für Run-Befehle.

## Betroffene Komponenten und Sicherheitsgrenzen

Connector-Fassade, Inventarzulassung, Quellbereichsprüfungen und nativer Workflowvertrag verwenden das explizite Profil. Das gemischte Connector-Produkt wählt weiterhin `default`. Eigentümer-, Revisions-, Hash- und No-follow-Prüfungen bleiben erforderlich.

## Akzeptanzkriterien

- Alle bestehenden Fall-IDs, Selektoren, Gruppen und die Grenze von 100 Fällen erhalten.
- In `native-cpp` nur die drei ausdrücklich registrierten Produkteingaben entfernen.
- Das Entfernen einer Kernabhängigkeit oder einer vollständigen Quellmenge ablehnen.
- Externe Projektionen nur bei exakter Übereinstimmung mit der kanonischen Projektion zulassen.
- Sonar-Implementierungen in Workflow-YAML und der erlaubten Scanner-Properties-Datei halten.
- Aufgezeichnete Messwerte und Laufresultate außerhalb versionierter Quellberichte ablegen und deklarierte Testdefinitionen erhalten.

- Nur das deklarierte Format, lückenlose begrenzte Abschnitte, eindeutige String-Pfade und kanonisches JSON zulassen.
- Gemischte Literal-/Abschnittsautoritäten, veränderte Payloadbytes, unbekannte Pfade und geänderten Materializer-Code ablehnen.
- Einen geprüften aktuellen Vertragsdigest und die separat fixierte passive Runtime erhalten.

## Untersuchte Alternativen

Ein allgemeiner Fallback für fehlende Dateien würde unabhängige Quellprüfungen schwächen. Ein zweiter separat gepflegter Katalog könnte Fälle und Selektoren auseinanderlaufen lassen. Die explizite Projektion erhält einen kanonischen Katalog.

## Implementierungsentscheidung

Zuerst den vollständigen Schema-5-Graph prüfen, danach beide Quellindexarrays anhand der Pfadidentität remappen. Feste Framework-Bindungen und Default-Profil erhalten. Die Projektion nur unter einer validierten externen Autorität erzeugen und ihre kanonische Identität vor der Ausführung erneut prüfen.

Der Support-Materializer prüft vor Dekodierung und Schreiben seiner erlaubten Hilfsdateien dieselben sauberen, exakten Quellrevisionen und externen Wurzeln. Der kanonische Leser untersucht Daten ohne Ausführung von Run-Blöcken. Der vollständige Workflowvalidator prüft dekodierte Identitäten, den exakten Decoderaufruf und alle übrigen Workflowfelder. Bisherige literale Daten bleiben für die unveränderte passive Runtime unterstützt. Allgemeine Action-Pin- und Python-Provisionierungsprüfungen behalten ihre bisherigen Regeln.

## Geänderte Dateien und Tests

Inventar-Engine, Connector-Fassade, Inventar-/Quellbereichsregressionen, geschlossene native CI-Vertragstests, zweisprachiger Profilguide und begrenzte LF-Attribute definieren diese Änderung. Generierte Inventar-/Archivbindungen müssen kontrolliert aus den tatsächlich integrierten Quellen erneuert werden.

Wiederverwendbare Datenleser und CI-/Provenienz-Fixtures verwenden die geprüften Workflow-Payloads, nachdem ihre separaten Implementierungsdateien entfernt wurden. Berichtsproduzenten wählen externe Ausgabewurzeln; Source-only-Generatoren erhalten deklarative Fallinformationen und schließen MRTS-Runtime- und Drift-Leser aus. Die zweisprachige Einrichtungsdokumentation erklärt die unabhängigen Repositories und die gewählten Profile.

Die Transportregressionen umfassen Unicode- und literale Escape-Rundläufe, doppelte und nicht deklarierte Daten, gemischte Autoritäten, nichtliterale Aufrufe, reine Datenuntersuchung, vollständige Payloadidentitäten, Materializer-Mutationen und Plattformgrenzen für Run-Texte. Bestehende Workflow-Quellselektoren bleiben verfügbar. Die Quellgrenzen-Fixture hält lange Datenskalare auf einer physischen Quellzeile und prüft gleichzeitig unveränderte geparste YAML-Semantik.

## Befehle und Ergebnisse

Der Profilguide dokumentiert die Zulassung mit `python3 -P -m modsecurity_test_framework.connector --source-profile native-cpp --check` in einem ausdrücklich vorbereiteten nativen Kontext. Vor dem Erneuern von Bindungen die fokussierten Projektions-, Quellbereichs- und CI-Vertragsregressionen ausführen. Logs und Ergebnisse außerhalb des Repositories ablegen; dieser Record enthält keine aufgezeichneten Ergebnisse.

## Sicherheitsauswirkung

Das Profil ergänzt weder allgemeine Missing-Source-Ausnahmen noch automatisches Überspringen von Spezialisten oder beliebige alternative Inventarausführung. Der native Workflow bleibt ein eigener geschlossener Validierungsfall. Dieser Record behauptet weder Sicherheitsbehebung noch Betriebsfreigabe.

Die Transportänderung erhält die späte Scanner-Zugangsdatenrolle, Prüfungen sauberer Quellen, No-follow-Behandlung und exklusive Hilfsdateierzeugung. Passive Scanner-Runtime und ihre Prozess-Lifecycle-Implementierung bleiben unverändert. Parent-Verbraucherhashes und der formale Framework-Gitlink benötigen ihren getrennten geprüften Handoff.

## Dokumentation und Runtime-Evidenz

Der [Profilguide](../../../docs/testing/native-cpp-source-profile.de.md) und die Variablenreferenz beschreiben den Quellvertrag. Runtime-Nachweise und Messwerte gehören in ein gewähltes externes Laufverzeichnis.

## Nicht ausgeführte Prüfungen

Dieser Record belegt weder gehostete CI noch einen veröffentlichten Verbraucher-Pin oder Host-/Protokoll-/CRS-/Lastabnahme. Dafür sind jeweils eine autorisierte Ausführung und externe Nachweise erforderlich.

## Einschränkungen und Restrisiko

Bisherige Spezialisten-Selektoren bleiben im Katalog und können für ein rein natives Produkt unpassend sein. Die Projektion überspringt sie nicht automatisch und behandelt fehlende Voraussetzungen nicht als Erfolg. Unbekannte Workflowdateien erweitern die geprüfte Quellmenge nicht stillschweigend.

## Finaler Diff- und Review-Status

Den integrierten Diff prüfen und nur geprüfte Quellbindungen nach fokussierten Prüfungen erneuern. Veröffentlichung und Verbraucher-Pin-Handoff sind getrennte Schritte. Aufgezeichnete Testergebnisse und Benchmark-Werte bleiben extern.
