# Vollständige Identität der Go-Proto-Version

**Sprache:** Deutsch | [English](CR-20261229-proto-version-identity.md)

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | CR-20261229-proto-version-identity |
| UTC-Datum | 2026-12-29 |
| Framework-Basisrevision | `6caaf56832dd847953fbf033b6924d6360ba83f6` |
| Issue oder Pull Request | Eigenständiger Framework-Vertragskandidat; Lieferung wird extern verfolgt |

## Motivation und Problemstellung

Der Abhängigkeitsvertrag muss die vollständige Envoy-Proto-Modulversion mit dem
deklarierten Parent-Pin vergleichen. Ein stabiles Versionstupel bildet den
Zeitstempel und das Revisionssuffix der fixierten Go-Pseudo-Version nicht ab.

## Betroffene Komponenten und Sicherheitsgrenzen

Das bestehende CI-Security-Workflow-Testmodul verantwortet den statischen
Vertrag. Modul und deklarierter Pin gehören dem Parent. Stabile Mindestversionen
der anderen registrierten Abhängigkeiten bleiben erforderlich.

## Akzeptanzkriterien

Vollständige Modulversionen in einzeiligen und blockweisen Anforderungen
erhalten. Verkürzte Proto-Identität, andere Revision, unterhalb der Mindestversion
liegende Sicherheitsabhängigkeit und Prerelease statt erforderlichem stabilem
Sicherheitsrelease zurückweisen.

## Untersuchte Alternativen

Das Entfernen des Pseudo-Version-Suffixes verliert Abhängigkeitsidentität. Eine
bereits ausgewählte Go-Abhängigkeit allein für einen statischen Tupelparser zu
ändern, würde eine unabhängige Abhängigkeitsänderung an diese Korrektur koppeln.

## Implementierungsentscheidung

Der Testhelfer erhält vollständige Versionsstrings. Der Proto-Pin vergleicht
diesen exakten String. Stabile Sicherheits-Mindestversionsprüfungen verlangen
separat stabile numerische Versionen vor dem Vergleich ihrer Komponenten.

## Geänderte Dateien und Tests

`connector_suite/modsecurity_connector_tests/test_ci_security_workflows.py`
passt Helfer und vorhandene Mindestversionsmethode an und ergänzt eine
Regression für vollständige stabile und Pseudo-Versionsidentitäten.
Quellmetadaten werden durch die vorhandenen Bindungs-/Archiv-Owner gepflegt,
ohne die Fallauswahl zu ändern.

## Befehle und Ergebnisse

Die Qualifikation verwendet den fokussierten bestehenden Mindestversionstest,
die neue Identitätsregression, negative Identitäts-/Mindestversionskontrollen,
relevante Quellprüfungen, Bindungs-/Archivchecks, Dokumentationsprüfungen und
`git diff --check`. Tatsächliche Ergebnisse und Laufartefakte bleiben extern.

## Sicherheitsauswirkung

Exakte Proto-Identität und stabile Sicherheits-Mindestversionen sind
unabhängige Anforderungen. Die Korrektur erhält beide. Keine Abhängigkeit,
Mindestversion, Scannerregel oder Laufzeitfähigkeit wird hier geändert.

## Dokumentation und Runtime-Evidenz

Dieser englisch/deutsche Eintrag beschreibt den Testvertrag. Statische
Abhängigkeitsprüfung bleibt von Connector-Build, Host- und Produktionsabnahme
getrennt.

## Nicht ausgeführte Prüfungen

Historische I12-Kampagnen, MRTS-Aufgaben und produktive Abnahme gehören nicht zu
dieser Framework-Korrektur. Hosted-Prüfung folgt freigegebener Veröffentlichung.

## Einschränkungen und Restrisiko

Der Parent muss seinen deklarierten Proto-Pin separat mit dem Modul konsistent
halten. Der Helfer erfasst unterstützte require-Direktiven; vollständige
Modulsyntax, Prüfsummen und Builds verantwortet weiterhin die Go-Werkzeugkette.

## Finaler Diff- und Review-Status

Der Kandidat verwendet einen eigenen Framework-Branch. Er ändert weder
Parent-Quellen noch Gitlink oder separate Sonar-Migration. Lieferstatus wird
extern verfolgt.
