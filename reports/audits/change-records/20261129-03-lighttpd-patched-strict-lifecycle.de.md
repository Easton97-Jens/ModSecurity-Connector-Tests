# Lighttpd-patched-Strict-Lifecycle

**Sprache:** [English](20261129-03-lighttpd-patched-strict-lifecycle.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | 20261129-03-lighttpd-patched-strict-lifecycle |
| UTC-Datum | 2026-11-29 |
| Framework-Basisrevision | `ed2de63098effb27933506a043cc7c55b7620568` |
| Issue oder Pull Request | Review vor Veröffentlichung auf `codex/lighttpd-h1-framing-strict-20261129` |

## Motivation und Problemstellung

Der Lifecycle-Runner für patched Lighttpd prüfte Safe-P4, aber keinen kanonischen Strict-Postcommit-Fall. Im Collector fehlte die bestehende Strict-Fall-ID in der Prüfung, die spätere technische Fehler ablehnt.

## Betroffene Komponenten und Sicherheitsgrenzen

Framework-patched-Lifecycle-Runner, Probe, Ergebniswriter, Profilresolver und Collector. Parent-H1-Abbruchimplementierung ist externe Abhängigkeit. Trusted-Namespace-Zulassung, Quell-/Lauf-/Transaktionsbindung und rohe Hostereignisvalidierung bleiben erhalten. Parent-Gitlink unverändert; MRTS read-only.

## Akzeptanzkriterien

Bestehenden Strict-Katalogfall ohne verifizierte Capability-Promotion auswählen; Clientpräfix vor Upstreamende, unvollständige deklarierte Entity mit EOF, korrelierten Hostabbruch und gesunde Folgeanfrage beobachten. Fehlende/falsche Evidenz und spätere technische Fehler ablehnen. Safe-Fall erhalten.

## Untersuchte Alternativen

Eine begrenzte Connector-Diagnose allein integriert keine kanonische Framework-Auswahl. Capabilities ohne kanonischen Hostlauf als verified zu markieren würde Evidenz übertreiben. Namespace-Zulassung zu umgehen wurde verworfen.

## Implementierungsentscheidung

Nach dem Safe-Host einen separat konfigurierten Strict-Host im zugelassenen Namespace ausführen, mit begrenzter synchronisierter Upstream-/Clientprobe und fail-closed Writer. late_intervention_abort als implemented_not_asserted auswählbar machen. Explizite Strict-Ergebniszeile durch generischen Collector importieren und Vorrang technischer Fehler auch auf die Strict-Fall-ID anwenden.

## Geänderte Dateien und Tests

`run_patched_full_lifecycle.sh`, `write_patched_lifecycle_results.py`, neue `patched_strict_probe.py` und `test_patched_strict_probe.py`; Lifecycle-`resolve-full-lifecycle-profile.py` und `test_full_lifecycle_profiles.py`; `collect-no-crs-source.py` und `test_collect_no_crs_source.py`. `connector_suite/adapters/lighttpd/tests/test_patched_host_contract.py`: Framework-Pfadzuordnung und Strict-Quellvertragserwartung korrigiert.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

- `make check-change-records check-bilingual-docs check-doc-links PYTHON="${PYTHON}" PYTHON_ENV_AUTO=0`

Die Common-Adoption-Prüfung verlangt den abgestimmten H1-Abortexport und eine
protokollierte Hostaktion; `late_intervention_abort` und `abort_connection`
bleiben exakt `implemented_not_asserted`. Negative Tests verwerfen fehlende
Module/Core-APIs und eine Capability-Promotion.

## Sicherheitsauswirkung

Collector-Negativkontrollen decken die späteren Fehlerklassen ab: engine_error, host_error, timeout, short_write, upstream_reset und status:error. Legitimer Abbruch allein bleibt zulässig; spätere Fehler erhalten keinen PASS. Namespace- und Ereignisbindungsgates bleiben erforderlich. Unter der Nutzer-Aussetzung wird kein neuer Sonar-Pass behauptet.

## Dokumentation und Runtime-Evidenz

Dieses EN/DE-Paar und `connector_suite/adapters/lighttpd/harness/README.md` mit `README.de.md` dokumentieren die Framework-Integration. Strict-Transport, unabhängige Folgeanfrage, ursprüngliche rohe technische Ereignisse, EOS und Cleanup bleiben getrennte Nachweise. Ein HTTP-Status allein kann widersprüchliche Transaktionsereignisse nicht ersetzen. Aufgezeichnete Hostergebnisse und frühere Diagnoseurteile werden ausschließlich extern geführt; diese Dokumentation behauptet keine kanonische Qualifikation.

## Nicht ausgeführte Prüfungen
Kanonische Full-Lifecycle-Hostausführung bleibt in dieser Namespace-Umgebung aus. Vollständige CI/Current-Head-Quality-Gate liefen nicht.

## Einschränkungen und Restrisiko

Nur H1-Auswahl; H2/H3 bleiben nicht verfügbar. implemented_not_asserted ist nicht verified. Drei Collectortests benötigen sauberen Trusted-Tree/reguläre common.sh und wurden im geänderten Checkout übersprungen. Parent-Abbruchverhalten benötigt weiterhin kanonische Hostevidenz für exakt diese Quellen.

## Finaler Diff- und Review-Status
Reviewstand vor Veröffentlichung: Der Kandidat ist lokal committet und auf den vertrauenswürdigen Framework-Master `ed2de63098effb27933506a043cc7c55b7620568` übertragen; die Integrationsfolgekorrektur ist lokal validiert. Der Koordinator prüfte Quell-, Pin- und Validierungsänderungen. Veröffentlichung, aktuelle PR-Prüfungen und Merge sind durch diesen Record nicht belegt. Parent-Gitlink und MRTS sind unverändert. Keine rohen Payloads, Zugangsdaten oder sensiblen Logs sind aufgenommen.

**Aktueller Delivery-Kandidat.**

Der Nutzer hat die Lieferung der Kandidatenkorrekturen bei weiterhin offener kanonischer Abnahme ausgewählt. Die erste Delivery-Validierung verwendete Framework-Basis `e69e60b36fd754f64388b8c631f6492853a19dbe`; der unten dokumentierte Stand nach Bootstrap ersetzt diese Basis. Der Framework-Capability-Validator verlangt für die 14 implementierten H1/P4-Kandidatenfähigkeiten exakt `implemented_not_asserted`; der Regressionstest verwirft `verified` und `not_implemented`. Inventar-Quellbindungen und das Spezialistenarchiv wurden mit dem nativen Generator aktualisiert; aktive Fallauswahl und Offline-Ausnahmen bleiben identisch. Log `framework-patched.log`. Die kanonische Stock-Attestierung, der kanonische patched Hostlauf und ein echter Engine-API-Fehlerbeleg bleiben offen.

Nach dem getrennten vertrauenswürdigen Bootstrap-PR wurde der unveröffentlichte Kandidat auf Framework-Master `ed2de63098effb27933506a043cc7c55b7620568` übertragen. Der Hosted-Analyse-Eingang ist unveränderlich Parent `ad4b6b62073a647a1d9497525224836b8f06affa`; der Token-tragende Workflow verwendet ausschließlich die bereits gemergte private Action aus `ed2de63098effb27933506a043cc7c55b7620568`. Quellvertrag, nativer Pin-Synchronisierer und generiertes Lock bleiben exakt gebunden. Die Common-Adoption-Prüfung verlangt den abgestimmten H1-Abortexport und eine protokollierte Hostaktion; `late_intervention_abort` und `abort_connection` bleiben exakt `implemented_not_asserted`. Negative Tests verwerfen fehlende Module/Core-APIs und eine Capability-Promotion. Workflow-/Sicherheitsverträge und Offline-Diagnostik benötigen externe Laufartefakte.

Der zusätzliche Common-Adoption-Regressionsfall besteht einschließlich negativer API- und Promotion-Mutationen.

PR #205: Die beiden Hosted-CI-Lintfehler am ersten Head hatten dieselbe Ursache: Der Negativtest zur kanonischen Action-Provenienz ersetzte eine veraltete SHA und änderte die Quelle dadurch nicht. Die Mutation verwendet nun die exakt geprüfte `COMMIT`-Konstante und verlangt vorab deren Vorkommen im Quelltext. Die Ablehnung beschädigter Provenienz bleibt erhalten; kein Workflow-Gate wird abgeschwächt.

Die anschließende Hosted-Archivprüfung erkannte den geänderten Quelldigest dieses Negativtests. Das Spezialistenarchiv wurde über den nativen Generator aktualisiert; exakt ein Quelldigest änderte sich, aktive Fallauswahl und Testdefinitionen blieben unverändert.

`write_optional_late_event`, `is_optional_late_event` und `record_event_failure` werden nun vor `write_event` als exakte Produktdefinitionen extrahiert. Der fokussierte C17/-Werror-Vertrag erhält Produktcode, Warnungen und Host-Stubs. Dies repariert die Abhängigkeitsclosure der für Lighttpd nötigen Produktfixture-Umstellung.

Nach Veröffentlichung des Helper-Closure-Fixes fehlten die PR-Workflows, weil der inzwischen gemergte Framework-PR #197 einen Konflikt in den beiden generierten Testmetadatendateien erzeugt hatte. Master `4a8f645ccfcabf57b0e51492d798ee67f3c947a4` wurde ohne Umschreiben veröffentlichter Historie integriert. Seine aktiven Ausführungen und Offline-Ausnahmen bleiben vollständig erhalten; Task-Quelldigests und Spezialistenarchiv wurden aus diesem kombinierten Stand nativ regeneriert. Die voneinander unabhängigen Collector-Änderungen beider Aufgaben bleiben erhalten. Ein früherer grüner CI-Stand wird nicht als Prüfung des neuen Merge-Heads gewertet.

die verlangte Null-Bedingung war damit nicht erfüllt. Die Harness-Korrektur extrahiert die unveränderten Präfix-, Bestätigungs- und EOF-Leseschritte aus der Strict-Probe und die Identitätsprüfung aus dem Writer. Zeitgrenzen, Bytegrenzen, technische Fehlerablehnung und rohe EOS-Metadaten bleiben erhalten. Der Pausendateiname ist zentral definiert, und eine ungenutzte Bindung entfällt. Das gemeinsame Transaktions-ID-Muster verwendet `\d` mit `re.ASCII`; Regressionen verwerfen arabisch-indische und vollbreite Dezimalziffern in Probe sowie Ziel- und Folge-ID des Writers. Ein neuer Hosted-Analysebeleg mit null Issues ist für diese Folgekorrektur noch ausstehend. Kanonische Stock- und patched-Abnahme bleiben offen.

Nach den Cloud-Korrekturen wurde auch Framework-Master `5dd49e2443fb9bac4bac8e4654eec3eaa325107d` aus PR #203 ohne Umschreiben der veröffentlichten Taskhistorie integriert. Erneut betrafen die Konflikte nur generierte Testmetadaten; die aktiven Ausführungen und Offline-Ausnahmen des neuen Masters wurden erhalten und die Task-Quelldigests nativ neu erzeugt. Der Collector behält sowohl die neuen NGINX-Invocation-Receipt-Prüfungen als auch die Lighttpd-Strict-Fehlerpräzedenz. CI und Cloud-Abnahme müssen den daraus entstehenden neuen PR-Head prüfen.

Als kleinste Folgekorrektur wurde ausschließlich die bestehende Prüfung erwarteter Fixture-Felder samt exaktem Typvergleich und identischer Fehlermeldung in einen Helper ausgelagert. Ziel-/Folge-Fehlerpräzedenz, Identitätsbindung, Ereignisauswahl und rohe EOS-Projektion bleiben erhalten. Der neue Null-Nachweis durch Hosted-Analyse steht aus; die kanonische Lighttpd-Abnahme bleibt offen.

Die normale Merge-Integration erhält den B1-Nativeintrag mit exakter `RUNTIME_SOURCE`-Bindung, 80 Default-Ausführungsdefinitionen und 1.150 Offline-Ausnahmen einschließlich fünf AWK-Staging-Einträgen und erweiterten Python-Staging-Fixtures. Lighttpd- und HAProxy-Extraktionsclosures bleiben erhalten. Die B1-Fixture verlangt die unabhängige `independent_overlap`-Eigenschaft und die getrennte Parent-B1-Runtimeimplementierung. Quell-, Test- und Gate-Verträge bleiben unverändert; tatsächliche Kompilierungs-, Runtime- und Hosted-Resultate werden extern geführt.

Die beiden danach gemergten Framework-Änderungen #199 und #206 wurden gemeinsam aus Master `2eb250a3ec35d80df5380ff9aea09701864ff535` in einer normalen Integration übernommen; ihre Envoy-/H2-Quellen bleiben unverändert. Konflikte beschränkten sich auf generierte Testmetadaten, die aus der gesamten aktuellen Fallauswahl nativ regeneriert wurden. Der gebündelte neue PR-Head benötigt erneut eigene CI- und Cloud-Belege; die kanonische Lighttpd-Hostabnahme bleibt offen.
