# Change Record: CR-20261230-no-mrts-revision-preflight

**Sprache:** [English](CR-20261230-no-mrts-revision-preflight.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | CR-20261230-no-mrts-revision-preflight |
| Datum (UTC) | 2026-12-30 |
| Basisrevision | `bf888997d29cf2cf11103345d02bcd7f2e1d8765` |

## Motivation und Problemstellung

Der exakte Fünferworkflow mit CRS und ohne MRTS checkt nur das direkte
Framework-Submodule aus. Sein Revisionsleser verlangt derzeit einen
initialisierten MRTS-Checkout, bevor irgendein ausgewählter Connector starten
kann, obwohl MRTS nicht ausgewählt ist.

Die Parent-Sonar-Bootstraps enthalten außerdem Lader-/Vertragsidentitäten eines
älteren Frameworks. Ihre vollständigen Workflow-Referenzprüfsummen müssen der
geprüften Korrektur von sechs Werten folgen. Ein neuer quellgebundener Test
prüft alle drei tatsächlichen Bootstraps gegen den kanonischen Lader und
Diagnosevertrag und weist veränderte Identitäten ab. Der geschlossene
Workflow-Vergleich bleibt exakt.

## Betroffene Komponenten und Sicherheitsgrenzen

Dem Framework gehören die beiden Profil-Actions, wiederverwendbaren
Regressionstests und ihre generierten Quellbindungen. Dem Parent gehören
Revisionshelfer und Sonar-Aufrufer. MRTS bleibt uninitialisiert und unverändert;
Scannerzugangsdaten und Quellzulassung behalten ihre vorhandenen exakten Verträge.

## Akzeptanzkriterien

Runtime- und Aggregat-Action fordern den ausdrücklichen no-MRTS-Revisionsmodus
an. Exakte Parent-/Framework-Identitäten, committeter Lock und beide Gitlinks
bleiben geprüft. Ein fehlender MRTS-Checkout wird nur im ausdrücklichen Modus
akzeptiert; ein vorhandener falscher Checkout wird in beiden Modi abgelehnt.
Normale Aufrufer benötigen weiterhin ein initialisiertes unabhängiges MRTS-Repo.

## Untersuchte Alternativen

Der vorhandene Herkunftsleser beschreibt den ungenutzten Checkout ausdrücklich.
Eine MRTS-Initialisierung würde diesem Profil eine ungenutzte Abhängigkeit
hinzufügen; entfernte aufgezeichnete Identitätsprüfungen würden seinen
Evidenzvertrag ungültig machen.

## Implementierungsentscheidung

Die beiden Profil-Actions verwenden die Option `--no-mrts-runtime` des
Parent-eigenen Revisionslesers. Wiederverwendbare Tests prüfen fehlenden
Checkout, falschen aufgezeichneten Gitlink, nicht ausgewählten vorhandenen
Checkout, Parent-/Framework-HEAD-Abweichungen sowie Ausgabe und Fehlerverhalten
der tatsächlichen CLI mit festem Quellroot. MRTS-Quellcode wird weder geändert
noch ausgeführt. Die automatische Testauswahl bleibt gleich; abgeleitete
Quellbindungen werden über ihren zuständigen Generator erneuert.

## Geänderte Dateien und Tests

Die beiden Actions für CRS ohne MRTS, Revisions- und CI-Workflow-Vertragstests,
generatorgeführte Inventar-/Archivbindungen und dieser gepaarte Record.

Hosted-Lint benötigt außerdem exakte aktuelle Quellnachträge für die beiden
geänderten Actions. Die Folgekorrektur erneuert deren Prüfsummen unter den
unveränderten eingefrorenen Migrationsankern, ergänzt den Aggregatnachtrag und
prüft exakte Revisionen, abgewiesene Flag-Entfernung und die Rekonstruktion des
historischen Quellstands.

## Befehle und Ergebnisse

Der private native Folgelauf besteht das vollständige Revisionsmodul
(22 Methoden), das vollständige CI-Workflow-Modul (51 Methoden) sowie alle drei
extrahierten tatsächlichen Sonar-Support-Bootstraps. Die normale CLI weist den
fehlenden MRTS-Checkout ab; die ausdrückliche no-MRTS-CLI besteht. Jede alte
Supportidentität scheitert vor Materialisierung und jede korrigierte Identität
besteht mit einem quellgebundenen Nachweis. Metadaten-Synchronisierung und
Gegenprüfung über den zuständigen Generator sowie exaktes Fixture-Whitespace
bestehen bei unveränderter automatischer Auswahl. Dokumentationsprüfungen
verwenden den nativen Besitzer jedes Repositories. Hosted-Gates des aktuellen
Heads stehen aus; Logs, vollständige Befehle und Belege bleiben außerhalb
von Git.

## Sicherheitsauswirkung

Exakte committete Herkunftsprüfungen bleiben erzwungen. Der ausdrückliche
no-MRTS-Modus erlaubt keine MRTS-Ausführung und lockert dessen aufgezeichnete
Identität nicht. Scanner, Abfragen, Gates, Berechtigungen, Tokengrenzen und
geschützte Runtime-Richtlinien bleiben gleich.

## Dokumentation und Runtime-Evidenz

Dieser gepaarte Record dokumentiert Quellverträge und tatsächliche
Vorprüfungen. Connector-Runtime-Evidenz wurde weder erhoben noch beansprucht.
Connector-Runtime- und Releaseabnahme bleiben getrennt.

## Nicht ausgeführte Prüfungen

Hosted-CI und Sonar des aktuellen Heads wurden für diese unveröffentlichte
Folgekorrektur noch nicht ausgeführt. Connector-Hostkampagnen und Releasechecks
liegen außerhalb dieser begrenzten Änderung.

## Einschränkungen und Restrisiko

Die Parent-Helferänderung muss vor Auswahl dieser Action-Revisionen verfügbar
sein. Die Parent-Übernahme ist eine getrennte autorisierte Übergabe. Nach
erfolgreicher Vorprüfung können spätere Runtime-Schritte eigenständige Fehler zeigen.

## Finaler Diff- und Review-Status

Die abgegrenzte Implementierung und fokussierte native Vorprüfung sind geprüft.
Die Lieferung verwendet eine getrennte Framework-PR; vor Integration müssen
Hosted-Prüfungen des exakten Heads bestehen. Kein Parent-Gitlink und kein
MRTS-Quellcode wird geändert.
