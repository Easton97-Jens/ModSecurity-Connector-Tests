# Änderungsnachweis

**Sprache:** [English](20261211-02-haproxy-h2-native-observation.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | 20261211-02-haproxy-h2-native-observation |
| UTC-Datum | 2026-12-11 |
| Framework-Basisrevision | `6ba50a73bd4e828218d2e0a8518e44db62972e6a` |
| Issue oder Pull Request | H2-Folgekandidat; PR-Auslieferung offen. |

## Motivation und Problemstellung

Die HAProxy-H2-Validatoren müssen fehlende oder widersprüchliche native
P4-Beobachtungen abweisen. Eine Regelentscheidung oder eine Ergebnisangabe
allein belegt weder Matchvollständigkeit noch tatsächliche Hostaktion oder
Isolation eines anderen Streams. Der native P2-Nachweis benötigt außerdem
einen legitimen POST-Kontrollfall mit unabhängig beobachteter
Upstream-Bodyidentität.

Die Headernamen-Fixtures müssen Title-Case-Eingaben mit Operatoren abstimmen,
die Kleinbuchstaben vergleichen; dazu gehört die Transformation `t:lowercase`.
Die Malformed-XML-Fixture muss in Phase 2 das Parserfehler-Flag
`REQBODY_ERROR @eq 1` statt eines unqualifizierten XML-Ziels prüfen.
Bestehende Regel-IDs, der erwartete HTTP-Status `403` und die ursprünglichen
Requestbytes bleiben erhalten.

## Betroffene Komponenten und Sicherheitsgrenzen

Die Änderung betrifft die getrennten HTX- und SPOP/HTX-H2-Adapter, ihren
wiederverwendbaren Bundle-Validator, den SPOP-Beobachterbuilder und gezielte
Regressionstests. Sie verbindet originale Common-/native Einträge,
Owner-/Handle-/Lease-Identitäten, Client-Wirebeobachtungen und Upstream-Fakten.
Der Parent besitzt nativen P4-Produzenten und Laufzeitverhalten; diese
Framework-Änderung prüft deren Belege.

## Akzeptanzkriterien

Gesunde P4-Owner-Snapshots verlangen die erwarteten nativen Matches und eine
vollständige Beobachtung, einschließlich vollständiger MIME-Kontrolle ohne
Match. Unvollständige, fremde, doppelte, phasenfremde oder widersprüchliche
Einträge lassen die Zulassung scheitern. Ein späteres Host-Outcome muss
Owner-Identität und Reihenfolge erhalten. Der legitime POST verlangt natives
EOS/Zähler und unabhängige Upstream-Bodyidentität. Eine vollständige
H2-Profilabnahme verlangt alle zwölf ausgewählten Fälle. Eine Teilmenge
bleibt Teilnachweis des Profils und begründet keine Vollständigkeit.

## Untersuchte Alternativen

Ein gesundes Allow-Ergebnis ohne vollständige native Beobachtung würde einen
fehlenden Produzentenpfad zulassen. Gesunde EOS-/Zählerfelder für den
bestehenden abgelehnten SPOP-P2-Eintrag zu verlangen, würde dort nicht
verfügbare Belege erfinden. Der gewählte Vertrag prüft dessen echte Ablehnung
und exakte Clientbytes und verlangt vollständiges gesundes EOS/Zähler
weiterhin für den legitimen POST.

## Implementierungsentscheidung

Beide expliziten H2-Spezialkampagnen ohne `--case` wählen alle zwölf Fälle,
einschließlich Off, Reject, hoher Prüfgrenze und MIME-Kontrolle. Die
Bundle-Prüfung akzeptiert explizite `required_cases`; ihre CLI bietet
`--require-complete-profile`. Ausgewählte Originale können einzeln bestehen;
`complete_profile` bleibt jedoch false, bis der gesamte Fallsatz vorliegt.
Die Standardauswahl des aktiven Inventars ist davon unberührt.

Native P4-`rule_match`-Zeilen müssen vor genau einem `phase_complete` mit dem
Grund `native_phase4_matches_complete` stehen. Die protokollierte legitime
Regel ist `1100302`; die MIME-Kontrolle erwartet keinen Match.
`observation_incomplete`, falsche Bodyzähler und unerwartete Phasen lassen die
Prüfung scheitern. Ein späteres `host_outcome` muss nach dem Snapshot stehen
und zu Owner, Hostaktion, Transport und sichtbarem Status passen. Ohne
OUTCOME bleibt die Hostwirkung unbeobachtet.

SPOP schließt die nativen Handoff-/Claim-Mengen und ordnet eindeutige
Handle-/Lease-Identitäten dem Owner-EOS und der HTX-Transaktion zu.
Companion-Reject verwendet tatsächliche v3-Owner-EOS- und typisierte native
Abbruchbelege zusammen mit originalen Wirebeobachtungen. Ein erfundener
Common-BODY_LIMIT-Eintrag wird abgewiesen. Der SPOP-Beobachterbuilder fügt
Logging direkt nach dem nativen EOS-Aufruf ein und erhält nachfolgende
Produktionsanweisungen. Fehlende, geänderte und doppelte Anker lassen seine
Regressionstests scheitern.

Die beiden betroffenen `REQUEST_HEADERS_NAMES`-Fixtures wenden jetzt
`t:lowercase` auf Headernamen an. Das fehlerhafte XML-Fixture prüft
`REQBODY_ERROR @eq 1` in Phase 2 entsprechend seiner Parserfehler-Absicht.
Die bestehenden Regel-IDs, der erwartete Status 403 und die ursprünglichen
Request-Bytes bleiben erhalten. Die Änderungen betreffen
Framework-Testdefinitionen, nicht das Parent-Laufzeitverhalten.

## Geänderte Dateien und Tests

Die Änderung umfasst `haproxy_h2_acceptance.py`,
`haproxy_spop_h2_acceptance.py`, `haproxy_h2_bundle.py`,
`prepare-haproxy-spop-h2-test-build.py`, vier H2-Testmodule,
`tests/runners/native_h2_probe.py` und die zusammengehörigen
HAProxy-Harness-READMEs. Der Probe bindet den tatsächlich gesendeten
Requestbody per SHA256. SPOP lässt einen generischen Teardown-Fehler nur für
die ausgewählte Zielanfrage zusammen mit unabhängigen Client-RST- oder
Upstream-Abbruchbelegen zu. Negativtests verändern Vollständigkeit, Phase,
Owner-Claims, Zählerwerte, Upstream-Bodyidentität, OUTCOME-Reihenfolge und
Widersprüche, Teardown-Ursachen, Pflichtfallauswahl und Builder-Anker.

Derselbe Framework-Branch ändert zudem drei HAProxy-YAML-Fälle:
`duplicate_header_case_normalization_gap.yaml`,
`v3_request_headers_names_lowercase_runtime_difference.yaml` und
`xml_request_body_malformed_connector_gap.yaml`. Das generierte
Testauswahlarchiv wurde mit dem eingecheckten Generator erneut erzeugt und geprüft; die drei YAML-Änderungen änderten seine Ausgabe nicht.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

Vorhandene Befehlsbeispiele ohne aufgezeichnete Resultate:

```sh
python -m unittest \
  connector_suite.modsecurity_connector_tests.test_haproxy_h2_acceptance \
  connector_suite.modsecurity_connector_tests.test_haproxy_spop_h2_acceptance
```

- `make check-documentation`

## Sicherheitsauswirkung

Die Zulassung scheitert, wenn ein gesunder Snapshot, eine Quellidentität oder
eine native/Host-/Client-Zuordnung fehlt oder widersprüchlich ist. Der begrenzte
Beobachtungsvertrag erhält den Unterschied zwischen Engineentscheidung und
physischer Host- sowie Clientwirkung. Diese Fixture-Tests belegen keine
Sicherheitsbehebung am Connector und keine Produktionsreife.

## Dokumentation und Runtime-Evidenz

Die EN/DE-Ergänzungen der Harness-READMEs beschreiben die Spezialauswahl von
zwölf Fällen, Teilprofilsemantik, P2-Produzentengrenze, native
P4-Vollständigkeit und getrennte Host-Outcomes. Erneutes Öffnen des Bundles
und Quell-/Laufbindung bleiben erforderlich. `catalog_promotion` bleibt
`not_performed`.

Portable Task-Referenzen sind
`chat05-continuation-20261211/h2-htx-runtime-06/report.json`,
`chat05-continuation-20261211/h2-spop-runtime-04/report.json` sowie die zugehörigen
`h2-htx-runtime-06.bundle-validate.stdout.log` und
`h2-spop-runtime-04.bundle-validate.stdout.log` unter derselben Task-Wurzel.

- HTX-Receipt: `02f62d7984cc63735648ea976a31860e550cc8489a8e93c967700c5ae88feb52`
- SPOP-Receipt: `86a45865ce5c96e7a682d3cdbb15712c5c6486ec8c80ed18dd6bb63b2af65ef4`

Historische Quellinputs: Parent `f4650ba75be1a10ebed1a7555665fd0656e115a5`
mit Framework `6477b167c6316f8d42b0a90b9cecb20454f163a9` sowie Nachfolger
`6ba4e2c12d2a7b63ef6063686ecc2dd9c2c423fb`. SPOA-/HTX-Build- und Hostreceipts
werden ausschließlich extern aufbewahrt und an ihr jeweiliges Quellpaar gebunden.
Master-Integration und Fixture-Regeländerungen benötigen eigene Nachweise;
ein späterer Quellstand erbt keine Qualifikation.

Für alle drei aufgezeichneten Quellpaare bleibt `catalog_promotion`
`not_performed`; der SPOP-Bericht enthält
`full_acceptance_campaign=NOT_RUN`. Die historischen 51 Fälle und die
vollständige aktive Matrix bleiben offen.

Die H1-P3-Fixture ergänzt fünf native
Precommit-Ablehnungsfelder aus einem echten Hosteintrag; zehn Mutationen
prüfen fehlende oder widersprüchliche Werte. Die portablen Task-Logs sind
`chat05-continuation-20261211/h2-merge-h1-fourmodules-v2.stderr.log` und
`chat05-continuation-20261211/h2-merge-h2-fourmodules-v2.stderr.log`.

## Nicht ausgeführte Prüfungen

Native HAProxy-Hostläufe für die drei korrigierten YAMLs, CI für die
endgültige Revision, SonarQubeCloud Quality Gate mit null neuen
Issues, Parent-Gitlink-/Pin-Integration und PR-Auslieferung bleiben offen.
Jedes aufgezeichnete native Profil-Receipt qualifiziert nur sein jeweils
genanntes exaktes Parent-/Framework-Quellpaar. Jeder spätere PR-Stand benötigt
eine frische Hostqualifikation und die jeweils geltenden Gates.

## Einschränkungen und Restrisiko

Die Komponententests belegen Validatorverhalten an ihren Fixtures. Die
aufgezeichneten nativen Profilläufe qualifizieren H2-Resetreichweite,
Weiterbetrieb von Nachbar-/Folgestream, Cleanup und native Produzentenausgabe
getrennt für ihre ausgewählten Profile und ihr Quellpaar. Ein Einzelfall-PASS
bleibt Teilnachweis des Profils. Die kanonische Katalogübernahme und die
vollständige aktive Kampagne verlangen eigene Ausführungs- und Zulassungspfade.

## Finaler Diff- und Review-Status

Dieser Nachweis betrifft den H2-Kandidaten und drei HAProxy-Fixture-Korrekturen. Hauptagentenreview,
Prüfungen der aktuellen Revision und Auslieferung bleiben offen. Logs,
Anfrage-/Antwortnutzlasten und Secrets verbleiben außerhalb dieses Nachweises.
