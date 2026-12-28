# Change Record: No-CRS-Sonar-Wartbarkeit

**Sprache:** [English](20261003-02-no-crs-sonar-maintainability.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | `20261003-02-no-crs-sonar-maintainability` |
| UTC-Datum | `2026-10-03` |
| Framework-Basisrevision | `b9b9534b7e0b15edad31393699ebd0617748148d` |
| Issue oder Pull Request | Framework-PR #135; externer Parent-PR #396 bleibt Draft |

## Motivation und Problemstellung
Dies ist nicht die unabhängige
historische Parent-PR #135. Ein bestandenes Gate bedeutet nicht Issue-Freiheit.

## Betroffene Komponenten und Sicherheitsgrenzen

`ci/checks/catalog/no_crs_baseline.py` und die dreizehn betroffenen
`tests/no_crs`-Module gehören dem Framework. Selection, Evidence-Matching,
Statusvorrang, Descriptor-gestützte Artefaktautorität und Receipt-Validierung
müssen unverändert bleiben. MRTS bleibt unverändert. Ein späteres Parent-
Gitlink-Update ist eine separat autorisierte Parent-Operation, keine
Framework-Sourceänderung.

## Akzeptanzkriterien

Echte Codeursachen ohne Suppressionen, Exclusions, Regeländerungen,
synthetische Runtime-Evidence oder verkleinerte Required-Auswahl entfernen.
Geordnete Fehlermeldungen, exakte Run-/Case-/Rule-/Phase-Identitäten, echte
aufbewahrte Bytes und Grenzen, geschlossene Config-Templates, No-Follow-
Admission, Cleanup und explizite Wiederverwendung erhalten. Fokus- und native
Framework-Gates sowie frisches Remote-Readback des exakten Heads verlangen.

## Untersuchte Alternativen

Validator-Abschwächung oder geänderte Sonar-Einstellungen würden die Ursachen
nicht beheben. Eine neue generische Validierungsabstraktion würde den Vertrag
unnötig erweitern. Kleine Helper-Extraktionen, Dateinamenkonstanten im vorhandenen
Stil und eng begrenzte Test-Assertion-/Exception-Hygiene nutzen.

## Implementierungsentscheidung

Die unveränderten Blattnamen `nginx.conf`, `stdout.log` und `stderr.log` in
Konstanten zentralisieren. Nach Ursachen getrennte Commits behandeln
Testdiagnostik und redundante Exception-Unterklassen. Acht eng begrenzte Helper
aus den vier komplexen Funktionen extrahieren; ursprüngliche Signaturen,
Validierungsreihenfolge, Descriptor-Ownership und explizite Evidence-Reuse-
Bedingungen erhalten. Katalog, Schema, Runner-Case, Capability, öffentlicher Vertrag und
Runtime-Verhalten werden nicht absichtlich geändert.

## Geänderte Dateien und Tests

Die genannte Produktdatei, die dreizehn durch Sonar identifizierten Testmodule,
dieses Record-Paar und der gepaarte Archivindex. Tests behalten geordnete
Spec-/Loader-Prüfungen; der Exception-Test bereitet Collaborators vor der einen
werfenden Invocation vor; der positive FIFO-Test behält sein Timeout und
scheitert bei einer unerwarteten Exception unmittelbar.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

## Sicherheitsauswirkung

Keine Sicherheitskontrolle wird gelockert und keine Runtime-Evidence erzeugt.
Die Wartbarkeitsarbeit erhält den vorhandenen Autoritäts-/Validierungsvertrag,
statt ihn zu reparieren oder zu erweitern. Descriptor-Lebensdauer, exaktes
Diagnose-Matching und selected-required Missing-Evidence bleiben verbindlich.

## Dokumentation und Runtime-Evidenz

Dieses EN/DE-Record-Paar und der Index dokumentieren den exakten Umfang.
Kein Connector-Lifecycle oder Full Exact-Head E2E wird in diesem Arbeitsschritt
gestartet. Alte Evidence wird nicht als neue Exact-Head-Evidence umetikettiert.

## Nicht ausgeführte Prüfungen

Full E2E ist ausdrücklich verboten. Remote-Prüfungen neu veröffentlichter
Commits stehen aus und dürfen vor echter Ausführung nicht behauptet werden.

## Einschränkungen und Restrisiko

Parity-Fixtures beweisen keine echte Hostausführung. Finale Sonar-Akzeptanz
benötigt den neu veröffentlichten exakten Framework-Head statt Baseline-Gate.
Framework-Delivery und Parent-Integration bleiben getrennt; keines ist ein Merge.

## Finaler Diff- und Review-Status
Der Dateinamenkonstanten-Schritt ist nach Einsetzen der unveränderten Werte für
das gesamte Modul AST-äquivalent. Ursprüngliche APIs und der Modul-AST außerhalb
der vier extrahierten Funktionen und ihrer acht Helper sind unverändert. Sonar/CI am neu
veröffentlichten SHA stehen noch aus. Secrets, generierte Runtime-Ergebnisse, MRTS-Änderungen
und Suppression-Konfiguration gehören nicht in diesen Change.
