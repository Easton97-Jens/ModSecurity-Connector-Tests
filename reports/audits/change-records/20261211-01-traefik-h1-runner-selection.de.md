# Traefik-H1-Auswahl zulassen sowie Modus- und Abschlussbelege prüfen

**Sprache:** Deutsch | [English](20261211-01-traefik-h1-runner-selection.md)

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | 20261211-01-traefik-h1-runner-selection |
| UTC-Datum | 2026-12-11 |
| Framework-Basisrevision | `c6f4ad2eca003a369eba798b6d0f293dae9592e7` |
| Issue oder Pull Request | Framework-PR #246; der aktuelle Lieferstand steht in GitHub und der Aufgabenübergabe |

## Motivation und Problemstellung

Der No-CRS-Katalog und spätere Shell-Zweige kannten `traefik_native_h1_v1` und `traefik_mrc1_h1_v1` bereits. Zwei frühe geschlossene Auswahlprüfungen im äußeren Runner und der inneren Host-Stage wiesen beide vor Beginn eines kanonischen Hostlaufs zurück. Dadurch konnten aktuelle Native- und klassische MRC1-H1-Safe-Hostläufe nicht starten.

## Betroffene Komponenten und Sicherheitsgrenzen

Die Framework-Änderung betrifft den No-CRS-Shell-Runner und die innere Host-Stage, archivierte Regression-Fixtures, Inventarbindungen, das generierte Archiv, generierte Korrekturen der Baseline unbenutzter Imports, Native- und MRC1-Modusdiagnosen, Prozessendbelege, begrenzte Native-Konfigurationssnapshots sowie Leser und Adapter für Abschlussbelege. Die geschlossene Auswahlgrenze weist unbekannte Namen weiter zurück. Parent-Connectoränderungen und Framework-Gitlink haben eigene Liefergrenzen; MRTS bleibt read-only.

## Akzeptanzkriterien

- Beide geprüften Traefik-H1-Selektoren passieren den echten äußeren Shell-Einstieg und die Auswahlprüfung der inneren Host-Stage.
- Unbekannte Selektoren und falsche Kombinationen aus Connector, Artefaktprofil oder Stage stoppen vor der Runtime-Einrichtung.
- Katalog, Inventarbindung, generiertes Archiv, Shell-Syntax, gezielte Regressionstests und das vollständige archivierte Runner-Modul bestehen.
- Modusdiagnosen weisen fehlende, doppelte oder widersprüchliche Hostaktionen ab und erhalten die Trennung zwischen Diagnoseergebnis und kanonischem Beleg.
- Prozessend- und Konfigurationsbelege behalten ihren tatsächlichen Geltungsbereich; ungeprüfte Buildherkunft oder Konfigurationsladung schließen keinen erforderlichen Beleg.
- Die Verdrahtung allein promoviert keinen Fall und keinen Hostnachweis.

## Untersuchte Alternativen

Ein allgemeines Auswahlmuster würde ungeprüfte Profile zulassen. Ein direkter Python-Katalogaufruf würde den fehlerhaften Shell-Einstieg umgehen. Deshalb erweitert die Änderung die geschlossene Liste um genau zwei bereits geprüfte Namen und testet den Einstieg.

## Implementierungsentscheidung

Beide frühen `NO_CRS_SELECTION_PROFILE`-Fallunterscheidungen enthalten jetzt die beiden Traefik-H1-Namen. Die vorhandene Folgeprüfung bindet sie weiter an `traefik:full_lifecycle:no_crs_baseline` und HTTP/1. Diese ursprüngliche Auswahlkorrektur änderte weder Modus noch Capability oder Ergebnismapping. Die später ergänzten Modusproducer sind unten beschrieben und benötigen eigene Host- und Evidenzprüfungen. Der Repositorygenerator aktualisierte den Shell-Quellhash im Inventar und das daraus sowie aus den erhaltenen Testdefinitionen erzeugte Archiv.

## Geänderte Dateien und Tests

`run-no-crs-baseline.sh` und `run-connector-stage.sh` enthalten die beiden Auswahlkorrekturen. `test_no_crs_selected_runner_wiring.py` ergänzt hermetische Tests für den äußeren und inneren Shell-Einstieg, beide erlaubten Selektoren und die abgewiesenen Kombinationen. `active-cases.json` und `test-selection-archive.generated.json` wurden mit den eingecheckten Generatoren aktualisiert. Die Tests bleiben on demand; das aktive Standardauswahlbudget ändert sich nicht. Bestehende archivierte Fixtures setzen nun `TEST_ROOT` explizit, verwenden den aktuellen Framework-Dispatchpfad und einen privaten Socket-Parent und prüfen das kanonische Manifest gegen den tatsächlich ausgewählten Checkout. Native-/Engine-Rezepterwartungen folgen den aktuellen Framework-Launchern; die Lighttpd-Prüfung verifiziert den Fehlerpfad für die explizite Connector-Wurzel. Alle Assertions für feindliche Make-/Python-/Socket-Eingaben bleiben erhalten.

Die Root-Make-Regression führt zusätzlich beide Framework-Startziele mit einer echten Interpreter-Fixture aus, deren Pfad Command-Substitution, Backticks, Anführungszeichen und ein Semikolon enthält. Eingaben aus Umgebung und Befehlszeile müssen die exakten Launcherargumente erhalten und dürfen keinen Shell-Seiteneffekt erzeugen; ein vom Aufrufer gesetzter Ausführungssnapshot darf den gewählten Interpreter nicht überschreiben. Im Aufgabenlauf `t07-resume-20261211` lauten die artefaktrelativen Logs `framework-tests/root-recipe/targeted.log`, `framework-tests/root-recipe/selected-full.log`, `framework-tests/root-recipe/archive-generate.log` und `final-local-current/archive-check.log`. Das waren frühere lokale Prüfungen;

Framework-master `6da25bf4` wurde gemergt; Konflikte betrafen nur das generierte
Inventar und Archiv. Beide wurden aus den vereinten Quellen neu erzeugt.
Closure-Teständerungen erfordern eine erneute Owner-Regenerierung und externe
Validierung des Archivs.

Die Closure-Vorarbeit aus lokalem Commit `81b64e20` wurde als `04887d370dfe5b1673d0100e4fccbac546c99602` integriert. `chat07_closure.py` liest Originalbytes unter der begrenzten Artefaktwurzel ohne Symlink-Verfolgung und prüft vor dem Parsen deren SHA-256. JSON-Reader verlangen UTF-8 ohne BOM, weisen doppelte Schlüssel und nichtendliche Konstanten ab und begrenzen die Verschachtelung auf 64 Container. Parser-Ressourcenfehler werden zu `ClosureError`. Der enge Native-H1-Helfer für normales Cleanup verlangt exakte Phase- und Message-Identitäten, P1–P4 in Reihenfolge und terminales normales Cleanup mit ausdrücklich falschen Fehlerflags. Er attestiert weder Prozessende noch Socket-Eigentum, Abbrüche oder ACKs. Ein enger Native-H1-Safe-Allow-Clientbeleg wird nun gegen hashgebundene Producer-Artefakte geprüft; alle anderen Belegtypen bleiben abgewiesen.

Testlogs und Receipts werden ausschließlich unter der externen Taskwurzel
aufbewahrt. Ihr Kontext-, Auswahl- und Quellenstatus muss getrennt geprüft
werden; dieses Quelldokument enthält keine Laufresultate.

Framework-master `526f5ed8` und danach `2dd0f949` wurden in den isolierten PR-Branch gemergt. Beide Konflikte betrafen nur das generierte Inventar und Archiv. Beide Generatoren wurden angewandt; Der zweite Merge ist `68e24f3f`.

Ein separater Closure-Commit `7e6c88d4` wurde als `12edd73b` integriert. Sein Schema-v2-Adapter akzeptiert nur den Native-H1-Safe-Clientbeleg `allow_without_marker`, nachdem Manifest-, Quellergebnis-, Regel- und Ereignisbytes, Revisionen, saubere Herkunft, HTTP-Ergebnis, eindeutige Transaktion und normale P1–P4-Folge geprüft wurden. Die übrigen 13 Belegtypen, anderen Fälle und alle 456 ungelösten Producer-Zuordnungen bleiben blockiert. unabhängige Neuberechnung der Hashes wies die gemeldeten Widersprüche und 36 einzelne Phasenfeld-Mutationen ab. Diese Prüfungen liegen vor dem Retest und der Cloud-Analyse auf dem endgültigen integrierten Head. Logs und Receipts liegen unter `t07-resume-20261211/closure-client-adapter/` mit Präfix `phase-`.

Der später integrierte Quellstand erweitert `runtime_native_smoke.py` um explizite Off-/Safe-/Strict-P1–P4-Diagnosen und modusgebundene Prüfungen terminaler Hostaktionen. Strict akzeptiert den tatsächlichen Common-Hostausgang: `MSCONN_EVENT_RESPONSE_BLOCKED`, angefordertes `deny`, tatsächliches `abort_connection` sowie passende Lauf-, Transaktions-, Regel-, Modus-, Commit- und unvollständige Clientframingbelege. Off verlangt den tatsächlichen Off-/Log-only-Ausgang; doppelte oder widersprüchliche Ausgänge scheitern. Diese expliziten Modusproben bleiben bis zur Zulassung durch die gemeinsamen Auswahl- und Evidenzverträge nichtkanonisch.

Native-Prozessbelege halten Prozessidentität, Startbeobachtungen, angeforderte Beendigung, Waitstatus und terminales Cleanup fest. Abstürze, Timeouts, erzwungenes Kill, Identitätswechsel und fehlende Childbelege werden nicht als erfolgreiches Cleanup bewertet. Das begrenzte Modul `traefik_native_config_snapshot.py` rendert feste Konfigurationsrollen, erfasst deren exakte Bytes vor Prozessstart und prüft sie nach der Interaktion. Der Artefakt-Stager erhält und relocatet den Snapshot. Dessen Feld `config_loaded_attested=false` bleibt ausdrücklich gesetzt. Der feste Snapshot steht nun im kanonischen Manifest; die tatsächliche Konfigurationsladung benötigt weiterhin eine unabhängige Prüfung.

Der MRC1-Runner ergänzt eine Off-Diagnose und eine getrennte Strict-Zulassungsprobe mit tatsächlich ausgeführten Safe-/Strict-/Safe-Konfigurationsprüfungen. Die Materialisierung weist doppelte oder verschleierte Autoritätsschlüssel, alternative Regelquellen und umgebundene Ereignispfade ab. Die P4-Prüfung korreliert zuerst alle Ereignisse nach Transaktion und Regel und verlangt danach genau eine widerspruchsfreie terminale Hostaktion. Das Strict-Zulassungsreceipt behält `admission_attested=false` und `build_provenance_verified=false`, bis ein unabhängiger Buildbeleg das geprüfte Binary an seine Quellen bindet.

Der Abschlussvalidator ergänzt Source-/Admissionprüfungen für genau vier Apache-spezifische Safe-H1-No-CRS-Katalogidentitäten. Er bindet die aktuellen Katalogbytes und wiederholt das feste benannte Profil, Hostprofil und die tatsächliche Fallauswahl; fremde oder neu gehashte Widersprüche bleiben abgewiesen. Die drei gemeldeten S3776-Funktionen wurden in kleinere Helfer aufgeteilt. Diese Quellrefaktorierung benötigt eine neue Cloudanalyse. Vier Apache-spezifische Registerzuordnungen sind nun geprüft, 452 bleiben ungelöst; die neuen Prüfungen promovieren keine anderen Fälle oder Belegtypen. Der Generator der Importbaseline entfernte insgesamt drei veraltete Einträge;

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

- `make check-no-crs-catalog`

## Sicherheitsauswirkung

Die geschlossene Auswahlgrenze weist unbekannte Profile ab. Begrenzte Closure-Reader, Modus- und Aktionskorrelation, Konfigurationsautoritätsprüfungen sowie terminale Prozessbelege weisen unvollständige oder widersprüchliche Evidenz ab. Die Native-H1-Safe-Allow-Client-/Collector-Adapter und vier Apache-spezifische Strukturprüfungen besitzen ausdrücklich enge Geltungsbereiche; andere Belegpflichten bleiben blockiert. Validierung, Authentifizierung und Evidenzgates wurden nicht abgeschwächt.

## Dokumentation und Runtime-Evidenz

Dieses Sprachpaar beschreibt Framework-Auswahl-, Quell- und Nachweisverträge. Tatsächliche Kandidatenläufe, Worktree-Prüfungen, Zeitstempel, HTTP-/Stream-Beobachtungen, Prozessresultate und Cleanup-Belege werden extern an ihre Revisionen gebunden. Sie qualifizieren keine andere Revision.

Der Native-H1-Safe-Allow-Adapter lässt ausschließlich `allow_without_marker` zu, nachdem Manifest, Source-Result, Regeln und Ereignisbytes erneut geöffnet und Revisionen, Provenienz, HTTP-Ergebnis, eindeutige Transaktionsidentität sowie P1–P4-Normaltrace geprüft wurden. Der Collector gleicht bereinigte Producerprojektion, Quellfallidentitäten, Terminalereignisse und Digests ab. Andere Nachweisarten behalten eigene Zulassungsbedingungen.

Modusdiagnosen decken Off/Safe/Strict P1–P4 ab. Strict bindet tatsächliches Common-`MSCONN_EVENT_RESPONSE_BLOCKED`, angefordertes `deny`, tatsächliches `abort_connection`, Lauf, Transaktion, Regel, Modus, Commitment und unvollständiges Clientframing. Off verlangt Off/log-only; doppelte oder widersprüchliche Ergebnisse werden abgewiesen. Solche Diagnosen bleiben nichtkanonisch, bis der gemeinsame Auswahl-/Nachweisvertrag sie zulässt.

Der Native-Loaded-Process-Beleg liest begrenzte `/proc/<pid>/cmdline`-Bytes beider lebenden Kinder und vergleicht sie bei geprüfter Prozess-/Executable-Identität mit den exakten Spawn-Vektoren. Eine zweite Live-Executable-Prüfung weist Ersetzung unter derselben PID ab. Der Beleg bindet Digest und ausgewählte Pfade des begrenzten Konfigurationssnapshots. Dies attestiert weder Traefik-Providerkonfiguration noch Engine-Regelladung: `config_loaded_attested=false` bleibt ausdrücklich erhalten.

Der strukturelle Adapter umfasst 18 Katalogzulassungszeilen: neun ausschließlich NGINX betreffende Phase-0-Konfigurationsfälle je Native- und Classic-H1-Rolle. Er prüft deren Ausschluss aus den geschlossenen Traefik-Auswahlen erneut, ohne ein NOT_APPLICABLE von generischem `select_catalog_case()` zu behaupten. Neu gehashte Widersprüche, fremde Profile und Varianten werden abgewiesen. Die Quellregistry deklariert 458 Pflichten und 3.356 Nachweisinstanzen, davon 22 geprüfte Mappings (vier strukturelle Apache- und 18 NGINX-Zulassungen) und 436 ungeklärte Mappings. Dies sind Registrydefinitionen/Statusdeklarationen, keine Ausführungs- oder Erfolgszahlen. Der Classic-H1-Off-Selektor erweitert den deklarierten Katalog auf 170 Fälle.

Das Cleanup-Bundle verlangt gebundene Client-, Collector-, Upstream-, Prozess-Terminal- und Dateisystemnachweise. Sein enger Adapter gilt nur für Safe-H1-Allow. Vollständige Host-, effektive Konfigurations- und Engine-Nachweise bleiben getrennt. MRC1-CRS-Requestkontrollen begründen weder vollständige P4-CRS-Verifikation noch kanonische Evidence. Safe-Fixture-Assertions weisen minimal-, Off- und Strict-Evidence ab.

Der Native-Konstruktorbeleg-Producer entfernt geerbte Konstruktorauswahlen und setzt die drei Launchvariablen für Laufidentität, normalisierten Konfigurationsdigest und frischen privaten Belegpfad. Der mit O_EXCL angelegte 0600-Beleg muss tatsächliche Child-PID, Lauf und unabhängig rekonstruierten Digest erfüllen. Ein getrennter begrenzter Beleg erfasst tatsächliche Engine-Skalare aus eigenem stdout. Envelope/Stager binden feste Pfade, Ownership, Nofollow-Lesen, Revisionen und Digests vor und nach Übergabe. Verzeichnisahnen lassen ausschließlich root oder die Launcher-UID zu. Die sechs umfassenderen Envelope-Claims bleiben false: kanonische Evidence, Vergleich mit erwarteten Enginewerten, vollständige effektive Konfiguration, geladene Regeln, Hostprotokoll und Terminalstatus.

Der Native-Streaming-Vertrag erlaubt zuvor zugelassene Bodychunks und Upstream-Kontakt vor P2-EOS. Der begrenzte Producer verbietet P1-Upstream-Kontakt und erfasst tatsächliche P2-Transaktion, Fixture-Präfixdigest, Terminalgrund, Clientstatus und korrelierte Engineentscheidung. `deny_order_attested=false` vermeidet ausdrücklich eine Behauptung zum Zurückhalten nach Deny. Der gemeinsame Validator prüft die exakten Prozessstart-, Terminalbeleg- und Staged-Snapshot-Referenzfelder, bindet Lauf und beide Revisionen unabhängig, berechnet Terminal-/Cleanup-Konsistenz erneut und projiziert eine kompakte Collectorsicht ohne Änderung der rohen Staged-Quelle. Snapshotbytes bleiben unter der unabhängigen Digestprüfung des Stagers.

Bestehende Selektoren, Negativkontrollen, Provenienz, Konfigurationsautorität, ursprüngliche Modussemantik, Ausgabedatenschutz sowie Current-Head-CI-/Cloud-Gates bleiben erforderlich. Quell-/Refactoringrecords und begrenzte Nachweisadapter begründen weder vollständiges Closure-Bundle, Hostqualifikation, CRS-Vollständigkeit noch Lieferung.

## Nicht ausgeführte Prüfungen
Eine vollständige Framework-Suite nach den letzten Adapter-/CRS-Ergänzungen, Native-/MRC1-H1- und H2-Off-/Safe-/Strict-/CRS-/Composite-Hostretakes auf sauberen finalen Heads, ein vollständiger Abschlussbund ohne unausgeführte Pflichten, Framework-/Parent-CI und Cloud-Nullbefunde auf exakten Heads, die geordneten Framework-/Parent-/Gitlink-Merges und master-Prüfungen stehen noch aus. die geänderte Quelle wurde noch nicht neu analysiert. Für die externe Parent-Abhängigkeit fehlen ebenfalls noch abschließende CI- und Cloud-Nullbefunde auf ihrem endgültigen Head.

## Einschränkungen und Restrisiko

Laufbelege gelten nur für ihre eigenen Revisionen. Native- und Classic-CRS-Requestkontrollen ersetzen keine vollständige P4-CRS-Qualifikation. Der Parent konsumiert eine Framework-Freigabe ausschließlich über den getrennten vorgeschriebenen Submodul-Updatepfad. Vollständige Tests und passende aktuelle Cloud-/CI-Anforderungen bleiben Lieferbedingungen.

## Finaler Diff- und Review-Status

Quellen, generierte Dateien und dieses EN/DE-Record-Paar benötigen abschließende integrierte Diff-, Secrets-, Dokumentations- und CI-Prüfung. Dieser Record behauptet keinen vollständigen Chat-07-Abschluss.
