# Regression für Traefik-Native-Informationsantworten

**Sprache:** Deutsch | [English](20261101-01-traefik-native-informational.md)

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | 20261101-01-traefik-native-informational |
| UTC-Datum | 2026-11-01 |
| Framework-Basisrevision | `d503ddbea1a3b6df7766edc247b0a9886ff10668` |
| Issue oder Pull Request | Externes Connector-Finding `SEC-TRAEFIK-NATIVE-001`; separate Framework-Lieferung |

## Motivation und Problemstellung

Eine Informationsantwort darf die finale Responseheader-Prüfung nicht
verbrauchen. Das Framework liefert Regression und realen Hostadapter für
diesen externen Connector-Fehler; der Produktfix gehört ins Connector-Repository.

## Betroffene Komponenten und Sicherheitsgrenzen

Native Traefik-Pakettests, dedizierter Hostadapter, geprüfte Inventarbindungen,
exakte Quellzuordnungen und generierte Registrierung. MRTS und die allgemeine
Protokollmatrix bleiben unverändert. Keine Tests kehren in den Produktbaum zurück.

## Akzeptanzkriterien

100/102/103 ausdrücklich auf HTTP-Transport beobachten; ausschließlich finale
Schutzheader und Status einmal prüfen; Deny/Redirect, Request-EOS, begrenztes
P4, Streaming, Keepalive und einmaliges Cleanup erhalten. Die Standardgrenze
bleibt bei 100 Fällen. Reale gepinnte Traefik-/Plugin-/UDS-/libmodsecurity-Evidence
bleibt eine eigene Abnahmebedingung.

## Untersuchte Alternativen

ResponseRecorder allein belegt keine Informationsantwort-Semantik.
Vollständiges Response-Buffering verletzt den Streaming-Vertrag. Alle Spezialisten
in die Standardauswahl aufzunehmen überschritte deren feste 100-Fälle-Grenze.

## Implementierungsentscheidung

Sechs ausdrückliche Go-Spezialselektoren expandieren zu 31 Blättern. Reale
HTTP-Tests verwenden `httptrace.Got1xxResponse`; synchronisierter Abschluss
erlaubt sichere Transaktionsbeobachtung unter dem Race-Detektor. Vier Hostfälle
verwenden eine Keepalive-Verbindung. Das Inventar erlaubt nur diese exakten
Spezialistenidentitäten/-selektoren/-gruppen; vorhandene Quell-, Expansions-,
Provenienz- und Pfadprüfungen bleiben bestehen. Die Migrationsregistrierung
führt vier neue Framework-Quellzuordnungen als Ergänzungen nach der Migration,
während historische Dateien weiterhin strikt aus unveränderlichen Quellen
gelesen werden.

## Geänderte Dateien und Tests

Die neue `informational_response_test.go` prüft finale Entscheidungen (13),
Request-EOS (3), implizite finale Pfade (10), Streaming (1), Upgrade/Hijack (1)
und Headergrenzen (3). Der Hostadapter prüft separat 103-Deny, Deny ohne 103,
103-Allow und legitimen Folgezugriff. Source-Map, Inventar, Archiv und Test-Map
registrieren die zusätzlichen Fälle. Die zweisprachige Testanleitung beschreibt
Aufruf und Geltungsbereich.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

## Sicherheitsauswirkung
Die Regressionsfixture verlangt P3-Prüfung der finalen `201`-Header statt der
informativen `103`-Header einschließlich des ausschließlich finalen Markers.
Sie muss den connector-eigenen Ablehnungsbody unterscheiden und die Fehler der
Headergrenzvalidierung erhalten. Dieser Bericht behauptet keinen eigenen
Framework-Schwachstellenfix.

## Dokumentation und Runtime-Evidenz

Siehe die zweisprachige [Testanleitung](../../../docs/testing/traefik-native-informational.de.md).
Reale Hostergebnisse, exaktes Commitpaar, Race/Vet und finale Scanevidence gehören
der koordinierenden Aufgabe und ihrem externen Lieferbericht. Ein Go-Paket-PASS
allein belegt keine Hostlaufzeitunterstützung.

### Sonar-Korrektur und autorisierte Integration

Die Connector-Pin-Prüfung nach dem Merge zeigte einen Dokumentationsfehler:
Die Sprachumschaltung im neuen deutschen Leitfaden hatte eine Reihenfolge,
die der bestehende Zweisprachigkeitsprüfer des Connectors ablehnt. Eine gezielte
Nachbesserung stellt die vorgeschriebene Reihenfolge her:
Der englische Link steht vor der deutschen Sprachbezeichnung.
Keine Änderung an Prüfern oder Runtime-Quellen. Die Connector-Integration bleibt
von einer bestandenen Prüfung des daraus entstandenen exakten Paars abhängig.

Die Integrationsfortsetzung überarbeitet die aufgeführten Quellrollen: `go:S3776` in den Tests
für finale Entscheidungen und impliziten Abschluss, `python:S3776` in Hostprobe
und Runner sowie `python:S1186` im absichtlich stillen Request-Log-Override.
Kohärente Helfer erhalten Assertions, Operationsreihenfolge und alle 31 Go-Fallnamen.
Der stille Override erklärt seinen Schutz privater Requestdaten. Keine Regel,
Schwelle, Gate, Warnung, Prüfung oder Assertion wird abgeschwächt oder unterdrückt.
Native Tools aktualisieren Quelldigests und generierte Registrierung; das
Standardinventar bleibt bei 100 Fällen und 80 Ausführungen.

Datierte Framework-/Connector-Baselineinventare und auftragsbezogene
PR-Analysen sind getrennte externe Artefakte. Sie dürfen nicht als Ergebnisse
einer anderen Revision ausgegeben werden. Unabhängiger Baseline-Code bleibt
unverändert.

Der Nutzer hat die reguläre Integration von Framework #146 und danach
Connector #435 mit dem tatsächlich entstandenen Framework-Master-SHA autorisiert.
Finale Head-CI, Sonar-Issues/-Gates, Regeln und Reviews werden nach der Korrektur
erneut geprüft. Der Koordinator dokumentiert terminale Ergebnisse und die frische
Hostabnahme des neuen Paares getrennt; frühere Paarnachweise bleiben historisch.

## Nicht ausgeführte Prüfungen

Diese begrenzte Teilaufgabe führte weder allgemeine Protokollmatrix noch MRTS
oder eine vollständige Repository-Testkampagne aus. Finales integriertes
Race/Vet, Secret-Scanning und drei reale Hostwiederholungen übernimmt die
koordinierende Aufgabe.

## Einschränkungen und Restrisiko

Quellverfügbarkeit, Go-Pakettests und echte Hostfähigkeit bleiben getrennte Grenzen. Exakte Paarbindung, Hostvoraussetzungen und Identitäts-/Isolationsprüfungen müssen erhalten bleiben. Tatsächliche Ausführungsnotizen und Rohlogs werden extern geführt; eine Kurznotiz ist kein wörtliches Rohlog.

## Finaler Diff- und Review-Status

Übergabe an die koordinierende Aufgabe für finales Diff-, Whitespace- und
Secret-Review sowie separate Framework-/Connector-Draft-PRs. Framework-
Integration muss einer abhängigen Connector-Pinänderung vorausgehen. Kein direkter
Master-Push oder Bypass ist autorisiert. Reguläre Merges erfordern alle finalen
Head-Integrationsbedingungen.
