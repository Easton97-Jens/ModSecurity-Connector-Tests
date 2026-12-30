# ModSecurity Connector Tests

**Sprache:** [English](README.md) | Deutsch

Gemeinsame Tests, Host-Testorchestrierung und Nachweisverträge für ModSecurity-
Connectoren. Dieses Repository hilft zu klären, welches Verhalten ein gewählter
Connector mit welcher Quellrevision, welchem Host, Profil und Input tatsächlich
gezeigt hat. Es implementiert keinen produktiven Webserver- oder Proxy-Connector.

**Entwicklungsstatus:** `main` ist ein Integrations- und Entwicklungsstand.
Prüfungen, generierte Inventare und die CI-Einbindung werden noch abgeglichen.
Bisherige Ergebnisse bestätigen weder den Gesamtstand noch Produktionsreife.
Weder ein erfolgreicher Build noch ein grüner Unit-Test belegt vollständige
Phase-4-, HTTP/2-, HTTP/3- oder CRS-Unterstützung. Generierte Sichten können veraltet sein.

## Repositories und Zuständigkeiten

| Repository | Zweck |
| --- | --- |
| [ModSecurity-Connector-Tests](https://github.com/Easton97-Jens/ModSecurity-Connector-Tests) | Dieses Framework: Tests, Testadapter, Harnesses, Provisionierung, Normalisierung und Nachweisvalidierung. |
| [ModSecurity-Connectors](https://github.com/Easton97-Jens/ModSecurity-Connectors) | Produktiver Connector-Code, Build, Runtime-Konfiguration, Installation und Auslieferung. |
| [ModSecurity-test-Framework](https://github.com/Easton97-Jens/ModSecurity-test-Framework) | Ursprung des hier fortgeführten gemeinsamen Frameworks. |

Das Produktrepository verwendet eine gepinnte Framework-Revision; das Framework
hat kein Produktrepository als Submodul. Capability-Deklarationen und Produkt-
Promotion bleiben Connector-Entscheidungen auf Grundlage der jeweils nötigen
beobachteten Nachweise. Der [Zuständigkeits- und Integrationsvertrag](docs/connector-test-suite.de.md)
erläutert diese Grenze im Detail.

Der neue Repository-Name benennt weder `modsecurity_test_framework`, die
Distribution `modsecurity-test-framework`, `modsecurity_connector_tests`,
`modsecurity_connector_ci`, `connector_suite.adapters` noch bestehende Profil-IDs um.
Das Parent-Submodulverzeichnis bleibt `modules/ModSecurity-test-Framework`.

## Wegweiser durch die Dokumentation

| Du möchtest … | Einstieg |
| --- | --- |
| Die gepflegten Anleitungen finden | [Dokumentationsindex](docs/README.de.md) |
| Zuständigkeiten und Abhängigkeiten verstehen | [Architektur](docs/architecture.de.md) |
| Fälle definieren, klassifizieren oder auswählen | [Katalog und Fälle](docs/catalog-and-cases.de.md) |
| Die öffentliche Inventar- und Ergebnis-API nutzen | [Framework-Contract-API](docs/framework-contract-api.de.md) |
| Einen Produktcheckout einbinden | [Testschnittstelle](docs/connector-test-suite.de.md) und [Connector-Integration](docs/connector-integration.de.md) |
| Den echten Host-Ausführungskontext vorbereiten | [Host-Ausführungskontext](docs/host-execution-context.de.md) |
| Ergebnisse, Parity und Promotion einordnen | [Testing und Evidence](docs/testing-and-evidence.de.md) |
| Eigenständiges Upstream-NGINX testen | [Upstream-NGINX-Integration](docs/nginx-upstream.de.md) |
| Kombinationen von Phase 1 bis Phase 4 prüfen | [Lifecycle-Matrix](docs/testing/lifecycle-matrix.de.md) |
| Beitragen oder das Projekt pflegen | [Entwicklung](docs/development.de.md) und [Änderungsnachverfolgbarkeit](docs/change-traceability.de.md) |
| Einen Pfad, Input oder Status nachschlagen | [Variablen](docs/reference/variables.de.md) und [Glossar](docs/reference/glossary.de.md) |

## Vom YAML-Fall zum Nachweis

1. Ein Fall definiert Request- und Response-Fixtures, Regeln, Erwartungen und Scope.
   Kataloge liefern stabile Identitäten und erhalten auch Fälle, die einen anderen
   Connector, ein anderes Profil, eine Abhängigkeit oder Beobachtungsmethode brauchen.
2. Die Auswahl verbindet diese Definitionen mit dem expliziten Connector-Kontext
   und Capability-Manifest. Definition, ausgewählter Fall und Ausführung sind
   verschieden; ein Retry ist ein weiterer Versuch desselben Falls.
3. Der gewählte Harness bereitet seine deklarierten Komponenten vor, prüft die
   Voraussetzungen und startet den echten Host mit Connector und Konfiguration.
   Ein Mock, Modellhost oder reiner Engine-Probe belegt nur seinen begrenzten Scope.
4. Ein Runner sendet die gewählten Requests und sammelt die relevanten Host-,
   Protokoll- und Lifecycle-Beobachtungen. Der Adapter besitzt die echten Host-Hooks
   und ihre Reihenfolge; gemeinsames YAML vereinheitlicht nicht alle Connectoren.
5. Normalizer und Assertions erzeugen daraus begrenzte Ergebnisse. Fehlende
   erforderliche Beobachtungen bleiben sichtbar, statt erfolgreiche Fälle zu werden.
6. Validatoren binden die jeweiligen Quell-, Auswahl- und Laufinputs an Nachweise.
   Generatoren erstellen daraus Berichte; ein Bericht allein bewirkt keine
   Capability-Promotion und belegt keine Produktionsabnahme.

`PASS` und `FAIL` beschreiben die beobachtete Prüfung. `BLOCKED`, `NOT_EXECUTABLE`,
`NOT EXECUTED` und `NOT APPLICABLE` behalten ihre getrennte Bedeutung. Ein Prozess-
Exit-Code oder Coverage-Prozentsatz ist mit Scope und Voraussetzungen zu lesen.
[Testing und Evidence](docs/testing-and-evidence.de.md) erklärt das vollständige Modell.

## Repository-Struktur

| Pfad | Aufgabe |
| --- | --- |
| `modsecurity_test_framework/` | Öffentliches Contract-Paket und Einstiegspunkte für Quellcheckouts. |
| `connector_suite/` | Migrierte Connector-Tests, CI-Prüfungen, Host-Testharnesses, Auswahlkonfiguration und Source-Maps. |
| `connector_native_tests/` | Native Test-Translation-Units und Unterstützung für ihren Aufruf. |
| `tests/cases/` | Gemeinsamer YAML-Korpus und No-CRS-Falldefinitionen. |
| `tests/runners/` | Validierung, Materialisierung, Auswahl, Assertions und Host-Treiber. |
| `tests/normalizers/` | Begrenzte Normalisierung gesammelter Beobachtungen. |
| `tests/upstream_nginx/` | Regressionstests der eigenständigen Upstream-Integration. |
| `ci/lib/` | Gemeinsame Shell- und Python-Unterstützung. |
| `ci/provisioning/` und `ci/runtime/` | Explizite Komponentenvorbereitung und Runtime-Einstiege. |
| `ci/checks/` und `ci/reporting/` | Contract-Prüfungen, Nachweisvalidierung und Berichtsgenerierung. |
| `docs/` | Gepaarte englische/deutsche Anleitungen und generierte Sichten. |
| `tools/MRTS/` | Separat gepinnte externe Testquelle mit eigener Integrationsgrenze. |
| `Makefile` | Gepflegte lokale Einstiegspunkte mit ihren Voraussetzungen. |

Die [Testschnittstelle](docs/connector-test-suite.de.md) dokumentiert Source-Mapping
und Auswahlautorität. Kopiere migrierte Tests nicht in produktiven Connector-Code
zurück und ersetze unterstützte öffentliche APIs nicht durch private Dateipfade.

## Umgebung und Toolchain

Verwende Linux/POSIX für die Host-Integration. Make-Einstiege benötigen eine
POSIX-Shell, Git und übliche Unix-Werkzeuge; Runtime-Tests können Signale, Rechte,
Unix-Sockets und den vom gewählten Profil deklarierten Ausführungskontext brauchen.
Ein Container oder eine UID allein belegt diese Voraussetzungen nicht.

Das Python-Minimum des Pakets steht in [pyproject.toml](pyproject.toml).
Die gepflegte CI-Umgebung ist enger definiert: Verwende die kanonischen Pins,
keine in dieses README kopierte separate Versionsliste.

- [ci/lib/common.sh](ci/lib/common.sh) besitzt die geprüften Komponenten- und CI-Tupel.
- [.python-version](.python-version) und [requirements-ci.lock](requirements-ci.lock)
  sind generierte Sichten der kanonischen Python- und PyYAML-Pins.
- [requirements-dev.txt](requirements-dev.txt) liefert die Entwicklungsumgebung.
- Der [Runtime-Komponenten-Lock](ci/provisioning/runtime-component-lock.json) enthält
  die geprüfte Komponentensicht; eine passende Versionszeichenfolge allein genügt nicht.

Hostläufe brauchen zusätzlich die gewählten SDKs, Host-Binärdateien, Connector-Module,
Engine-Bibliotheken und protokollfähigen Clients. Abhängigkeitsbezug und Builds
sind explizite Vorgänge. Folge [Entwicklung](docs/development.de.md) und dem
[Abhängigkeitsverfahren](docs/security/ci-security-tooling.de.md) für die gewählte Spur.

## Klonen und vorbereiten

Für eigenständige Framework-Entwicklung:

```sh
git clone https://github.com/Easton97-Jens/ModSecurity-Connector-Tests.git
cd ModSecurity-Connector-Tests
make setup-dev
```

Stelle vor dem Setup das vom Repository gewählte Python bereit. `setup-dev` ruft
[bootstrap-python.sh](ci/tools/bootstrap-python.sh) auf, erstellt `.venv` und installiert
die Entwicklungsabhängigkeiten. Es greift auf den Abhängigkeitsindex zu, baut oder
qualifiziert aber keinen Connector. Make nutzt `.venv/bin/python`, wenn vorhanden.

Setze `TMPDIR` vor Prüfungen mit Arbeitsdaten auf ein vorhandenes privates
Verzeichnis außerhalb beider Checkouts. Erzeuge darunter eine eigene Laufwurzel:

```sh
umask 077
export TEST_STORAGE_ROOT="$(mktemp -d "${TMPDIR:?Set TMPDIR to a private external temporary directory}/modsecurity-tests.XXXXXX")"
export BUILD_ROOT="$TEST_STORAGE_ROOT/build"
export SOURCE_ROOT="$TEST_STORAGE_ROOT/src"
export TMP_ROOT="$BUILD_ROOT/tmp"
export LOG_ROOT="$BUILD_ROOT/logs"
export EVIDENCE_ROOT="$BUILD_ROOT/evidence"
export RUNTIME_REPORT_OUTPUT_ROOT="$TEST_STORAGE_ROOT/reports"
mkdir -p "$SOURCE_ROOT" "$TMP_ROOT" "$LOG_ROOT" "$EVIDENCE_ROOT" "$RUNTIME_REPORT_OUTPUT_ROOT"
```

Dies sind temporäre Runtime-Pfade, keine vorgeschriebenen Host-Defaults. Halte sie
außerhalb beider Checkouts. Verwende absolute Pfade und beachte Eigentümer-,
Ancestry- und Namensregeln in [Variablen](docs/reference/variables.de.md).

`EVIDENCE_ROOT` wählt rohe Nachweise, `RUNTIME_REPORT_OUTPUT_ROOT` die
generierten Runtime-Berichte. Halte die Reportwurzel mit Modus `0700` privat
und übergib für den gewählten Lauf dieselbe Wurzel an Erzeuger und Validatoren.

## Die passende Prüfung wählen

Führe Repository-Prüfungen aus der Framework-Wurzel aus:

```sh
make quick-check
make check-documentation
make test-upstream-nginx
make test-live-matrix-contract
```

`quick-check` enthält die aggregierten `lint`-Voraussetzungen, fokussierte Contract-
Regressionen und Quellprüfungen; sein Name bedeutet keinen Host-Smoke. Die beiden
fokussierten Testziele oben prüfen die Upstream-Adapter- und Lifecycle-Matrix-
Infrastruktur. Ihre simulierten Prozesse und Modellbeobachtungen sind Unit-
Nachweise, keine erfolgreichen Transaktionen durch einen produktiven Connector.

| Ziel | Scope |
| --- | --- |
| `make check-no-crs-catalog` | Den No-CRS-Katalog validieren. |
| `make test-contract-api` | Öffentlichen Katalog und Contract-API prüfen. |
| `make test-protocol-client` | Verwaltete Protokollwerkzeuge einschließlich Modellhost-Verhalten testen. |
| `make check-documentation` | Links, gepaarte Dokumentation, Records und Aktualität der generierten Zusammenfassung prüfen. |
| `make smoke-nginx` | Expliziter NGINX-Runtime-Smoke mit seinen Host-Voraussetzungen. |
| `make test-no-crs` und `make test-with-crs` | Explizite Runtime-Spuren mit unterschiedlichen Regelinputs. |

Lies Ziel und Anleitung vor einem Hostlauf. Fehlende Voraussetzungen bleiben
Blocker. Eine reine Framework-Prüfung validiert den Produktcheckout nicht.

## Einstiegspunkte für Host-Integration

### Eigenständiges Upstream-NGINX

Die Schnittstelle `nginx-upstream` adressiert einen eigenständigen Upstream-
Connector-Checkout, nicht Parent-Quellstruktur oder aktives Inventar. Prüfe zuerst die Auswahl:

```sh
PYTHONPATH="$PWD" .venv/bin/python -P -m modsecurity_test_framework.upstream_nginx inventory
```

Die [NGINX-Anleitung](docs/nginx-upstream.de.md) definiert genaue Connector-Revision,
Built-in-/Dynamic-Modulinputs, private Ausgabe, PyYAML und Exit-Status.
`--suite http` ist ein expliziter portabler HTTP-Scope; `--suite all` zeigt auch
Pflichteinträge ohne Executor und kann unvollständig bleiben. Keine dieser
Auswahlen belegt vollständige Korpus-Parity, CRS-Abdeckung oder Produktionsreife.
Ein Quellcheckout ist nötig; das schlanke Contract-Wheel reicht nicht aus.

### Connector-Parity

`make check-connector-parity` vergleicht einen bereits laufenden Loopback-Host mit
dem gemeinsamen Verhaltensvertrag. Der Aufrufer konfiguriert und startet den Host;
das Werkzeug startet sein Backend. Übergib `PARITY_PROFILE`, `PARITY_URL` und
`PARITY_BACKEND_PORT` sowie passende Modus-, Protokoll- und Eventlog-Inputs.
Folge der [Parity-Anleitung](docs/testing-and-evidence.de.md#connector-vergleich).
Ein lokales Parity-Ergebnis ist kein kanonischer Nachweis und promotet keine Capability.

### Lifecycle- und Protokollnachweise

`make test-live-matrix-contract` prüft die Matrixmechanik. `make live-matrix`
führt mit `LIVE_MATRIX_ARGS` einen explizit übergebenen gebauten Host aus; die
[Lifecycle-Anleitung](docs/testing/lifecycle-matrix.de.md) beschreibt unterstützte Hosts,
Protokolle, Clients und externe Ausgabe. Ein gewählter Matrixlauf beschreibt seine
tatsächlichen Kombinationen und qualifiziert nicht jeden Host oder jedes Protokoll.

Die getrennten Ziele `make protocol-client`, `make check-protocol-evidence` und
`make check-full-lifecycle-promotion` haben unterschiedliche Inputverträge.
Lies [Testing und Evidence](docs/testing-and-evidence.de.md) und
[Protokollvorbereitung](docs/protocol-acceptance-preparation.de.md), bevor du
Client-Beobachtungen als laufkorrelierte Nachweise behandelst. HTTP/2 oder HTTP/3
muss auf dem jeweiligen Pfad beobachtet werden; Kompilierung belegt das nicht.

## Produkteinbindung und externe Wurzeln

Klone das zugehörige Produkt mit seinen aufgezeichneten Submodulrevisionen:

```sh
git clone --recurse-submodules https://github.com/Easton97-Jens/ModSecurity-Connectors.git
cd ModSecurity-Connectors
```

Verwende den von diesem Produktcheckout gewählten Framework-Gitlink, statt das
Submodul auf die neueste Branchspitze zu verschieben. Ein Framework-Update und die
abhängige Produkteinbindung brauchen getrenntes Review und passende Nachweise.

Gib bei unabhängigen Checkouts explizit `FRAMEWORK_ROOT` oder `TEST_ROOT`,
`CONNECTOR_ROOT`, die genaue `CONNECTOR_REVISION`, `CONNECTOR_TEST_PROFILE` und
eine vorhandene externe `CONNECTOR_TEST_OUTPUT_ROOT` an, wo die Schnittstelle sie
verlangt. Nur die gewählte Framework-Wurzel und ihr `connector_suite/` gehören für
Connector-Quellcheckout-Tests in `PYTHONPATH`. Die
[Aufrufanleitung](docs/connector-test-suite.de.md#aufruf) enthält den vollständigen
Befehl und trennt Inventarprüfung von Ausführung.

`BUILD_ROOT`, `SOURCE_ROOT`, `TMP_ROOT`, `LOG_ROOT` und `EVIDENCE_ROOT` wählen
unterschiedliche beschreibbare Ressourcen; keine davon erlaubt, einen Checkout
zu ersetzen oder einen fremden Lauf wiederzuverwenden. Erhalte Quellidentität,
tatsächlichen Dirty-Status, Auswahl und Laufidentität in den Nachweisen.
Frühere Läufe qualifizieren keine neuen Inputs.

## Externe Artefakte, Beiträge und Lizenz

Erzeuge Runtime-, Protokoll- und Messartefakte nur unter der expliziten externen
Laufwurzel. Validatoren lesen den gewählten Lauf dort. Halte Messwerte,
Benchmark-Ergebnisse und Runtime-Ergebnissnapshots aus diesem Repository heraus.

Die [Quell-Coverage-Zusammenfassung](TEST-COVERAGE-SUMMARY.de.md) im Root ist eine
unterstützte generierte Ausnahme für Framework- und Connector-Prüfungen. Aktualisiere
quellabgeleitete Sichten über ihren zuständigen Generator statt von Hand.
`make refresh-framework-reports` und `make check-test-matrix` können versionierte
generierte Sichten schreiben; prüfe vor ihrer Verwendung die Ausgaberichtlinie.
Sie sind keine rein lesenden Dokumentationsprüfungen.

Reiche fokussierte Änderungen mit gepaarter Dokumentation und dem nötigen
[Change Record](docs/change-traceability.de.md) ein. Erhalte stabile Fall-/Profil-IDs,
Quellprovenienz, fehlgeschlagene Voraussetzungen und Nachweisgrenzen. Nenne die
ausgeführten Prüfungen, Fehler, Blocker und nicht ausgeführte Prüfungen. Halte Secrets,
Rohtraffic und ungeprüfte Hostlogs aus Commits und öffentlichen Berichten heraus.
[Entwicklung](docs/development.de.md) beschreibt Erwartungen an Validierung und Review.

Projekteigene Inhalte stehen unter der [Apache License, Version 2.0](LICENSE).
Für Drittquellen und Submodule gelten die jeweiligen Lizenzbedingungen.
