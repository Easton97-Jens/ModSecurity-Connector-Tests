# Abhängigkeiten der NGINX-Mapper-Status-Fixture korrigieren

**Sprache:** Deutsch | [English](20261102-01-nginx-mapper-status-fixture.md)

## Identität

| Feld | Wert |
| --- | --- |
| Change ID | 20261102-01-nginx-mapper-status-fixture |
| UTC date | 2026-11-02 |
| Framework base revision | `bc08ee7ca413012da189902b8b9c61c98151e76b` |
| Issue or pull request | Framework-PR #153; externer Connector-PR #348; separat autorisierten Integrationsstand unten beachten |

## Motivation und Problemstellung
Der echte Request-Mapper ruft jetzt `ngx_http_modsecurity_http3_authority` auf.
Die eigenständige Fixture extrahierte den Mapper, aber nicht diese im Header
definierte Abhängigkeit. Reproduziert mit obiger aktueller
Framework-Basis und externem Connector-Input
`97dfcaddb698d5b95c3f78531eb81803699ffbe1`.

## Betroffene Komponenten und Sicherheitsgrenzen

Nur Framework-Testkonstruktion und nativ generierte Beschreibungen ändern sich.
Kein Connector-Produktcode, keine Runtime-Entscheidung, Abhängigkeitsversion oder
MRTS-Datei ändert sich. Echte Allokations-/interne Fehler und strenge Warnungen
bleiben erhalten; Compiler-Setupfehler dürfen nicht als bestandene Tests gelten.

## Akzeptanzkriterien

Die fünf vorhandenen Methoden kompilieren mit `-std=c17 -Wall -Wextra -Werror`,
laufen ohne Skips und behalten alle Assertions. Gültiges Mapping wird weiterhin
akzeptiert; beide Pointer-Fehler und acht Poolfehler bleiben HTTP500,
Headerüberschreitung bleibt HTTP400, das Null-Limit bleibt akzeptiert.
Standardauswahl erhalten und echte Helper-Übernahme unabhängig prüfen.

## Untersuchte Alternativen

Kein Authority-Stub, keine kopierte Alternativimplementierung, kein Entfernen von
`-Werror`, keine Produktänderung, entfernten Negativfälle oder weggefilterte
Fixture. Tatsächliche Header-Funktionen mit bestehendem Extraktor übernehmen.

## Implementierungsentscheidung

Echten `ngx_http_modsecurity_next_header` vor seinem echten Authority-Aufrufer
extrahieren; die vom zeilenbasierten Extraktor ausgelassenen Signaturen
`static ngx_inline ngx_table_elt_t *` und `static ngx_inline ngx_str_t` erhalten.
Hostfelder, Null-String-/Inline-/Versionsmakros und das Host-Primitiv für
Groß-/Kleinschreibungsvergleich bereitstellen. Der unveränderte HTTP/1.1-Request
initialisiert neue Hostfelder mit NULL. HTTP/3 ist zur Kompilierung standardmäßig
aktiv; explizites `CC='cc -DNGX_HTTP_V3=0'` prüft auch den deaktivierten Zweig.
Das ist bedingte Fixture-Kompilierung, keine neue Protokollqualifikation.

## Geänderte Dateien und Tests

Nur `connector_suite/modsecurity_connector_tests/test_nginx_request_mapper_status.py`,
natives Auswahlarchiv, Migrationsbaseline und Test-Map sowie diesen zweisprachigen
Record ändern. Keine neuen Methoden/Selektoren/Fälle. ASTs aller fünf Methoden und
von `probe` sind zur Basis identisch. Vierzehn Probes und zehn benannte Unterfälle
bleiben:1gültig,2Pointer-Fehler,8Allokationsfehler,2Headergrenzen,1Null-Limit.
Vorhandene Inventarbytes unverändert:100/80Standardfälle/-Ausführungen,
2586/1140On-Demand,528feste Framework-Quellbindungen,235revisionsgebundene
Product-Pfade und1993erhaltene Baseline-IDs.
Der native Migrationsgenerator aktualisiert außerdem bestehende externe
Envoy-Makefile-Aufruferzeilen für die explizit gewählte Connector-Revision;
kein Selektor oder Produktcode ändert sich.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

Vorhandene Befehlsbeispiele ohne aufgezeichnete Resultate:

```text
ON_DEMAND_TESTS=1
TEST_ROOT=$FRAMEWORK_ROOT
FRAMEWORK_ROOT=<explicit selected Framework checkout>
FRAMEWORK_REVISION=bc08ee7ca413012da189902b8b9c61c98151e76b
CONNECTOR_ROOT=<explicit selected Connector checkout>
CONNECTOR_REVISION=97dfcaddb698d5b95c3f78531eb81803699ffbe1
CONNECTOR_TEST_PROFILE=protocol-integrity
CONNECTOR_TEST_OUTPUT_ROOT=$EXTERNAL_RUN
RUNNER_TEMP=$EXTERNAL_RUN/after
TMPDIR=$EXTERNAL_TMP
PYTHONPATH=$FRAMEWORK_ROOT:$FRAMEWORK_ROOT/connector_suite
PYTHONDONTWRITEBYTECODE=1
PYTHONNOUSERSITE=1
```

- `modsecurity_connector_tests.test_nginx_request_mapper_status.NginxRequestMapperStatusTests.`

## Sicherheitsauswirkung

Testintegritätskorrektur, keine Behebung einer validierten Produktlücke.
Kein Erfolgsstub, keine Warnungsunterdrückung, Auswahl-/Collector-Ausnahme,
Gate-Abschwächung oder manuelle Digeständerung. Fehlerkontrollen bleiben erhalten.

## Dokumentation und Runtime-Evidenz

Dieser EN/DE-Change-Record ist die einzige gepflegte Textänderung.
Ergebnisse belegen eigenständige C-Kompilierung und fokussierte Verträge,
kein gehostetes NGINX-/TLS-/H2-/H3-Verhalten. Keine Hostkampagne oder MRTS-Ausführung.

## Nicht ausgeführte Prüfungen

Vollständige Standard-/historische Suiten und H2-/H3-Qualifikation sind nicht Teil
dieses begrenzten Auftrags. Frische Dokumentations-/Secret-Prüfungen, finales
Commitpaar und New-Head-CI/CodeQL/Sonar bleiben an diesem Vorbereitungspunkt
Lieferschritte; alte grüne Heads sind keine Evidenz für neue Commits.

## Einschränkungen und Restrisiko

Eigener veröffentlichter exakter Fixcommit und unabhängige Hosted-Prüfungen stehen
noch aus. Connector #348 darf den veröffentlichten PR-SHA laut Abhängigkeitsvertrag
vorläufig pinnen; Framework muss vor einem späteren Connector-Merge integriert
werden. Hier ist kein Merge autorisiert. Externe Connector-/MRTS-Zuständigkeit
bleiben getrennt; lokal uninitialisiertes MRTS ist keine verifizierte Provenienz.

## Finaler Diff- und Review-Status

Unabhängiges Read-only-Fixture-Review bestätigt echte Bodies/Signaturen/Reihenfolge
ohne Assertion-/Probe-Änderung. Abschließendes Staging-/Generator-/Doc-/Secret-Review
und Lieferevidenz werden bei Beobachtung separat erfasst. Keine Zugangsdaten,
vollständige geerbte Umgebung, Request-Bodies oder unbeschränkten Rohlogs enthalten.

### Abschließende lokale Vorbereitungsprüfungen

portable Beispiele korrigierten
die Records ohne Checkeränderung. Exakte expandierte lokale Pfade bleiben nur
in den genehmigten externen Receipts.
Unabhängiges EN/DE-Review bestätigt Parität. kein Rerun oder erfundener Status. Hosted-Prüfungen und finaler
Parent-Pin bleiben getrennte Lieferevidenz.

### Separat autorisierter Integrationsstand

Vorstehende Vorbereitungsergebnisse und Mergeverbot gehören zum ursprünglichen
Korrekturauftrag. Der aktuelle Benutzer autorisiert separat die reguläre
Integration von Framework #153, danach Repinning und Integration von Connector
#348, nur nach frischen Prüfungen am exakten Head. Squash ist die einzige
aktivierte Mergeart. Direkter Master-Push, Force-Push, administrativer Bypass,
abgeschwächte Prüfungen, MRTS-Änderungen und die separate Integration von
Connector #436 sind nicht autorisiert.

Framework-master ist auf `2a723ef05c85f8eaa85299826a9ec8f41c373736`
(#152) vorgerückt. Dessen unabhängige Traefik-/Lighttpd-CodeQL-Korrekturen und
Lighttpd-Source-Binding bleiben durch normalen additiven Basis-Merge erhalten.
Der einzige Inhaltskonflikt lag im generierten Migrationsbaseline; auch das
Archiv wurde neu generiert. Native Archiv-/Map-Generatoren endeten mit
100/80 Standardfällen/-ausführungen, 2586/1140 On-Demand und 1993 erhaltenen IDs.
Keine manuelle Digest- oder Selektoränderung. Fixture sowie alle fünf
Methoden-/Probe-Bodies bleiben gegenüber der Korrektur unverändert.

Integrations-Run-ID: `nginx-mapper-integration-20261102`. Framework-eigenen
Interpreter und expliziten externen Kontext oben mit externer Connector-Quelle
`b93f2fb2113824e200b41a87ad90918e1eb98e8f` und frisch aufgelösten Revisionen
verwenden. Frische Methodenprüfungen am eingecheckten Head in beiden
V3-Konfigurationen, angrenzende Verträge, Generatoren/Archiv/Bindings,
Dokumentation/Secrets, CI/CodeQL/Sonar einschließlich Issues/Hotspots,
Repository-Regeln und Post-Merge-Baum-/Masterprüfungen bleiben verpflichtend.
Beobachtete Receipts und exakte finale/Merge-SHAs werden extern und in
PR-Metadaten erhalten. Kein altes PASS wird auf neue Revisionen oder
Live-Protokollqualifikation übertragen. MRTS unverändert; keine
Branch-/Worktree-/Evidenzlöschung angefordert.

Die Zwischenstandsüberschrift folgt der vorhandenen Unterüberschriftenkonvention,
ohne den Checker zu ändern. Exakte eingecheckte Heads, angrenzende Verträge,
Generatoren, Dokumentation, Secrets und Post-Merge-Gates benötigen getrennte
externe Liefereceipts.