# Connectoren mit einem Verhaltensvertrag vergleichen

**Sprache:** [English](CR-20261225-connector-parity.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | CR-20261225-connector-parity |
| Datum (UTC) | 2026-12-25 |
| Basis-Revision | 6e59c96982bc70762449f26f5a32d9731c0d2843 |

## Motivation und Problemstellung

Alle Connectoren sollen dieselbe Anfrage gleich beantworten. Unterschiede wurden bisher mit
lokalen Skripten gemessen, die nicht im Repository liegen. Deshalb konnte niemand den
Vergleich wiederholen oder erkennen, wann ein Connector das Ziel erreicht.

## Betroffene Komponenten und Sicherheitsgrenzen

Die Änderung ergänzt einen Vertrag, ein Kommandozeilenwerkzeug, dessen Tests, ein
Make-Target und Dokumentation. Das Werkzeug nimmt nur Loopback-Adressen an, startet sein
Backend auf 127.0.0.1 und schreibt keine Request- oder Response-Bodys in sein Ergebnis.
Keine Vertrauensgrenze ändert sich.

## Akzeptanzkriterien

- Ein Befehl führt dieselben Fälle gegen jeden Connector aus.
- Eine gesperrte Anfrage, die die Anwendung erreicht, ist ein Fehler.
- Eine verkürzte Antwort gilt nur als Abbruch, wenn der Client sie erkennen kann.
- Ein eingeschränktes Profil erscheint als `LIMITED` und nie als `PASS`.
- Das Phase-4-Log des Connectors lässt sich im selben Lauf prüfen.

## Untersuchte Alternativen

Neue YAML-Fälle für die vorhandenen Runner bräuchten je Host ein eigenes Harness und würden
parallele Anfragen und abgebrochene Übertragungen nicht abdecken. Eine Erweiterung von
`protocol_client.py` würde dessen Evidenzvertrag mit einer Entwicklungsprüfung vermischen.

## Implementierungsentscheidung

- `connector-parity-contract.json` enthält 19 Fälle für `off`, `safe` und `strict` sowie die
  Ausnahmen von `envoy-ext-authz` und `traefik-forwardauth`.
- `connector_parity.py` startet ein kleines Backend, sendet die Anfragen mit Curl und
  vergleicht Status, Redirect-Ziel, Vollständigkeit und die Zahl der Anfragen am Backend.
- Die Regeln sind die vorhandenen aus `tests/rules/no-crs-baseline.conf`.
- Das Ergebnis weist aus, dass es kein kanonischer Nachweis ist.

## Geänderte Dateien und Tests

- `ci/checks/protocol/connector-parity-contract.json`
- `ci/checks/protocol/connector_parity.py`
- `tests/protocol_client/test_connector_parity.py`
- `Makefile`
- `docs/testing-and-evidence.md`, `docs/reference/variables.md` und ihre deutschen Fassungen

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

- `make check-documentation`
- `make lint`

## Sicherheitsauswirkung

Keine auf ein Produkt. Die Prüfung macht sichtbar, wenn eine Anfrage trotz sperrender Regel
die Anwendung erreicht.

## Dokumentation und Runtime-Evidenz

Die englische und die deutsche Dokumentation beschreiben das Target und seine Variablen. Die
Host-Läufe sind Entwicklungsprüfungen und kein kanonischer Nachweis.

## Nicht ausgeführte Prüfungen

HAProxy, Envoy, Traefik und lighttpd wurden nicht gestartet. HTTP/3 lief nicht, weil das
installierte Curl es nicht unterstützt.

## Einschränkungen und Restrisiko

Die Prüfung des Logs braucht eine separate Logdatei mit JSON-Zeilen. Einen Treffer im
allgemeinen Log des Hosts prüft sie nicht. Der Status für eine Anfrage über einer
Größengrenze gehört nicht zum Vertrag.

## Finaler Diff- und Review-Status

Der vollständige Diff wurde geprüft. Die Änderung wird als Draft-Pull-Request geliefert.
