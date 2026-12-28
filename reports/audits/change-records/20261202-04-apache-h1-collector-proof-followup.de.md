# Änderungsbericht zur Apache-H1-Collector- und Proof-Bindung

**Sprache:** Deutsch | [English](20261202-04-apache-h1-collector-proof-followup.md)

## Identität

| Feld | Wert |
| --- | --- |
| Change ID | `20261202-04-apache-h1-collector-proof-followup` |
| UTC-Datum | 2026-12-02 |
| Framework-Lieferbasis | `8d5e7025f1ab0c07d91f58c61a69b5eca29a6654` |
| Erhaltener Folgestand | `2fb505234ef1ef9c0d45de9ea0cce9f361e7fbb0` |
| Issue oder Pull Request | [Framework-PR #223](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/223), Fortsetzung des gemergten [Framework-PR #209](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/209) |

## Motivation und Problemstellung

Die Apache-H1-Smoke-Zusammenfassung erwartete YAML-Dateinamen, obwohl zwei Phase-4-Fixtures andere Laufzeit-Fallkennungen veröffentlichen. Das zusätzliche FirstByte-Kind erbte den Ausgabekanal des Starters und konnte seine Diagnose verlieren, wenn dieser Kanal geschlossen wurde. Sein Fehler konnte außerdem einen früheren Stage-Fehler ersetzen.

Das generische Protokollgate verlangte für den Off-Sentinel einen Interventionsevent, obwohl dessen dedizierter Originalproof gerade das Fehlen dieses Events bezeugt. Eventgebundene Off-Deny-Evidenz benötigte außerdem ein Quellfeld, das das generische Client-Identitätsgate ablehnte. Die Gegenprüfung reproduzierte anschließend falsche Annahmen über alternative Fall-ID-Felder, eine abweichende kanonische Quelle sowie kanonische Entscheidungs- oder Katalogmetadaten, die einem ansonsten gültigen Originalproof widersprachen.

Damit wurde ein widersprüchlicher Framework-Aufruf sichtbar; eine MIME-Entscheidung des Connectors wurde dabei nicht gemessen.

## Betroffene Komponenten und Sicherheitsgrenzen

Die Framework-Änderung umfasst `connector_suite/adapters/apache/harness/run_apache_smoke.sh`, `connector_suite/modsecurity_connector_ci/runtime/lifecycle/run-no-crs-baseline.sh`, `connector_suite/modsecurity_connector_ci/runtime/lifecycle/apache_phase4_content_type_synchronized_upstream.py`, `ci/checks/catalog/no_crs_baseline.py`, ihre fokussierten Tests und generierte Inventar-/Archivbindungen. Die Grenze ist die Identität und Veröffentlichung von Evidenz: Fall, Lauf, Quelle, Request, Protokoll, Entscheidung, Originalartefakt-Authority und Digests müssen übereinstimmen, bevor ein PASS erhalten bleibt. Die Änderung bearbeitet weder Connector-Produktquellen noch Parent-Gitlink oder MRTS.

## Akzeptanzkriterien

- Die ausgewählten Laufzeit-IDs erreichen den strengen Summary-Vollständigkeitsguard; fehlende, doppelte und unerwartete Ergebnisse schlagen weiterhin fehl.
- FirstByte-Ausgaben bleiben über den vorhandenen Sanitizer erhalten; ein früherer Stage-Fehler bleibt bei einem späteren Kindfehler bestehen.
- Gültige Off-Sentinel- und Deny-Proofs bestehen ihre dedizierten HTTP/1-Prüfungen; falsche Quelle/Lauf, Identitätsaliase, Katalogwerte, Entscheidungsfelder und Transaktionen schlagen bei der finalen Validierung konsistent fehl.
- Jeder tatsächliche Framework-Fallschreiber erhält genau eine explizite validierte Ausgabe-Authority; verschobene Kopien sowie fehlende, falsche oder doppelte Argumente schlagen im Regressionstest fehl.
- Der MIME-Helfer akzeptiert die beiden registrierten Bodymarker, erhält den Standard bei ausgelassener Option, gibt die ausgewählten Bytes nach der Synchronisationsbarriere weiter und weist einen unbekannten Marker vor Veröffentlichung eines Listeners ab.

## Untersuchte Alternativen

Das Entfernen des Summary-Vollständigkeitsguards, ein erfundener Off-Sentinel-Event, eine ausgelassene Quellbindung oder gelockerte Payload-Redaktion würden den Evidenzvertrag schwächen. Eine globale Literalanzahl von vier auf drei zu ändern würde einen fragilen Test erhalten. Der gewählte Ansatz verwendet Laufzeitmetadaten, den vorhandenen Originalproof-Prüfer und erfasste Argumente der drei tatsächlichen Schreiber.

## Implementierungsentscheidung

Ausgewählte IDs werden mit `runtime_case_id(load_case(...))` aufgelöst. FirstByte-stdout/stderr werden in lauflokalen Dateien erfasst und für die Sanitization an die vorhandenen rohen Stage-Logs angehängt; der erste Stage-Status ungleich null bleibt erhalten. Nur die dedizierten Apache-Off-Verträge verwenden ihren Originalproof-Prüfer. Akzeptierte Eingaben über `case_id`, `case` und `name` werden vor der Quellprüfung aufgelöst; die finale Konsistenzvalidierung wiederholt die Lauf-/Quellbindung. Aktion, Modus, Commit und Transaktionsmetadaten von Off-Deny werden an den erneut geöffneten, hashgeprüften nativen Event gebunden, Phase/Regel an den Katalog. Das eventgebundene Quellfeld ist nur zulässig, wenn dieser dedizierte Proof validiert.

Der aktuelle Framework-Master wird als Abhängigkeit integriert. Generierte Quellbindungen werden über die nativen Inventar- und Archivwerkzeuge aktualisiert. Der stabile, vom Inventar ausgewählte Name des Vollständigkeitstests bleibt mit seinen erweiterten Assertions für fehlende/doppelte/unerwartete Ergebnisse erhalten.

Die MIME-CLI lässt über `--body-marker` ausschließlich `no-crs-response-body-marker` und `no-crs-phase4-exec-sentinel` zu; ohne Option bleibt `no-crs-response-body-marker` erhalten. Die ausgewählten UTF-8-Bytes werden zum späteren Chunk des synchronisierten Upstreams. Die bestehenden MIME-, Timeout-, Control-Root-, Pause/Release-, EOS- und Evidenzregeln bleiben wirksam.

## Geänderte Dateien und Tests

Die fokussierte Abdeckung umfasst `test_apache_smoke_case_output_root.py`, `test_native_first_byte_shell_environment.py`, `test_result_identity_contract.py` und `test_apache_off_proof.py`. Der Writer-Test führt `case-info`, `request-window` und `materialize` mit Argumenterfassung aus. Neun Mutationen entfernen, ändern oder duplizieren jeweils die Authority; eine Kopie an anderer Stelle erfüllt den Vertrag des Schreibers nicht. Off-Regressionen prüfen akzeptierte Identitätsaliase, abweichende kanonische Quelle/Lauf, geänderte Entscheidungen/Transaktionen, abweichende Katalogphase/-regel sowie legitime eventlose Sentinel- und eventgebundene Deny-Kontrollen.

`test_apache_phase4_content_type_synchronized_upstream.py` startet die tatsächliche Helfer-CLI und liest deren originale chunked HTTP/1-Wire-Ausgabe für ausgelassenen Marker, Standardmarker und Sentinel. Der Test prüft den Custom-MIME-Header, den 17-Byte-Präfix in der Pause vor EOS, das Fehlen des Markers vor Freigabe, die exakten abschließenden Chunkbytes, vollständige Serverevidenz ohne gespeicherten Payload und den geschlossenen Listener.

Die Apache-Beispielprüfung folgt jetzt der aktuellen EN/DE-Konfigurationstabelle und den Links zur generierten Referenz. Sie prüft progressive Bucket-Weitergabe und Safe-Log-only-Verhalten in den kompakten Beispielen; die strengeren Aussagen zur Weitergabe ohne Warten auf EOS und zur Aufbewahrung ausschließlich des terminalen EOS-Fragments bleiben in den generierten Referenzen geprüft. Whitespace-Normalisierung entkoppelt die Semantik von Markdown-Zeilenumbrüchen.

`test_apache_phase4_config_defaults.py` kompiliert `apache_phase4_config_probe.c` gegen den ausgewählten externen Parent-Resolver und Common-Konfigurations-/Statusquellen. Die fünf Primitivverträge sind: ungesetzter ungemergter Modus wird Off, explizite Modi, Safe-/Strict-Vererbung durch ein ungesetztes Kind, explizites Child-Off und gemergtes Default-Off. Byte-Snapshots müssen die Eingaben erhalten. Eine falsche Default-Header-Mutation muss bei unverändertem Kompilierpfad an der Default-Prüfung scheitern. Dies sind Konfigurationsverträge und keine Hostabnahme.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

- `test_apache_phase4_config_defaults.py`

Beim kanonischen Statuslesen ist die Apache-Off-Lauf-/Quellbindung für behauptetes PASS, Live-Ausführung oder einen erhaltenen Off-Beleg erforderlich. Nicht ausgeführte Katalogplatzhalter ohne Beleg behaupten diese Evidenz nicht und benötigen daher keine Lauf-/Quellfelder. Regressionen verwerfen weiterhin fehlende oder fremde Bindungen für alle drei Evidenzbehauptungen, erhalten inaktive Zeilen und prüfen Finalisierung sowie erneutes Lesen einer abgeschlossenen Clientbeobachtung.

## Sicherheitsauswirkung

Die korrigierten Pfade verhindern, dass widersprüchliche Evidenz zu kanonischem PASS hochgestuft wird. Originalproof-Wiederholungen prüfen den Quellalias-Bypass und die alternativen Metadatenmutationen mit legitimen Kontrollen. Artefakt-Authority, Digestprüfung, Requestfenster, Payload-Redaktion und der negative Eventzeuge des Sentinels bleiben wirksam. Die Befunde betreffen die Framework-Evidenzintegrität; sie belegen keine ausnutzbare HTTP-Produktschwachstelle.

## Dokumentation und Runtime-Evidenz

Dieses Sprachpaar beschreibt Framework-Änderungen. Native Ergebnisse, CI-/Cloudprüfungen und unabhängige Audits gehören mit exakten Parent-/Framework-Revisionen und Originalbundles in externe Laufartefakte. Sie qualifizieren keine andere Revision. Die Quelle hält die HTTP-/Stream-, Disclosure-, Identitäts-, Request-Window-, ACL- und Cleanup-Anforderungen getrennt; dieses Dokument ergänzt keinen Hostbefund und behauptet keine aktuelle Abnahme.

Die wiederholte lowercase Revisionsform bleibt als `SOURCE_REVISION_HEX_PATTERN` zentral definiert; Stringkonvertierung, `re.fullmatch` und Fehlerpfade bleiben erhalten. Die diagnostische Action-, Frozen-Implementierungs- und Workflow-/Lock-Generatorbindung muss als zusammengehörige Quellrolle geprüft werden. Der Generator darf nur aus der ausdrücklich vorherigen Rolle migrieren; fremde und ältere Rollen bleiben abgewiesen. Inventar und Archiv werden durch ihre gepflegten Generatoren erzeugt. Normative Cloud-/Quality-Gate-Anforderungen bleiben Bedingungen der jeweiligen Übergabe.

## Nicht ausgeführte Prüfungen

Historische Host-, CI-, Cloud- und Diagnoseartefakte werden außerhalb des
Repositories geführt. Jeder spätere PR-Head benötigt seine anwendbare CI-,
Cloud- und native Evidenz unabhängig; dieser Bericht sagt deren Ergebnisse
nicht voraus und behauptet keinen Framework-Sanitizer-Build.

## Einschränkungen und Restrisiko

**Jüngster Quellenabgleich:** Product-Kandidat `1985ee990150e25d638ac3bb05c1249c47d3f0d8` integriert Master `70bec7f0ec53da41ae81e6096a376e7fe4208359`. Dessen neue Common-API für reine Run-Provenienz liegt außerhalb der Apache-APXS-Quellliste; die vier Apache-Aufgabenquellen bleiben erhalten. Framework-Master `1b8a0905ea503240e471d5acece7e90890d4cfdf` bleibt mit seinen gemeinsamen Status-/Collector-Ergänzungen integriert; Inventar und Archiv wurden regeneriert. Der ausgewählte Apache-H1-Vertrag enthält weiterhin 21 Pflichtfälle; fehlende ausgewählte Fälle bleiben Fehler, ohne `NOT_EXECUTED` zu unterdrücken. Private Action-Fixture, Workflow und Orakel binden nun den exakten Product-Kandidaten und lehnen die abgelöste Revision `b75bce10cd96229a02223517d8d92e6f48f7680e` sowie ältere Revisionen ab. Lokale Secrets-Scans wurden wieder aufgenommen. Neue CI-, Cloud- und Hostabnahmen für die aktuellen Heads bleiben erforderlich.

Ein historisches PASS oder lokaler Test qualifiziert keine andere Revision. Strict-Reset-Evidenz erhält tatsächlich empfangene Bytes und Peer-/Folgeanfrage-Beobachtungen derselben Verbindung; daraus folgt keine allgemeine Behauptung zu verhinderter Offenlegung oder Precommit-Deny. Kontrollierte Enginefehlerproben verwenden getrennt instrumentierte Module. Erhaltene sanitizierte Projektionen und Clientartefakte bewahren ihre dokumentierte Evidenzgrenze.

## Finaler Diff- und Review-Status

Dieser EN/DE-Bericht begleitet Framework-PR #223 durch Quell-, generierte Metadaten- und Product-Bindungsänderungen. Externe Laufartefakte bleiben an ihre ursprünglichen Revisionen gebunden;
spätere exakte Heads benötigen eigene Nachweise. Lokale Quellprüfungen und unabhängiger Action-Implementierungsreview gehen jedem unveränderlichen Pin voraus. Weder Merge noch Parent-Gitlinkupdate sind impliziert. Dokumentations-, Leerraumprüfungen und Originalbelege bleiben in externer Task-Evidenz erhalten; der Bericht übernimmt keine Secrets, rohen Payloads oder ungeprüften Logs. Die nachfolgenden Synchronisierungseinträge erhalten die Revisionshistorie und ihre Voraussetzungen zur Vorbereitungszeit.

**Historische Master-Integration:**

Framework-Master `3d7ac0666e924a1cb36118b3efa6a1e93e48c3be` ohne Umschreiben der PR-Historie zusammenführen. Die vorgelagerten Inventar-Szenarioattestierungen und Parser-Fuzzer erhalten, danach aktive Quellbindungen und Archiv regenerieren. Der gemeinsame native Aufzeichnungsvertrag umfasst 89 Quellen: Apache-Konfigurationsprobe und alle drei neuen vorgelagerten Parser-Fuzzer bleiben enthalten. Die Product-Fixture auf `361cdfca9b96a093cd7dbe2474de2b18ba26b199` pinnen; diese integriert den aktuellen Parent-Master und erhält den Apache-Resolver. Den Guard der privaten Diagnose-Action aktualisieren und die abgelöste Product-Fixture ausdrücklich ablehnen. Frische CI-, Cloud-0-neue-Issues-/Quality-Gate- und exakte Hostabnahme bleiben für die resultierenden Heads erforderlich.

**Synchronisierung der Product-Metadaten:** Parent-Master wurde durch den reinen Metadaten-/Submodulupdate `e6006ddb5e086ef9d2e89e923cf5f04c795db94e` und den Dokumentations-/Policy-Update `4a3b358723a26f18ee67f11ecc1800019f7fc68d` fortgeführt. Ihre Integration in den Product-PR ergibt `d4d06a833d710fc15ebf01095945474f8bd49864`; die Apache- und Common-Quellbäume bleiben bytegleich zu `361cdfca9b96a093cd7dbe2474de2b18ba26b199`. Exakte Product-Fixture, privaten Diagnose-Guard, Workflow-Orakel und generierte unveränderliche Action-Rolle an diesen Nachfolger binden und die abgelöste Product-Fixture ablehnen. Diese Metadatensynchronisierung überträgt frühere Runtime-Claims nicht auf eine neue Revision; frische CI-, Cloud- und Hostqualifikation des aktuellen Heads bleiben erforderlich.

**Synchronisierung der Product-Quellen:** Parent-Master ergänzte anschließend eine Formatierungsassertion im Common-Kapazitätstest und SPDX-/Upstream-Kommentarköpfe in Apache und Common samt zusätzlicher Lint-Prüfung. Der Product-Kandidat `9fb3b786949cb0be92cdec9b49c2dfba3ae34d01` integriert Master `d53dff08949dcf5e73bbd01fad951eea8438b589`. Seine Quellhashes unterscheiden sich vom früheren Paar; dessen Runtime-, CI- und Cloud-Abnahme wird nicht übertragen.

**Synchronisierung der Product-Berichte:** Product-Nachfolger `6150f1825d34bb9c9d108df29e87aaa5c276d144` integriert Master `7c498c19b16e280bb7973491a25339b2e3f56f49`, der Berichtsaufbewahrung, Ignore-Regeln für generierte Ausgaben und eine Lint-Voraussetzung aktualisiert. Exakte Fixture, Diagnose-Guard und Workflow-Orakel an diesen Nachfolger binden; der Offline-Test lehnt die abgelöste Revision `9fb3b786949cb0be92cdec9b49c2dfba3ae34d01` ausdrücklich ab. Alle Argument-, Warnungs-, Zeitgrenzen- und Quellidentitätskontrollen erhalten. Externe Runtime-, CI- oder Cloud-Artefakte dürfen nicht auf diesen Nachfolger
umetikettiert werden. Für die resultierenden exakten Heads bleibt eine frische Qualifikation erforderlich.

**Weiterer Master-Abgleich:** Framework-Master `5e2dfc171db9b382b40ca764aff9ff19c7bcd256` ist integriert, dessen HAProxy-Runtime-Quellleser erhalten; die zwei konfliktbehafteten Inventar-/Archivausgaben wurden aus den kombinierten Quellen regeneriert. Der Ausführungsgraph bleibt unverändert. Product-Kandidat `050b50b7a5bf163738ce8ba652b3a4d0a6f0c08a` integriert Parent-Master `5e2199dc84c2848bf05251307acdb6b2c4b9a441` und eine Dokumentationsfortsetzung, die revisionsgebundene Abnahmen präzisiert. Exakte Fixture, Diagnose-Guard und Workflow-Orakel an ihn binden und die abgelöste Revision `8b668a00b5567fec1b86222e5283a3ea7da3227d` ablehnen. Bestehende Diagnosekontrollen und den getrennten Review-/Pin-Ablauf der unveränderlichen Action erhalten. Frühere native, CI- und Cloud-Abnahmen bleiben revisionsgebunden; die resultierenden exakten Heads benötigen eine frische Qualifikation.
