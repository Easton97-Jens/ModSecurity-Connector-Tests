# Change Record: CR-20270101-phase4-native-dispatch

**Sprache:** [English](CR-20270101-phase4-native-dispatch.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | CR-20270101-phase4-native-dispatch |
| Datum (UTC) | 2027-01-01 |
| Basisrevision | `fd8d75acac1e1bd9a38f77d023194cf476a64374` |

## Motivation und Problemstellung

Die Connectoren halten eine Antwort künftig nicht mehr zurück, bis Phase 4 entschieden hat. Sie folgen ModSecurity-nginx, erweitert nur um die Phase-4-Entscheidung aus dessen Pull Requests 464, 465 und 466: Sind die Header noch nicht gesendet, antwortet jeder Modus mit der Regel. Sind sie gesendet, beenden `off` und `strict` die Antwort, und `safe` sendet sie vollständig. Die Prüfungen im Framework verlangen noch das Zurückhalten, und das Framework muss zuerst gemergt werden.

## Betroffene Komponenten und Sicherheitsgrenzen

Quellverträge, der Paritätsvertrag, die Laufmatrix, Testfixtures in C und Go, die Auswertung der Abnahmeläufe für Apache und Traefik, die Dokumentation und das generierte Inventar. Es ändert sich kein Produktcode.

## Akzeptanzkriterien

- Die Prüfungen akzeptieren Connector-`main` und die Connector-Revision ohne Zurückhalten.
- In der neuen Form wird ein verbliebenes Zurückhalten oder eine verlorene Entscheidung abgelehnt.
- Paritätsvertrag und Laufmatrix beschreiben das neue Verhalten jedes Modus.

## Untersuchte Alternativen

Die alte Form sofort zu entfernen, würde das Connector-Repository zwischen den beiden Merges rot machen.

## Implementierungsentscheidung

- Die Prüfer für NGINX und Apache haben einen zusätzlichen Vertrag für die direkte Form. Diese gilt nur, wenn kein Zustand für Header oder Body gespeichert wird.
- Der Paritätsvertrag kennt keine Haltegrenze mehr. Für NGINX ist der späte Abbruch einer Antwort mit `Content-Length` als Grenze vermerkt, weil ihr Body vollständig ausgeliefert sein kann, bevor ihr Ende gemeldet wird.
- Die Laufmatrix akzeptiert für eine kurze Phase-4-Antwort den Status der Regel oder das Ergebnis einer begonnenen Antwort. In `off` und `strict` akzeptiert sie auch eine geschlossene Verbindung ohne Daten. Die entsteht bei NGINX, solange die Header noch im Ausgabepuffer warten.
- Tests, die den Produktquelltext lesen, erkennen, welche Form der gebundene Connector hat.
- Späte Treffer in `off` gelten als Abbruch mit dem Grund `response_committed_off`, zusätzlich zum älteren Ergebnis von Apache.
- Go-Tests für ein spätes Ergebnis, das nur protokolliert wird, wählen `safe` ausdrücklich.

## Geänderte Dateien und Tests

`ci/checks/protocol/`, `connector_suite/modsecurity_connector_ci/checks/` (Apache, NGINX, Optionsreferenz), `apache_off_proof.py`, die Harnesse `run_apache_smoke.sh` und `traefik_native_h2_acceptance.py`, Connector-Tests und Fixtures für alle Hosts, `tests/runners/live_matrix*.py`, `tests/protocol_client/test_connector_parity.py`, sechs Fallkommentare, `docs/` sowie das generierte Inventar und Testarchiv.

## Befehle und Ergebnisse

- Alle 125 `check-*`-Ziele mit Connector-`main` und mit der neuen Connector-Revision: gleiche Ergebnisse.
- Alle 490 Testmodule der Connectoren, vorher (Connector-`main`) und nachher (neue Connector-Revision): gleiche Fehler, alle durch die lokale Umgebung, bis auf einen HAProxy-Test, der angepasst wurde und jetzt besteht. Ein Mutationsmodul für Traefik schlägt lokal in beiden Ständen wegen alter System-Header fehl.
- Die Common-Adoption-Prüfung für NGINX auf beiden Revisionen; die drei übrigen Fälle wurden angepasst und erneut ausgeführt.
- `live_matrix_run.py` mit HTTP/1.1, h2c und h2 gegen die neuen Connectoren: NGINX 144 von 144, Apache 144 von 144.
- Go-Tests mit Race-Detektor für Envoy und Traefik auf beiden Revisionen: gleiche Ergebnisse. `TestConstructorReceiptSelectionMatchesIndependentGoldenVector` schlägt auf beiden fehl.

## Sicherheitsauswirkung

Für den heutigen Connector wird keine Prüfung schwächer. Für die neue Form lehnen die Prüfungen ein Zurückhalten und eine verlorene späte Entscheidung ab.

## Dokumentation und Runtime-Evidenz

Die Lebenszyklusmatrix, die Katalogseite und die Evidenzseite sind in beiden Sprachen angepasst. Die Läufe sind Entwicklerprüfungen und keine kanonische Evidenz.

## Nicht ausgeführte Prüfungen

HTTP/3 sowie echte Hosts mit Envoy und Traefik.

## Einschränkungen und Restrisiko

Die alte Form kann entfallen, sobald das Connector-Repository die neue verwendet. Die Fall-ID `traefik_phase4_off_log_only` bleibt, weil ForwardAuth einen späten Treffer nur protokollieren kann.

## Finaler Diff- und Review-Status

Als vollständiger Diff geprüft. Es kamen keine Geheimnisse oder Nutzdaten hinzu.
