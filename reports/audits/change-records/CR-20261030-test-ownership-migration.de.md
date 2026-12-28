# Change Record: CR-20261030-test-ownership-migration

**Sprache:** [English](CR-20261030-test-ownership-migration.md) | Deutsch

## Identität

| Field | Value |
| --- | --- |
| Change-ID | CR-20261030-test-ownership-migration |
| Datum (UTC) | 2026-10-30 |
| Basis-Revision | `3a4f2281568139d94fda6b51dc2e07bb8fc06c67` |

## Motivation und Problemstellung

### N35-Vollständige Konsolidierung der Artefaktnamen

Die N34-Analyse beseitigte ihre 8 vorangegangenen Findings, zeigte aber 1 weiteres
wiederholtes `sequence-observation.json`-Literal an einem geänderten Erstvorkommen.
Der Reader teilt jetzt alle übrigen 25 wiederholten Artefakt-/Quellbasisnamen,
insgesamt 36 Namen. Jede neue Konstante behält ihren ursprünglichen Stringwert;
das Inlining nur dieser Ergänzungen und Entfernen ihrer Deklarationen
rekonstruiert den gesamten vorherigen Modul-AST exakt. Kein nicht ausgenommener
String mit mindestens 5 Zeichen bleibt 3-mal wiederholt; reine Bezeichner behalten
die dokumentierte Regelausnahme. Auswahl, Assertions, Ausführungsreihenfolge und
Bytevalidierung bleiben erhalten. Headgenaue CI-/Sonar-Prüfung und finale Pin-Abnahme
bleiben erforderlich. Die folgenden Sicherungsstände behalten ihre historische Evidenz.

### N34-Literalkonsolidierung nach gehosteter Analyse

Die Korrektur ergänzt
8 wertgleiche Konstanten für Artefaktnamen; ihre bisherigen Häufigkeiten
(8, 5, 6, 3, 3, 3, 3, 3) werden jeweils 1. Zusammen mit den N32-Konstanten gibt
es 11 gemeinsame Artefaktnamen. Das Inlining nur dieser 8 Ergänzungen rekonstruiert
den gesamten vorherigen Modul-AST exakt. Testerwartungen, Reader-Kontrollfluss,
rohe Artefaktnamen, Allowlists, Grenzen und Fehlerbytes bleiben äquivalent.
Kein Finding wird unterdrückt oder akzeptiert; eine neue headgenaue Analyse und
finale Integrationsprüfungen bleiben erforderlich. Die folgenden N32-Ergebnisse
beschreiben jenen früheren Sicherungsstand.

### N32-Folgekorrektur des nativen Receipt-Readers

Die Folgekorrektur betrifft erhöhte Literalvorkommen (6→7, 7→8, 3→4) und den erweiterten `read_invocation`-Dispatcher. Frühere Cloud-Messwerte und Issue-Inventare werden extern geführt.

In `tests/runners/nginx_native_operation_bundle.py` ersetzen 3 wertgleiche
Konstanten die duplizierten Artefaktnamen; 5 gezielte Helper trennen Receipt-
Identität, Sequenz-Lesezugriffe, Input-Lesezugriffe und Worker-Selfmap-Validierung.
Unabhängiges Konstanten-/Helper-Inlining rekonstruiert den gesamten ursprünglichen
Dispatcher-AST exakt; alle 41 anderen Funktionen/Klassen und bisherigen
Modul-Globals bleiben äquivalent. Grenzen, Ownership, versiegelte Bytes, exakte
numerische Typen, Lese-/Validierungsreihenfolge und abschließende Quell-/Build-
Prüfungen bleiben erhalten.

Kontrollierte interne NULL-Pointerfehler verlangen HTTP 500 und `connector_error`. Fehlerhaftes Client-HTTP 400 bleibt getrennt abgedeckt. Die beiden korrigierten Erwartungen erhalten alle 11 Methoden und 53 Assertion-/Subtest-Aufrufe des Moduls. Dies sind Fixture- und Quellverträge, keine Host- oder UID-Qualifikation.

Quellbindungen und generierte Inventar-/Archiv-/Map-Ansichten werden über ihre
Generatoren aktualisiert. Die Auswahl bleibt bei 100 Standardfällen /
80 Ausführungen und 2551 optionalen Fällen / 1133 Ausführungen. Headgenaue
gehostete Sonar-Prüfung, Integration und finale Connector-Pin-Abnahme bleiben
erforderlich. Alle folgenden Sicherungsstände sind historisch und behalten
ihre aufgezeichneten Revisionen und Evidenzgrenzen.

### N30-Sicherungsstand zur Owner-Berechtigung kanonischer Inventare

Dies dokumentiert Implementierung und lokale Prüfung zum N30-Sicherungsstand; alle folgenden N29-Abschnitte sind historisch.
Aktuelle Lieferung, Pins, gehostete Prüfungen und Paarfakten stehen in Framework-
PR #142 und Connector-PR #434 und müssen für die gewählte Revision erneut gelesen werden.

Der gehostete Traefik-sudo-Aufruf lehnte sein kanonisches Inventar ab. Die
Quellprüfung identifizierte die Owner-Allowlist `{0, euid}` als zu eng für den
gewählten runner-eigenen Framework-Checkout über diese Identitätsgrenze. Die
numerische Owner-UID wurde gehostet nicht per stat erfasst; 1001 ist eine Ableitung.

Die begrenzte Korrektur leitet eine Berechtigung für kanonische Eingaben aus der
unabhängig gewählten, validierten Framework-Wurzel ab, einem echten Verzeichnis
ohne Gruppen-/Fremdschreibrechte. Nur kanonische Lesezugriffe dürfen im gesamten
gehaltenen Deskriptor-Walk `{0, euid, selected_root_uid}` zulassen. Alternative
Inventarwurzeln und ihre Nachfahreneingaben bleiben auf den effektiven Nutzer
beschränkt; der Checkout-Owner autorisiert keine Alternative. Nofollow, Typ-/Größen-
grenzen, Quellwurzel-Ausschlüsse und deklarierte Alternativwurzeln bleiben erhalten.
Die Korrektur ist angewendet und erhält alle 62 vorherigen Methoden-ASTs. Eine gemeinsame Meldungskonstante ersetzt 3 identische Literale bei exakt erhaltenen Fehlerbytes; das C-Fixture ergänzt nur Zeiger-Constness bei erhaltener Body-Semantik.

Neue explizite Methoden / Fälle: **4 / 16**.
Die Standardgrenze bleibt **100 Fälle / 80 Ausführungen**; der finale optionale Katalog
enthält **2551 Fälle / 1133 Ausführungen**
mit **522 Framework-Bindungen / 235 Produktpfaden**.
JSON-Bytes / expandierte UTF-8-Pfadbytes: **1144468 / 1099374**;
beide behalten die Grenze **2097152 Bytes (2 MiB)**. Inventar-SHA-256:
`242cacd401596e95a9f462755f0bfe60afcff205b5be1b2e4c0ec66d04840453`. tatsächliche UID-65534-Ausführung war NOT_EXECUTED.

Die getrennte DEV-Abnahme wählte Framework
`78461314f5b1df294de02e1cb7c8a3fa00910bbb`. Diese Belege
behalten ihren Paarumfang und qualifizieren keine künftige N30-Revision. Tatsächliche
UID-1001-Ausführung bleibt **NOT_EXECUTED**; ein Owner-Policymodell ist kein Runtime-Beleg.

Die historische Lighttpd-Pfadfluss-Einstufung bleibt eine einzeln geprüfte Disposition mit eigenem Guard- und Parserkontext. Sie ist weder pauschale Verwerfung noch ein Quality-Gate-Nachweis für einen anderen Head. Aufgezeichnete Statusabfragen werden extern geführt.

Die Parent-eigene Duplizierungsgrenze von 2% bleibt ein Akzeptanzkriterium. Die getrennte Bereinigung entfernt sechs unerreichbare Validierungszeilen unter den bestehenden `Path.parts`-, Absolutpfad- und Kein-`..`-Vorbedingungen. FD-, Nofollow-, Hash-, Größen-, Tool-, Exit-77- und Gate-Kontrollen bleiben erhalten. Tatsächliche Duplizierungsresultate gehören in externe Analyseartefakte.

### N29-Folgeänderungen und Veröffentlichungsstand (2026-11-01)

Dies ist der festgehaltene Vorbereitungsstand vor Veröffentlichung der
N29-Folgeänderung. Veröffentlichungs-, Pin-, Scanner- und Paarstatus in diesem
Abschnitt beziehen sich auf diesen Stand. Spätere Lieferung und Prüfungen für
den exakten Head werden in Framework-PR #142 und abhängigem Connector-PR #434
festgehalten; sie sind für die gewählte Revision erneut zu lesen.

Dieser Abschnitt ersetzt frühere Aussagen zum aktuellen Stand. Die folgenden
N28-Zahlen, alten Paarbelege und Scannerinventare bleiben historische Snapshots;
sie beschreiben weder den finalen N29-Katalog noch nehmen sie dessen
unveröffentlichte Quellen ab. Framework-PR #142 und Connector-PR #434 bleiben
Draft. Veröffentlichung des neuen Framework-Folgestands, sein exakter Parent-Pin
und frische headgebundene Prüfungen stehen aus. Mergefähigkeit wird nicht
behauptet.

Der finale Schema-5-Katalog umfasst **100 Standardfälle / 80 Ausführungen**,
**2535 On-demand-Fälle / 1129 Ausführungen**,
**522 Framework-Bindungen / 235 Produktpfade**
und **2635 Fälle / 1209 Ausführungen insgesamt**.
Sein JSON belegt **1139659 Bytes**; expandierte UTF-8-Quellpfade belegen
**1097778 Bytes**. Beide behalten die unveränderte Grenze von
**2097152 Bytes (2 MiB)**. Der finale Inventar-SHA-256 lautet
`04233fe7c0f6d5f885f8a6666e6d08352efbb7c9430e54bf566f7671fe780184`. Alle 757 geordneten Quellpool-Einträge werden genutzt. Die Erweiterung enthält
142 explizite Methoden: 133 reine Kontrollen; 157 prozessausführende Zeilen in
13 zugelassenen Modulen bleiben erhalten. Die 22 neuen Methoden / 92 Fälle sind
reine Ergänzungen; die Standardauswahl bleibt bei 100 Fällen.

#### Eingabe- und Werkzeugautorität

Das vom Framework gewählte kanonische Inventar bleibt unabhängig von
`RUNNER_TEMP`, `TMP_ROOT` und `CONNECTOR_TEST_OUTPUT_ROOT`. Ein alternatives
Inventar ist ein reines Zulassungsfixture: Es muss unter der Vereinigung dieser
unabhängig übergebenen Anwendungswurzeln und außerhalb der tatsächlichen Produkt-
und Framework-Checkouts liegen. `TMPDIR` und frei gewähltes CLI-`--output-root`
vergeben keine Leseberechtigung für Eingaben. Einzelne Alternativinventare ohne
deklarierte Anwendungswurzel scheitern nun geschlossen. Synthetische isolierte
Fixturewurzeln behalten ihre Schnittstelle; das gemappte Fixture mit echtem
Checkoutmodell legt seine Alternative unter der bereits deklarierten
Ausgabewurzel ab. POSIX-`//`-Pfade werden vor Bereichsprüfungen oder Ausgabeeffekten
auf den `/`-Anker des gehaltenen Deskriptor-Walks vereinheitlicht. Die Zulassung
alternativer Eingaben durchläuft eigene vertrauenswürdige Verzeichnisse über
gehaltene Nofollow-Deskriptoren und liest vor strengem JSON-Parsing einen eigenen,
begrenzten regulären Leaf ohne gemeinsame Schreibrechte. Kanonische Quellen
dürfen auch root gehören; ein unprivilegierter Leser muss diesen Checkout nicht
besitzen. Die Inventarzulassung erzeugt keine Dateien und führt keine Tests aus.
Absichtliche Namensraummutation mit derselben UID und Austausch der
vertrauenswürdigen Anwendungsumgebung bleiben außerhalb dieser Grenze.

Die native Lighttpd-Kontextvorbereitung lässt den exakten Ausgabewurzel-String
vor Laufzeitpolicy, Verzeichniserzeugung oder Subprozessaufruf zu. Unterstützte
Namen verwenden Unicode-Buchstaben/Ziffern oder kombinierende Zeichen sowie
`/._-+@`; Whitespace, Steuerzeichen, Parser-Sonderzeichen und führendes `//`
werden früh abgelehnt. Unterstützte literale Komponentennamen und Unicode-Sequenzen bleiben erhalten;
die bestehende lexikalische Pfadbehandlung von pathlib bleibt bestehen.
Die Prüfung umfasst Pfade, die später configure, erzeugtes config.status und
Make beim Anlegen von Abhängigkeitsdateien interpretieren; ein einzelnes
Subprozess-Argument beweist die nachgelagerte Parsergrenze nicht. Bestehende
Quellpins, Ownership-/Freshness-Prüfungen und Rückgabestatusanforderungen bleiben
erhalten. Für diese neuen Pfadregressionen wurde kein configure/build ausgeführt.

`--shellcheck` wählt einen einzelnen vorhandenen ausführbaren Pfad, der vor der
Übergabe an actionlint vollständig aufgelöst wird. Vorhandene Pfade mit Leerzeichen
oder befehlsähnlichem literalem Text bleiben ein literales ausführbares Werkzeug.
Nicht auflösbare Befehlsstrings werden vor actionlint abgelehnt; die zugelassene
Datei wird unmittelbar vor Nutzung erneut geprüft. Dies vertraut der gewählten
Werkzeugdatei und ihrer Elternpolicy; es bietet keine atomare deskriptorbasierte
Werkzeugausführung und keinen Schutz gegen absichtlichen Austausch mit derselben
UID.

Die acht Qualitätskorrekturen erhalten alte Assertions und Auswahlsemantik. Zwei NGINX-Fixturerunner korrigieren sechs Referenzen auf verschobene
Fixtures: 3 configure-Referenzen und 3 Hashing-Referenzen. Ihre 2 Versionsfelder
werden nun vom bereits validierten Pin `nginx-1.31.6` abgeleitet und ersetzen
veraltete Metadaten `1.31.4` ohne Abhängigkeitsupgrade oder Hostkampagne. Alle 32 alten Methoden-ASTs bleiben exakt. Tatsächliche Inhaltslesezugriffe erfassen die 3 C-Fixtures und 3 configure-Dateien; der neue Trace bindet 17 Framework-Quelldateien und 0 Produktdateien. Dies sind Quell-/Pfadbelege ohne neuen nativen Hostlauf.

#### Nachweise und verbleibende Lieferung

Die Erweiterung deklariert 22 neue reine Methoden / 92 Fälle. Die aggregierte Kontrolle ohne CLI-Opt-in muss auch mit `ON_DEMAND_TESTS=1` den erwarteten Exitstatus 2 verlangen. Getrennte Auswahlen und ihre Belege dürfen nicht als ein kombinierter Lauf ausgegeben werden.

Einzeln geprüfte Dispositionen ersetzen keine vollständige aktuelle Serverabfrage. Ungeklärte Findings bleiben offen. Scannerregeln, Ausschlüsse, Warnungen, Tests, Quality Gates und Merge-Schutz bleiben erhalten. Ein neuer Framework-Head und ein nachfolgender Parent-Pin benötigen eigene passende Analysen und Paarabnahme; frühere Laufwerte werden extern geführt.

Sämtliche Connector-Tests und Testinfrastruktur müssen ins unabhängige
Framework wechseln. Connector behält produktiven Code/Build/Delivery und kleine
gepinnte Integrationsaufrufe. Getrennte Worktrees erhalten die Originalcheckouts.

## Betroffene Komponenten und Sicherheitsgrenzen

Explizite `TEST_ROOT` und `CONNECTOR_ROOT` trennen Testmechanik und geprüftes
Produkt. Der in Schema 5 erhaltene Schema-4-Vertrag bindet Framework-Quellhashes fest und Produktquellsnapshots an
die ausgewählte exakte Revision. Begrenzte Produktquellimporte ersetzen einen
globalen Connector-Importpfad. Geschützte Ausführung authentifiziert geschützte
Parent-Gitobjektkette und gepinnte Framework-Quelle vor der Codeauswahl.
Erforderliche Gates, Hostisolation und Quellauthentizität dürfen nicht umgangen
werden. Kundenpayloads und Zugangsdaten gehören nicht in versionierte Evidence.

Der vorgelagerte [Framework-PR #139](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/139)
und [Connector-PR #432](https://github.com/Easton97-Jens/ModSecurity-conector/pull/432)
sind bereits gemergt. Der Task übernahm die Framework-Upstream-Basis
`1d1e73fb069598e0f0f809d0bf16b5e59047ff88`; Taskänderungen und Backups blieben
durch Dreiwegeabgleich erhalten. Diese Upstream-Integration ist von der Lieferung
der Migrations- und MRTS-bezogenen Framework-Pakete getrennt.

## Akzeptanzkriterien

Die erhaltene Auswahlbasis umfasst 100 Standardfälle / 80 Ausführungen und
1893 On-demand-Fälle / 839 Ausführungen. Neue Migrationsregressionen bleiben auf
Abruf; die Standardgrenze bleibt 100. Testidentitäten, Assertions und Zählung
unterschiedlicher Fälle müssen erhalten bleiben. Produkt-Builds dürfen keine
Framework-Laufzeitabhängigkeit erhalten. Framework-Delivery geht dem abhängigen
Connector-Pin voraus; die aktuelle Nutzerfreigabe erlaubt Merge nur bei sauberer
Sonar-Analyse, keinen neuen offenen Findings und bestandenen Pflicht-Gates.

## Untersuchte Alternativen

Connectorspezifische Tests im Parent oder ein umgekehrtes Connector-Submodul
würden die unerwünschte geteilte Ownership erhalten. Globale Produktimportpfade
erlauben Kandidatendateien, vertrauenswürdige Module zu überdecken. Explizite
Quellcheckout-Schnittstellen, Quelldomänenzulassung und externe Overlays vermeiden
diese Varianten.

## Implementierungsentscheidung

Framework besitzt migriertes `connector_suite/`, `connector_native_tests/`,
gemeinsame öffentliche Adapter-/Quellschnittstellen, Ergebniskorrelation und
exakt gepinnte CI-Actions. Das Mapping erhält logische Quellidentitäten bei
eindeutigen physischen Paketnamespaces. Produktcode ist expliziter revisionsgebundener
Input, keine Framework-Laufzeitabhängigkeit und kein Submodul.

Die genannten nativen/Komponentenergebnisse belegen weder Host-Requestverkehr
noch Produkt-Promotion. Apache-Duplikatheader werden explizit an beobachtete
zusammengeführte Werte angepasst; HTTP 200, Regel `1100504` und Auditassertions
bleiben erhalten. NGINX-Tests interner Pointerfehler verlangen HTTP 500 /
`phase1_error` / `MSCONN_EVENT_CONNECTOR_ERROR` / `reason=connector_error`;
fehlerhafte Clienteingabe behält HTTP 400. Dies korrigiert veraltete Testverträge
ohne Abschwächung des Produkts.

## Geänderte Dateien und Tests

`connector_suite/` enthält migrierte Tests, Adapter, Fixtures, Inventar,
Provisionierung, Evidence-/Reporttools und Pfad-/Fallmaps. `connector_native_tests/`
enthält extrahierte native Programme und ihr Quellmanifest.
`modsecurity_test_framework/`, `tests/runners/`, `tests/normalizers/`, `ci/`,
`.github/actions/` und `.github/workflows/` integrieren explizite Roots, sichere
Importe, Korrelation und authentifizierte Orchestrierung. Neue Regressionen bleiben
auf Abruf.

Dokumentationspaare: `docs/connector-test-suite`, `docs/connector-integration`,
`connector_suite/modsecurity_connector_ci/README`,
`connector_suite/modsecurity_connector_tests/README` und dieser Record
(`.md` / `.de.md`). Der finale Git-Diff ist die vollständige Dateiliste.

Die angeforderten Arbeiten sind wie folgt zugeordnet; offene Validierung und
Delivery werden ausdrücklich ausgewiesen und nicht aus dem Dateiumzug abgeleitet.

| Angeforderter Bereich | Umsetzung oder Abgrenzung |
| --- | --- |
| Basis und Zuordnung | Quell-/Fallmaps erhalten ursprüngliche Identitäten, Prüfzwecke, Selektoren und alte Aufrufer neben aktuellen Framework-Pfaden und öffentlichen Aufrufern; Verfügbarkeit bleibt von Auswahl und Ausführung getrennt. |
| Vollständige Test-Ownership | Testimplementierungen, Fixtures, Orchestrierung, Provisionierung, Collectors und Reports wechselten ins Framework; produktiver Code/Build/Delivery bleiben im Connector mit kleinen gepinnten Einstiegen und zwei authentifizierten Broker-Shims. |
| Repository-Schnittstelle | Explizite Roots, Revision, Profil und externe Ausgabe; öffentliche eindeutige Python-Namensräume und begrenzte Importe; einseitige Abhängigkeit Connector → Framework und unveränderte geschützte Vertrauensgrenzen. |
| Auswertungsfehler | Requestlokale Identität lehnt fremde/mehrdeutige Anreicherung ab; Envoy erhält ausgeführten Traffic nach Assertion-Fehlern; Pflichtschreibfehler und leere vorgeschriebene Ergebnismengen scheitern; Wiederholungen erhöhen die Zahl eindeutiger Fälle nicht. |
| Laufzeitabweichungen | Zusammengeführte Apache-Duplikatheader verlangen explizite native Regelanpassung unter Erhalt von Regel `1100504` und Auditassertion; injizierte interne NGINX-Fehler verlangen HTTP 500 und Connector-Error-Semantik, fehlerhafte Clienteingabe behält HTTP 400. Finale Paarabnahme und vollständige Lifecycle-Qualifikation bleiben getrennt. |
| Parallele Themen | HTTP/2, HTTP/3, Coverage und vollständige Abhängigkeitsprüfung bleiben außer erforderlichen Pfad-/Aufruferanpassungen außerhalb des Umfangs. MRTS-Paket-/Importkorrekturen gehören zum separaten Framework-Followup-Paket und gemeinsamen Integrationscheck. |
| Gemeinsame Mechanik und Codeumfang | Native Extraktion ist Verschiebung; Loader-Konsolidierung entfernt Caller-Implementierung bei zusätzlichem gemeinsamem Helfercode. Daraus werden weder eine gleich große Gesamtreduktion noch vollständige mechanische Gleichwertigkeit abgeleitet. |
| Validierung und Delivery | Paarabnahme, installierte Gates und gehostete Current-Head-Gates behalten eigene Verträge. Tatsächliche Teilausführungsledgers liegen extern und qualifizieren keine andere Revision. Merge bleibt an alle geltenden CI-/Review-Gates gebunden. |
| Erweiterungsklassifikation und Datenschutz | Eine geschlossene geprüfte Menge mit Prozessausführung nutzt migration-integration; reine Kontrollen behalten Offline-Audit, ursprüngliche Baseline-Gruppen und Guard-ASTs bleiben erhalten. Private externe Ausgabe und Ausschluss von Kundennutzdaten/Zugangsdaten bleiben erforderlich. |

## Befehle und Ergebnisse

Die authentifizierte Parent-Bridge stellt die eigenständige CLI `connector-context`
über `ci/run-trusted-framework.py --tool connector-context` bereit. Sie ersetzt
22 lokale Context-Action-Aufrufe in 9 Workflows und erhält Authentifizierungs-
und Privilegienguards. Vier neu registrierte geschützte reine Methoden decken
15 expandierte Fälle ab; die Quellclosure folgt tatsächlichen Imports und
öffentlichen Einstiegen. Dies ergänzt weder Standardfälle noch einen globalen
Produkt-Importpfad.

Die aktuelle Arbeitsfassung der Bridge delegiert die rohe Gitobjektidentität an
das feste unprivilegierte `git hash-object --no-filters`; beim lokalen Git-Build
wurde SHA1_DC nachgewiesen. Dies belegt weder den kryptografischen Build aller
Hosts noch eine SHA-256-Gitidentität. Unveränderliche Byteprüfungen behalten
SHA-256. Ein versiegeltes eigenes JSON-memfd transportiert Quelldateinamen und
exakte argv; der feste Interpreterbefehl enthält nur eigene Deskriptoren.
Exaktes main-/Exitstatus-Verhalten, UID-Guards und die Cells-API bleiben erhalten.
Zwei separat registrierte Prozessmethoden decken sechs exakte argv-Rundläufe und
acht benannte ungültige Deskriptor-/Envelope-Fälle ab. Produkt-Komponenten-
Basisnamenguard und Spezialisierung toter Zweige erhalten Authentifizierungsweg
und Digestprüfungen. Updater-CLI-Bootstraps nutzen ein festes gemeinsames Register
mit acht Kompatibilitätsexporten, der Workflow-Updater eine Framework-Pfadkonstante.
ASCII-JSON-Escaping erhält gültige POSIX-Argumente mit Surrogate-Escapes;
der sechste argv-Fall ist separat registriert. Collector-Metadaten verwenden
exakte Bindungspaare getrennt von Nutzargumenten; eine neue reine Methode
deklariert fünf Fälle, ohne einen Snapshot-Helfer hinzuzufügen.

Die native Erfassungsclosure verwendet tatsächliche SDK-`ALL_INCS` und zugeordnete Header-Eingaben. Die ursprünglichen 18 Methoden-ASTs, vier präzise Framework-Quellowner sowie acht direkte, zwei semantische und zwei öffentliche Einstiegsabhängigkeiten bleiben erhalten. Der sechste Surrogate-Escape-argv-Fall ist getrennt registriert. Die Quality-Folgekorrektur betrifft 66 Quelldateien: 23 S1192-Literale in 13 Dateien werden zu Konstanten; 24 ungenutzte Parameterplätze in 23 Dateien ändern nur Deklarationen. Sechs API-Komplexitätsrefactorings erhalten Guards und Signaturen. Sieben Go-Helferextraktionen in fünf Dateien erhalten nach Inlining 210 ursprüngliche Funktions-ASTs und 112 Testdefinitionen. Die 17 YAML-Guards sowie Actionlint-/Zizmor-Verträge bleiben erhalten. Der Callee-Default wird bei unverändertem Dispatch-/Call-Vertrag entfernt. Ausführungsresultate, Äquivalenzprotokolle und Compilerergebnisse werden extern aufbewahrt. Bestehende Opt-ins `--on-demand` und `ON_DEMAND_TESTS=1` bleiben erforderlich; die Revisionsumgebung darf kein zukünftiges committetes Paar vortäuschen.

Die Migrationskorrekturen erhalten die vertrauenswürdige Run-ID über die zweite `sudo`-/`env -i`-Grenze, entfernen ein doppeltes Envoy-CRS-`run_id` ohne Parserlockerung und wählen den Framework-Owner für Importstatus-Lesen und Fingerprint. Das Quellmanifest deklariert 80 `former_xfail`- und 10 `mapped_only`-Einträge. Common-Helfer erhalten drei Test-Heredocs und 679 Assertions; HAProxy-Standardshelfer bleiben C17. Framework-Make scannt die verschobenen Shell-/Python-Quellen und das Manifest und exportiert die ausgewählte Framework-Revision. Der C++-Collector lässt nur den exakten getrackten, regulären und revisionsgebundenen Framework-Evaluator zu. Der erforderliche Lighttpd-`on_demand`-Input hat keinen redundanten Callee-Default; der Parent-Dispatch-Default bleibt false, mit expliziter gleichnamiger Weiterleitung und unveränderten Typ-, Permission-, Pin- und Triggerprüfungen. Acht ungültige Schnittstellen bleiben Negativfixtures. Capability-Erfassung löst gemappte Pfade im Framework und produktive ungemappte Pfade im Parent auf; ein fehlendes Mapziel darf keinen Product-Köder zulassen. Dies sind Quellverträge und keine Hostfähigkeitsnachweise.

Die erneuerte Capability-Erfassung prüft den ausgewählten Quelleigentümer:
zugeordnete Pfade liegen im Framework, nicht zugeordnete produktive Pfade im
Produkt; ein fehlendes zugeordnetes Ziel weist einen Produkt-Köder zurück. Dies prüft Quellverträge und belegt keine Laufzeit-
Hostfähigkeit. Die früheren fünf Source-Owner-Orakel belegten
Verdrahtung, keine vollständige Kompilierung.
Die bisherigen 20 Methoden / 47 Varianten und 20 Ablehnungen behalten ihre eigenen
quellgebundenen Belege; ein gemeinsamer Lauf mit 21 Methoden wird nicht behauptet.
Die gehostete N28-Abnahme bleibt ausstehend;

Parents `%`-Dispatcher startet ein Submake je Target. Die Make-Korrektur erhält quotierte relative Framework-Python-Weiterleitung und `-m modsecurity_connector_ci.tools.lint_installed_workflows`. Tatsächliche Prüflogs und Resultate bleiben extern.

Native Beschaffung verwendet höchstens drei Versuche ausschließlich bei transienten Transportfehlern. HTTPS/TLS und Digests bleiben erforderlich; permanente Fehler werden nicht wiederholt und vorhandene Ziele nicht überschrieben. Dies fügt dem Runtimepfad keinen weiteren Retry hinzu.

Vier Traefik-Source-Owner-Reparaturen erhalten alle 62 Testmethoden-ASTs; die
beiden eigenständigen Module erhalten ihre vollständigen ursprünglichen ASTs
abgesehen von wiederhergestellten Imports. Dies sind
begrenzte lokale/Quellnachweise, keine öffentliche Hostqualifizierung. Frischer
Standardlauf, nächstes committetes Paar und gehostete New-Head-Abnahme bleiben
getrennt nachzuweisen.

Der Umzug von 1295 Quellpfaden ist von Deduplizierung zu unterscheiden. Die
begrenzte Loader-Konsolidierung ersetzte 326 Blöcke und entfernte netto 1067
Loader-Zeilen; 29 neue gemeinsame Loader-Zeilen sind separat erfasst. Dies sind
Loader-Metriken, keine Behauptung über die gesamte Codeverkleinerung.

Zum N28-Sicherungsstand enthielt das registrierte Schema-5-Inventar **100 Standardfälle /
80 Ausführungen**, **2443 On-demand-Fälle / 1107 Ausführungen**, **515 feste
Framework-Testquellbindungen** und **235 Produktquellsnapshots**. Der Katalog
deklariert **1187 Ausführungsdefinitionen / 2543 Fälle**; dies sind Auswahlmengen,
keine Zahlen ausgeführter oder bestandener Fälle. Das kompakte JSON umfasst **1112077 Bytes**; die expandierten UTF-8-Quellpfade
belegen **1086696 Bytes**. Beide liegen unter der unveränderten Grenze von
**2097152 Bytes (2 MiB)**. Alle bisherigen Bindungsidentitäten bleiben erhalten;
alle 750 geordneten Quellpooleinträge werden genutzt. Die ursprünglichen 1993
Falldictionaries und Standard-IDs bleiben unverändert. Die Zulassung prüft die
Grenze expandierter UTF-8-Quellpfade weiterhin vor der Materialisierung.

Zum N28-Sicherungsstand enthielt die Erweiterung **120 explizite On-demand-Methoden**, einschließlich
37 neuer Methoden / 79 Fälle in N28: 5 Methoden zur Argumentzulassung / 15 Fälle,
2 native Fixturemethoden / 6 Fälle, 12 Go-Capture-Methoden / 31 Fälle und
18 Archivsnapshot-Methoden / 27 Fälle. Jede neue Methode besitzt eine eigene
registrierte Auswahl und explizite Varianten. die 2 nativen Methoden nutzen die explizite Prozessgrenze.
Es gibt 111 reine Erweiterungskontrollen und 157 Zeilen mit Prozessausführung
über 13 explizit erlaubte Module. Die Standardauswahl bleibt auf 100 begrenzt.
Commit/Push des Paars und gehostete CI-/Sonar-Prüfung für exakt diesen Stand
stehen noch aus.

Die fünf neuen Quellbindungen folgen beobachteten kanonischen Lese-Closures.
Zwei bestehende NGINX-Zeilen ergänzen außerdem den tatsächlichen sofortigen
P3-Runner-Import in ihrer Closure. Dies ändert die Quellerfassung, ohne
unabhängige Fälle hinzuzufügen oder zu verstecken. Kein Archiv wird automatisch
ausgewählt und kein Standardfall ergänzt.
Das neue native Fixturemodul verwendet den bereits unterstützten vollständigen
Framework-Prefix für Quellbindungen. Die historische Source-Map bleibt bytegleich
zu `cb129a45`; es entsteht kein erfundener früherer Produktpfad. Eine neue, noch
unveröffentlichte Fall-ID wurde deterministisch auf die unveränderte Grenze von
128 Zeichen gekürzt; ursprüngliche und Standard-IDs bleiben erhalten.

Diese lokalen Ergebnisse belegen
keine gehosteten Gates des aktuellen Heads.

Standardauswahl, Hostvoraussetzungen und Quellrevisionen bleiben getrennte Verträge. Ausführungsledgers werden extern geführt; Teilauswahlen verschiedener Revisionen begründen keinen vollständigen Standardlauf.

Ergebnisintegrität, Quellisolation und Quelldomänenzulassung verwenden Python `-P`, `PYTHONSAFEPATH=1` und ein Framework-exklusives `PYTHONPATH`. Native Spezialtests und ihre Fehler bleiben von Hosted-H1- und Final-Head-Qualifikation getrennt; tatsächliche Resultate liegen außerhalb des Repositories.

Der Quellerhalt-Audit prüfte 5886 Python-Testmethodendefinitionen der Basis,
einschließlich der vier vorgelagerten MRTS-Methoden, und fand zu diesem Zeitpunkt
keine fehlenden Methoden oder geringeren `self.assert*`-Zahlen. Dieser syntaktische Audit belegt keine semantische
Gleichwertigkeit. Die anfängliche native Extraktion erhielt laut Quellmanifest 69 Funktionen /
2011 Zeilen bytegleich. Loader-Konsolidierung ersetzte 326 wiederholte Blöcke und
entfernte 1067 Caller-Zeilen; der gemeinsame Helfer benötigt zusätzlichen Code,
daher wird keine gleich große Gesamtreduktion behauptet.

Dies ist weder vollständiger
Securityscan noch privilegierter Hostlauf oder Qualifikation mit installiertem Gate.

Die ursprüngliche Parent-Creator-/Checker-API benötigt das Originalcheckout und
einen ausdrücklich begrenzten externen Taskroot-Ausgabe-/Prüfumfang. Eine Prüfung
über diese API ersetzt weder vollständige Repository-Make-Targets für
Zweisprachigkeit/Links noch den Faktenreview.

Die obigen eingefrorenen Inventarsummen beschreiben Auswahl und
Quellzulassung und behaupten keine Ausführung.

Die finale Leserlinkkorrektur richtete 40 Links in 32 Connector-Markdown-Dateien
anhand der exakten Migrationsquellmap neu aus, ohne historische Prosa zu ändern. Für zwei exakte historische JSON-Byteidentitäten
und zwei exakte Negativfixture-Zeilen gilt eine geschlossene provenancegebundene
Regel; geänderte Bytes, veraltete Guards und zusätzliche aktive Pfade bleiben
Fehler. Historische Evidence und
Negativinput-Bytes blieben erhalten.

Der Hashvertrag bleibt erhalten: Das geprüfte Manifest erwartet
`89ff282b7287ab30a4194bc06c04835f104b8037442e89b35a68fd1253dcfcfc`, während
sowohl die ursprünglichen Connector-Bytes aus
`ec18f9e92286379a2410e917f76e6a5502675804` als auch die bytegleiche migrierte
Eingabe den Hash
`a220539856ea8164302f7b427fe72c829f035541387aebce620aebae0fa1310e` haben.
Kein Registry-Hash oder historisches Objekt wurde abgeschwächt oder umgeschrieben.
Eine getrennte breitere Spezialistenkontrolle lehnt das Laden eines externen
erfassten Controllers aus einer nicht ausgewählten Quelle fail-closed ab; diese
Ablehnung bleibt eine Nicht-PASS-Positivkontrolle. Diese Ergebnisse sind von den
136 bestandenen Portabilitätsmethoden getrennt.

Prüfsummenverifiziertes Ruff `0.16.10` wurde als freigegebenes isoliertes natives
CI-Tool bezogen. Die Formatierung
von sieben Dateien erhielt deren ASTs;

## Sicherheitsauswirkung

Explizite `TEST_ROOT` und `CONNECTOR_ROOT` trennen Testmechanik und geprüftes
Produkt. Der in Schema 5 erhaltene Schema-4-Vertrag bindet Framework-Quellhashes fest und Produktquellsnapshots an
die ausgewählte exakte Revision. Begrenzte Produktquellimporte ersetzen einen
globalen Connector-Importpfad. Geschützte Ausführung authentifiziert geschützte
Parent-Gitobjektkette und gepinnte Framework-Quelle vor der Codeauswahl.
Erforderliche Gates, Hostisolation und Quellauthentizität dürfen nicht umgangen
werden. Kundenpayloads und Zugangsdaten gehören nicht in versionierte Evidence.

## Dokumentation und Runtime-Evidenz
Die Allow-Kontrolle verwendete
eine reine Clientbeobachtung `request_bound`; sie belegt keine
Hostfähigkeit. dies ist kein bestandener Hostlauf. Diese
Beobachtungen qualifizieren weder einen vollständigen H1-Lifecycle noch ein
installiertes geschütztes Host-Gate.

Live-Nachweise binden Lauf, Fall, Request und Quellrevision; Hostnachweise
verlangen zusätzlich eine eindeutige Hosttransaktion. Ein Request-Beleg begrenzt
das erfasste Logintervall; fremde oder mehrdeutige Transaktionen dürfen den Fall
nicht anreichern. Ein abgeschlossener Request mit gültigem abgeschlossenem Beleg
kann eine typisierte reine Clientbeobachtung `request_bound` mit
`transaction_id: null` und `promotion_allowed: false` liefern. Dies dokumentiert
die Clientantwort, ohne eine Hosttransaktion zu erfinden oder eine Hostfähigkeit
zur Promotion freizugeben. Beobachteter Clientstatus und Interventionsstatus
bleiben getrennt. Schreibfehler, fehlende Pflichtzeilen und leere vorgeschriebene
Ergebnismengen lassen den Lauf scheitern. Ausgeführter Envoy-Traffic bleibt bei
Assertion-Fehlern sichtbar, auch vor dem ersten Katalogfall, ohne einen Fall-PASS
zu erfinden.

Die genannten nativen/Komponentenergebnisse belegen weder Host-Requestverkehr
noch Produkt-Promotion. Apache-Duplikatheader werden explizit an beobachtete
zusammengeführte Werte angepasst; HTTP 200, Regel `1100504` und Auditassertions
bleiben erhalten. NGINX-Tests interner Pointerfehler verlangen HTTP 500 /
`phase1_error` / `MSCONN_EVENT_CONNECTOR_ERROR` / `reason=connector_error`;
fehlerhafte Clienteingabe behält HTTP 400. Dies korrigiert veraltete Testverträge
ohne Abschwächung des Produkts.

## Nicht ausgeführte Prüfungen
Weder ein NGINX-Host-PASS noch ein Nachweis mit
installiertem geschütztem Host-Gate ist hier dokumentiert. Current-Head-CI,
finaler Gesamtdiffreview, finale Quellmap-/Inventarregenerierung und abhängige
PR-Delivery benötigen getrennte beobachtete Ergebnisse. HTTP/2, HTTP/3,
Coverage-Featurearbeit und vollständiger Abhängigkeitsaudit liegen
außer notwendigen Pfadanpassungen außerhalb des Umfangs. Der öffentliche Adapter
ist eine Quellcheckout-Schnittstelle; installierbare Paketinhalte sind ein
getrennter Vertrag. MRTS bleibt schreibgeschützt. Kein Migrationsmerge wird behauptet.

## Einschränkungen und Restrisiko
Weder ein NGINX-Host-PASS noch ein Nachweis mit
installiertem geschütztem Host-Gate ist hier dokumentiert. Current-Head-CI,
finaler Gesamtdiffreview, finale Quellmap-/Inventarregenerierung und abhängige
PR-Delivery benötigen getrennte beobachtete Ergebnisse. HTTP/2, HTTP/3,
Coverage-Featurearbeit und vollständiger Abhängigkeitsaudit liegen
außer notwendigen Pfadanpassungen außerhalb des Umfangs. Der öffentliche Adapter
ist eine Quellcheckout-Schnittstelle; installierbare Paketinhalte sind ein
getrennter Vertrag. MRTS bleibt schreibgeschützt. Kein Migrationsmerge wird behauptet.

Der Migrationsmap-Generator erzeugt jetzt Schema 3 mit einer `prerequisites`-
Referenz je Test-ID auf einen Ausführungskatalog. Die TSV erhält ihre
ursprünglichen sieben Spalten und ergänzt maschinelle Voraussetzungen sowie
lesbare Spalten für Tool, SDK, Host, Profil, Privilegien, Abhängigkeiten, Checkout
und externe Ausgabe. Tatsächliche Quellrouten von Parent-Root-/Komponenten-Make,
Framework-Make und `connector.mk`, CI/Actions, Python-Discovery, nativen C/C++-,
Go- und Framework-Selbsttests werden festgehalten. Discovery-Kandidaten oder
gebundene Quellen belegen keine automatische Auswahl oder beobachtete Ausführung.
SDK-/Tool-/Host-/Privilegiendeklarationen behalten Quellstellen und bedingten oder
ungeklärten Status; Verfügbarkeit wird nicht abgeleitet. Fallprofilmetadaten
bleiben vom Laufzeitparameter `--profile` getrennt.

Dasselbe Artefakt ordnet fünf stabile Anforderungs-IDs der aktuellen
Dateizuständigkeit zu: `migration.test-ownership`,
`migration.shared-test-mechanics`, `migration.mrts-separate-packet`,
`migration.connector-thin-integration` und `migration.clean-pair-integration`.
Das MRTS-Paket gehört zu einem separaten Framework-Followup-Worktree/PR;
`tools/MRTS` bleibt gepinnt und schreibgeschützt. Guards für verschachtelte
Definitionen und Validierungsquellen, Regressionserhalt und Framework-Integration
werden getrennt vom Werkzeugrepository nachverfolgt. Archiv- und Map-Ausgaben
wurden zum dokumentierten Quellenfreeze in dieser Reihenfolge regeneriert; Die jüngste Quellclosure-Registrierung der vier Kontextmethoden ist ein
getrennter Quellbeleg. Die obigen
kanonischen Inventarzahlen beschreiben Auswahl, keine erfolgreiche Ausführung.

Die Clean-Pair-CLI prüft eine committete Connector-Revision standardmäßig gegen
ihren eingetragenen Framework-Gitlink. Beide Quellrepositories müssen die
gewählten Gitobjekte enthalten. Sie erzeugt daraus saubere lokale Checkouts,
prüft erforderliche Einstiege und Schnittstellen, ruft das tatsächliche
Parent-Make-Target `test-framework-integration-probe` auf und validiert das exakte
zugelassene Ergebnis des Common-Headertests. Die Prüfung verlangt vorhandenes Git,
Make, kompatibles Python und `cc` sowie vorhandenen privaten externen
Ausgabespeicher. Uncommittete Quelländerungen werden nicht in das Paar kopiert.

```sh
PYTHONSAFEPATH=1 PYTHONPATH="$FRAMEWORK_ROOT:$FRAMEWORK_ROOT/connector_suite" \
"$FRAMEWORK_PYTHON" -P -m modsecurity_test_framework.connector_integration \
  --connector-source "$CONNECTOR_ROOT" --framework-source "$FRAMEWORK_ROOT" \
  --connector-revision "$CONNECTOR_REVISION" --output-root "$EXTERNAL_OUTPUT" \
  --python "$FRAMEWORK_PYTHON" --profile h1
```

Eine getrennt ausgewählte Entwicklungsrevision verwendet die folgende explizite
Option. Ihr Beleg enthält `mode: development` und `standard_combination: false`;
sie bleibt von der Prüfung der Standardkombination mit eingetragenem Pin getrennt.

```sh
PYTHONSAFEPATH=1 PYTHONPATH="$FRAMEWORK_ROOT:$FRAMEWORK_ROOT/connector_suite" \
"$FRAMEWORK_PYTHON" -P -m modsecurity_test_framework.connector_integration \
  --connector-source "$CONNECTOR_ROOT" --framework-source "$FRAMEWORK_ROOT" \
  --connector-revision "$CONNECTOR_REVISION" --output-root "$EXTERNAL_OUTPUT" \
  --python "$FRAMEWORK_PYTHON" --profile h1 \
  --development-framework-revision "$(git -C "$FRAMEWORK_ROOT" rev-parse HEAD)"
```

Ein erfolgreicher Prüflauf belegt das Repository-Schnittstellenverhalten für den tatsächlichen
Common-Fall. Gehostetes H1 und installierte Gates verlangen eigene Nachweise.

Die aktuelle Integration übernimmt außerdem Connector-Master `ee134` aus
[Connector-PR #433](https://github.com/Easton97-Jens/ModSecurity-conector/pull/433)
über den regulären Merge `8c7e8c44`. Alle 1993 Baseline-Fallobjekte des aktuellen
Masters stimmen exakt mit ihren Framework-Gegenstücken überein. Ursprüngliche
unveränderliche Baseline-Identitäten bleiben von dieser späteren Integration getrennt.

Dies ändert Framework-Paketierung und Guards;
`tools/MRTS` bleibt gepinnt und schreibgeschützt. Dies sind getrennte Suiten; ihre Anzahlen erhöhen
nicht die eindeutigen Inventarfallzahlen.

Die Runtime-Root-, Run-ID- und Namespace-Verträge sowie sämtliche Methoden-IDs und Assertion-Anzahlen bleiben erhalten. Die Make-Rezeptvarianten decken Standard, `MS`-Fallback, explizite `RULES`-Priorität und widersprüchliche `RULES`/`MS` beim Companion ab. Die strukturelle Change-Record-Prüfung begründet keine Runtime- oder CI-Qualifikation.

Die SDK-Korrektur verwendet `BUILD_ROOT` mit expliziten Include-/Library-Pfaden. Build-/Konfigurationsprüfung und Laufzeit-Lifecycle bleiben getrennt. Das Quellprofil enthält 76 C17-, vier C++17- und eine ursprüngliche Smoke-C99-Übersetzungseinheit; Compileraufrufe erhalten `-Wall -Wextra -Werror` ohne `-Wno`. Generierte HAProxy-/Lighttpd-Includes verwenden gepflegte ursprüngliche Einheiten und exakte Produktextraktionen. Alle 28 bestehenden Builder-Testmethoden-ASTs und nativen Funktionskörper bleiben erhalten; fünf ehemalige Kommentarmarker werden echte Includes. Tatsächliche Erfassungs- und Kompilierungsresultate gehören in externe Artefakte.

Der historische gemeinsame Sonar-Analysevertrag wählt die kompatible veröffentlichte Produkteingabe `cfd5e49cada3fc793ef50993147e3796a0907443`; Vormigrationsstand `ee134` enthält doppelte Testhelfer. Die Auswahl verwendet weder Product-Submodul noch umgekehrten Framework-Pin. Sechs Namespace-Reparaturmodule erhalten 71 vorhandene Methoden und 234 Assertion-ASTs. Diese Quellrollen sind keine aktuelle Analysefreigabe. Gehostete Gates und Paarabnahme bleiben an die jeweilige tatsächliche Revision gebunden.

Gitleaks-Baseline-Beobachtungen und geprüfte Fehlalarmklassifikation sind
getrennt. Die aktuelle Konfiguration enthält zwei `generic-api-key`-Allowlists,
die jeweils zugleich den exakten öffentlichen SHA und seinen geprüften Pfad
verlangen (AND-Verknüpfung). Der Rohbeleg mit 70 öffentlichen Hash-Fehlalarmen
und acht positive/negative Kontrollen bleiben erhalten. Frühere Baseline-Scans
ohne Unterdrückungen bedeuten nicht, dass die aktuelle Konfiguration keine
Allowlists enthält. Die tatsächliche Remote-CI-Prüfung dieser Konfiguration steht
noch aus; Zugangsdaten oder Kundennutzdaten sind in versionierten Belegen unzulässig.

Die separat ausgewählte reine Backend-Isolationsregression lautet
`offline.migration.prepared-backend-imports-are-isolated-and-reject-tampering`
(`DiagnosticTests.test_prepared_backend_imports_are_isolated_and_reject_tampering`). Der AST der ursprünglichen Methode für deklarierte Fälle wurde
exakt wiederhergestellt; die neue Logik erhält fünf eigene On-demand-Fall-IDs
und erweitert keine alte ausgewählte Schleife.

Die NGINX-Produktkorrektur der Beobachtbarkeit in Commit `1c1` erfasst nur einen
bekannten Requestfehlerstatus 400..599, andernfalls null, vor dem unveränderten
Timeout-504-Override. Nicht beobachtbarer Transport, sichtbarer Status null und
leere tatsächliche Aktion bleiben erhalten.
Interne Pointerfehler verlangen kanonisch `connector_error`,
`MSCONN_EVENT_CONNECTOR_ERROR`, typisiertes `request_headers` und HTTP500;
fehlerhaftes Client-Framing bleibt HTTP400/Protokollfehler. Die zusätzliche Artefaktleserreparatur für bestehende Helfer erlaubt nun das
strenge Wiederöffnen beider frischen Fehlerbundles mit anschließender Projektion
und Vertragsableitung. Der unten beschriebene ausgewählte Entwicklungsnachweis
belegt weder einen vollständigen Lifecycle noch ein Gate des finalen committeten Paars.

Die aktuelle Merge-Freigabe des Nutzers gilt nur bei sauberer Sonar-Analyse,
keinen neuen offenen Findings und bestandenen Pflicht-Gates. Ein Cloud-Gate des
aktuellen Heads oder ein Migrationsmerge wird hier nicht behauptet.

Die beiden neuen
reinen Selektoren deklarieren somit fünf beziehungsweise sieben Teilfälle
getrennt. Nur das redundante Präfix `Migration regression: ` wurde aus 360
Prüfzwecken neuer Fälle entfernt, um die Inventargrenze von 2 MiB einzuhalten;
alle 1993 ursprünglichen Baseline-Falldictionaries bleiben unverändert.

Der NGINX-Nachweisvertrag trennt Baseline-HTTP 200 von internen Fehlern mit HTTP 500, `connector_error` und typisiertem `request_headers`. Strenge Wiederöffnung, Quellbindung, Projektion und Vertragsableitung bleiben erforderlich. Layernachweis begründet keine kanonische Promotion, vollständige native Auswahl oder finale Paarabnahme.

Das MRTS-Followup [Framework-PR #141](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/141)
wurde unter der bedingten Nutzerfreigabe gemergt: Der exakte Head `197df49` wurde
als `f5a0940c56edbb94d55d309636ce3d6f501e31a2` gesquasht. Alle 16 Actions-Checks
waren terminal (13 erfolgreich, 3 beabsichtigte beratende Skips); Der gemergte Master hat 9 terminale Checks: 8 erfolgreich
und einen bestehenden eventabhängigen Skip. Der veröffentlichte reguläre Framework-Master-Merge
`5a827f3db670588febebd29fa6115142da198c6f` erhielt den geprüften Tree `8037cff4`.
Dies belegt weder das Current-Head-Gate des Migrations-PRs noch die Abnahme nach
späteren Pinänderungen.

Die Formatierung der bestehenden CI-Testdateien erhält ihre ASTs. Private Kandidatenausgaben verwenden eine exakte private externe Wurzel und `CONNECTOR_TEST_OUTPUT_ROOT` im Kindprozess; bestehende Assertions und Nachweisaufbewahrung bleiben erhalten. Pyright behält sein gehostetes Typ-Gate. Tatsächliche lokale und gehostete Prüfresultate werden extern geführt.

## Finaler Diff- und Review-Status
Die Migrationslieferung nutzt getrennte Task-Worktrees und veröffentlichte
Framework-PR #142 / Connector-PR #434. Nachfolgende Pins, Paarabnahme und gehostete Current-Head-Prüfungen benötigen eigene externe Artefakte.
Pyright benötigt sein gehostetes Gate. Ein Migrationsmerge wird nicht behauptet.

**Historische N28-Quelländerungen und Nachweisgrenzen**

N28 extrahiert begrenzte Helfer für Migrationsmap-Erzeugung, Inventarzulassung,
Wartung, native Erfassung, Beobachtungen und Ergebnisprojektion; bestehende
Selektoren und Assertions bleiben erhalten. Die Argumentzulassung verhindert,
dass Make-aktive Interpreterpfade sowie Archiv-Responsefile-/Optionsoperanden
ihre nachgelagerten Parser erreichen. Bestehende benutzerdefinierte
Unicode-Interpreterpfade bleiben unterstützt.

Das private native Eventfixture hält zugelassene Verzeichnisdeskriptoren und
räumt relativ zu seiner geöffneten Wurzel auf. Der reparierte Zweig für root-eigene Eltern-/Leafpfade nutzt vor dem
Identitätswechsel einen gehaltenen Arbeitsverzeichnisdeskriptor und feste
relative Eventpfade. Der vollständige Zweig für UID 65534 war lokal
**NOT_EXECUTED**, weil erforderliche UID-Abbildungen/Berechtigungen fehlten.
Statische Prüfung und Pfadkontrollen mit aktueller Identität ersetzen diesen
Zweig nicht. Die Prozessmodul-Allowlist wächst explizit von 12 auf 13.

Go-Capture lässt private Quell-/Ausgabewurzeln vor dem Compileraufruf zu, lehnt
Responsefiles sowie mehrdeutige/überschreibende Ausgabeargumente ab und hält Bytes
über eigene Deskriptoren. Die Deskriptorverantwortung bleibt auch bei Fehlern der
Stream-Wrapper-Konstruktion erhalten. Die Fehlerbehandlung löscht keinen
ersetzten Namensraumeintrag; private unvollständige Artefakte können zur
expliziten Prüfung zurückbleiben. Konsumenten müssen zusätzlich zur
Artefaktintegrität einen erfolgreichen Producerstatus verlangen. Die 12 neuen
Methoden / 31 Fälle decken dieses begrenzte Verhalten ab. Die separate Frage
`_7KV` zur Berechtigung der Werkzeugauswahl bleibt OPEN; diese Datenpfadreparatur
autorisiert keine beliebige Compilerauswahl.

Beide NGINX-Fixtureaufrufer öffnen die Quelle nun über einen vertrauenswürdigen
Nofollow-Vorfahren-FD-Walk, kopieren höchstens **67108864 Bytes (64 MiB)** in einen
privaten `BytesIO`, hashen die kopierten Bytes und extrahieren dasselbe Objekt.
Ein Austausch des Quellpfadnamens nach dem Hashen kann die extrahierten Bytes
nicht ändern. Das tatsächlich gepinnte Archiv `nginx-1.31.6` umfasst
**1373124 Bytes**. Die komprimierte Eingabegrenze ist neu; sie begrenzt den
Archivinhalt, nicht den gesamten RAM oder extrahierte/unkomprimierte Daten.
Python-Puffer-/Kopieroverhead kommt hinzu. Es entsteht keine neue Anforderung
an `O_TMPFILE` oder Dateisystemunterstützung. Bestehende Prüfungen für Memberzahl,
Traversal, Links und Geräte bleiben erhalten. Eine fehlgeschlagene
Archivzulassung kann die deterministische Taskwurzel zurücklassen; ein erneuter
Versuch mit derselben Wurzel scheitert geschlossen. Unsichere automatische
Bereinigung wird nicht ergänzt. Die 18 neuen Methoden / 27 Fälle führen kein
nicht vertrauenswürdiges Fixture-`configure`-Skript aus.

Sechs bestehende Collectortests benötigten ebenfalls Migrationsabgleich. Vier
synthetische Quellzeilen ließen die bereits im Event vorhandene Transaktions-ID
aus; der unveränderte Collector lehnte das Ausleihen dieser Events korrekt ab.
Die Fixtures enthalten nun die jeweils passenden IDs. Zwei weitere Tests prüfen
den Framework-eigenen Artifact-Stager-Pfad und lesen die ausgewählte
`connector_suite/connector.mk` für die bestehenden Protocol-Client-Assertions.
Alle 44 Methoden, 190 Assertions und 3 Subtest-Aufrufstellen bleiben erhalten. die Methode wird nicht als
rein bezeichnet. Keine Provenienz-, Runtime- oder Audit-/Scrubbing-Prüfung wurde
abgeschwächt.

Result-Runner-Voraussetzungen, Fixture-Reparaturen und ausgewählte Quell-Closures bleiben getrennt. Eine unabhängige Hashaktualisierung außerhalb ausgewählter Closures kann keinen Testlauf ersetzen oder frühere Skips zu PASS machen. Exakte Input- und Revisionsbindungen sowie tatsächliche Ergebnisse werden extern geführt.

Die FIPS-/Build-ID-Fixtures behalten ihren 32-Byte-Eingabevertrag und die expliziten Werte `development_only=true` und `import_eligible=false`. Dies ist keine FIPS-Zertifizierung, Hostabnahme oder gehostete Sonar-Qualifikation. Der historische Input bleibt die unveränderliche Produkteingabe `cfd5e49cada3fc793ef50993147e3796a0907443`; ein Vergleich mit einem anderen Quellbaum darf keine ursprüngliche Kompilierung umetikettieren. Beobachtete Hashparität und Testergebnisse werden extern geführt.

Alle 25 beziehungsweise 112 ursprünglichen Funktions-ASTs der
jeweiligen Module bleiben exakt; kein Report wurde generiert. Keine aktive
Zeile ist betroffen; der eine indirekt gebundene Testhash wurde aktualisiert.
Die 37 öffentlichen Quell-Closures bleiben durch diese unabhängigen Korrekturen
unverändert.
Staging/Gitleaks, Commit/Push des Paars und gehostete CI-/Sonar-Prüfung für exakt
diesen Stand stehen aus. Diese lokalen
Ergebnisse belegen weder gehostete Gates für exakt den aktuellen Head noch
Mergefähigkeit.

Vollständige Issue-Inventare, individuelle Dispositionsabfragen und Quality-Gate-Resultate gehören in externe Analyseartefakte. Ungeklärte Findings bleiben offen. Bedingte Integration verlangt passende aktuelle Sonar-Analyse, keine neuen offenen Findings sowie alle erforderlichen CI- und Review-Bedingungen. Regeln und Gates bleiben unverändert; eine aktuelle Mergefähigkeit wird hier nicht behauptet.
