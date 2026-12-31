# Change Record: CR-20261231-active-common-code-only

**Sprache:** [English](CR-20261231-active-common-code-only.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | CR-20261231-active-common-code-only |
| Datum (UTC) | 2026-12-31 |
| Basisrevision | `ecce3d114adc153872e4dc9674d05bed4f95a30e` |

## Motivation und Problemstellung

Das Connector-Repository behält in `common` nur Code, den ein Connector verwendet. Das Framework verlangte und testete noch Module, die kein Connector aufruft. Deshalb ließen sie sich nicht entfernen.

## Betroffene Komponenten und Sicherheitsgrenzen

Die Prüfungen der Common-Verträge, der Common-Helfer-Smoke, die C-Standardprüfungen von drei Connectoren und das aktive Testinventar. Keine Sicherheitsgrenze wird geschwächt: Die Prüfungen für Remote-Regeln, Limits und Events ohne Nutzdaten bleiben.

## Akzeptanzkriterien

Die geänderten Prüfungen bestehen mit der Connector-Revision, die die unbenutzten Module enthält, und mit der Revision ohne sie.

## Geprüfte Alternativen

Eine Abfrage mit `__has_include` je Modul würde Tests für Code behalten, den niemand verwendet.

## Implementierungsentscheidung

- Die Prüfungen verlangen die unbenutzten Module, die C++-Wrapper und die Hilfsfunktionen ohne Aufrufer nicht mehr.
- Der Smoke baut das späte P4-Abbruch-Event selbst. Alle Prüfungen des JSON-Schreibers bleiben damit erhalten.
- `connector_source_paths` nennt die 35 unbenutzten Produktdateien nicht mehr.
- Zwei Erwartungen im Smoke waren veraltet und schlugen auch auf der Basis fehl: Ein zu großer Header ergibt jetzt 431, und eine unsichere Transaktions-ID vom Client wird durch die Ersatz-ID ersetzt.

## Geänderte Dateien und Tests

`check-common-helpers.sh`, `check-common-sdk-contract.py`, `check-adapter-contracts.py`, `check-build-contracts.py`, `check-origin-governance.py`, die C-Standardprüfungen von Apache, NGINX und HAProxy, die Katalog-Smokes, `test_remote_rules_disabled.py`, `generate-common-docs.py`, die Action common-structure, `active-cases.json` und das generierte Testarchiv.

## Befehle und Ergebnisse

- Die 13 betroffenen Prüfungen liefen mit dem Basis-Framework und mit dieser Änderung jeweils gegen Connector-`main` sowie mit dieser Änderung gegen das verkleinerte `common`. Der Helfer-Smoke schlug vorher fehl und besteht jetzt. Alle anderen liefern dasselbe Ergebnis wie die Basis.
- `update-inventory-bindings.py --apply` und `update-test-archive.py`: Inventar verifiziert.

## Sicherheitsauswirkung

Es wurde keine Sicherheitslücke behoben. Die Ablehnung von Remote-Regeln bleibt für Konfiguration, Loader und Runtime geprüft.

## Dokumentation und Runtime-Nachweise

Der generierte Common-Überblick nennt keine entfernten Teile mehr. Es wurden keine Runtime-Nachweise erhoben.

## Nicht ausgeführte Prüfungen

Profile mit echten Hosts liefen nicht. Diese Änderung berührt sie nicht.

## Einschränkungen und Restrisiko

`test_apache_and_nginx_directives_fail_before_native_conversion` schlägt schon auf der Basis fehl, weil der NGINX-Connector die erwartete Meldung nicht mehr enthält. Daran ändert sich hier nichts. Zwischen dieser Änderung und dem Entfernen im Connector-Repository haben die unbenutzten Module keinen Test.

## Abschließender Diff- und Prüfstatus

Als vollständiger Diff geprüft. Es kamen keine Geheimnisse oder Nutzdaten hinzu.
