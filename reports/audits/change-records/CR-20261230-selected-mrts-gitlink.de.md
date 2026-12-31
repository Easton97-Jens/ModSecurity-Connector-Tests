# Change Record: CR-20261230-selected-mrts-gitlink

**Sprache:** [English](CR-20261230-selected-mrts-gitlink.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | CR-20261230-selected-mrts-gitlink |
| Datum (UTC) | 2026-12-30 |
| Basis-Revision | `a8590baf47076afab54a75e929594466d04a8f45` |

## Motivation und Problemstellung

Der generische with-CRS/no-MRTS-Normalizer muss die ausgewählte MRTS-Revision
auch bei absichtlich uninitialisiertem Checkout aufzeichnen. Ein Git-Befehl
im leeren Submodulverzeichnis kann das umgebende Framework-Repository finden.

## Betroffene Komponenten und Sicherheitsgrenzen

Framework besitzt Normalizer und bestehendes Regressionsmodul. Parent
besitzt Connector-Laufzeitbelege und die getrennte Framework-Übergabe. MRTS
bleibt uninitialisiert und unverändert; es liefert hier keine Laufzeiteingabe.

## Akzeptanzkriterien

Den exakt committeten `tools/MRTS`-Gitlink aus Framework-HEAD lesen. Modus
`160000`, Objekttyp `commit`, exakten Pfad und vollständige Revision verlangen.
Einen fehlenden oder regulären Dateieintrag ablehnen. Weder ein fehlendes
Checkout-Verzeichnis noch eine uncommittete Indexänderung darf die ausgewählte
Revision ersetzen.

## Untersuchte Alternativen

MRTS-HEAD zu lesen verlangt einen Checkout, den dieses Profil nicht verwendet.
Der committete Gitlink zeichnet die Auswahl bereits ohne diesen Checkout auf.

## Implementierungsentscheidung

Genau einen Eintrag von `git ls-tree -z HEAD -- tools/MRTS` aus der ausgewählten
Framework-Wurzel lesen. Bestehende Repository-Wurzelprüfung und saubere
Git-Prozessumgebung erhalten. MRTS weder initialisieren noch ausführen oder ändern.

## Geänderte Dateien und Tests

Generischer Normalizer, bestehendes Runtime-Testmodul, dieses Record-Paar
und eigentümergenerierte Quellbindungen. Echte temporäre Git-Fixtures prüfen
uninitialisierte und fehlende Checkouts, Indexänderungen und falsche Eintragstypen.
Bestehende Normalizer-Tests behalten alle Host-, Isolations- und Belegassertionen.

## Befehle und Ergebnisse

Erforderlich sind die vollständigen bestehenden Module
`test_with_crs_no_mrts_runtime` und `test_with_crs_no_mrts_profile`, Quell-Lint,
native Record-/Sprach-/Linkprüfungen und der Quellbindungsgenerator mit
anschließendem Prüfmodus. Ausführungsbelege und Ergebnisse bleiben außerhalb
von Git. Hosted-Prüfungen müssen den veröffentlichten Head vor Integration bestätigen.

## Sicherheitsauswirkung

Das Herkunftsfeld an die bestehende ausgewählte Revision binden. Sämtliche
nachgelagerte strikte Validierung, Laufzeitbeobachtungen, Isolationsassertionen,
Scannerumfänge, Zugangsdaten, Rechte und automatische Testauswahl erhalten.

## Dokumentation und Runtime-Evidenz

Dieses Record-Paar beschreibt nur die Revisionsauswahl. Temporäre Git-Fixtures
und Unittests qualifizieren keinen Connector-Host oder Produktionseinsatz.

## Nicht ausgeführte Prüfungen

Vollständige Connector-Host- und Releasekampagnen bleiben getrennte Anforderungen.
Aktuelle CI-/Sonar-Prüfungen des veröffentlichten Heads sind nach freigegebener Lieferung nötig.

## Einschränkungen und Restrisiko

Eine Laufzeitbeobachtung muss weiterhin alle ausgewählten Revisionen und den
unveränderten gemeinsamen Vertrag erfüllen. Parent muss die geprüfte offizielle
Framework-Revision getrennt übernehmen.

## Finaler Diff- und Review-Status

Nur Framework-eigene Dateien liegen im Umfang. Abgeleitete Bindungen durch
ihren Eigentümer erneuern. Keine Änderung von Parent-Gitlink oder MRTS-Quellen.
Vor öffentlicher Lieferung private Prüfung und Pflichtprüfungen abschließen.
