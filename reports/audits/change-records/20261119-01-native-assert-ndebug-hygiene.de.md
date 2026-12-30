# Change Record

**Sprache:** [English](20261119-01-native-assert-ndebug-hygiene.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | 20261119-01-native-assert-ndebug-hygiene |
| UTC-Datum | 2026-11-19 |
| Framework-Basisrevision | `95f228936efe17fda24f21323ad87cd698940b48` |
| Issue oder Pull Request | Framework-Pull-Request für Branch `fix/test-assert-ndebug-hygiene-20261119`; zugehörige Parent-Änderung `CR-20261119-verified-cppcheck-findings-connector-hardening` |

## Motivation und Problemstellung
Native C-Tests nutzten `assert()` um Arbeit, die der Test zwingend ausführen muss:
Schreiben von Fixture-Dateien, `fclose()`, Pfadformatierung, Thread- und Socket-Aufbau sowie
die getestete Operation selbst. Mit `-DNDEBUG` expandiert `assert()` zu nichts. Ein solcher
Build übersprang diese Arbeit, konnte uninitialisierte Fixture-Pfade lesen, ließ
`FILE`-Handles offen und konnte `PASS` ausgeben, ohne den Code auszuführen. mit `-Werror` kompilierte er nicht
einmal, weil der gesamte Testkörper wegfiel. Cppcheck meldete diese Stellen als
`assertWithSideEffect` und `resourceLeak`.

## Betroffene Komponenten und Sicherheitsgrenzen

Native Framework-Testquellen unter `connector_suite/` und das generierte Spezialisten-Archiv.
Die Grenze ist die Testaussagekraft: Ein leeres Bestehen verdeckt Produktregressionen. Dieser
Record ändert weder Produktcode noch Connector-Laufzeitverhalten.

## Akzeptanzkriterien

- Jede nicht-I12-Framework-C/C++-Testquelle, die `<assert.h>` einbindet, hebt `NDEBUG` vor
  ihrem ersten Include auf.
- Jede `assertWithSideEffect`-Stelle, die ein realistischer Cppcheck-Lauf über die
  geänderten nicht-I12-Quellen meldet, ist auf `TEST_REQUIRE()` umgestellt, das sein
  Argument immer auswertet.
- Ein `-DNDEBUG`-Build führt die Prüfungen weiterhin aus und schlägt bei einer falschen
  Erwartung fehl.
- Ein Regressionstest für den Parent-Fix der SPOP-`rule_id`-Formatierung existiert.
- Das bestehende Verhalten der betroffenen Tests bleibt unverändert; das Spezialisten-Archiv
  stimmt mit seinem Generator überein, und das aktive Inventar bleibt bei 100 Fällen.

## Untersuchte Alternativen

- Nur `#undef NDEBUG`: garantiert die Ausführung, aber Analysewerkzeuge modellieren
  `assert()` weiterhin als entfernbar und melden weiter Lecks; als alleinige Maßnahme
  verworfen.
- Umstellung aller `assert()`-Aufrufe (rund 1.900): großer, nicht reviewbarer Diff;
  verworfen.
- Ein gemeinsamer neuer Header: Einige Quellen werden aus extrahierten oder materialisierten
  Kopien kompiliert, in denen ein neuer relativer Include fragil ist; gewählt wurde eine
  kleine Definition pro Datei.

## Implementierungsentscheidung
Die 16 Quellen/Header mit Seiteneffekt-Assertions erhielten eine
  geschützte `TEST_REQUIRE()`-Definition (`fprintf` nach `stderr` und `abort()` bei Fehler).
- 419 Assertion-Stellen wurden auf `TEST_REQUIRE()` umgestellt: die Stellen aus dem
  ursprünglichen Scan des gesamten Checkouts plus die, die ein realistischer Scan mit echten
  Include-Pfaden fand. Nur der Makroname änderte sich; die Ausdrücke sind unverändert.
- I12-Harnessquellen (`/i12/`-Pfade und `*_i12_*`-Probes) bleiben wegen des I12-Arbeitsstopps
  unverändert; dies setzt die Ausnahme im Regressionstest durch und ist dokumentiert.
- Neues `test_native_assert_ndebug_contract.py` (On-Demand): prüft die Schutzreihenfolge in
  allen erfassten Quellen und kompiliert `test_nginx_engine_call_budget.c` mit `-DNDEBUG`;
  die Kontrolle muss bestehen, ein verfälschtes `TEST_REQUIRE()` und ein verfälschtes
  einfaches `assert()` müssen fehlschlagen.
- `test_haproxy_spop_event_sink_failures.py`: neues Harness-Szenario `rule-id=` und
  `test_phase4_event_renders_only_positive_signed_rule_ids`.
- `connector_suite/reports/testing/test-selection-archive.generated.json` wurde mit seinem
  Generator `update-test-archive.py` neu erzeugt.

## Geänderte Dateien und Tests

- 26 C-Testquellen und 2 Test-Header unter `connector_suite/` (Schutz und/oder
  `TEST_REQUIRE()`), siehe Dateiliste des Pull Requests.
- `connector_suite/modsecurity_connector_tests/test_native_assert_ndebug_contract.py` (neu)
- `connector_suite/modsecurity_connector_tests/test_haproxy_spop_event_sink_failures.py`
- `connector_suite/reports/testing/test-selection-archive.generated.json` (generiert)
- Dieses Record-Paar.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

- `make check-active-inventory`

## Sicherheitsauswirkung
Keine
Sicherheitskontrolle, kein Gate, keine Suppression und kein Schwellenwert wurde abgeschwächt.

## Dokumentation und Runtime-Evidenz

Nur dieses Record-Paar. Es wurde keine Runtime- oder Lifecycle-Evidenz erhoben; alle
Ergebnisse sind Compile-, Unit- und Statikanalyse-Evidenz.

## Nicht ausgeführte Prüfungen

- Vollständige Framework-CI und Sonar-Analyse: laufen in der CI des Pull Requests.
- I12-Harnessquellen: bewusst unverändert (I12-Arbeitsstopp).
- `make test` und die vollständige Default-Matrix: außerhalb dieses begrenzten Fixes.

## Einschränkungen und Restrisiko

- Nicht umgestellte `assert()`-Aufrufe mit Seiteneffekten, die Cppcheck nicht erkennt,
  bleiben bestehen; der `#undef NDEBUG`-Schutz hält sie ausführbar.
- Der SPOP-`rule_id`-Regressionstest erwartet den zugehörigen Parent-Fix; gegen eine ältere
  Parent-Revision schlägt er absichtlich fehl.
- Fünf `assertWithSideEffect`-Stellen in I12-Quellen bleiben bestehen.

## Finaler Diff- und Review-Status

Diff auf Umfang, Whitespace (`git diff --check`) und Secrets geprüft; es sind keine
Zugangsdaten oder sensiblen Nutzdaten erfasst.
