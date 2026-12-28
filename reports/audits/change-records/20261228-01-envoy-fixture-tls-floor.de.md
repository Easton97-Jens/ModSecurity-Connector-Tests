# Change Record: ausdrückliche TLS-Untergrenze der Envoy-Fixture

**Sprache:** Deutsch | [English](20261228-01-envoy-fixture-tls-floor.md)

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | 20261228-01-envoy-fixture-tls-floor |
| UTC-Datum | 2026-12-28 |
| Framework-Basisrevision | `b47be2547801ee20c8ba59546936dcd22611cc28` |

## Motivation und Problemstellung

Die Envoy-HTTP/2-Acceptance-Fixture soll ihre minimale TLS-Version ausdrücklich festlegen. Bei alleiniger Verwendung der Interpreter-Voreinstellung bleibt die Fixture-Regel implizit.

## Betroffene Komponenten und Sicherheitsgrenzen

Der Framework-eigene Loopback-Fixture-Server erzeugt seinen TLS-Kontext über `fixture_tls_context`. Bestehende Zertifikate und Listener bleiben die Eingaben. Parent-Connector-Code, Parent-Gitlink und MRTS liegen außerhalb dieser Änderung.

## Akzeptanzkriterien

TLS 1.2 oder neuer im tatsächlich von `start_fixture` verwendeten Kontext verlangen. Moderne Aushandlung, Zertifikatsprüfung sowie jede bestehende TLS-Regressionsmethode und jeden Legacy-Negativkontrollfall erhalten.

## Untersuchte Alternativen

Eine ausdrückliche Kontextregel macht die Zulassungsgrenze über unterstützte Python-Runtimes hinweg prüfbar. Query-Ausschlüsse und abgeschwächte Regressionen würden diese Regel nicht belegen.

## Implementierungsentscheidung

`minimum_version = ssl.TLSVersion.TLSv1_2` vor Laden der Zertifikatskette und Wrappen des Sockets setzen. Das bestehende Verhalten zur maximalen Version erhalten. Den tatsächlichen Fixture-Kontext in die gemeinsamen TLS-Regressionen aufnehmen.

## Geänderte Dateien und Tests

`connector_suite/adapters/envoy/harness/envoy_h2_acceptance.py` besitzt Kontextfabrik und Aufruf. `tests/security_regression/test_tls_protocol_floor.py` prüft diese Fabrik mit echten TLS-Gegenstellen im Speicher.

## Befehle und Ergebnisse

Prüfbefehl: `python -B -m unittest tests.security_regression.test_tls_protocol_floor -v`. Ausführungsergebnisse, Logs und Messwerte liegen im externen Aufgabenspeicher und im Delivery-Review.

## Sicherheitsauswirkung

Die Änderung legt eine ausdrückliche minimale Protokollversion fest. Runtime-Voreinstellungen können diese Grenze bereits erzwingen; die Änderung belegt keinen ausnutzbaren Legacy-Protokollpfad und behauptet keine betroffene Releaseversion.

## Dokumentation und Runtime-Evidenz

Dieses Sprachpaar beschreibt den Quellvertrag. TLS-Aushandlung auf Unit-Ebene qualifiziert keinen Envoy-Host, keinen Connector-Protokollsupport und keine Produktionsreife.

## Nicht ausgeführte Prüfungen

Der fokussierte TLS-Regressionsbefehl ist keine Envoy-Host-, Last- oder historische I12-Kampagne.

## Einschränkungen und Restrisiko

Die Kontextregel gilt für den Fixture-Server. Zertifikatserzeugung und alle anderen Kontexte behalten eigene Verträge. Integration in den Standardbranch und dessen anschließende Analyse sind getrennte Delivery-Schritte.

## Finaler Diff- und Review-Status

Umfang: Kontextfabrik und Aufruf, die bestehende Regressionssuite, dieses Sprachpaar und erforderliche quellgenerierte Metadaten. Die Maintainer-Freigabe wurde vor öffentlicher Delivery im privaten Review eingeholt. Endpunkt ist ein Draft-PR; Parent-Pointer-Änderung und Merge benötigen eigene Autorisierung.
