# Protokollintegritätsintegration nach dem Testumzug

**Sprache:** [English](20261101-02-protocol-test-integration.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | 20261101-02-protocol-test-integration |
| UTC-Datum | 2026-11-01 |
| Framework-Basisrevision | `d503ddbea1a3b6df7766edc247b0a9886ff10668` |
| Issue oder Pull Request | Framework-Integration für Parent-Draft #348; Veröffentlichung ausstehend |

## Motivation und Problemstellung

Der abgeschlossene Umzug verschob alle Connector-Tests ins Framework. Dreizehn
Parent-#348-Prüfer-/Testdeltas verblieben an gelöschten Pfaden. Verwerfen verliert
24 Definitionen und Common-Protokollassertionen; Wiederherstellen verletzt
Eigentumsgrenzen. Der Nutzer wählte auch verifizierte Artefakt-/QUIC-Fixes aus
Drafts #143/#144 aus.

## Betroffene Komponenten und Sicherheitsgrenzen

Framework-Common-/Apache-/NGINX-Prüfer, sieben Python-Testmodule, drei Go-Testquellen
und Fixture-Annahme. Ein Mutationsprüfer muss seine tatsächlich kopierte Fixture
prüfen, keinen geerbten echten Parent. Parent-Source ist eine explizite externe
Validierungsabhängigkeit; keine Produktquelle, MRTS- oder fremde Host-Kontext-
Arbeit wird hier verändert.

## Akzeptanzkriterien

Alle13 zugeordneten Deltas und24 Definitionen erhalten;100 Standardfälle/
80 Ausführungen und alle Selektoren bewahren. Bindungen/Archiv/Map nativ
regenerieren. Positive Kontrollen bestehen; Mutationen erreichen den echten
Prüfer und scheitern. Integration vor separat autorisiertem Framework-Master-
Merge und exaktem Parent-Pin verifizieren. Kein Parent-Master-Merge oder breite
Qualifikationskampagne.

## Untersuchte Alternativen

Keine Parent-Tests wiederherstellen, alten Schema-Hash kopieren, Prüferverhalten
mocken, Kontext/Gates/Warnungen abschwächen oder ungeprüften Pin wählen.
Nur cwd auszuwählen genügte nicht. Ein echter isolierter Fixture-Git-Snapshot
erhält den Kontextvertrag ohne Produktionsbypass.

## Implementierungsentscheidung

Verifizierte #143 `b7d643f` und #144 `9e49913` normal mergen, dann Parent-
`db431efa`-Deltas über aktuelle Source-Map portieren. Standardauswahl erhalten.
Jeder Prüferprozess wählt den Git-HEAD seiner isolierten Fixture nach Mutation,
mit bereinigten Git-Overrides, isolierter Konfiguration und deaktivierten Hooks/
Templates/Signierung. Framework-Code/-Kontext bleiben echt und unverändert.
Nach Open im neuen Unvollständige-Antwort-UDS-Test idempotentes Close-Cleanup
registrieren.

## Geänderte Dateien und Tests

Die13 zugeordneten Quellen erhalten19 Go- und fünf Python-Definitionen sowie
bestehende Testerweiterungen/Common-Assertions. Gemeinsamer reiner Testhelfer
korrigiert Apache-/NGINX-Mutationseingaben. Vier generierte Inventar-/Archiv-/
Migrationsmap-Sichten, gepaarte Eigentumsdokumentation und Record aktualisieren.
#143/#144 behalten ihre Records und16 neu autorisierten On-demand-Methoden.
Keine Standardfälle hinzufügen oder in Sammlern verbergen.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

- `make check-common-helpers-c17 ON_DEMAND_TESTS=1`

## Sicherheitsauswirkung

Stellt Mutationseingabeherkunft wieder her und erhält Fail-closed-Protokoll-/
Phasen-/EOS-Verträge. Authentifizierung, Isolation, Warnungen, Gates und
Produktionskontextprüfung bleiben unverändert. Integritäts-/Regressionspflege,
keine neue validierte Connector-Schwachstelle oder authentifizierte Attestierung.

## Dokumentation und Runtime-Evidenz

EN/DE-Eigentumsanleitung und Record aktualisiert. Unit-/Race-/Common-Ergebnisse
belegen keinen echten Host-/TLS-/H2-/H3-Verkehr oder Lifecycle/Stream-Isolation.
Der übersprungene `TestUDSEngineNativeBodyPolicy` benötigt einen privaten
Common-/libModSecurity-UDS-Dienst; sein Echtdienstverhalten bleibt ungeprüft.

## Nicht ausgeführte Prüfungen

Keine volle historische/Standard-Suite-Kampagne, Live-Host-/TLS-/H2-/H3-
Qualifikation, neue Modul-/Toolchain-Version oder MRTS-Ausführung. Lokales
Go 1.27.3 entspricht der ausgewählten Toolchain; Modul-Minimum-Direktiven bleiben
bei 1.26.9 und sind kein Toolchain-Pin. Unveröffentlichte
Hosted-PR-/Master-Checks und Sonar stehen noch aus.

## Einschränkungen und Restrisiko

Protokollbewusste Prüfererwartungen binden die explizite Parent-Paritätssource.
Framework-Master-Integration und exakter Parent-Lock-/Workflow-Pin bleiben
getrennte Auslieferungsschritte; breitere ursprüngliche Qualifikation bleibt offen.

## Finaler Diff- und Review-Status

Die Sprachumschaltung des geerbten deutschen Informational-Response-Guides folgt English/Deutsch. Die 31 neuen Informational-Response-Leafdefinitionen behalten ihre getrennte Produktabhängigkeit; Quellverfügbarkeit oder Kompilierung bedeutet keine Ausführung oder vollständige Traefik-Qualifikation. Fremde Produktfixes, Selektoren, Assertions, Regeln und Gates bleiben unverändert. Native Generierung, Admission, Dokumentation, Hosted-CI/Sonar, Framework-Lieferung und abhängiger Parent-Pin benötigen jeweils passende Nachweise. Tatsächliche frühere Ausführungsresultate und Laufzahlen werden ausschließlich extern geführt.
