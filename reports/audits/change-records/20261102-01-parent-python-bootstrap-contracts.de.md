# Change Record

**Sprache:** [English](20261102-01-parent-python-bootstrap-contracts.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | 20261102-01-parent-python-bootstrap-contracts |
| UTC-Datum | 2026-11-02 |
| Framework-Basisrevision | `91145b7ba721bdec4e89af754cf40bf496fd2a08` |
| Issue oder Pull Request | Angeforderte Reparatur der Parent-Runs `41412784227` und `41412832386`; Framework-PR #158; ursprünglicher Record entstand vor PR-Erstellung |

## Motivation und Problemstellung

Aktuelle Parent-Python-Updater-Prüfungen lehnen die Framework-Composite-
Bootstrap-Reihenfolge, veraltete Job-Inventare und nicht unterstützte geschützte
oder historische Workflow-Komposition ab. Der Kontext-Binder führte zuvor Python
vor Setup und Interpreter-Verifikation aus. Diese Framework-Änderung repariert
wiederverwendbare Verträge; native Parent-Änderungen bleiben eine eigene Lieferung.

## Betroffene Komponenten und Sicherheitsgrenzen

Die 18 Implementierungen unter `.github/actions/connector-ci/`, der
Framework-eigene Python-Workflow-Checker und
`modsecurity_test_framework/workflow_sources.py` erhalten die Grenze zwischen
Parent-Gitlink, ausgechecktem Framework-Code, unveränderlichen Remote-Actions
und authentifizierter geschützter Ausführung. MRTS bleibt unverändert.

## Akzeptanzkriterien

Shell-Source-Nachweis vor ausgechecktem Interpreter-Verifier; Setup und
Verifikation vor Kontextbindung. Normales Inventar entspricht 47 aktuellen Jobs.
Geschützte Jobs behalten den exakten authentifizierten Verifier. Historische
Komposition akzeptiert nur ihre geprüfte unveränderliche Form. Bestehende
negative Umgehungstests bestehen.

## Untersuchte Alternativen

Eine pauschale First-Use-/Kontext-Ausnahme würde ungeprüftes Python akzeptieren.
Ein direkter Verifier statt geschütztem Wrapper verlöre Authentifizierung. Den
historischen Reusable-Aufrufer als lokalen normalen Job einzuordnen würde
Ausführung erfinden. Alle drei Alternativen wurden abgelehnt.

## Implementierungsentscheidung

Shell-Gitlink-/HEAD-Gleichheit, exakte Setup-/Verifier-/Kontext-Reihenfolge,
getrennte geschlossene Inventarklassen und ein geschlossenes historisches
Workflow-Call-Mapping. Geprüft werden sechs verpflichtende String-Inputs,
gleichnamige Weitergabe, Deny-Default-Berechtigungen, `contents: read`, genau ein
unveränderlicher verschachtelter Aufruf auf
`8ae707d72f1a8acb25d239e55e28a73cbc7522b1` und fehlende Concurrency-Overrides.
Nur zwei geschützte Broker-Jobs erlauben den exakten authentifizierten Verifier
`ci/run-trusted-framework.py --tool python-interpreter`.

## Geänderte Dateien und Tests

18 Composite-Action-Definitionen; Connector-Python-Workflow-Checker und dessen
`test_python_version_contract.py`; `workflow_sources.py` und
`tests/connector_adapter/test_workflow_sources.py`; zweisprachige
Connector-Integrationsdokumentation und dieser Record. Tests führen positive und
negative Source-Gates aus, lehnen unbelegte Kontext-Ausnahmen ab, mutieren
historische Grants/Pins/Inputs/Jobs und lehnen direkte Verifier in geschützten
Jobs ab.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

- `connector_suite/modsecurity_connector_tests/test_framework_workflow_pin_projection.py`
- `make check-canonical-common-pins PYTHON="$FRAMEWORK_PYTHON"`
- `tests.ci_security.test_connector_action_pins`

## Sicherheitsauswirkung

Die Änderung repariert Bootstrap-/Source-Vertragskorrektheit und erhält
unveränderliche Referenzen, Berechtigungen, authentifizierte geschützte
Einstiegspunkte und Fehler-Gates. Ursprüngliche Reihenfolgefehler und alternative
Umgehungen durch unbelegten Kontext oder direkten geschützten Verifier decken
negative Tests ab. Dies ist keine Connector-Sicherheitsbewertung.

## Dokumentation und Runtime-Evidenz

`docs/connector-integration.md` und die deutsche Begleitdatei beschreiben den
Bootstrap und die begrenzte Komposition. Tests liefern statische Source- und
lokale Shell-Evidenz. Dieser Record belegt keine vollständig erfolgreiche CI für den aktuellen
Commit, Connector-Host-Runtime, Merge oder Parent-Pin-Aktualisierung.

## Nicht ausgeführte Prüfungen
Die verbliebenen Befunde im neuen
Code wurden ohne Unterdrückungen bearbeitet; die erneute Analyse steht noch aus.
Connector-Runtime-Matrizen liegen außerhalb dieser Workflow-Vertragsänderung.
Das vollständige Default-Inventar wurde nicht erweitert oder abgeschwächt.

## Einschränkungen und Restrisiko

Native Parent-Reihenfolgereparaturen und der Bezug dieser Framework-Revision
sind getrennte Voraussetzungen kombinierter CI-Kompatibilität. Der alte
Parent-Framework-Pin liefert diese neuen Verträge nicht. Historische
verschachtelte Workflow-Inhalte bleiben unveränderlich; ihre Schnittstelle zu
komponieren führt sie nicht aus.

## Finaler Diff- und Review-Status

Implementierungsdiff und Whitespace geprüft; keine Secrets oder Rohlogs erfasst.
Unabhängiges Review fand keinen offenen Blocker; gehostete Prüfungen bleiben vor finaler Lieferung offen.

sein NGINX-Setup/Quick-Check verweigerte anschließend korrekt das abgeleitete Spezialistenarchiv. `connector_suite/reports/testing/test-selection-archive.generated.json` wurde mit dem vorhandenen `update-test-archive.py` neu erzeugt. Die vorherigen Inventar- und Quelldigests entsprachen exakt der letzten Archiv-Basis. Die Änderung beschreibt den neuen Inventar-Digest, 16 vorhandene und einen neuen Quelleintrag sowie 35 zusätzliche On-Demand-Definitionen. Native Quellen, Framework-Fallkataloge und extrahierte native Definitionen bleiben unverändert. Dies beschreibt deklarative Verfügbarkeit, keine zusätzliche automatische Auswahl oder Ausführungsevidenz.

Dauerhafter Updater-Folgefix: Ein normaler Python-Patch oder kanonisches
Komponentenupdate würde sonst das vollständig quellgebundene `common.sh`
ändern, ohne Inventar/Archiv zu erneuern. Der exakte Einstieg
`sync-maintenance-test-views.py`, geordnete native Ableitung und genau diese zwei
generierten Pfade wurden in Candidate-, Publisher- und Rollback-Profile der
Common-Wartung aufgenommen. Python-Veröffentlichung behält die einzelne
Zuweisung und vier exakte Pfade; vor dem Draft-Checkout prüft vertrauenswürdiger
Code feste reguläre Git-Blobs, unveränderte Modi, den strikten ASCII-Python-
Selektor und bytegenaue basisabgeleitete Metadaten. Zu große Blobs werden vor
dem Einlesen verweigert, fremder Git-/Kontextbezug und zusätzliche Metadaten-
änderungen abgelehnt. Im bewusst minimalen Snapshot des Workflow-Tool-Validators
läuft keine Vollquellableitung. Eigenständige Schreibläufe brechen beim Fehler
ab; Common-Maintenance stellt beim Generatorfehler seinen Snapshot wieder her.

Exakte geprüfte Programmhashes und geschlossene Metadaten-Pfadmengen
wurden gemeinsam angepasst. Die Metadatenansichten werden erst nach Abschluss
dieser Quell-/Teständerungen erneuert.

Ein synthetischer Offline-Pinwechsel von `3.15.2` auf `3.15.3` durchlief die echten
nativen Python-Pin- und Testansicht-Generatoren: Genau vier Ausgabedateien änderten
sich, im Inventar ausschließlich der vorhandene Common-Quelldigest und im Archiv
der daraus abgeleitete Digest. Keine Auswahl änderte sich. Alle vier Taskdateien
wurden bytegenau wiederhergestellt; dies behauptet kein Upstream-Release. Das finale Archiv erhält 8.021 On-Demand-
Definitionen; diese sind von 2.686 auswählbaren Katalogfällen und den unveränderten
100 automatischen Standardfällen zu unterscheiden.

Eine explizite Laufzeitprüfung verwirft fehlende Modulspezifikation oder Loader
vor dem Import. Typprüfungen benötigen eine eigene Umgebung und externe
Laufartefakte; der native Helper bleibt Eigentümer des Archiv-Quelldigests.

Der Helper akzeptiert nun keine Revisionsargumente per CLI: Der Kandidatenmodus verwendet ausschließlich die festen Referenzen `origin/master` und `origin/automation/update-framework-python-315`. Nach Prüfung des angegebenen Checkouts liefert die Root-Auswahl die vertrauenswürdige Tool-Root-Konstante. Zwei Regressionstests prüfen diese festen Referenzen und verweigern Überschreibungen vor dem Prozessstart. Git-Optionsgrenzen, begrenzte Blobs, Modusprüfungen und bytegenaue Begleitprüfungen bleiben wirksam.

Die native Neugenerierung erhielt die automatische Auswahl unverändert und ergänzte ausschließlich die zwei neuen On-Demand-Testdefinitionen auf insgesamt 8.023 archivierte Definitionen.

Der aktuelle Default-Branch wurde durch die Wartungs-Import-/Diagnosekorrektur auf `ea442cf90861ddc6d555e67352d053d4ad95f731` aktualisiert. Er wurde in diesen Feature-Branch integriert; sichere Diagnosen und aufbewahrte Fehlerartefakte bleiben erhalten. Das kombinierte Resolver-Programm ist an SHA-256 `99d1d2f4bd3416cdf82dab590c2dee5bdf1937570a2c4a94fdd91e76ce06a98a` gebunden. OSV ergänzt genau ein exaktes Kompatibilitätstupel des aktuellen Default-Branches mit dessen geprüftem Selektor `3.14.10`; beide früheren exakten Tupel bleiben unterstützt.

Genau ein Dateiname wird ergänzt. Drei Regressionstests prüfen Registry-Vollständigkeit, echte native Workflow-Projektion und Anwenden/Rollback samt Ablehnung benachbarter Pfade. Dabei wurden keine Komponentenupdates veröffentlicht.

Der verschachtelte CRS-Runner erhält ein explizit gewähltes externes `PYTHONPYCACHEPREFIX`, deaktivierte Bytecode-Schreibzugriffe und seine geschlossene Umgebung. Das bestehende 2-Sekunden-Readiness-Limit sowie FIFO-Deadline, Ablehnungsassertion, Readerkontrolle und CLI-Timeout bleiben unverändert. Tatsächliche Importzeiten und Probeergebnisse werden extern geführt.

Der Nutzer bat zusätzlich um die Versionen aus den offenen Dependency-Review-Issues: #161 (CPython 3.15.2) ist durch die Interpreter-Umstellung abgedeckt; #160 wird mit Ruff 0.17.3 statt 0.16.10 umgesetzt. Das [offizielle Ruff-Release 0.17.3](https://github.com/astral-sh/ruff/releases/tag/0.17.3) ist das aktuelle stabile Release und weder Draft noch Vorabversion. Sein unveränderlicher Tag-Commit ist `ba65abf8ba7bfbcc059f7fb9712be5ba9cab6abc`; der SHA-256 des Linux-x64-GNU-Artefakts `2b0890f5a55900af741f133918c2656919bbf18c2ab7741b4ca8403a90e647a9` stimmt mit offizieller Prüfsumme und GitHub-Artefaktdigest überein. Der vorhandene native prüfsummengebundene Fetcher installierte das geprüfte Binary im externen Task-Speicher. Regeln, Formatkonfiguration und Quellformatierung mussten nicht geändert werden. Ausschließlich die drei veränderten Ruff-Pinfelder und ihr generierter Lock-Eintrag werden aktualisiert; andere kompatible Updates aus dem archivierten 43-Update-Plan gehören nicht zu diesem zusätzlichen Issue-Umfang.

Der Default-Branch wurde anschließend durch ein unabhängiges MRTS-Gitlink-Update auf `68ca7b411db12ed96ee6208aa792b43e8043470c` aktualisiert. Das noch unveröffentlichte Wartungs-Kompatibilitätstupel bezeichnet nun ausschließlich diese exakte Basis mit dem unabhängig geprüften Selektor `3.14.10`. Der Feature-Branch integriert die Wartungscode-Korrektur aus `ea442cf`; MRTS wird weder geändert noch initialisiert. Die vorhandene Framework- und Parent-MRTS-Revision bleibt in der geprüften Integration ausgewählt.

Der zwischenzeitliche Default-Branch-Commit ohne MRTS-Änderungen `ff7cae78e085e179950c4b871bbf1d5327c69069` (PR #159) ist ebenfalls integriert. Beide Konflikte generierter Ansichten wurden durch Übernahme der eingehenden generierten Basis und Ausführung der bestehenden nativen Generatoren gegen die kombinierten Quellen gelöst. Gegenüber diesem eingehenden Inventar ändern sich genau zehn SHA-Blätter; alle Auswahlfelder und Listen sind identisch. Native, Extraktions- und Fallfelder des Archivs bleiben erhalten; die native Ableitung ergibt 8.034 On-Demand-Definitionen. daraus folgt keine Connector-Laufzeit- oder historische Qualifikation. Der MRTS-Gitlink wird durch diesen Feature-Branch nicht verändert.

Die erste gehostete OSV-Prüfung von `3d84ad30` verweigerte den tatsächlichen PR-Snapshot-Basisstand `ff7cae78e085e179950c4b871bbf1d5327c69069`, obwohl der aktuelle Default `68ca7b4` bereits geprüft war. Sein exakter Selektor `3.14.10` und das geprüfte CP314-PyYAML-Wheel wurden unabhängig verifiziert. Ein eigener kanonischer Tooling-Basis-SHA ergänzt ausschließlich diesen exakten Snapshot neben der aktuellen Default- und den beiden historischen Identitäten. Beide OSV-Schritte binden dieselben vier Identitäten; das geprüfte Bootstrap-Programm hat nun SHA-256 `9db6116f3f62bf6b7ba498619cc994320c76f57012fb3ad567df1ce61d39b147`. Das neue Feld bleibt ausschließlich manuell gepflegt und erhält keine automatische Update-Autorität. Dies ergänzt eine geschlossene Identität und erlaubt nicht allgemein CP314.
