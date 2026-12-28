# Change Record: CR-20261215-nginx-v105-adoption

**Sprache:** [English](CR-20261215-nginx-v105-adoption.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | CR-20261215-nginx-v105-adoption |
| UTC-Datum | 2026-12-15 |
| Framework-Basisrevision | `f6db24d6ff9a0dfcc0206f6f6682a733b0fb48d6` |
| Issue oder Pull Request | [Framework-PR #303](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/303) |

## Motivation und Problemstellung

Parent-[PR #568](https://github.com/Easton97-Jens/ModSecurity-conector/pull/568)
übernimmt selektiv Upstream-NGINX v1.0.5. Die bisher gepinnte Prüfung wies neun
geprüfte statische Strukturverträge zurück. Diese reine Framework-Änderung
akzeptiert die bisherige und neue geprüfte Parent-Form.

## Betroffene Komponenten und Sicherheitsgrenzen

Die Nginx-Common-Adoption-Prüfung und ihre Regressionstests erzwingen statische
Quelltextverträge. Nativer Connector-Code, CI-Workflows, Case-Inventar, MRTS
(standardmäßig nur lesend) und Parent-Gitlink bleiben unverändert.

## Akzeptanzkriterien

- Bisherige Common-Mapper-Validierung, Raw-Sink-Ownership,
  Precommit-Zulassung, Grenzen und Fail-closed-Pfade erhalten.
- Nur die geprüften Ablehnungen fehlender Methoden/URI und Main-/Subrequest-
  Header-Guards, synthetische/gelöschte Header-Traversierung und Encoding-
  Helferformen zulassen. Encoding-Header, Coding-Literale und Tokens prüfen.
- Kodierte Speicher-/Dateibereiche ohne nativen Append und falsche Completion
  beobachten; normale validierte Speicher-/Dateiauslieferung erhalten. Main-EOS
  und wartende Ersatzantworten für den neuen Precommit-Pfad erfordern.
- Makro-Ersetzungen neuer sicherheitsrelevanter Helfer-/Feldnamen ablehnen.
- Die zuvor akzeptierte Legacy-Form erhalten und veränderte neue Pfade in
  isolierten synthetischen Repository-Fixtures negativ prüfen.

## Untersuchte Alternativen

Strukturprüfungen zu entfernen oder beliebigen Kontrollfluss zu akzeptieren
würde den Vertrag schwächen. Nur die neue Quellform zu verlangen würde
kompatible ältere Parent-Revisionen ablehnen. Die bisherigen Prüfungen und
präzise neue Varianten bleiben erhalten.

## Implementierungsentscheidung

Explizite Varianten und positive/negative Fixture-Tests für die geprüfte
Quellform ergänzen; den Legacy-Pfad erhalten. Die nachträgliche
Dokumentationskorrektur verwendet exakt die aktuelle zweisprachige Vorlage,
ohne den Validator oder die Strukturprüfungsimplementierung zu ändern.

## Geänderte Dateien und Tests

- `connector_suite/modsecurity_connector_ci/checks/connectors/nginx/check-nginx-common-adoption.py`
- `connector_suite/modsecurity_connector_tests/test_nginx_common_adoption.py`
- Dieses EN/DE-Change-Record-Paar.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

## Sicherheitsauswirkung

Keine Connector-Security-Remediation in diesem Repository. Die statische
Vertragsabdeckung erhält Fail-closed-Pfade; positive und negative Tests
prüfen die neuen Varianten, ohne vorhandene Guards aufzuheben.

## Dokumentation und Runtime-Evidenz

Dieses Change-Record-Paar dokumentiert die statische Test-Evidenz. Beide
Quellstände wurden anhand exakter Revisionen abgerufen; die Fixture-Checkouts
sind lokale synthetische Git-Repositories. Keine native Runtime- oder
Lifecycle-Evidenz wurde erfasst.

## Nicht ausgeführte Prüfungen

Nativer Host, Protokollmatrix und vollständige Framework-CI benötigen eigene
quellengebundene Nachweise; gehostete Prüfungen bleiben verpflichtend.

## Einschränkungen und Restrisiko

Der gepinnte Parent nutzt weiterhin die ursprüngliche Prüfung. Das Framework
benötigt eigene erfolgreiche CI und Secrets-Verifikation, anschließend einen
separat geprüften Parent-PR `Update submodules`, bevor der abhängige Parent-PR
den neuen Pin übernehmen kann. Statische Prüfungen belegen keine
Runtime-Promotion.

## Finaler Diff- und Review-Status

Die Nachkorrektur ist auf dieses Dokumentationspaar beschränkt. Die
ursprünglichen Checker- und Testdateien wurden geprüft und mit verifizierten
Blob-Hashes hochgeladen. Gehostete Prüfungen am korrigierten exakten PR-Head
sind erforderlich; zum Stand dieses Records wird kein Merge beansprucht.
