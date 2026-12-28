# Traefik-Hostruntime- und Abschlussvertrag

**Sprache:** [English](20261203-01-traefik-hostruntime-closure-contract.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | 20261203-01-traefik-hostruntime-closure-contract |
| UTC-Datum | 2026-12-03 |
| Framework-Basisrevision | `1b8a0905ea503240e471d5acece7e90890d4cfdf` |
| Issue oder Pull Request | Dieser Record erfasst lokale Vorbereitung vor PR-Delivery; aktueller PR-/CI-Status steht in GitHub und Abschlussbericht |
| Lieferstand | Lokale Vorbereitungsvalidierung vor PR-Delivery; aktueller PR-/CI-Status steht in GitHub und Abschlussbericht |

## Motivation und Problemstellung

Der kanonische No-CRS-Hostruntime-Writer verlangt ausdrückliche Belege für
Prozess, Konfiguration, Readiness, Interaktion, Ergebnis und Cleanup. Die
Traefik-Producer und der Collector bewahrten bisher kein vollständig gebundenes
Objekt bis zum Finalizer. Bestandene ausgewählte Fallzeilen konnten deshalb mit
einem blockierten Hostruntime-Record zusammenfallen.

Der vollständige Chat07-Abschluss benötigt außerdem eine geschlossene Sollmenge
über Hostvarianten, Modi, Protokolle und Fixtures. Das Nutzerkriterium
`NOT_EXECUTED=0` gilt für dieses vollständige Abschlussbündel. Teilprofil-Läufe
behalten ihre bisherige wahrheitsgemäße Auswahlsemantik.

## Betroffene Komponenten und Sicherheitsgrenzen

Diese Framework-Änderung umfasst die Native- und klassischen MRC1-Traefik-
Smoke-Runner, `collect-no-crs-source.py`, `no_crs_baseline.py`, den gemeinsamen
Validator `lifecycle/traefik_hostruntime.py`, das kanonische Ergebnisschema, `run-no-crs-baseline.sh`, aktive Quellbindungen und deren gezielte
Tests. Die neuen Dateien `chat07_closure.py` und
`chat07-traefik-obligations.json` definieren einen eigenen Vollabschlussvertrag.

Die Vertrauensgrenze ist die Übernahme roher Hostbeobachtungen in kanonische,
begrenzte Metadaten. Parent-Connectorimplementierung, Parent-Gitlink-Lieferung und
MRTS sind getrennte Grenzen. Dieser Framework-Diff ändert sie nicht. Der
Framework-Gitlink im Parent bleibt unverändert; MRTS bleibt read-only.

## Akzeptanzkriterien

- Die sechs Hostruntime-Dimensionen nur aus tatsächlichen Lifecycle-
  Beobachtungspunkten veröffentlichen und an kanonischen Lauf, Parent-/Framework-
  Revision, Hostprofil, Auswahl, Modus und Protokoll binden.
- Native-Erfolg folgt erst nach Prozessende, Join des Upstreamthreads, privatem
  Socket-Cleanup und Cleanup der temporären Workspaces. Klassische
  MRC1-Evidenz folgt auf Teardown sowie Sentinel-/First-Byte-Prüfung.
- Fehlende, doppelte, unsichere oder widersprüchliche Collector-Metadaten
  abweisen. Ein positives Evidenzflag darf seinen erforderlichen
  Detailbeobachtungen nicht widersprechen.
- Die gebundene Evidenz durch Finalizer und geschlossenes Ergebnisschema
  erhalten; fehlende Evidenz verhindert weiter einen Hostruntime-PASS.
- Den vollständigen Abschluss gegen seine ausdrückliche Sollidentitätsmenge und
  unabhängig vorgegebene Parent-/Framework-/MRTS-Pins prüfen. Ungelöste
  Producer-Zuordnungen, fehlende Belege, alte Pins und verpflichtendes
  `NOT_EXECUTED` verhindern den Abschluss.

Dies sind Akzeptanzkriterien für Vertrag und Instrumentierung. Echte erneute
Hostläufe und die abschließende Vollabnahme bleiben offen.

## Untersuchte Alternativen

Das Umbenennen fehlender Ausführungszustände würde Evidenzlücken verbergen. Eine
`full_catalog`-Ausführung als alle Varianten, Modi und Protokolle zu behandeln,
würde unterschiedliche Hostidentitäten vermischen. Historische Receipts unter
neuen Revisionen wiederzuverwenden, würde die Provenienz aufheben. Der gewählte
Ansatz erhält die Teilläufe und ergänzt eine gebundene Lifecycle-Projektion sowie
einen eigenen geschlossenen Vollabschlussvalidator.

## Implementierungsentscheidung

Native behält seinen Upstreamthread und verschiebt den kanonischen Erfolg bis
nach abgeschlossenem Cleanup. Native und klassisches MRC1 versuchen bei einer
Exception jeden eigenen Teardownschritt unabhängig; ein Cleanupfehler verhindert
PASS. MRC1-Threadstart, Konfigurationsstaging und Konfigurationshash-Lesen sind
durch Teardownbehandlung geschützt. Native-Cleanup nach partiellem Setup und
MRC1-Markerfehler nach Cleanup schlagen mit einem FAIL-Receipt geschlossen fehl.
MRC1 erhält alle acht Diagnosefälle und projiziert genau sechs kanonische
Case-IDs, sechs passende Transaktions-IDs und Zählung 6. Der gemeinsame Validator
akzeptiert die tatsächliche Producerausgabe und weist ungültige oder fehlende
Fälle ab. Beide Producer schreiben sechs ausdrückliche Boolesche neben
begrenzten `hostruntime_observations`. Der Collector lässt genau
einen passenden Traefik-Producer mit bekannten Feldern, variantenspezifischen
Detailmengen und konsistenten positiven Flags zu. Collector und Finalizer
verwenden dieselbe exakte variantenspezifische Prüfung in
`lifecycle/traefik_hostruntime.py`. Der Finalizer prüft die kanonische Identität
und weist direkte Native-/MRC1-Einreichungen mit widersprüchlichen positiven
Flags vor der Projektion der sechs Dimensionen nach `hostruntime_evidence` ab;
das Ergebnisschema erlaubt nur diese bekannten booleschen Properties.

Die Shell-Orchestrierung exportiert dieselbe ausdrückliche Identität an
Producer und Collector. Das gemeinsame Modul `traefik_hostruntime.py` ist in
`connector_suite/source-map.json` mit passendem aktivem Inventardigest
registriert. Aktive Quelldigests werden aktualisiert, ohne das automatische
Auswahlbudget von 100 Fällen zu erweitern;

Das erste Abschlussregister enthält 456 ausdrückliche Pflichtidentitäten mit
`mapping_state=unresolved`. Der Validator prüft die vollständige Sollmenge,
Revisions- und Rulesetbindung, Receipt-Hashes und erforderliche Belegdimensionen.
Strukturdispositionen werden gegen ausdrückliche Bedingungen und Receipts
geprüft. Die ungelösten Zuordnungen verhindern bewusst einen echten
Abschluss-PASS. Eine als `reviewed` bezeichnete Zeile erhält aus selbst
bescheinigten Receipts weder PASS noch strukturelles N/A: Ohne echten
Proof-Adapter bleiben beide Dispositionen BLOCKED. C-API-Nullpointer-/Count-
Pflichten verwenden die Belegebene `contract-c-api`. Der Validator hält
`production_ready` und `full_matrix_ready` auf false.

## Geänderte Dateien und Tests

Die Implementierung ändert die beiden Traefik-Runner, Collector,
Shell-Orchestrator, kanonischen Finalizer, kanonisches Ergebnisschema und aktive
Inventar-Quellbindungen. Gezielte Runner-, Collector-, Finalizer- und Shelltests
decken Cleanup-Reihenfolge, falsche oder fehlende Identität, fehlende Dimensionen,
widersprüchliche Beobachtungen und ungültige Metadaten ab. Die
Abschlussvertragstests verwenden synthetische Contract-Fixtures und prüfen
Vollständigkeit der geschlossenen Menge, doppelte Zeilen, alte Pins,
fehlende/falsche Belege, Artefaktmanipulation und Strukturdispositionen. Diese
Fixtures sind Unit-Testdaten und liefern keine Hostruntime-Attestierung.
Direkte Finalizer-Tests prüfen widersprüchliche Native- und MRC1-Lifecycle-Details.

Der repositoryeigene Generator `update-test-archive.py` erneuert nach den
Inventar-/Source-Map-Änderungen
`connector_suite/reports/testing/test-selection-archive.generated.json`. Dieses englisch/deutsche Record-Paar und die gepaarten
Indizes dokumentieren den Meilenstein.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

- `python -m unittest discover -s tests/no_crs -p test_no_crs_baseline.py -q`
- `python -m unittest discover -s tests/no_crs -p test_chat07_closure.py -q`
- `python -m modsecurity_connector_ci.lib.active_test_inventory --check`
- `make check-documentation`

## Sicherheitsauswirkung

Diese Änderung verstärkt Evidenzübernahme und Ressourcen-Cleanup. Sie
zertifiziert keine Connectorsicherheit und behebt keine
Parent-Produkt-Schwachstelle. Negativtests prüfen fehlende Identität, fehlenden
Cleanup, widersprüchliche positive Flags, unsichere Metadaten, alte Pins und
veränderte Artefakte. Die erforderlichen Secrets-Scans führt der Hauptagent aus;
Unteragenten stellen keine Sonar-Anfragen. Die Quellmapping-Darstellung erhält die bestehenden Scannerregeln ohne Unterdrückung;
Scanner- und PR-Gate-Ergebnisse werden ausschließlich extern geführt.

## Dokumentation und Runtime-Evidenz

Dieser gepaarte Change Record ist die Leserdokumentation für den
Vertragsmeilenstein. Für diesen Folgeworktree wird kein neuer echter Hostlauf
behauptet. Historische Receipts mit Bindung an Parent `b1128971` / Framework
`b9d8d8b6` bleiben historisch und behalten ihre ursprünglichen Revisionen. Sie
werden nicht in die aktuellen Parent- oder Framework-master-Revisionen umbenannt.

## Nicht ausgeführte Prüfungen

Frische Native-/klassische MRC1-Hostläufe, ein vollständiges revisionsgleiches
Chat07-Bündel mit `NOT_EXECUTED=0`, direkter terminaler Observer-ACK-Empfang und
CRS-P3/P4-Abdeckung sind noch nicht verifiziert. Gehostete Folge-PR-Workflows,
SonarCloud-Quality-Gates auf dem exakten aktuellen Head, Dokumentationsprüfungen
nach diesem Record-Update und Lieferreview waren beim dokumentierten lokalen
Vorbereitungsmeilenstein noch offen. Der aktuelle Lieferstatus steht in GitHub
und Abschlussbericht.

## Einschränkungen und Restrisiko

Cleanup und Diagnose-/Kanonik-Fallmengen müssen dieselbe Producer-Ausgabe
verwenden. Der gemeinsame Validator muss gültige Producerausgaben annehmen und
ungültige sowie fehlende Fälle abweisen. Diese Unit-Verträge ersetzen keine
Validierung der Pfade mit echten Hosts.

Alle 456 Vollabschluss-Producer-Zuordnungen sind ungelöst. Register und Validator
machen diese Lücken ausdrücklich sichtbar; sie liefern weder die fehlenden
Producer noch echte Hostreceipts. Bestehende Profil-Capabilitygrenzen,
Modus-/Protokollabdeckung, ACK-Beobachtung, CRS-Phasenabdeckung und abschließende
Collector-/Hostabnahme benötigen weiterhin Implementierung oder
Ausführungsevidenz. Produktionsreife oder vollständige Matrixreife wird nicht
behauptet.

## Finaler Diff- und Review-Status
Dieser Record erfasst lokale Vorbereitungsvalidierung vor PR-Delivery. Der
aktuelle PR-/CI-Status steht in GitHub und Abschlussbericht. Parent-PR #501 ist
eine getrennte Änderung in Parent-Verantwortung und liefert diese
Framework-Arbeit nicht aus. Spätere Änderungen erfordern Abgleich, abschließende
Secrets-/Diff-/Dokumentationsprüfungen, Bindung des finalen Commits sowie
CI-/SonarCloud- und Hostabnahme auf dem aktuellen Head.

### CI- und Sonar-Nacharbeit für PR #232

Die CRS-Synchronisationsfixture kopiert jetzt `connector_suite/` zusammen mit den
übrigen Framework-Quellen. Damit ist der gemeinsame Hostruntime-Validator auch
im isolierten Checkout verfügbar. Bestehende Blöcke für Register, Identität,
Setup-Cleanup, Ergebnisabschluss und Diagnoseregeln sind aufgeteilt, um die
gemeldete kognitive Komplexität zu reduzieren. Die gemeldeten Dictionary- und
Assertion-Formen sind ohne Änderung ihrer Entscheidungen korrigiert.

Die Chat07-Root-Traversierung prüft jetzt jede POSIX-Verzeichniskomponente vor
dem Öffnen ausdrücklich. Slash, NUL und Traversierungskomponenten werden
abgewiesen; Leerzeichen, Unicode und wörtliche Backslashes bleiben unterstützt.
Der Descriptor-Cleanup behandelt auch `ValueError`: Im bisherigen Code blieb
der aktuelle Verzeichnisdescriptor offen, wenn ein Root mit NUL-Zeichen
`os.open` erreichte. Drei gezielte Regressionstests prüfen gültige Namen,
Traversierungs-/Symlink-Abweisung und die Schließung aller geöffneten
Descriptoren nach ungültiger Eingabe. Die bestehende Descriptor-Traversierung
ohne Symlink-Folgen bleibt erhalten.

Unix-Socket-Rechte, Verzeichnisidentität und Berechtigungen gemeinsamer temporärer
Verzeichnisse sind umgebungsabhängige Voraussetzungen der Native-Regressionen.
Ihre Laufartefakte bleiben extern und ersetzen keine vollständige Suite-Qualifikation.

Frische gehostete CI- und SonarCloud-Prüfungen bleiben für den resultierenden
PR-Head erforderlich. Quelländerungen belegen weder Hostruntime-Evidenz noch
einen abgeschlossenen Chat07-Vollabschluss.

### Prüfung der master-Integration

Framework-master `4113b27f` ist in diese Nacharbeit integriert. Die kanonischen
Generatoren gleichen Inventar und Archiv ab und erhalten dabei alle 80 aktiven
Ausführungen und 100 ausgewählten Fälle. Die Apache-Off-Proof-Validierung und
First-Byte-Diagnoseerfassung aus master bleiben gemeinsam mit der
Native-/MRC1-Hostruntime-Projektion des PR erhalten. Acht bestehende
Quellbindungen erhalten aktualisierte Hashes.

Diese lokalen Prüfungen ersetzen weder die
geforderten gehosteten CI- und SonarCloud-Gates auf dem aktuellen Head noch
belegen sie neue Hostruntime-Evidenz.

### Unabhängige Chat07-Artefaktautorität

Der aktuelle Integrationsbezug für Framework-master ist
`41550612021f2141d1c7b7a400299dd12a5a9e23` einschließlich der geprüften
HAProxy-Receipt-Änderungen aus PR #220. Der vorbereitete Kandidat erhält das
kombinierte HAProxy-/Traefik-Verhalten von Collector, Schema und Finalizer.

Chat07 verlangt ein unabhängig konfiguriertes `BUILD_ROOT` als Artefaktautorität.
Diese Autorität und `--artifact-root` verwenden die bestehende rein lesende
`approved_runtime_root`-Validierung. Das ausgewählte Verzeichnis muss der
Autorität entsprechen oder darunter liegen; ähnlich benannte Geschwisterroots
werden abgewiesen. Die Policy für externe Roots, Eigentümer, Rechte und
konfigurierte Runtime-Anker bleibt erhalten.

Damit wird der CLI-Vertrag enger: Aufrufer müssen `BUILD_ROOT` getrennt
konfigurieren und das ausgewählte Artefaktverzeichnis innerhalb dieses
autorisierten Bereichs ablegen. Leerzeichen, Unicode und wörtliche Backslashes
bleiben darin gültig. Der geprüfte Pfad geht in den bestehenden Descriptor-Walk
ohne Symlink-Folgen; die Prüfung relativer Artefaktpfade, regulärer Dateien,
Größenlimits und SHA-256-Bindung gilt weiter. NUL-Eingaben werden vor dem Öffnen
eines Verzeichnisses abgewiesen; Fehler beim Öffnen schließen weiterhin alle
erworbenen Descriptoren.

Chat07-Tests bleiben retained/on-demand;
aktive Auswahlen bleiben unverändert. Der neu veröffentlichte Head benötigt
weiterhin ein eigenes gehostetes CI- und SonarCloud-Ergebnis einschließlich
null offener neuer Findings. Zusätzliche Hostruntime-Evidenz wird nicht behauptet.
