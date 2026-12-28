# Folgekorrektur der Compiler- und Apache-Migrationsintegrität

**Sprache:** [English](20261101-03-compiler-migration-integrity.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | 20261101-03-compiler-migration-integrity |
| UTC-Datum | 2026-11-01 |
| Framework-Basisrevision | `91f5370c7eddcebdc7e49d2099c58054ec2d5d5d` |
| Issue oder Pull Request | Followup zu gemergtem Framework #148 für Parent-Draft #348; neuer PR ausstehend |

## Motivation und Problemstellung

Finale Integrationsprüfungen zeigten veraltete Compiler-Erwartungen vor der
Migration und einen Apache-AST-Goldenwert ohne die Ownership-Migration aus #142.
Dies sind Integritätsfehler bestehender Tests, keine neuen Connector-Runtime-Findings.

## Betroffene Komponenten und Sicherheitsgrenzen

Das Framework besitzt beide bestehenden Testmodule, Quellbindungen und
generierte Inventaransichten. Externe Parent-Eingabe ist
`b43faa78d403afd492c007e8f4a740ad21da1ac9` mit separat verantworteter,
uncommitteter Compiler-Generator-Korrektur. Kein Parent-Code gehört zu dieser
Framework-Änderung. MRTS bleibt unverändert/schreibgeschützt.

## Akzeptanzkriterien

Alle bestehenden Assertions, vollständigen Apache-AST-Schutz,
Mutationsempfindlichkeit und echte Make-Regelprüfung erhalten. Alle 44
bestehenden Methoden und acht Target-Kontrollen bestehen. Native
Inventarregenerierung/-prüfung und öffentliche Admission erhalten Auswahl und
historische IDs. Frische gehostete Followup-Prüfung und abhängiger Parent-Pin
bleiben erforderliche Auslieferungsschritte.

## Untersuchte Alternativen

Keine gelöschten Parent-Tests wiederherstellen, beliebige Targets akzeptieren,
Weiterleitung mocken, AST-Knoten ignorieren, zwei Golden-Hashes akzeptieren oder
Provenienz/Gates abschwächen. Nur unabhängig geprüfte Migrationserwartungen und
tatsächliche Regelerkennung anpassen.

## Implementierungsentscheidung

Compilerprüfungen verwenden migrierte Apache-/HAProxy-Harness-URLs und lesen
tatsächliche Regeln aus `connector_suite/connector.mk` nur, wenn das ausgewählte
Parent-Makefile seine explizite Weiterleitung enthält; Make-Zuweisungen sind
keine Targets.

Die unabhängige Rekonstruktion von Parent `c5993ed9` verwendet genau sechs
Ersetzungen: expliziter `connector_context`-Import, `ROOT` zu `connector_root()`
und `source_path` für Apache-Quelle, Dokumentation, Architekturreport und
APXS-Wrapper. Ihr Ergebnis ist byteidentisch zum Prüfercode seit #142.
Prädikate, Meldungen, Reihenfolge und Kontrollfluss bleiben erhalten. Nur der
geprüfte vollständige AST-Goldenwert ändert sich von
`2ea7f8e9c46f644deea24fe8879d7f9e30f2d820ce355302c0901779a762c49b` zu
`bb412c592b9d09f7e65224a51f005c8c7f07e150cad22302e2ff7e8fcf8c7722`.

## Geänderte Dateien und Tests

`test_compiler_guides.py` und `test_apache_common_adoption.py` unter
`connector_suite/modsecurity_connector_tests/` anpassen; keine neuen Methoden,
Fälle oder Selektoren. Eine bestehende Compiler-Quellbindung in
`active-cases.json` aktualisieren, danach Auswahlarchiv und Migrationsbaseline
nativ regenerieren. 526 feste Framework-Bindungen, 235 dynamische Produktquellen,
100/80 Standard- und 2586/1140 optionale Fälle/Ausführungen sowie alle 1993
Baseline-IDs bleiben erhalten. Der gepaarte #148-Record korrigiert nur die
Go-Bezeichnung: 1.27.3 ist die ausgewählte Toolchain; 1.26.9 ist das Modulminimum,
kein Toolchain-Pin. Versionen und Abhängigkeiten bleiben unverändert.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

- `make check-apache-common-adoption ON_DEMAND_TESTS=1`
- `python -m unittest`
- `python -m modsecurity_test_framework.connector --check`
- `make check-documentation check-canonical-common-pins check-canonical-python-pins check-canonical-workflow-pins check-canonical-crs-contract-pins`

## Sicherheitsauswirkung

Integritätswartung, keine Security-Remediation einer validierten Schwachstelle.
Vollständige AST-Abdeckung und bestehende Mutationsprüfungen bleiben erhalten;
kein alternativer Hash, ignoriertes Prädikat, Kontextbypass, gelockerte
Compilerwarnung oder abgeschwächtes Gate.

## Dokumentation und Runtime-Evidenz

`docs/connector-test-suite.md` / `.de.md` und diesen gepaarten Record anpassen.
Begrenzte Tests und statische/Katalognachweise belegen kein echtes
Host-/TLS-/H2-/H3-Verhalten. Framework #148 ist bereits an der genannten Basis
gemergt; dieses Followup hat am Vorbereitungsstand keinen veröffentlichten PR,
headgenauen gehosteten Nachweis oder Merge.

## Nicht ausgeführte Prüfungen

Frische gehostete Followup-CI/Sonar, Review und Integration stehen noch aus.
Keine breite Qualifikationskampagne, Live-TLS-/H2-/H3-Verkehr, neue
Toolchain/Version, MRTS-Ausführung oder Standard-Suite-Erweiterung; dies liegt
außerhalb dieses Inkrements.

## Einschränkungen und Restrisiko

Externe Parent-Generator-Korrektur und exakter finaler Framework-Pin sind
getrennte erforderliche Änderungen; Parent #348 bleibt Draft/ungemergt.
Katalog-Admission führt keine Fälle aus und erledigt nicht die breitere
ursprüngliche Protokollqualifikation.

## Finaler Diff- und Review-Status
Task-eigene Framework-Vorbereitung;
Sechsundzwanzig isolierte Make-Parser-Kontrollen erhalten exakte Target- und
Zuweisungsgrenzen; dies ist statische Erkennung, keine Make-Ausführung.
Frische gehostete Prüfung steht noch aus. Die Dokumentation enthält nur sichere
Zusammenfassungen und geprüfte Hashes, keine Secrets, Roh-Bodies,
Zugangsdaten oder vollständigen Umgebungsdumps.

### Abstimmung mit aktuellem Master

Unabhängiges #147 führte den Master von der anfänglichen Basis auf
`5ef57603a4933f18c988f1f9f32b93f478182440`, während der zuerst veröffentlichte
#150-Head `e1b4f8b24ab95749d685db3e6581e26da302dd57` geprüft wurde. Ein
normaler Merge hat einen Inventarkonflikt. Beide neuen Master-Preflight-Bindungen,
ihre fünf bestehenden Standardverbraucher und den Compilerquellhash aus #150
erhalten, dann Inventar-/Archiv-/Migrationsansichten nativ regenerieren.
Der gemeinsame Katalog hat 528 feste Framework-Bindungen / 235 Produktpfade,
unveränderte 100/80 Standard- und 2586/1140 optionale Fälle/Ausführungen sowie
1993 Baseline-IDs.

Das unabhängige begrenzte Quellreview bestätigt durch #147 unveränderte
Apache-Prüfer/-Tests, Compilertest, Make-Weiterleitung, Harness-Pfade, Kontext
und Source-Map-Verträge. Keine semantische #150-Anpassung oder zusätzliche
Hostkampagne ist erforderlich. Alle Nachweise des ersten Heads oben bleiben
historisch; abgestimmte lokale Prüfungen und frische headgenaue Hosted-CI/Sonar
sind vor Integration/Pinning erforderlich.

Dies ersetzt weder headgenaue Hosted-Prüfungen noch die tatsächliche
Master-Verifikation.
