# Change Record: CR-20261212-apache-h2-post-proof

**Sprache:** [English](CR-20261212-apache-h2-post-proof.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | CR-20261212-apache-h2-post-proof |
| Datum (UTC) | 2026-12-12 |
| Framework-Basis-Revision | `0ff3e5009a37325411abf36de3a971588c437e60` |

## Motivation und Problemstellung

Der Beleg für `phase2_allow` muss die Methode, Bytezahl und den Body-Hash des ursprünglichen POST erhalten. Der Basis-HTTP-Handler übernimmt die Entität und löscht den temporären Zustand, bevor der Apache-Antwortschreiber schreibt. Ein späterer GET-Fallback im Antwortschreiber darf diese Belegzeile nicht überschreiben. Das bestehende POST-Orakel bleibt unverändert.

## Betroffene Komponenten und Sicherheitsgrenzen

Die Änderung betrifft nur den Framework-eigenen Apache-H2-Adapter, seinen Unit-Test und dieses englisch/deutsche Change Record. Host-Anfragepfad, ursprünglicher Bundle-Validator, POST-Orakel, Parent-Connector-Quelltext und MRTS bleiben unverändert.

## Akzeptanzkriterien

Der Antwortschreiber muss die gemessene Upstream-POST-Methode, Bytezahl, Hash und Stream-Ende erhalten, nachdem der Basis-Handler den temporären Entitätszustand verbraucht hat. Eine spätere GET-Anfrage muss ihren unabhängigen GET-Beleg behalten. Alle 15 originalen H2-Fälle und ihre unabhängigen Bundle-Prüfungen müssen auf sauberen exakten Quellrevisionen bestehen. Vor dem Merge sind CI sowie eine abgeschlossene SonarQube-Cloud-PR-Analyse mit null neuen Issues und grünem Quality Gate erforderlich.

## Untersuchte Alternativen

Eine Änderung des POST-Orakels würde widersprüchliche Belege zulassen. Eine zweite Erfassung im Antwortschreiber würde den Zustand duplizieren, nachdem ihn der Basis-Handler absichtlich verbraucht hat. Der bereits gemessene Beleg des Basis-Handlers erhält die ursprüngliche Prüfung.

## Implementierungsentscheidung

Das redundante Update im Apache-Schreiber entfällt. Der Basis-Handler kopiert die gemessene Entität bereits in die Belegzeile und löscht das temporäre Handler-Attribut vor dem Antwortschreiben, damit eine spätere Anfrage auf derselben Verbindung keine alten Werte erbt. Erwartungswert und Validator bleiben unverändert.

## Geänderte Dateien und Tests

Das bestehende Apache-H2-Testmodul enthält nun eine Regression, die gemessene POST- und GET-Zeilen nach Verbrauch des temporären Zustands durch die echte Antwortschreiber-Methode führt. Sie prüft unveränderte Zeilen und die Delegation an den ursprünglichen Basis-Schreiber.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

- `python -m unittest modsecurity_connector_tests.test_apache_h2_acceptance -v`

## Sicherheitsauswirkung

Die Korrektur bewahrt tatsächlich gemessene Upstream-Anfragedaten, statt sie durch ein künstliches GET zu ersetzen. Zulassung, Cleanup, Quellbindung und Abnahmekriterien werden nicht abgeschwächt.

## Dokumentation und Runtime-Evidenz

Dieses Sprachpaar beschreibt den Framework-Quell- und Fixture-Vertrag. Ursprüngliche Hostbelege sowie neue exakte Commit-Paar-Nachweise werden extern geführt. Ein Unit- oder Quellnachweis ersetzt keine vollständige Hostabnahme.

## Nicht ausgeführte Prüfungen

Der vollständige Hostlauf, Framework-CI und die Cloud-Prüfung des exakten Heads benötigen den committeten PR-Stand und stehen bei Erstellung dieses Records noch aus.

## Einschränkungen und Restrisiko

Die gezielte Unit-Regression prüft den Belegschreiber. Vollständige Live-H2-Auswahl und Parent-Master-Integration bleiben separate Pflichtprüfungen.

## Finaler Diff- und Review-Status

Die gezielten Quelltext- und Teständerungen wurden geprüft. PR-Prüfungen und finale Integration stehen noch aus.
