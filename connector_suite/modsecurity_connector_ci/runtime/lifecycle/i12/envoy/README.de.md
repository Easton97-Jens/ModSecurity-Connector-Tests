# Envoy-I12-Hostevidenz

**Sprache:** [English](README.md) | Deutsch

Für die folgenden aktuellen Quellcheckout-Befehle beide Checkouts, einen
kompatiblen Interpreter und vorhandenen freigegebenen externen Speicher explizit
wählen. Diese Beispielpfade durch tatsächliche physische Pfade ersetzen;
Quellvorbereitung verlangt weiterhin die beschriebene unabhängige Zulassung und
autorisiert keinen Hostlauf.

```sh
export CONNECTOR_ROOT="/absolute/product/checkout"
export CONNECTOR_REVISION="$(git -C "$CONNECTOR_ROOT" rev-parse HEAD)"
export TEST_ROOT="/absolute/framework/checkout"
export FRAMEWORK_ROOT="$TEST_ROOT"
export FRAMEWORK_PYTHON="/absolute/framework-venv/bin/python"
export CODEX_TEMP_ROOT="/absolute/approved/external/storage"
export I12_TEST_ROOT="$CODEX_TEMP_ROOT"
export CONNECTOR_TEST_OUTPUT_ROOT="$CODEX_TEMP_ROOT"
export PYTHONSAFEPATH=1
export PYTHONPATH="$TEST_ROOT:$TEST_ROOT/connector_suite"
```

Diese reine Envoy-Testerweiterung nutzt die vorhandene Capture-Variante
`envoy` und den gemeinsamen nativen Observer. Sie erhält die ursprünglichen
284 Fall-IDs und 125 Original-Oracle-Definitionen. Fixture-gebundene
Quellvorschläge bleiben von kanonischer Auflösung und Hostabnahme getrennt.
Synthetische Hostproben qualifizieren Original-IDs nicht automatisch. Aktuelle
Qualifikationsergebnisse und Retake-Messungen gehören außerhalb des
Repositories.

## Grenze für gepflegte Parser und Veröffentlichung

Aktuelle Verbraucher importieren die gepflegten Module
`host_log_observations.py` und `grpc_stream_observations.py` aus diesem
Verzeichnis. `--helpers` wählt ausschließlich erhaltene Herkunftsdaten:
Beide historischen Helperhashes müssen dem Capture-Manifest entsprechen;
kein Helper-Verzeichnis wird dem Python-Importpfad hinzugefügt. Der
Objektspeicher erhält die exakten historischen Helperbytes als verlustfreie
JSON-Zeilendaten. Neue physische Reviews verwenden `current_parser_sha256`
für die gepflegten Module und `helper_sha256` für historische Herkunft.
Neue Originalfallpakete verwenden `current_parser_sha256` und
`historical_helper_sha256`; beide Identitäten werden bei Reproduktion erneut
geprüft. Eine historische Helperidentität kann die aktuelle Parseridentität
nicht ersetzen. Archivierte Reviews, Pakete und Ergebnisse behalten ihre
ursprüngliche Revisionsbindung und werden durch diese Änderung nicht erneuert.

Der gepflegte Hostparser verwendet einen eindeutigen Scan des Taginhalts,
auch bei nicht abgeschlossenen Tags. Die Ausgabe von Transport, physischen
Reviews, Current-Base-Supplementen und Reconciliation verwendet neue,
deskriptorbasierte Dateien innerhalb konfigurierter Runtime-Wurzeln. Der Runner
prüft Matrixlabels und sämtliche unterschiedlichen Logziele vor Controllerstart,
erstellt private Logs einmalig und ersetzt nur seinen zugelassenen Checkpoint
atomar. Quellwurzeln, Traversierung, Symlink-Eltern und fremde Ziele werden durch
die gemeinsame Grenze `ci/lib/i12_path_safety.py` zurückgewiesen. Die normalen
CLI-Optionen bleiben unverändert; eine Ausgabe außerhalb konfigurierten
Runtime-Speichers ist ein Fehler.

Der Quellobserver-Adapter akzeptiert zusätzlich den expliziten C-Nachfolger
`5038d0068cef52f7cf4f2013355cf1b828648061993dd89c51d14f5439cfe387`
unter `i12.envoy.preserve-source-observer.v2`. Sein Beleg erfasst den
tatsächlichen archivierten C-Hash; der vorhandene Pfad `0d903fc5…` behält seinen
ursprünglichen v1-Vertrag und seine Nachweismetadaten. Das historische
Envoy-Capture-Profil und seine Ergebnisidentitäten bleiben unverändert. Eine
akzeptierte Eingabeidentität liefert keinen Runtime-Nachweis.

## Abnahmegrenze für Originalfälle

Die Qualifikation eines Originalfalls verlangt seine exakte Quelle, Fixture
und frischen physischen Nachweis. Konfigurations- oder Quellvalidierung allein
wird nicht zur Lifecycle-Abnahme. Authorization-Trailer und Process-Status
müssen dem jeweiligen Stream zugeordnet sein; fehlender entfernter gRPC-Status
ist kein erfolgreicher Abschluss. Mehrere Clientwrites belegen keine mehreren
nativen Callbacks. Bestehende Originalidentitäten und ihre
Oracle-Anforderungen bleiben unverändert.

## Producer

| Producer | Evidenzgrenze |
| --- | --- |
| `reconcile.py` | Prüft ursprüngliche Oracle-Quellen und physisches Ledger erneut; erhält alle 284 exakten Envoy-IDs |
| `prepare_native.py` | Git-freie aktuelle Quellkopie, unveränderte Capture-Overlays, native/CGo-Build, Go/Race/Vet und Observer-Kontrollen |
| `source_inventory.py` | Rekonstruiert sämtliche Buildeingaben aus dem hashgebundenen Gitarchiv und den expliziten Capture-Ergänzungen |
| `evidence_io.py` | Begrenzt physische Lesezugriffe auf erlaubte, besitzgeprüfte Pfade; sperrt Symlinks, private Konfiguration und Änderungen beim Lesen |
| `validate_oracles.py` | Prüft alle 125 Original-ID-Reviews und physischen Referenzen; erhält kanonische Ergebnisse |
| `host_scenarios.py` | Versiegelte unabhängige Fixtures, TLS-Eingaben, Binary-/Quellbindung und privater Controller; startet keine Hosts |
| `fault_scenarios.py` | Versiegelte Response-EOS-Fehlerfixture mit separatem Testproxy; realer Lauf `fault-host-v1` bleibt Runner77/Controller1/Client1, unqualifiziert und ohne neuen PASS |
| `bind_originals.py` | Versiegelt neue Retakes geprüfter Fixtures unter exakten Original-IDs mit sämtlichen Eingaben innerhalb des aktuellen privaten Laufs |
| `run_host.py` | Begrenzte Starts mit dem bestehenden nonroot Controller; Exitcodes bleiben Beobachtungen |
| `review_runs.py` | Physische Hashes, geladene Images, Client-/Backendbytes, native/Hostcallbacks, Cleanup und Transportfakten |
| `current_base_evidence.py` | Bindet das separate native/Host-Supplement der aktuellen Base sowie verworfene und ersetzte Versuche; ergänzt keine Original-ID-Qualifikation |
| `transport.py` | Unterscheidet tatsächlichen lokalen HTTP/2-Reset von explizitem Remote-gRPC-Erfolg |
| `host_log_observations.py` | Gepflegte Extraktion tatsächlicher, über Nonce abgegrenzter Hostlogger-Zeilen |
| `grpc_stream_observations.py` | Gepflegte Extraktion eindeutig abgegrenzter Process-Reset- und HTTP/2-Abschlussfakten |
| `qualify_originals.py` | Bereitet ausgewählte Originalfälle vor; Einzelfreigabe verlangt exakte Fixturegleichheit, frische Reproduktion aller 35 Nachweisfelder und den gemeinsamen Validator |
| `write_report.py` | Erzeugt nur den eigenen EN/DE-Taskbericht und das exakte ID-JSON; ändert keine gemeinsamen Generatoren oder Ledger |

Ein neuer Companion-NEED-allow-Retake bindet vor Ausführung ein separates ergänzendes Quellreview. Seine frühe Backend-Request-Line-Erfassung belegt genau einen Ziel- und einen Nachbarrequest; alte Receipts mit unterer Zählgrenze bleiben unverändert.

## Validierung

Mit der obigen expliziten Quellcheckout-Umgebung ausführen:

```sh
ON_DEMAND_TESTS=1 "$FRAMEWORK_PYTHON" -P -B -m unittest discover -s "$TEST_ROOT/connector_suite/modsecurity_connector_ci/runtime/lifecycle/i12/envoy" -p 'test_*.py' -v
"$FRAMEWORK_PYTHON" -P -B "$TEST_ROOT/connector_suite/modsecurity_connector_ci/runtime/lifecycle/i12/capture_sources.py" verify
```

Die vollständige aktuelle Envoy-Suite hat 257 PASS und 0 Skips. Beleg: `ci/final-envoy-controls-257-sonar-v3.json`. Die fokussierten Fehlerproben-Kontrollen haben 16 PASS, die separaten Go-Testproxy-Kontrollen 10 PASS. Diese Kontrollen qualifizieren den Hostlauf nicht automatisch.

Jeder Producer bietet `--help`. Native Vorbereitung benötigt eine neue
registrierte externe Laufwurzel, den aktuellen Checkout, den vorhandenen
Offline-Modulcache, das ausgewählte echte SDK und die gepatchte Go-Toolchain.
`--validate-existing` erhält fehlgeschlagene Setup-Evidenz und wiederholt
Prüfungen, ohne Binaries still neu zu bauen. Für UDS-Tests einen kurzen privaten
physischen Temporärpfad verwenden.

Hostvorbereitung benötigt außerdem die ausdrücklich hashgebundenen erhaltenen
v5-Controller-/Template-Eingaben und die passende native Build-Receipt. Diese
sind externe Voraussetzungen, keine mitgelieferten Binaries und keine Erlaubnis
zur Toolinstallation. Der Controller entfernt Capabilities, wechselt in private
Namespaces und lässt UID/GID 65534 mit NoNewPrivs zu, bevor Capture-Programme
laufen. Die Envoy-Kopie hält ihren positiv identifizierten PID-Namespace bis
nach Cleanup offen, damit Inode-Wiederverwendung keine fremden Prozesse
fehlzuordnet. Alle ursprünglichen Prüfungen bleiben aktiv; fehlgeschlagene
Ownership-Prüfungen bleiben Fehler.

Historische Quellprofile erhalten ihre exakten Toolchain- und
Abhängigkeitsidentitäten, darunter Go 1.27.2, x/net 0.61.0, ModSecurity 3.0.14
und Envoy 1.39.1. Die getrennte Hostumgebungsbezeichnung Go 1.27.3 kann die
quellseitig ausgewählte Build-Toolchain nicht ersetzen. Für jede Reproduktion
das passende geprüfte Quell- und Toolchain-Ledger wählen; diese Versionsangaben
sind keine Ausführungs- oder Qualifikationsergebnisse.

Native und Host-Receipts, Retakes, Fehlermessungen, Cleanup-Beobachtungen und
Original-ID-Urteile gehören in externen Laufspeicher. Sie müssen ihre eigene
Quellbindung erhalten und können keine andere Revision oder einen anderen
Originalfall hochstufen. Authorization- und Process-Status, HTTP-Framing, EOS,
Finish und Cleanup bleiben nach den ursprünglichen Validatoren getrennte
Nachweisfelder.

## Aussagegrenzen

`max_request_bytes` ist Envoys Hostbuffer-Grenze. Authorization-Samples, native
Limits und technische gRPC-Fehler benötigen getrennte Beobachtungen. Begonnene
oder abgebrochene Backendrequests werden unabhängig von abgeschlossenen Receipts
gezählt. Mehrere Client-Schreibvorgänge allein belegen keine mehreren nativen
Bodycallbacks. Vollständiges HTTP-Framing, TCP-Reset, gRPC-Status, EOS, Finish
und Free sind getrennte Fakten. Fehlender Remote-gRPC-Status ist niemals
erfolgreicher Abschluss.

Verbleibende Lücken stehen im Taskbericht und im exakten ID-JSON. Über diese
Erweiterung keine gemeinsamen Manifeste, Originalkataloge, anderen Connectoren
oder Produktquellen ändern. Rohartefakte extern erhalten; nur geprüfte Metadaten
versionieren.
