# Change Record: 20261114-01-cross-connector-review-regressions

**Sprache:** [English](20261114-01-cross-connector-review-regressions.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | 20261114-01-cross-connector-review-regressions |
| UTC-Datum | 2026-11-14 |
| Framework-Basisrevision | `6e2c433a9c4e63df0634442b2bb63f151917dac5` |
| Issue oder Pull Request | [Framework PR 171](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/171) |

## Motivation und Problemstellung

Framework-Regressionen müssen korrigiertes Connector-Verhalten von reinen Source-Assertions unterscheiden und ehrliche Source-/Host-Evidenzgrenzen erhalten.

## Betroffene Komponenten und Sicherheitsgrenzen

Framework besitzt wiederverwendbare Tests/Checker/Runner; Parent besitzt Produktverhalten. MRTS bleibt unverändert. Die zehn logischen Profile sind Apache nativ; NGINX nativ; HAProxy HTX; HAProxy SPOE/SPOP mit nativem Response-Companion; Envoy ext_proc; Envoy ext_authz mit Response-Companion; Traefik native Middleware; Traefik forwardAuth mit Response-Companion; Lighttpd Stock-Sidecar; und Lighttpd gepatcht nativ.

## Akzeptanzkriterien

Response-Beobachtung darf kein doppeltes Body-Limit setzen; Append-Reject und EOS-Regelergebnisse bleiben getrennt; optionale Eventfehler dürfen native Durchsetzung oder Strict-Abbruch nicht abschwächen. Runner-Ablehnung erfolgt vor Ausführung, zugelassenes argv bleibt wörtlich, Pfadgrammatik wird geprüft und Fehler räumen Kindprozesse auf. Tests und Dokumentation müssen die Parent-/Framework-Eigentumsgrenze erhalten und ausstehende Evidenz ausdrücklich beschreiben.

## Untersuchte Alternativen

Reine Source-Muster-Prüfungen können weder kausales Append-/EOS-Verhalten noch ausführbare Runner-Grenzen belegen. Vorhandene kompilierte Produkt-Seams, native Engine-Fixtures und tatsächliche Helper-/Prozesstests wurden erweitert, statt Zulassung abzuschwächen oder ein festes System-Binary einzusetzen.

## Implementierungsentscheidung

Common verwendet für Response-Beobachtungen bei `UINT64_MAX` sättigende `uint64_t`-Zähler ohne zweite Response-Inspektions-/Auslieferungsgrenze bei `SIZE_MAX` oder 4 GiB. Native API-Chunklängen bleiben `size_t`; Request-Überlaufprüfungen und separate Speicher-, Storage-, Chunk-, Frame- und Timeout-Kontrollen bleiben bestehen. Verbraucher der Runtime-Body-Progress-ABI müssen mit passenden Headern neu gebaut werden. Go-Response-Summary-Bytefelder bleiben `int64` und sättigen bei `MaxInt64`; `uint64`-Chunk-Zähler sättigen bei `MaxUint64`. Beide erreichen nach Sättigung weiterhin den tatsächlichen Engine-/EOS-Pfad und erhalten Request- und Transportprüfungen.

Ein nativer Response-Body-Reject erfordert einen gültigen angenommenen Append vor EOS sowie tatsächliche Intervention-Metadaten: RESPONSE_BODY, disruptive 1, Status 403, rohe Redirect-URL NULL und keine Rule-ID. Exakter englischer Logtext und die SDK-Liste geloggter IDs sind keine kausale Autorität. Eine echte EOS-Regelintervention bleibt getrennt; fehlerhafte/API-/technische Fehler bleiben Fehler. Apache versiegelt/bricht einen nativen Reject nach Commit in jedem Modus ab und erhält nativen Status/Erstursache ohne zweite Response.

Die optionale Safe-Event-Ausnahme gilt ausschließlich für gesunde, abgeschlossene, bereits committete Phase 4 mit einer tatsächlichen kausal zugeordneten Regelintervention. Sie gilt niemals für nativen Body-Limit-Reject, API-/Verarbeitungs-/Native-Audit-Fehler oder einen früheren verpflichtenden Eventfehler. Reine Event-Sink-/Short-Write-/Serialisierungs-/Allokationsfehler warnen, ohne Response oder erforderliches natives Audit/Cleanup zu ändern. Strict-Abbruch bleibt auch bei fehlgeschlagener Eventausgabe wirksam. Lighttpd gepatcht nativ behandelt Reject in jedem Modus terminal; Common weist Body-Limit-LOG_ONLY-Host-Aktionen in Phase 4 ebenso wie in Phase 2 zurück. Traefik erhält physisches Wire-DENY 403 vor Commit und meldet danach einen typisierten Native-Reject-Fehler; Envoy erhält den typisierten Fehler, bevor generisches Deny/Continue dessen Ursache verlieren kann.

Die Runner-Zulassung liefert jetzt typisierte validierte Binary-/Modul-/Ausgabewerte, die an Ausführungssenken verwendet werden. Wörtliche argv-Verarbeitung erhält legitime zugelassene Binary-Namen; NGINX- und SecAuditLog-Pfade haben getrennte grammatikgerechte Darstellungen und weisen nicht unterstützte Syntax ausdrücklich zurück. Die PID-Verarbeitung akzeptiert positive Ganzzahlen vor Prozessdateizugriffen. Zusammenhängende Hilfsfunktionen reduzieren die Komplexität der Hauptfunktion und erhalten Source-/Manifest-Zulassung, Credentials-, Worker-, Audit- und Cleanup-Prüfungen. NGINX-Constness-, Callback-Adress-, redundante Cast-/Semikolon- und zusammenhängende Kontextfeldänderungen adressieren die gemeldeten lokalen Sonar-Regelursachen ohne Unterdrückungen oder Gate-Änderungen.

## Geänderte Dateien und Tests

Geänderte wiederverwendbare Fixtures und Auswahlen unter `connector_suite/modsecurity_connector_tests`: native Intervention-Normalisierung und Engine-Limit-C-Fixtures; Companion-Transport-/Runtime-Fixtures; Apache-Lifecycle-, Native-Limit- und Event-Sink-Tests; HAProxy-Native-/Host-/Physical-Event-/Engine-Limit-Tests; NGINX-Logging-/Error-Page-Tests; Runtime-Event-/Beobachtungs-, Companion-Zähler- und Rule-ID-Tests; Runner und dessen neue verhaltensbasierte Regressionsdatei. Der NGINX-Adoption-Checker und seine vollständige Mutationssuite erhalten Evidenzprüfungen nach der Kontextgruppierung. Runner-Tests prüfen echte Pfadzulassung, Symlink-/Eigentümer-/Manifest-Ablehnung vor Ausführung, wörtliches Prozess-argv, Ablehnung fehlerhafter PIDs, Konfigurationsgrammatikgrenzen, Szenario-Orchestrierung und Kindprozess-Cleanup. Abschließende Envoy-/Traefik-Response-Beobachtungs- und Lighttpd-/Traefik-/Envoy-Native-Reject-Regressionen prüfen tatsächliche Engine-/EOS-Pfade und physische Bridge-Fixtures, erhalten Request-Überlaufprüfungen und unterscheiden Ablehnung vor Commit von Fehlern nach Commit.

Das CI-Kompatibilitäts-Followup ändert `connector_suite/modsecurity_connector_tests/test_haproxy_binding_refactor.py`: Der C-Stub akzeptiert die fünf Interventionsargumente und verwirft jeden von null verschiedenen Response-Append-/EOS-Kontext im einmaligen Request-Evaluator. Positive Regel-ID-Fälle verwenden vollständige Engine-Metadaten; nackte Klammer-IDs und `id:42` bleiben negative Provenienz-Kontrollen neben fehlerhaften und nicht darstellbaren Metadaten. Produkt, Parent-Pin, CI und Gates bleiben unverändert.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

- `make check-common-helpers ON_DEMAND_TESTS=1 FRAMEWORK_ROOT=$F PYTHON=$PY BUILD_ROOT=$E/sonar-followup/common-helpers`
- `make check-nginx-common-adoption FRAMEWORK_ROOT=$F PYTHON=$PY`
- `make check-bilingual-docs check-doc-links FRAMEWORK_ROOT=$F PYTHON=$PY`

## Sicherheitsauswirkung

Die Änderungen erhalten die Durchsetzung und trennen native Limits, echte Regelentscheidungen und technische Fehler. Das Runner-Review belegte keine Command-/Path-Injection-Schwachstellen im bestehenden zugelassenen argv-Pfad; die Korrekturen machen die Autorität von Zulassung bis Senke ausdrücklich und beheben einen reproduzierten Fehler der Konfigurationspfad-Serialisierung. Source-/Binary-Zulassung, kanonische Pfade, Symlink-, Eigentümer-, Single-Link-, Manifest-, Worker-, Audit- und Cleanup-Kontrollen bleiben bestehen. Unterdrückungen, Gate-Abschwächungen, Abhängigkeitsinstallationen oder MRTS-Änderungen gehören nicht zu diesem Followup.

## Dokumentation und Runtime-Evidenz

Parent-EN/DE-Dokumentation zu Phasen, ABI und Profilen wird in `CR-20261114-cross-connector-review-followup` koordiniert. Dieses Framework-Paar dokumentiert wiederverwendbare Regressionsevidenz. Frische native Host-Ausführung mit neu gebauten Artefakten und die entfernte Sonar-Analyse des aktuellen Heads wurden zum Record-Commit nicht ausgeführt: Native-Artefakt-Zulassung benötigt den sauberen Produkt-Commit, CI-/Sonar-Auslieferungsanalyse benötigt Push. Spätere Receipts werden in [Parent PR 448](https://github.com/Easton97-Jens/ModSecurity-conector/pull/448) und [Framework PR 171](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/171) verfolgt. Frühere native Ergebnisse gehören zu ihren ursprünglichen Source-Identitäten. Kompilierte Seams und echte Engine-Fixtures belegen kein Runtime-Verhalten sämtlicher Hosts. Es wird weder native 32-Bit-Ausführung noch eine Hostmatrix aller Profile, vollständige Go-Validierung oder ein neues Sonar-Nullergebnis behauptet. Diese ausgelassenen Auslieferungsprüfungen bleiben erforderlich; dieser Record befreit nicht davon.

## Nicht ausgeführte Prüfungen

Frischer Native-Lauf sowie CI-/Sonar-Analyse nach Commit/Push bleiben erforderlich; Gründe und zugehörige PRs stehen im Abschnitt „Dokumentation und Runtime-Evidenz“.

## Einschränkungen und Restrisiko

Die oben dokumentierten Source-/Host-Evidenzgrenzen bleiben bestehen. Ausgewählte Regressionen ersetzen weder Hostmatrix noch native 32-Bit-Ausführung; abschließende Auslieferungsprüfungen sind weiterhin erforderlich.

## Finaler Diff- und Review-Status
Record-Paar für Koordinator-Review erstellt; kein Commit, Push oder Merge durch diesen Autor. Das native Parent-Scaffold war erfolgreich; Framework verwendet die dokumentierte Begleitvorlagen-Alternative, da kein Framework-Scaffold-Generator gefunden wurde. Finales Source-Review, abschließender Evidenzabgleich für den exakten Head und PR-Auslieferung verbleiben beim Koordinator.

### Zweite Review- und Verifikationswelle

Die zweite Welle adressiert Parent-Maintainability-Arbeiten in privaten Common-/Apache-/HAProxy-Helpern und der Callback-Adressschreibweise sowie Framework-Maintainability-Arbeiten durch zusammenhängende Fixture-Helper, flache Fallmatrizen und auf einen Aufruf begrenzte Exception-Prüfungen. Alle 97 C-Fixture-Assertions und bestehenden Go-Fatal-Assertions bleiben erhalten. Veraltete HAProxy-Fünfargument-/Request-/Bare-ID-Kontrollen und fünf Runtime-Extraktionslisten wurden an den Sechsargument-Vertrag und Const-Mock-Grenzen angepasst. Die Phase-2-/Phase-4-Host-Action-Prüfung bleibt byteidentisch zu `d0bc8b51c8a07582b4554574c2fb55aa30ca88e1`.

Ausführungszahlen, Laufzeiten und CI-/Cloudresultate bleiben mit ihrer exakten Quellbindung in externen Laufartefakten. Überlappende Auswahlen werden nicht addiert. Die finale Audit-Prüfung trennt Fehler und Erfolg: Nur eine gefangene `FixtureFailure` setzt den Fehlerstatus und wird erneut ausgelöst; erfolgreiche Validierung setzt den Erfolgsstatus. Beobachtete finale Anzahlen werden vor der Validierung gespeichert. Kein Scanner- oder Quality-Gate-Vertrag wird unterdrückt; die jeweilige Übergabe verlangt frische passende Nachweise.

`$PY -m unittest -v modsecurity_connector_tests.test_runtime_host_action_validation modsecurity_connector_tests.test_lighttpd_i10_adapter_errors modsecurity_connector_tests.test_traefik_i10_dispatcher modsecurity_connector_tests.test_envoy_bridge_failures modsecurity_connector_tests.test_runtime_event_sink_failures modsecurity_connector_tests.test_runtime_response_observation_policy modsecurity_connector_tests.test_native_result_event_protocol modsecurity_connector_tests.test_i09_native_decision`

### Abschließende Prüfung des nativen Audits

Das finale Review fand, dass der Runner das Audit nach Shutdown zwar parste, diesen Snapshot jedoch verwarf; dadurch konnte ein spätes Duplikat der früheren Ownership-Prüfung pro Request entgehen. Der neue Helper `verify_final_audit` liest das finale Audit einmal, validiert jedes Szenario erneut mit `validate_audit_result` und aktualisiert Receipt-Zähler/Rule-IDs anhand dieser finalen Records. Ein abgelehnter Fall dokumentiert seinen beobachteten Zähler und Fehlerstatus. Zulassung, Artefakt-/Source-Identität, Credentials, verwalteter Shutdown und Listener-Prüfungen bleiben erhalten.

Dies sind Tests des tatsächlichen Parsers/Validators mit kontrolliertem HTTP-/Storage-/Socket-I/O; jede Exception-Assertion enthält einen Aufruf. Das native Fixture-Modul und der Artefakt-Zulassungsvertrag bleiben unverändert. Frische Ausführung aller neun nativen Szenarien mit der neu committeten Framework-Identität und anschließende CI bleiben vor Auslieferung erforderlich; dieses Unitergebnis behauptet sie nicht.
