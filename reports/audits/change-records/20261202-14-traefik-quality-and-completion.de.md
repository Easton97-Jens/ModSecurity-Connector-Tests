# Änderungsnachweis

**Sprache:** Deutsch | [English](20261202-14-traefik-quality-and-completion.md)

## Identität

| Feld | Wert |
| --- | --- |
| Change ID | 20261202-14-traefik-quality-and-completion |
| UTC date | 2026-12-02 |
| Framework base revision | f3137637dcd455757667651f7cbb40d6a5798430 |
| Issue or pull request | [Framework #222](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/222) |

## Motivation und Problemstellung

Inventar-Quelldigests müssen den deklarierten Quellen entsprechen. Readiness- und
Folgeclients dürfen erst nach dem nativen Transaktionsabschluss schließen.
Diese Quellverträge ersetzen keine kanonische Abnahme.

## Betroffene Komponenten und Sicherheitsgrenzen

Framework-Traefik-Abnahmerunner, kanonische Katalog-/Eventvalidierung, nativer Preflight, CRS-Include-Identität, Quellsammlung und Artefaktstaging sowie deren Tests und generierte Digestbindungen/Archiv. Parent-Connectorimplementierung und Gitlink bleiben unverändert; MRTS bleibt nur lesbar. Kontrollen für private Pfade, Identität, Fehler und Promotion bleiben wirksam.

## Akzeptanzkriterien

Die akzeptierte Laufzeitsemantik bei Behebung der gemeldeten Qualitätsbefunde erhalten. Evidenzdateien nur mit expliziter Rootbegrenzung sowie No-follow-/Regular-File-Prüfungen lesen. Jeden eindeutigen CRS-Include innerhalb der vorhandenen Zyklus-/Dateianzahl-/Größengrenzen einmal lesen. Vor dem Schließen erfolgreicher Readiness-/Folgeclients normalen P4-Abschluss und Cleanup für exakten Run und Transaktion verlangen. Sentinel-Hashes nach dem Stoppen der Host-/Dienst-Audit-Schreiber erfassen. Nur den zusätzlichen öffentlichen Timeoutwert `transaction` akzeptieren; technische Fehlerklassifikation und Abweisung unbekannter Werte bleiben erhalten. Die geschlossene Kataloganzahl mit ihren 169 Fällen einschließlich Traefik-P4-Allow-Sentinel abgleichen.

## Untersuchte Alternativen

Gehostete Prüfungen abzuschalten, technische Lifecycle-Events zu ignorieren, beliebige Timeoutstrings anzunehmen oder einen veränderlichen Auditdigest zu erfassen würde Evidenz schwächen. Wiederholtes Lesen bereits besuchter CRS-Dateien würde Eingabearbeit ohne zusätzliche Closure-Evidenz verstärken. Diese Ansätze wurden verworfen.

## Implementierungsentscheidung

Die integrierte Folge lautet f3137637 (sichere gestagte Hostversion), 3a54ffa3 (Traefik-Qualitätsrefactorings), 580b9645 (Evidenzlesen und Validierungsverträge), e617b616 (eindeutige CRS-Lesezugriffe), 160dfaa0 (MRC1-Abschlussbarrieren und finale Sentinel-Erfassung) f903515c (exaktes Common-Transaktions-Timeoutvokabular) und 1de69ee6 (strikte finale MRC1-Event-Endzeilenprüfung). Inventarfix 1de65737 und Startreihenfolgefix 02abc018 liegen davor. Benannte Helfer und Konstanten vereinfachen die Validierung unter Erhalt ihrer Entscheidungen. Nativer Abschluss bleibt an Run, Connector, Integrationsmodus und Transaktion gebunden; fehlerhaftes Cleanup bleibt ein Fehler. Live-Eventpolling darf bei aktiven Schreibern eine unvollständige letzte Zeile zurückstellen; die finale Prüfung nach Writer-Stopp verwirft eine nicht abgeschlossene Endzeile einschließlich vollständigem Fehlerobjekt ohne Newline. Die Katalogprüfung wechselt von 168 auf 169 entsprechend dem aktuellen geschlossenen Katalog.

## Geänderte Dateien und Tests

Änderungen betreffen `ci/checks/catalog/no_crs_baseline.py`, das no-CRS-Eventschema, Traefik-H2-/Native-/MRC1-Runnerhelfer, Hostruntime-Preflight, CRS-Identität, Collector-/Stagervalidierung und fokussierte Regressionen. Native Generatoren erneuern Active-Case-Quelldigests und das Testauswahlarchiv während der Integration. Dieser Record und beide Indizes liefern gepaarte Nachverfolgbarkeit.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

## Sicherheitsauswirkung

Die beiden Evidenz-Lesesinks verweigern Traversal, Symlinks und nicht reguläre Dateien durch explizite Roots und deskriptorbasierten No-follow-Zugriff. CRS-Closureprüfungen verwerfen Zyklen und überzählige Dateien vor weiterem Inhaltslesen. Unabhängige Negativkontrollen umfassten fremde Pfade, Traversal, Symlinks und FIFOs. Die Enummerweiterung `transaction` erfasst einen echten Producerfehler; sie macht die Transaktion nicht gesund und lockert kein PASS-Gate.

## Dokumentation und Runtime-Evidenz

Strict-Transportnachweise müssen Zielstream-Ende, unabhängigen Peer-/Folgestream, Entity-Completeness und die jeweilige Quellpaarbindung getrennt erhalten. Tatsächliche Stream-IDs, empfangene Bytezahlen, Reset-Beobachtungen und Cleanupresultate werden ausschließlich in externen Laufartefakten geführt. Diese Dokumentation behauptet keine aktuelle Hostqualifikation.

Kanonische Fallabnahme und vollständige Hostruntime-Attestierung sind getrennt.
Ein fehlendes Hostruntime-Evidenzobjekt bleibt unzulässig; ein generischer
synthetischer Fallback darf keinen Echt-Host-First-Byte-Claim promovieren.
MRC1-H1- und H1-CRS-Abnahme benötigen eigene Originalartefakte und Validatoren.
Die engen Folgeänderungen am Quelltext stehen in [Record 15](20261202-15-traefik-host-artifact-boundaries.de.md).

Nativer Cleanup belegt Backend-Abschluss; direkter Empfang eines terminalen RELEASE-/FINISH-ACK durch den Observer ist nicht unabhängig aufgezeichnet. Das ausgewählte forwardAuth-H2-Profil ist MSC2 Composite; dessen Evidenz belegt keine klassische MRC1-H2-Unterstützung.

## Nicht ausgeführte Prüfungen

Frische Hostwiederholungen nach den Folgefixes, vollständige Hostruntime-Attestierung und gehostete SonarCloud-/CI-Gates für den finalen Framework-PR-Head stehen aus. Der gehostete Fehler des alten Heads ist kein Ergebnis für einen neuen Head. Lokale Sonar-CLI und Hooks bleiben durch ausdrückliche Nutzeranweisung ausgesetzt; ein lokaler Secrets-PASS wird nicht behauptet. Dieser Dokumentationstask führte keinen Host oder Scanner aus; separate Hosttasks erzeugten die Receipts oben und prüften sie unabhängig.

## Einschränkungen und Restrisiko

Bestandene fokussierte Tests oder einzelne HTTP-Beobachtungen belegen weder vollständige Matrixabdeckung noch H1-CRS-Attestierung, direkten terminalen ACK-Nachweis oder Produktionsreife. Kanonische Fallabnahme und vollständige Hostruntime-Attestierung bleiben unterschiedliche Evidenzschichten. Nachfolgende MRC1-H1- und CRS-Wiederholungen müssen ihr exaktes integriertes Quellpaar verwenden und ehrliche Fehler-/Cleanup-Evidenz bewahren.

## Finaler Diff- und Review-Status

Begrenzte Änderungen und unabhängige Sicherheitsbeobachtungen sind ohne Payloads, Secrets oder rohe sensible Logs dokumentiert. Dieser gepaarte Record beschreibt die integrierten Qualitätsfixes und exakte 23ff-Evidenz; nachfolgende generierte Bindungen, gehostete Gates und frische Folgehostreceipts gehören zur Root-Integration. Dieser Dokumentationstask führt keinen Push oder Merge aus.
