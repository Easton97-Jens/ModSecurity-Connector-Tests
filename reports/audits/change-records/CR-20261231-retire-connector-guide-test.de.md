# Change Record: CR-20261231-retire-connector-guide-test

**Sprache:** [English](CR-20261231-retire-connector-guide-test.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | CR-20261231-retire-connector-guide-test |
| UTC-Datum | 2026-12-31 |
| Framework-Basisrevision | `7cc749c69a17e482e895931a66ebaae25089af0b` |
| Issue oder Pull Request | Beim Schreiben keiner |

## Motivation und Problemstellung

Das Parent-Repository möchte `scripts/generate_connector_guides.py` löschen. Nichts führt diesen Generator noch aus; nur dieser Framework-Test lädt ihn. Außerdem nennt das Parent-Repository seinen Standardbranch in den Regeln jetzt `main` statt `master`. Das ändert die Digests, die dieses Repository festhält.

## Betroffene Komponenten und Sicherheitsgrenzen

Die Testauswahl in `connector_suite/` und `.codex/inheritance-manifest.toml`. Keine Sicherheitsgrenze ist betroffen.

## Akzeptanzkriterien

Das Parent-Repository kann den Generator löschen, ohne dass ein Framework-Ziel fehlschlägt. Die Archivprüfung besteht. Die vererbten Digests passen zu den aktualisierten Parent-Regeln.

## Untersuchte Alternativen

Den Test zu behalten, würde einen unbenutzten Generator am Leben halten. Ihn bei fehlendem Skript zu überspringen, würde einen echten Quellverlust verbergen.

## Implementierungsentscheidung

Den Test, sein Make-Ziel `check-connector-guides` und seinen Eintrag in der Source-Map entfernen und das Testarchiv neu erzeugen. Die eingefrorene Migrations-Baseline behält ihren historischen Eintrag. Die Digests hat das Aktualisierungswerkzeug des Parent-Repositorys geschrieben.

## Geänderte Dateien und Tests

Geändert: `connector_suite/connector.mk`, `connector_suite/source-map.json`, das erzeugte Testarchiv, der Quelldigest in `connector_suite/config/testing/active-cases.json`, `.codex/inheritance-manifest.toml` und dieses Recordpaar; entfernt: `connector_suite/modsecurity_connector_tests/test_connector_guides.py`. `test_compiler_guides.py` prüft weiterhin die Guides, die das Parent-Repository veröffentlicht.

## Befehle und Ergebnisse

| Befehl | Exit-Code | Kurzes Ergebnis | Run-ID oder zulässiger Evidenzpfad |
| --- | --- | --- | --- |
| `python connector_suite/modsecurity_connector_ci/tools/update-test-archive.py` | 0 | Archiv neu erzeugt | Keine |
| `python connector_suite/modsecurity_connector_ci/tools/update-test-archive.py --check` | 0 | Archiv aktuell | Keine |
| `python -P connector_suite/modsecurity_connector_ci/tools/update-inventory-bindings.py --check` | 0 | Bindungen nach `--apply` bestätigt | Keine |
| `python .codex/bin/update-codex-inheritance.py --target framework --write` (Parent) | 0 | acht Digests aktualisiert | Keine |

## Sicherheitsauswirkung

Es wurde keine Sicherheitslücke behoben, und das Sicherheitsverhalten ändert sich nicht.

## Dokumentation und Runtime-Evidenz

Dieses Recordpaar ist die einzige Dokumentationsänderung. Es wurde keine Runtime-Evidence erhoben.

## Nicht ausgeführte Prüfungen

Host-Runtime-Tests: Die Änderung berührt keinen Runtime-Pfad.

## Einschränkungen und Restrisiko

Die Digests passen erst, wenn die Parent-Änderung mit dem umbenannten Branch gemergt ist. Bis dahin meldet der lokale Vererbungsprüfer des Parent-Repositorys eine Abweichung; kein Workflow führt ihn aus.

## Finaler Diff- und Review-Status

Der Diff wurde auf Umfang, Whitespace und Secrets geprüft. Er wartet als Draft-Pull-Request auf Review.
