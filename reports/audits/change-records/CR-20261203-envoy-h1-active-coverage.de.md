# Weitere Envoy-No-CRS-Fälle am nativen Host ausführen

**Sprache** | [English](CR-20261203-envoy-h1-active-coverage.md)

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | CR-20261203-envoy-h1-active-coverage |
| UTC-Datum | 2026-12-03 |
| Framework-Basisrevision | `5e2dfc171db9b382b40ca764aff9ff19c7bcd256` |

## Motivation und Problemstellung

Der Envoy-Lifecycle deklariert 80 Fälle. Der H1-Runner benötigt aktive Proben für die drei P1-Verhalten und eine strenge Zuordnung von Client- und Engine-Beobachtungen zu ihren ursprünglichen Fällen. Ein Fallkatalog oder vorhandener Runner begründet keine vollständige Ausführung oder Abnahme.

## Betroffene Komponenten und Sicherheitsgrenzen

Die Änderung betrifft den Framework-Envoy-Runner, seinen HTTP-Client, den Lifecycle-Collector und die Fallnormalisierung. Die Proben nutzen privaten TLS-Loopback und synthetische Marker aus der vorhandenen No-CRS-Fixture.

## Akzeptanzkriterien

429 und 302 mit der exakten P1-Regel und Transaktions-ID beobachten, das Redirect-Ziel prüfen und für die Schreibweisenprüfung einen kleingeschriebenen Headernamen senden. P3-Deny vor Commit und P4-Log-only an die passenden Client- und nativen Ereignisse binden. Die bestehende Auswahl beibehalten.

## Untersuchte Alternativen

Ein Status aus der Laufzusammenfassung kann eine Clientbeobachtung und eine Regelentscheidung aus verschiedenen Anfragen zusammenführen. Der Collector prüft deshalb Clientbeobachtung und natives Ereignis gemeinsam.

## Implementierungsentscheidung

Die H1-Baseline sendet drei zusätzliche Anfragen. Der Collector bindet den P3-403 und den P4-First-Byte-Beleg an das jeweilige native Ereignis. Die P3-Statusmetadaten verlangen das Hostereignis, da Envoy zusätzlich die Engine-Entscheidung ausgibt.

## Geänderte Dateien und Tests

Der Envoy-H1-Shellrunner und sein Client, der No-CRS-Collector und der Finalizer sowie ihre bestehenden fokussierten Testmodule sind aktualisiert. Die nativen Inventarbindungen und das Spezialtestarchiv wurden regeneriert.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

## Sicherheitsauswirkung

Die Normalisierung verlangt den exakten Lauf, die Transaktion und eine native Hostintervention. Negativtests prüfen eine fremde Anfrage, einen anderen Lauf, widersprüchliche Interventionsdaten und doppelte native Hostereignisse.

## Dokumentation und Runtime-Evidenz

Die Änderung erfasst zusätzliche Evidenz im bestehenden Laufpfad. Der lokale Lauf und der exportierte Vergleich halten native und normalisierte Beobachtungen fest.

### Native Transportabdeckung

Der vollständige Lifecycle führt die fünf gepflegten H2-Proben und einen eigenen Strict-H1-Prüfer für die ausgewählten Fälle aus. Ein unabhängiger Client beobachtet das Ende des HTTP/2-Streams oder die unvollständige HTTP/1.1-Antwort. Kontrollverbindung und Folgeanfrage werden getrennt gemessen. Der Finalizer bewahrt die Rohbelege auf, öffnet sie erneut und bindet ihre Digests an Lauf und Quellrevisionen. Das Common-Engine-Ereignis und die gemessenen Transportfakten bleiben getrennt.

Die H1-Safe-Fixture sendet den P4-Marker über zwei Response-Chunks. Der Collector übernimmt den Split-Beleg nach Clientbeobachtung des ersten Teils an der Barriere, vollständig übertragenem Body und passender nativer Regelentscheidung samt Laufzeitabschluss. Die Ereignis-Allowlist nimmt dafür das zusätzliche boolesche Feld auf.

Die privaten H1-Lifecycle-Proben führen einen Einzelrequest mit anschließendem Shutdown und eine zusammenhängende 200/403/200-Folge aus. Die private P1-Fixture konfiguriert den unterstützten Header für die Transaktionskennung. Das Audit lässt Header- und Body-Abschnitte weg und bindet Regel-IDs an HTTP-Antworten und native Completions. Die zusätzlichen Hostbelege werden anhand ihrer versiegelten Dateien erneut geprüft.

## Nicht ausgeführte Prüfungen

Kanonische Abnahme verlangt saubere exakte Quellen, unveränderte Provenienzprüfung und vollständige Abdeckung der ausgewählten Originalfälle. Tatsächliche Aufrufe, Endberichte und Ausführungsresultate werden außerhalb des Repositories geführt.

## Einschränkungen und Restrisiko

H1- und H2-Nachweise bleiben getrennt, bis sie in die kanonische Auswertung eingebunden sind. Der ausgewählte P4-Vertrag `minimal` benötigt seine ursprüngliche fachliche Klärung, da Envoy Off, Safe und Strict zulässt. Aus Quell- oder Unitprüfungen wird keine neue Profilfreigabe abgeleitet.

## Finaler Diff- und Review-Status

Der Kandidat wurde lokal gegen Parent `5e2199dc` geprüft. Der Framework-Pin bleibt `5e2dfc17`.
