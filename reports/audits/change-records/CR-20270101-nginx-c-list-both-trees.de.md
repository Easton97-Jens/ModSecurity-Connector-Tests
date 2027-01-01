# Change Record: CR-20270101-nginx-c-list-both-trees

**Sprache:** [English](CR-20270101-nginx-c-list-both-trees.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | CR-20270101-nginx-c-list-both-trees |
| Datum (UTC) | 2027-01-01 |
| Basisrevision | `fd8d75acac1e1bd9a38f77d023194cf476a64374` |

## Motivation und Problemstellung

Die vorige Änderung hat `redaction.c` und `crs.c` aus der festen NGINX-Liste für die C-Standards entfernt. Connector-`main` baut beide Dateien noch, und eine Prüfung verlangt, dass die Liste genau zum NGINX-Build passt. Deshalb kann das Connector-Repository nicht auf den neuen Framework-Stand wechseln. Diesen Stand braucht es aber, bevor es die Dateien entfernen kann.

## Betroffene Komponenten und Sicherheitsgrenzen

Die NGINX-Prüfung der C-Standards und die zugehörige Verdrahtungsprüfung. Keine Sicherheitsgrenze ist betroffen.

## Akzeptanzkriterien

Beide Prüfungen bestehen mit einem Connector, der die zwei Dateien noch hat, und mit einem, der sie nicht mehr hat.

## Untersuchte Alternativen

Die zwei Namen ohne Bedingung wieder aufzunehmen, würde den Fehler nur auf die Connector-Änderung verschieben, die sie entfernt.

## Implementierungsentscheidung

Das Skript nimmt die zwei Dateien auf, solange sie im Connector vorhanden sind. Die Verdrahtungsprüfung übergeht sie nur, wenn sie fehlen. Eine vorhandene Datei, die im NGINX-Build fehlt, wird weiterhin gemeldet.

## Geänderte Dateien und Tests

`check-nginx-c-standards.sh`, `check-nginx-c-standard-wiring.py` und der neue Test `tests/ci_security/test_nginx_c_standard_sources.py`.

## Befehle und Ergebnisse

- `test_nginx_c_standard_sources.py`: 3 Tests bestehen.
- `make check-nginx-c-standards` mit NGINX-Quellen, gegen Connector-`main` und gegen den Connector-Branch ohne die Dateien: C17 und C23 übersetzen; C2y wird übersprungen, weil der lokale Compiler es nicht unterstützt.
- Alle 125 `check-*`-Ziele gegen Connector-`main`: Neu schlägt nur `check-python-version-contract` fehl, weil die Workflow-Pins in dieser lokalen Kombination noch den vorigen Framework-Stand nennen. Das Connector-Update ändert diese Pins.

## Sicherheitsauswirkung

Es wurde keine Sicherheitslücke behoben.

## Dokumentation und Runtime-Evidenz

Keine Dokumentation außer diesem Eintrag. Es wurden keine Runtime-Nachweise erhoben.

## Nicht ausgeführte Prüfungen

Profile mit echten Hosts liefen nicht. Diese Änderung berührt sie nicht.

## Einschränkungen und Restrisiko

Die Bedingung kann entfallen, sobald keine unterstützte Connector-Revision die zwei Dateien mehr hat.

## Finaler Diff- und Review-Status

Als vollständiger Diff geprüft. Es kamen keine Geheimnisse oder Nutzdaten hinzu.
