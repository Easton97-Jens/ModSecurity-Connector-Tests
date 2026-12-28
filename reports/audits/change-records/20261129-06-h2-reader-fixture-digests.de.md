# HTTP/2-Kompatibilität der Reader-Digest-Fixtures

**Sprache:** [English](20261129-06-h2-reader-fixture-digests.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | 20261129-06-h2-reader-fixture-digests |
| UTC-Datum | 2026-11-29 |
| Framework-Basisrevision | `132d8162111749f089a685db378e08c0569419a4` |
| Issue oder Pull Request | Lokale Fortsetzung zu Framework-PR #208 |

## Motivation und Problemstellung
Der gemeinsame HTTP/2-Validator verlangt jetzt Client-Body-Digests. Archivierte Companion-Metadaten entstanden vor diesem Feld; Ein separater HAProxy-Wire-Writer-Test konstruierte einen Client ohne Initialisierung seiner neuen Digestsammlung.

## Betroffene Komponenten und Sicherheitsgrenzen

Nur der Companion-Reader-Test und der HAProxy-SPOP-HTTP/2-Testaufbau ändern sich. Produktiver Digestvalidator und archivierte Clientmetadaten bleiben unverändert. Generierte Spezialistendefinitionen folgen ihrem Quellgenerator.

## Akzeptanzkriterien

Reader-Kontrollen akzeptieren explizit synthetische Digests und lehnen fehlende oder verfälschte Digests ab. Archivierte Metadaten allein werden vom aktuellen Validator weiterhin abgelehnt. Die Wire-Writer-Fehlerkontrolle erreicht den beabsichtigten Fehler beim exklusiven Schreiben und schließt ihren Socket.

## Untersuchte Alternativen

Abgeleitete Digests in archivierte Clientbeobachtungen einzutragen würde deren Herkunft falsch darstellen. Ein abgeschalteter Validator würde seinen Vertrag schwächen. Die Tests erzeugen deshalb ausdrücklich synthetische Digest-Eingaben im Speicher.

## Implementierungsentscheidung

Ein Testhelper berechnet Digests aus den harmlosen Entitäten des aktuellen Upstream-Producers und prüft deren Länge gegen die archivierten Bytezahlen. Testnamen kennzeichnen synthetische Digest-Eingaben. Kontrollen für fehlende und verfälschte Digests bleiben wirksam. Der manuell konstruierte Wire-Client initialisiert seine Digestsammlung wie sein Konstruktor.

## Geänderte Dateien und Tests

`test_companion_h2_acceptance.py` ergänzt synthetischen Aufbau und die ausdrückliche Ablehnung unveränderter Archivmetadaten; bestehende Verfälschungskontrollen prüfen auch fehlende und falsche Digests. `test_haproxy_spop_h2_acceptance.py` initialisiert die Writer-Fixture. Der native Archivgenerator erneuert Quellhashes und umbenannte Spezialistendefinitionen. Die aktive Inventarauswahl bleibt bei 80 Selektoren und 100 Fällen.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

## Sicherheitsauswirkung

Keine Security-Remediation oder Änderung produktiver Kontrollen. Digest-Ablehnung bleibt erzwungen. Keine Secrets oder privaten Rohdaten hinzugefügt.

## Dokumentation und Runtime-Evidenz

Dieses gepaarte Change Record beschreibt die Testkorrektur. Keine neue Host-Runtime- oder Lifecycle-Evidenz erhoben oder beansprucht. Die synthetischen Digests beweisen nicht, dass archivierte Clients diese Felder beobachteten.

## Nicht ausgeführte Prüfungen

Keine vollständige Hostmatrix und kein GitHub-Workflow gestartet. Lokales Sonar entfiel auf ausdrückliche Nutzeranweisung; gehostete Qualitätsprüfungen bleiben eine getrennte Delivery-Anforderung.

## Einschränkungen und Restrisiko

Diese Tests prüfen Reader- und Writer-Verträge. Sie qualifizieren historische Hostläufe nicht erneut und ersetzen keine fehlenden historischen Clientbeobachtungen.

## Finaler Diff- und Review-Status

Fokussierter Diff und Whitespace wurden geprüft. Archivmetadaten sind bytegleich zur Basis. Die Änderung bleibt als lokaler Framework-Commit für spätere Bündelung erhalten; keine Parent- oder MRTS-Änderung enthalten.
