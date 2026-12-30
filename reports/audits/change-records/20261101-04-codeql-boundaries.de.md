# Änderungsnachweis: Framework-CodeQL-Grenzen

**Sprache:** [English](20261101-04-codeql-boundaries.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change ID | 20261101-04-codeql-boundaries |
| UTC-Datum | 2026-11-01 |
| Framework-Basisrevision | `5ef57603a4933f18c988f1f9f32b93f478182440` |
| Integrationsbasis (regulärer Merge in Task-Branch) | `b85280278310f4034af78149ac13671438965c7b` (#150 unabhängig gemergt; Quellenänderungen bewahrt) |
| Issue oder Pull Request | [#151](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/151), `codex/framework-codeql-remediation-20261101`; #147 bereits gemergt, unabhängiger #150 erhalten |

## Motivation und Problemstellung

26 offene GitHub-CodeQL-Meldungen (#3–#28) benötigen getrennte Flussbewertungen. Bestätigt sind Backend-Pfadtraversal und ungeprüfte Headerreflexion; echte Wildcard-Negativtests benötigen nachgewiesene Isolation. Scannerkonfiguration, Unterdrückungen und Meldungsstatus werden nicht verändert.

## Betroffene Komponenten und Sicherheitsgrenzen

Framework-eigene Traefik-Testbackend-Artefakte, Lighttpd-Probeheader sowie NGINX-/Lighttpd-Kernel-Negativtests. Parent-Gitlink bleibt unverändert; MRTS bleibt `default_read_only`. Keine Connector-Produktqualifizierung.

## Akzeptanzkriterien

Vollständiges Request-Target vor Body-/Datei-/Receipt-Zugriff prüfen; alle 16 bestehenden Fälle erhalten. Originalangriff auf Basis reproduzieren, korrigiert und mit Umgehungsvarianten prüfen. Header-Kontrollzeichen abweisen; gültige Reflexion weiterhin vom Supervisor ablehnen. Wildcard-Binds nur in nachgewiesener privater Netzwerk-Namespace ausführen. Alle 26 IDs einzeln bewerten; reguläre CI, native Generatoren, EN/DE-Paar und abschließende Prüfungen abgleichen.

## Untersuchte Alternativen

Ein 16-Zeichen-Limit bricht bestehende Fälle (Maximum 23). Nur self.path zu prüfen verliert bereits normalisierte führende Slashes oder Whitespace. Dekodieren, Abschneiden oder Bereinigen wäre mehrdeutig. Wildcard-Mocks würden Kernel-Gegenevidenz entfernen; globale Scanner-Ausnahmen sind nicht gerechtfertigt.

## Implementierungsentscheidung

Raw-Request-Line und do_POST prüfen unabhängig das gesamte Target gegen `/[a-z0-9-]{1,23}`; Ablehnung erfolgt mit 400, auch vor 100-continue. Die begrenzte Grammatik ist keine endliche Fall-Allowlist. Headerreflexion akzeptiert ausschließlich `[A-Za-z0-9._:-]{1,128}`. Gemeinsamer Namespace-Helfer verlangt andere Namespace-Identität und genau `lo`; fehlende Voraussetzungen führen zu ausdrücklichem BLOCKED-Skip vor jedem Wildcard-Bind.

### Einzelbewertung der Meldungen

Zeilen beziehen sich auf die Basis bzw. die bezeichneten Funktionen; Änderungen können Zeilen verschieben. Jede Zeile nennt Quelle, Transformation, Senke, Schutz/Erreichbarkeit und Urteil/Gegenevidenz. Ein lokales Urteil ist keine GitHub-Schließung.

| ID | Quelle → Transformation → Senke | Schutz, Urteil und Evidenz |
| --- | --- | --- |
| #3 | `ci/checks/security/check-security-data-flow-cases.py:30–35` → boolean match `:72` → label diagnostic `:70,:122` | Nur feste Musternamen gelangen nach stderr; Trefferwerte werden nicht eingesetzt. |
| #4 | `connector_suite/adapters/traefik/scripts/runtime_smoke.py:635–645` → fixed socket name `:686` → YAML `socketPath:448` → write `:738` | Serialisiert wird der private Verzeichnis-/Socketpfad, kein Zugangsdateninhalt. |
| #5 | `connector_suite/modsecurity_connector_tests/test_go_version_contract.py:32–56` → static workflow text → temporary write `:60–63` | Keine Auswertung von GitHub-Ausdrücken oder Zugangsdatenabfrage; nur Fixture. |
| #6 | `connector_suite/modsecurity_connector_tests/test_python_version_contract.py:182–190` → checked-in workflow text → temporary write `:187` → `parse_jobs:188` | Öffentliches Programm zur Interpreterprüfung, keine Secret-Auflösung. |
| #7 | `connector_suite/modsecurity_connector_ci/runtime/lifecycle/i12/envoy/test_review_runs.py:137` → inert receipt fixture `:140–143` → `review_runs.client_summary:206`, `event_summary:399` | Geschlossene Ausgabefelder und Enum-Filter schließen synthetischen Marker aus; Assertions :147–150. |
| #8 | `connector_suite/modsecurity_connector_tests/test_update_go_components.py:64–90` → `baseline_go_sum()` → fixture write `:207` | Feste net/sys/text/grpc-Tokens oder öffentliche Go-Prüfsummen; keine Zugangsdaten. |
| #9 | `connector_suite/modsecurity_connector_tests/test_update_go_components.py:64–90` → `baseline_go_sum()` → fixture write `:479` | Gleiche Herkunft aus öffentlicher Prüfsummen-Fixture; keine Zugangsdaten. |
| #10 | `connector_suite/modsecurity_connector_tests/test_update_go_components.py:64–90` → `baseline_go_sum()` → fixture write `:489` | Gleiche Herkunft aus öffentlicher Prüfsummen-Fixture; keine Zugangsdaten. |
| #11 | `connector_suite/modsecurity_connector_tests/test_update_go_components.py:64–90` → `baseline_go_sum()` → fixture write `:516` | Gleiche Herkunft aus öffentlicher Prüfsummen-Fixture; keine Zugangsdaten. |
| #12 | `connector_suite/modsecurity_connector_ci/checks/common/check-python-version-contract.py:2093` → `test_trusted_lighttpd_namespace_dispatch_workflow.py:82–105` forbidden-marker tuple → diagnostic `:110` → checker output | Untersucht wird der literale secrets.-Marker, ohne Auflösung; feste Diagnose. |
| #13 | `connector_suite/modsecurity_connector_ci/checks/common/check-python-version-contract.py:2093` → same fixed marker diagnostic → checker stderr `:2248` | Kein Secret-Wert gelangt nach stderr; Quelle ist das literale Tupel verbotener Marker. |
| #14 | `connector_suite/modsecurity_connector_ci/runtime/common/hostruntime_preflight.py:103–122` → distinct `(Path, reason)` → unpack `:532` → reason-only `_check:534` → bounded JSON `:828` | Gemeldeter Fluss vermischt Tupelelemente; Ausgabe enthält feste Grund-/Statuscodes. |
| #15 | `connector_suite/modsecurity_connector_ci/runtime/broker/nginx_root_broker.py:1884` → validated build root → bundle `:2315` → manifest check `:2371` → directory `:2376` → print `:5046` | Senke gibt einen Verzeichnis-Path aus, keine Zugangsdaten oder Dateiinhalte. |
| #16 | `connector_suite/modsecurity_connector_tests/test_trusted_lighttpd_runtime_supervisor.py` request header → parsed transaction ID → `send_header` | Vollständiges ASCII-Token [A-Za-z0-9._:-]{1,128}; ungültige Werte werden mit 400 vor Reflexion abgewiesen. Der Quellvertrag unterscheidet Header-Reflexion von beliebiger New-Header-Injektion. Loopback-Regression bleibt erforderlich. |
| #17 | `connector_suite/adapters/haproxy/harness/i12_companion_host.py:176` default verified client → fixed loopback → `wrap_socket:182`, localhost | Keine spätere Abschwächung; CERT_REQUIRED und Hostnamenprüfung. Effektive Handshake-Ergebnisse sind plattformgebunden und werden extern geführt; keine universelle TLS-Mindesteigenschaft. |
| #18 | `connector_suite/adapters/haproxy/harness/i12_native_sequences.py:129` default verified client → loopback `connect:80–82` with fixed hostname | Keine spätere Abschwächung; CERT_REQUIRED und Hostnamenprüfung. Effektive Handshake-Ergebnisse werden extern geführt; Gegenevidenz bleibt begrenzt. |
| #19 | `connector_suite/modsecurity_connector_tests/test_envoy_transport_hardening_contract.py:54` default server context → certificate → TLS socket `:56` | Keine spätere Abschwächung. Server-CERT_NONE belegt keine Clientprüfung. Effektive Handshake-Ergebnisse werden extern geführt. |
| #20 | `connector_suite/modsecurity_connector_tests/test_haproxy_htx_transaction_id.py:120` default server context → certificate `:121` → TLS socket `:122` | Keine spätere Abschwächung. Effektive Handshake-Ergebnisse werden extern geführt; keine universelle TLS-Mindesteigenschaft. |
| #21 | `connector_suite/modsecurity_connector_tests/test_haproxy_i12_companion_host.py:36` default server context → certificate `:37` → accepted-socket wrap `:41` | Keine spätere Abschwächung. Effektive Handshake-Ergebnisse werden extern geführt; Gegenevidenz bleibt begrenzt. |
| #22 | `connector_suite/adapters/lighttpd/tests/test_backend_close_harness_contract.py` IPv6-wildcard negative test → real :: bind → Linux no-listener guard | Gleiche Namespace-/Interfaceprüfung; beide IPV6_V6ONLY-Einstellungen und Assertions zur Abwesenheit nach Schließen bleiben erhalten. Tatsächliche Kernelresultate sind extern. |
| #23 | `connector_suite/modsecurity_connector_tests/test_nginx_port_cleanup_probe.py` wildcard-listener negative test → real 0.0.0.0 bind → cleanup probe | Echtes Wildcard-Verhalten bleibt Gegenstand der Regression; verifizierte andere private Netzwerk-Namespace mit genau lo begrenzt den Testkörper. Tatsächliche Kernelresultate sind extern. |
| #24 | `connector_suite/modsecurity_connector_tests/test_nginx_port_cleanup_probe.py` dual-stack negative test → real :: bind → reuseaddr/cleanup probe | Gleiche geschlossene Namespace-/Interfaceprüfung; EADDRINUSE und Assertions zur Freigabe nach Schließen bleiben erhalten. Tatsächliche Kernelresultate sind extern. |
| #25 | `connector_suite/adapters/traefik/harness/i12_auth/backend.py` raw request target → self.path.lstrip('/') → request-body artifact write | Die gemeldete historische Pfadgrenze betrifft Writes außerhalb der Backendwurzel. Vollständige Raw-Target-/do_POST-Prüfungen liegen vor Body-/Datei-/Receipt-Operationen; Negativfixtures erhalten ursprüngliche und alternative Pfade. |
| #26 | `connector_suite/adapters/traefik/harness/i12_auth/backend.py` raw request target → same name → response-body artifact write | Gleiche Pfadgrenze und gemeinsamer Guard; getrennte Request-/Response-Sentinels bleiben Teil des unveränderten Vertrags. Tatsächliche Beobachtungen werden extern geführt. |
| #27 | `connector_suite/adapters/traefik/harness/i12_auth/auth_proxy.py:35` prefix/nonempty alphanumeric-hyphen validation → name `:37` → .sample.raw `:38` | Keine Separatoren, Punkte oder Prozentkodierung; kein späteres Dekodieren. Validierte Identität begrenzt den Pfad; fehlerhafte Suffixe bleiben Negativfixtures. |
| #28 | `connector_suite/adapters/traefik/harness/i12_auth/auth_proxy.py:35–37` validated unchanged name → .receipt.json `:55` | Gleiche Pfadbegrenzung; Prüfung folgt begrenztem Body-Lesen, daher keine Zusage vor Body-Zugriff. |

## Geänderte Dateien und Tests

- `connector_suite/adapters/traefik/harness/i12_auth/backend.py`: zwei Target-Grenzprüfungen.
- `tests/security_regression/test_traefik_auth_backend.py`: fünf Methoden prüfen 57 ungültige direkte Handler-Targets, ein echtes externes Sentinel-Szenario, 16 Raw-Parser-Targets, alle 16 gültigen Katalogfälle und vier echte Loopback-Requests. Assertions erhalten Request-/Response-Artefakte, Receipt-Hashes, Status/Header, p3-deny, p4-safe, die große 40.019-Byte-Antwort und das observer-abort-Längenverhalten.
- `connector_suite/modsecurity_connector_tests/test_trusted_lighttpd_runtime_supervisor.py`: begrenztes reflektiertes Token und echte Regression für fehlerhafte Header; bestehende Ablehnung gültiger Reflexion bleibt erhalten.
- `modsecurity_test_framework/private_network_test.py`, `connector_suite/modsecurity_connector_tests/test_nginx_port_cleanup_probe.py`, `connector_suite/adapters/lighttpd/tests/test_backend_close_harness_contract.py`: Isolationshelfer, echte Wildcard-Regressionen sowie geschlossene Prüfungen gleicher Namespace/fremdes Interface.
- `.github/workflows/ci-findings-regressions.yml` registriert im bestehenden Workflow fünf Backend-Methoden plus sieben explizite Selektoren: zwölf Methoden/104 expandierte Szenarien für diese Regressionen, davon acht neue Methoden. Jeder Skip schlägt fehl; Standardauswahl bleibt 100 Fälle/80 Ausführungen. Der CI-Launcher bildet UID/GID 0 einer äußeren User-Namespace auf Host-UID/GID des Checkout-Eigentümers ab. Verschachtelte private Netzwerk-Namespaces behalten diese Dateisystemidentität und können private Runner-Verzeichnisse lesen; Namespace- und Interfaceprüfungen bleiben vor Wildcard-Binds verpflichtend.
- Native Bindings aktualisieren eine Backend-Quelle. Archiv-Neugenerierung ergänzt acht neue Methoden dieser Aufgabe. Die zehn Host-Preflight-Definitionen und eine Sequenz-Methode aus #147 sind inzwischen durch den unabhängig gemergten #150 in der Integrationsbasis enthalten und werden bewahrt. Optionale Migrationszuordnung: 2.586 Fälle/1.140 Ausführungen, 528 feste/235 dynamische; 1.993 IDs erhalten.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

- `make check-documentation check-canonical-common-pins check-canonical-python-pins check-canonical-workflow-pins check-canonical-crs-contract-pins PYTHON=${PYTHON} FRAMEWORK_ROOT=${FRAMEWORK_ROOT} BUILD_ROOT=${RUN_ROOT}/build`

## Sicherheitsauswirkung

Backend-Traversal konnte Request- und Response-Artefakte außerhalb des Backend-Roots überschreiben. Gemeinsame frühe Target-Zulassung schließt beide Senken vor Body-Zugriffen, auch für alternative normalisierte/rohe Targets sowie Suffix-/Kodierungsvarianten. Headerreflexion gab zuvor obsolete Faltung, SOH und DEL aus; beobachtete Faltung belegt fortgesetzte Headerausgabe, keine beliebige neue Headerinjektion. Ungültige Werte liefern jetzt 400 ohne Reflexion. Echte Wildcard-Tests erhalten Kernelverhalten und begrenzen die Ausführung auf nachgewiesene isolierte Namespaces; ungeeignete Kontexte überspringen ausdrücklich als BLOCKED.

Für die übrigen Meldungen gilt die jeweils einzeln genannte Gegenevidenz; keine pauschalen Verwerfungen. Für TLS #17–#21 bleiben Python **3.14.4**, Pin **3.14.8**, OpenSSL **3.5.5** und Sicherheitsstufe **2** Versions-/Kontextangaben. Die Sourcewerte `minimum_version=MINIMUM_SUPPORTED` und `maximum_version=MAXIMUM_SUPPORTED` begründen keine universelle TLSv1_2-Mindesteigenschaft. Effektive Handshake-Ergebnisse und ihre Plattformbindung gehören in externe Laufartefakte. Die [offizielle Python-SSL-Dokumentation](https://docs.python.org/3.14/library/ssl.html#ssl.SSLContext) beschreibt Standardwerte und Plattformabhängigkeit. Keine spekulativen TLS-Änderungen.

## Dokumentation und Runtime-Evidenz

Dieses vollständige englisch/deutsche Change-Record-Paar dokumentiert Framework-Umfang. Evidenz sind begrenzte Unit-/Parser-/Loopback-/Kernel-/TLS-Gegenprüfungen unter dem externen Run-Root. Keine Connector-Host-/Profilqualifizierung oder Promotion-Evidenz erhoben. Parent-Pin unverändert; MRTS schreibgeschützt behandelt. Keine GitHub-Meldungsstatusänderungen, kein Merge, keine Änderungen an PR #150.

## Nicht ausgeführte Prüfungen

Tatsächliche CI-/CodeQL-/Sonarresultate und Plattform-/Namespace-Proben werden ausschließlich extern geführt. Die S5778-Testkorrektur erstellt das dekorierte Callable vor `assertRaises`, sodass allein der echte Guardaufruf die Exception-Assertion erfüllen kann. Namespace-root wird dem Dateisystemowner des Runners zugeordnet; Import-, Isolations- und Hostkontexte bleiben getrennt. Gehostete Scanner und Quality Gates bleiben erforderlich; dieser historische Record erteilt keine aktuelle Ausnahme von Secrets-vor-Lesen.

## Einschränkungen und Restrisiko
ein vorbestehender Migrationsfehler löst das zentrale Manifest unter Parent statt Framework auf. `prepare.py` wurde unverändert wiederhergestellt. Eine weitergehende Pfadkorrektur berührt das versiegelte Traefik-Profil und bleibt außerhalb dieses Fixes; keine Aktualisierung versiegelter Hashes oder Abschwächung von Guards.

Echte Wildcard-Literale bleiben für CodeQL sichtbar; Isolationsevidenz beweist keine automatische Meldungsschließung. TLS-Evidenz hängt vom tatsächlichen Interpreter/OpenSSL ab und validiert nicht den gepinnten Interpreter. CI muss bei fehlenden Namespaces ausdrückliche BLOCKED-Semantik erhalten. Die begrenzte Backend-Grammatik erlaubt sichere Namen zusätzlich zum aktuellen endlichen Katalog. Keine Rohbodys, Zugangsdaten, Secret-Treffer oder vollständigen Logs in diesem Nachweis.

## Finaler Diff- und Review-Status

Die EN/DE-Paarung, 26 deklarierten ID-Zeilen, generierten Artefakte und technischen Grenzen bleiben Gegenstand des Quellreviews. Tatsächliche Dokumentations-, Unit-, Kernel- und gehostete Prüfresultate werden extern an ihre Revision gebunden. Aus dieser Dokumentation folgen weder Alertstatusänderung, neue pauschale Einstufung noch Merge.
