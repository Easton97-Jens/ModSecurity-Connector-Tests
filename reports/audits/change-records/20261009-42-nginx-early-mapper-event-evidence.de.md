# Change Record

**Sprache:** [English](20261009-42-nginx-early-mapper-event-evidence.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | 20261009-42-nginx-early-mapper-event-evidence |
| UTC-Datum | 2026-10-09 |
| Framework-Basisrevision | b283851c1fd70a031832d2e95e10dfcc4bc4f068 |
| Issue oder Pull Request | Draft-Framework-PR #137 Follow-up |

## Motivation und Problemstellung

Echte NGINX-Common-Mapper-Fehler treten vor der Aufnahme kanonischer
Request-Metadaten auf. Ihr Source-`protocol_error` enthält deshalb leere
`method` und `uri`, während getrennt versiegelte Access-, Fault-, Config- und
Cleanup-Artefakte den tatsächlichen Request und die Transaction binden. Der
Bundle-Reader verlangte fälschlich die spätere Access-URI im frühen Event und
konnte echte R7-Evidence nicht aufbewahren.

## Betroffene Komponenten und Sicherheitsgrenzen

Der pure Common-Input-Fault-Vertrag und der strikte NGINX-Native-Bundle-Reader.
Source-Authority, Bytes, Receipts, Containment, Revisionen, Status,
Worker-Identität und Cleanup-Grenzen bleiben unverändert.

## Akzeptanzkriterien

Nur einen exakten frühen `protocol_error` mit leeren String-Werten für
Methode/URI und derselben Transaction akzeptieren. Fehlende, nichtleere,
fremde, falsch typisierte, doppelte oder falsch klassifizierte Events ablehnen.
Vor jeder Canonical-Projektion weiterhin exakte Access-/Fault-/Config-/Cleanup-
Korrelation und `driver_exit_code == 0` verlangen.

## Untersuchte Alternativen

Das Befüllen des Events aus rohen NGINX-Request-Daten wurde verworfen, weil das
Parent-Produkt diesen Fehlerpfad ausdrücklich auf bereits aufgenommene
kanonische Metadaten begrenzt. Das Weglassen der Methode-/URI-Prüfung wurde
verworfen, weil es die akzeptierte Form verbreitern würde.

## Implementierungsentscheidung

Die Pre-Mapping-Felder der beiden Common-Input-Fault-Records werden im puren
Helper und strikten Reader als exakt leer deklariert. Request-/Case-Identität
bleibt in authentifizierter Transaction, Access-Record, fester Konfiguration,
Own-Worker-Fault-Ledger und Cleanup-Event. Das aufbewahrte Source-Event wird nie
umgeschrieben.

## Geänderte Dateien und Tests

`tests/runners/nginx_common_input_faults.py`,
`tests/runners/nginx_native_operation_bundle.py`,
`tests/no_crs/test_nginx_common_input_faults.py`,
`tests/no_crs/test_nginx_native_operation_bundle.py` und dieses Record-Paar.
Positive Kontrollen decken beide Required-Cases ab; Negativkontrollen decken
nichtleere Methode oder URI sowie vorhandene Identitäts-, Rollen-, Phasen-,
Rule-, Reihenfolge-, Seal- und Pfadmutationen ab.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

- `make check-documentation`
- `make lint`

## Sicherheitsauswirkung

Kein Validator wird deaktiviert. Die akzeptierte Form wird auf exakte leere
Strings verengt und bleibt an unveränderliche unabhängige Evidence gebunden.
Die Security-Prüfung fand einen Evidence-Vertragsdefekt, keine validierte
Schwachstelle.

## Dokumentation und Runtime-Evidenz

Dieses englisch/deutsche Change-Record-Paar dokumentiert den Framework-Vertrag.
Historische Parent-Runtime-Artefakte bleiben ausschließlich extern und an ihre
ursprüngliche Revision gebunden; sie sind kein Framework- oder Current-Head-Nachweis.

## Nicht ausgeführte Prüfungen

Remote-CI/Sonar für den künftigen Commit, Parent-Gitlink-Integration, frischer
Build und der 97-Record-Lifecycle wurden noch nicht ausgeführt. Ruff bleibt
getrennt nicht verfügbar und wurde nicht ausgeführt.

## Einschränkungen und Restrisiko

Unit- und versiegelter Fixture-Erfolg belegen keine NGINX-Runtime. Der Parent-
Selector muss gemeinsam mit diesem Reader integriert werden; danach müssen
frische Exact-Source-Artefakte und echte Root/nobody-Requests finale Canonical-
Evidence erzeugen.

## Finaler Diff- und Review-Status

Fokussierter Diff und unabhängige Code-/Security-Prüfung fanden kein
handlungsrelevantes Problem; Dokumentation, 405 No-CRS-Tests und der korrekt
Root-gebundene breite Lint sind grün. Finaler Commit/Push/Readback und aktueller
Remote-Quality-Status stehen aus. Kein Merge, History-Rewrite oder MRTS-
Änderung.
