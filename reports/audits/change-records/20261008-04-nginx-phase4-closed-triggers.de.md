# Änderungsnachweis

**Sprache:** Deutsch | [English](20261008-04-nginx-phase4-closed-triggers.md)

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | 20261008-04-nginx-phase4-closed-triggers |
| UTC-Datum | 2026-10-08 |
| Framework-Basisrevision | `11e1d20990d4ecbbcf18641782b04f0bb6369c69` |

## Motivation und Problemstellung

Acht ausgewählte Required-Phase-4-Records besitzen keine angesetzte native Operation. Deklarative Future-Fixtures beweisen weder getrennte Verarbeitung noch EOS, Engine-Limit-Ergebnisse oder begrenzte native Metadaten.

## Betroffene Komponenten und Sicherheitsgrenzen

Geschlossener Framework-Eingabehelfer, NGINX-Fixtures und fokussierte Unittests. Tatsächliche Parent-Host-Operationen und native Produktbeobachtungen bleiben getrennte Grenzen.

## Akzeptanzkriterien

Geschlossene Eingaben behalten alle acht Identitäten, begrenzte Antwort-Chunks, ausdrückliche Engine-Limits und deterministische Wiederverwendungsquellen. Unbekannte Identitäten scheitern. Eingabespezifikationen enthalten keinen beobachteten Status und keine erfundenen Events.

## Untersuchte Alternativen

Off-Evidence für safe wiederzuverwenden, beobachtete Ergebnisse aus Eingaben zuzuweisen oder beliebige native Events anzunehmen würde den exakten Vertrag nicht belegen. Geschlossene Eingaben und separate echte Beobachtungen erhalten diese Unterschiede.

## Implementierungsentscheidung

`tests/runners/nginx_phase4_contracts.py` liefert frische begrenzte Spezifikationen und acht eindeutige NGINX-Fixtures. Ein Marker verteilt sich auf 16- und 11-Byte-Chunks; keiner trifft einzeln. Limit-Operationen verwenden 64/65-Byte-Antworten und ausdrückliche `SecResponseBodyLimitAction`-Werte `ProcessPartial` oder `Reject`. Die bestehende Required-Identität `phase4_deny_after_commit_log_only_minimal` verwendet aufgrund der neuesten ausdrücklichen Benutzerentscheidung "minimal muss in safe rein" den bestehenden Modus `safe`. Kein Parser-Modus oder Alias `minimal` wird eingeführt; bestehendes Legacy-Verhalten von off bleibt erhalten. EOS verwendet nur die exakte Split-Operation wieder; begrenzte Metadaten nur die exakte Over-Limit-Operation.

## Geänderte Dateien und Tests

Neuer Helfer, `tests/runners/test_nginx_phase4_contracts.py`, acht Fixtures unter `tests/cases/connector-specific/nginx/` sowie dieses EN/DE-Paar. Gemeinsame Katalog-/Schema-/Normalizer-Integration gehört dem Koordinator.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

- `make check-documentation`

## Sicherheitsauswirkung

Keine Selection-Verkleinerung, Validator-Abschwächung, Payload-Events, synthetischen nativen Beobachtungen oder MRTS-Schreibzugriffe. Die Engine besitzt weiterhin die Antwort-Inspektionspolitik; kein kumulatives Connector-Budget wird eingeführt.

## Dokumentation und Runtime-Evidenz

Eingabefixtures sind keine Evidence. Native Chunk-Zustellung, Regel-/EOS-Beobachtung, tatsächliche Engine-Inspektionslänge/-Aktion, Root/nobody, Clientergebnis, Cleanup und strenge kanonische Zuordnung bleiben erforderlich. Ein Off-Aufruf belegt nicht die getrennt ausgewählte Safe-Operation. Reject bleibt gemäß Quelldeklaration future, bis der echte native Operationsvertrag validiert ist; eine erfolgreiche HTTP-Erwartung wird nicht erfunden. Quelländerungen begründen weder finale Exact-Head-Coverage noch Protected-Abnahme. Tatsächliche Operationsresultate werden extern geführt.

## Nicht ausgeführte Prüfungen

Vollständiger Framework-Lint und finale integrierte Host-/CI-/Sonar-Validierung gehören dem Koordinator; Eingabetests ersetzen sie nicht.

## Einschränkungen und Restrisiko

Tatsächliche Engine-Inspektionslänge und natives Limit-Ergebnis sind durch Fixture-Größe oder an Append übergebene Bytes nicht belegt. Eigene native Beobachtung und strenge Zuordnung bleiben Pflicht.

## Finaler Diff- und Review-Status

Implementierung im exklusiven Worktree; keine Veröffentlichung oder Parent-Gitlink-Aktualisierung durch diesen Arbeitsstrang.
