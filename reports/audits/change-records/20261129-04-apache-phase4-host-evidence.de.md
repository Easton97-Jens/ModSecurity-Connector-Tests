# Change Record für die Apache-Response-Phasen

**Sprache:** [English](20261129-04-apache-phase4-host-evidence.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | `20261129-04-apache-phase4-host-evidence` |
| UTC-Datum | 2026-11-29 |
| Framework-Ausgangsrevision der Lieferung | `2eb250a3ec35d80df5380ff9aea09701864ff535` |
| Ausgangsrevision der isolierten Diagnose | `aaf9eee82a78381c1b17ac7fd54705d059934e86` |

## Motivation und Problemstellung

Apache gibt Bodydaten vor der P4-Entscheidung am EOS weiter. Die Custom-MIME-Fixture erwartete HTTP 403 vor dem bereits sichtbaren Präfix. Der Apache-H2-Reader wies außerdem gültige libcurl-Abschlüsse ohne eigene Verbindungs-ID ab und leitete die Reset-Richtung aus dem Diagnosetext ab.

Der H2-Zeitordnungsoracle muss gleiche First-DATA- und Abschlusszeitstempel
zulassen, wenn beide dasselbe empfangene DATA-Frame mit END_STREAM bezeichnen.
Target-Cleanup, Freigabe des Nachbarstreams und Folgeanfrage behalten ihre
strikten Ordnungsanforderungen.

Der H1-Rohbelegvertrag muss bereits projizierte Eingaben und ersetzte Auditpfade
abweisen. Er bindet Ziel-Requestzeile und Regel an denselben Auditblock,
verlangt die unabhängig festgelegte Folgeentity `ready\n` sowie eine begrenzte,
durch den Sanitizer unveränderte Transaktions-ID. Der finale Verifier akzeptiert
nur vom Collector erzeugte redigierte Projektionen; Rohartefakt-, Quell- und
Identitätsprüfungen bleiben erforderlich.

Die Ausgabeautorität des First-Byte-Kindprozesses schloss benachbarte Runtime- und Ergebnispfade aus; die Off-Fixtures verwendeten Elternpfade im Katalog; und die Hauptstufe übergab keine Kontrollautorität für den synchronisierten Upstream. Die strenge Pfadprüfung machte diese Framework-Integrationsfehler sichtbar.

## Betroffene Komponenten und Sicherheitsgrenzen

Betroffen sind der Apache-Smoke-Harness, die Custom-MIME-Fixture, der Apache-TLS-H2-Adapter und sein Opt-in-Registereintrag. Die Tests verwenden benigne Bodymarker auf Loopback. Produktquellen und Standardauswahl behalten ihre bestehenden Verträge.

## Akzeptanzkriterien

Die MIME-Fixture verlangt ein gemessenes Präfix vor EOS, die vollständige HTTP-200-Entity und eine korrelierte P4-Entscheidung zu Regel 2190404 mit `log_only` nach Commit. H2 verlangt verifiziertes TLS mit ALPN `h2`, beobachtete Streamenden, Clientbytes und SHA-256 sowie erfolgreiche Nachbar- und Folgestreams auf derselben Verbindung. Der `off`-Fall verlangt einen P4-Bodytreffer. Strict verlangt ein empfangenes `RST_STREAM` am Ziel.

## Untersuchte Alternativen

Der progressive Apache-Commit-Vertrag bestimmt die Erwartungen der Fixture. Das Framework stellt bereits einen TLS-Frame-Reader für die unabhängige Streammessung bereit.

## Implementierungsentscheidung

Eine Inline-Apache-Direktive leert die Engine-MIME-Liste vor dem separaten Laden der Regeldatei mit dem Custom-MIME-Typ. Bei der gepinnten libmodsecurity 3.0.17 verwirft der Merge die ausgewählten Typen, wenn Clear und Auswahl im selben Load stehen. Die synchronisierte Upstream-Barriere bleibt erhalten. Regel, Aktion, Commit und EOS der Entscheidung werden gemeinsam geprüft. Die übrigen H2-Fälle nutzen den gemeinsamen libcurl-Lebenszyklusvalidator. Response-Phasen und Upstream-Reset verwenden einen verifizierten TLS-Socket mit direkter Framebeobachtung.

## Geänderte Dateien und Tests

- Apache-H1-Smoke-Harness und Custom-MIME-Fixture mit gezielten Negativkontrollen für das Orakel.
- Apache-H2-Adapter und Frame-Reader mit Tests für abgelöste Transferabschlüsse und Framebelege.
- Apache-H2-Opt-in-Register und Registertest für `apache_h2_phase4_off`.
- Apache-spezifische kanonische Off-Katalogzeilen, synchronisierter H1-Beleg, redigierte Collector-Projektionen und negative Validierungstests.
- Umgebung der kanonischen H1-Kindprozesse, Apache-Fixtures innerhalb des Katalogs und eng begrenzte Apache-Fallerkennung mit Regressionstests für die Grenzen.
- Native Response-Limit-Fixtures und ein unabhängiger Verifier für Engine-, Debug- und Clientbelege mit Manipulationskontrollen.
- Gemeinsame Request-Window-Publikation für synchronisierte Apache-Anfragen und ein nativer Apache-Strict-Alias zum kanonischen Collectorfall mit Negativtests für die vollständige Entscheidung.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

## Sicherheitsauswirkung

Die Clientbelege halten Status, Frame-Metadaten, Längen und Digests fest. Die synthetischen Antwortbytes liegen in der Fixture. Der Reader prüft Regel, Anfrage, Stream, Cleanup und Artefaktherkunft vor dem PASS.

## Dokumentation und Runtime-Evidenz

Dieses Sprachpaar beschreibt Framework-Verträge. Tatsächliche Artefaktzulassung, Buildidentitäten, native Hostausführung, Protokollresultate und Cleanup werden in externen Laufartefakten mit exakter Quellbindung geführt.

## Nicht ausgeführte Prüfungen
Gehostete CI und SonarQube Cloud liefen noch nicht auf dem kombinierten Integrationsstand. Gehostetes Scaffold-Lint fand zudem einen veralteten generierten Framework-Vertragskatalog. Die lokale Integration enthält nun den regenerierten Katalog, korrigierte API-Zählerassertions und gezielte Quellkorrekturen. Der kombinierte Commit wurde noch nicht gepusht; Cloud- und CI-Ergebnisse für den aktuellen Head stehen aus. Lokale Sonar-Prüfungen bleiben auf ausdrückliche Benutzeranweisung ausgesetzt.

## Einschränkungen und Restrisiko

Hostnachweise gelten für die erfasste Laufzeit, ihre aktiven Regeln und die verwendete Revisionskombination. Unit- und Vorabprüfungen belegen ihre eigene Ebene.

## Finaler Diff- und Review-Status

Die Änderungen liegen lokal im Lieferbranch des Auftrags auf Basis von Framework-master `2eb250a3ec35d80df5380ff9aea09701864ff535`. Die erfassten nativen Hostdiagnosen verwendeten den getrennten isolierten Kandidaten auf Basis von `aaf9eee82a78381c1b17ac7fd54705d059934e86`; ihre Ergebnisse gelten für diese dokumentierte Quellkombination. Die abschließende Hostvalidierung auf einem sauberen Liefercommit steht noch aus.

Die Apache-H1-Auswahl bildet aktuelle Safe/Minimal- und Strict-Katalogaliase auf bestehende native Fixtures ab. Sie ergänzt zwei getrennte Opt-in-Off-Fälle: einen nicht disruptiven Body-Sentinel (1100399) ohne die kanonische Deny-Regel und einen späten nativen Deny (1100301). Beide messen ein Präfix vor EOS und prüfen eine erlaubte Folgeanfrage am selben laufenden Host. Der Deny verlangt einen abgebrochenen Clienttransfer mit einem exakten Präfix der erwarteten Entity, mindestens dem vor EOS beobachteten Präfix; der Sentinel verlangt den vollständigen Body. Die Annahme durch den kanonischen Collector bleibt ein Prüfschritt des Hostlaufs. Empty-Body-Deny ist ein separater möglicher Precommit-Kontrollfall; die progressive nichtleere Fixture beweist keinen Precommit-Deny.

Der progressive Host kann alle Datenbuckets vor der finalen EOS-Entscheidung weitergeben. Off/Strict akzeptieren deshalb 17 bis 44 exakte Entitybytes bei curl-Teiltransfer oder Verbindungsreset. Der Synchronisationsbeleg erfasst tatsächliche und erwartete Entitylängen und Digests, den Empfang der vollständigen Entity und den unvollständigen Transport. Neue Beobachtungen binden originale Chunked-Antwortheader und die passende Clientdiagnose; der unabhängige Verifier öffnet diese Artefakte erneut und weist geänderte Bytes, Zusatzbytes, erfolgreichen Abschluss und widersprüchliche Messungen ab. Eine vollständige Entity mit anschließendem Transportabbruch beweist weder Trunkierung noch verhinderte Offenlegung. Fehlgeschlagene Off-Quellzeilen ohne finalen Beleg bleiben kanonische FAIL-Beobachtungen, statt die Belegübernahme abstürzen zu lassen; erfolgreiche Quellzeilen verlangen weiterhin den Originalbeleg.

Die H1-Safe-/Strict-Fixtures erzwingen die synchronisierte Clientpräfix-vor-EOS-Barriere. Die Prüfung vergleicht den erhaltenen Präfix bytegenau und die Folgeantwort mit der Readiness-Entity. Auditregel und Ziel-URI müssen in derselben Audittransaktion stehen; das Connectorereignis wird getrennt nach URI, Regel, Commit, EOS und Grund geprüft. Audit- und Connector-IDs werden nicht gleichgesetzt.

Off-Deny erhält zusätzlich einen geschlossenen nativen Requestbeleg aus dem abgeschlossenen fallspezifischen Request-Fenster mit originalem Quelldigest, Request-Nonce, Fensterdigest und beobachteter nativer Transaktion. Die Rohprüfung öffnet das verankerte Fenster erneut und verlangt genau ein natives Zielereignis; der Collector gleicht außerdem die unabhängig erfasste Transaktion und Request-Nonce der Rohzeile ab. Der redigierte Beleg erhält diesen Requestbeleg und die getrennt geprüfte Audittransaktion. Fehlende oder doppelte Ziel-Auditblöcke, fehlende Fenster, geänderte Ereignistransaktionen und abweichende Rohzeilenidentitäten werden abgewiesen, ohne die beiden ID-Namensräume gleichzusetzen.

Das P4-Ereignisorakel fordert zusätzlich die tatsächliche Aktion und den wirksamen Modus. Ausführbare Safe-/Strict-Negativfälle verfälschen Aktion, Modus, Ziel-URI und Folgeantwort-Entity und müssen abgewiesen werden.

Der H1-Synchronisationshelper speichert nun je Fall einen Präfix-Snapshot und einen Pausebeleg vor der Upstream-Freigabe. Der finale Beleg bindet die Originalartefakte für Clientstatus und Exit, Antwortbytes, Pause und Freigabe, Audit und Folgeanfrage über SHA-256; der erwartete Digest der Folgeantwort stammt aus der Readiness-Entity des Hosts. Negativtests weisen eine vorherige Freigabe, EOS, falsches Präfix, geänderte Pause, geänderte Identität und Artefakte außerhalb der Autoritätswurzel ab. Katalogpfade werden anhand des Fixture-Dateinamens dedupliziert.

Der kanonische Collector validiert die ursprünglichen Audit- und P4-Dateien vor seiner regulären Redaktion. Der aufbewahrte kanonische Beleg verwendet für diese Logs einen zielspezifischen Auditnachweis und eine P4-Ereignisprojektion mit erlaubten Feldern; die übrigen Dateibindungen verweisen weiterhin auf die ursprünglichen Client-, Pause-, Freigabe- und Folgeanfrageartefakte.

Der Raw-Collector weist bereits projizierte Eingaben und ersetzte Auditpfade zurück. Er verlangt die exakte Ziel-Requestzeile im selben Auditblock wie die Regel, eine unabhängig festgelegte Folgeentity `ready\n` und eine begrenzte Transaktionskennung, die vom vorhandenen Sanitizer unverändert übernommen wird. Diese Kontrollen entstanden nach einer unabhängigen False-PASS-Gegenprüfung; der finale Validator akzeptiert nur vom Collector erzeugte redigierte Projektionen.

Rohbeleg und Projektion besitzen jetzt geschlossene Mengen für Top-Level- und Artefaktnamen. Der Collector baut den kanonischen Beleg ausschließlich aus erlaubten Feldern neu auf; das Case-Result-Schema weist zusätzliche Felder zurück. So kann kein ungeprüftes Payloadfeld die reguläre Quelllog-Redaktion überstehen.

Das H2-Live-Reihenfolgeorakel erlaubt gleiche Zeitstempel für erstes DATA und Abschluss ausschließlich dann, wenn beide dieselbe empfangene DATA+END_STREAM-Frame beschreiben. Ziel-Cleanup, Nachbarfreigabe und Folgeanfrage behalten ihre strenge Reihenfolge. In der finalen Neun-Fälle-Hostserie empfing Strict einen Ziel-RST_STREAM Code 2 bei gesundem Nachbarstream und erfolgreicher Folgeanfrage auf derselben TLS-ALPN-h2-Verbindung. Der Client hatte vor dem Reset allerdings bereits alle 45 Zielentitybytes erhalten; dieser Lauf belegt daher weder Truncation noch verhinderte Bodyoffenlegung. Der kanonische H1-Hostlifecycle bleibt ein eigener Runtime-Prüfschritt.

Im technischen Kontext dieses Records gibt der progressive Outputfilter vorangehende DATA-/FLUSH-Brigaden vor EOS weiter. Die progressive nichtleere Fixture ist deshalb kein Precommit-Nachweis. Der beschriebene Produktvertrag verspricht keine verlässliche Precommit-P4-HTTP-Ablehnung gewöhnlicher Antworten. Ein EOS-only-Pfad ohne vorherige Brigade bleibt hier theoretisch und ohne unterstützte Hostfixture; native Limitablehnung ist eine andere Bedingung. Diese Dokumentation ergänzt keine aktuelle Source- oder Hostbewertung.

Der kanonische First-Byte-Kindprozess erhält nun die Raw-Run-Autorität, die Runtime, Logs und benachbarte Ergebnisse umfasst. Die Hauptstufe erhält den expliziten synchronisierten Control-Root, den der getrennte First-Byte-Kindprozess bereits verwendet. Beide Off-Fixtures liegen mit sicheren relativen Pfaden innerhalb des Katalogs. Die Fallerkennung erkennt das genaue verschachtelte Apache-Layout und erhält die ausschließliche Apache-Anwendbarkeit; der Collector weist Elternpfade weiterhin ab.

Historische Fixture-Eingaben sind MIME `text/html`, ein Acht-Byte-
Inspection-Präfix, eine vollständige 44-Byte-Entity sowie getrennte Sieben- und
Acht-Byte-Kontrollen unterhalb und an der Grenze. Der Verifier bindet wirksame
Regeln, eine native Engine-Transaktion, das exakte Präfix, Clientabschluss und
Phasenereignisse. Reject verlangt die bekannte native Fehlerentity; ProcessPartial
weist doppelte oder widersprüchliche Regelauswertungen ab. Connector-Angebotszähler
und tatsächlich von der Engine geprüfte Bytes bleiben getrennt. Tatsächliche
HTTP-/Match-/Forwarding-Beobachtungen werden ausschließlich extern geführt.

Synchronisierte Apache-Anfragen publizieren nun denselben an Quelle und Lauf gebundenen Request-Window-Beleg wie gewöhnliche Anfragen. Das Fenster beginnt vor dem Start des Zielclients und endet nach dessen Abschluss, vor modusspezifischen Folgeanfragen. Verhaltenstests weisen fehlenden Beginn oder Abschluss sowie eine geänderte Laufidentität ab und prüfen, dass frühere und folgende Phasenereignisse außerhalb des Zielintervalls bleiben.

Der Collector bildet den nativen Apache-Fall `phase4_deny_after_commit_abort` nur dann auf den ausgewählten kanonischen Fall `phase4_deny_after_commit_abort_strict` ab, wenn genau eine Zielintervention den vollständigen Strict-Vertrag trägt: Regel 1100301, gesendete Header und gestarteter Body nach Commit, EOS, später Strict-Modus, Abbruchaktion, ursprünglicher und sichtbarer Status 200 sowie beabsichtigter Status 403. Eine fehlende Transaktions-ID, fehlende oder widersprüchliche Felder, doppelte Interventionen oder ein anderer Connector verhindern den Alias. Die Beobachtung behält ihre nativen Status-, Transaktions- und Artefaktbelege; die vorhandene PASS-Prüfung gilt weiterhin.

Der aktuelle Framework-master enthält bereits die Abhängigkeit zur nativen Fallidentität aus [Framework-PR #197](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/197). Registrierte Runnerpfade werden in Request-Windows, Fallergebnissen und der Kindweitergabe an ihre Katalog-ID gebunden; der historische YAML-Name bleibt erhalten. Dies ist für die P3-Redirect-Fixture erforderlich, deren deklarierter Name von der Katalog-ID abweicht. Unkatalogisierte Kopien behalten ihren deklarierten Namen, mehrdeutige Katalogidentitäten werden abgewiesen, und eine ausdrücklich falsche Fall-ID scheitert weiterhin. Die Apache-Änderung baut auf dieser integrierten Abhängigkeit auf; ihr PR-Delta enthält weder diese Identitätsdateien noch die getrennten NGINX-Änderungen dieses PRs.

die Dokumentationsprüfung umfasste 476 Sprachpaare. Inventar und Archiv wurden aus diesem finalen Quellstand neu erzeugt und geprüft. Diese Prüfungen ersetzen den abschließenden Apache-Host-Lifecycle auf dem sauberen Commit nicht.

Die Lieferportierung korrigiert die P3-Identität und aktiviert das Regelaudit
explizit in den beiden Safe-/Strict-Fixtures. Quellenvertrag und Hostabnahme
bleiben getrennt; die Lieferquellen benötigen einen eigenen Hostlauf und dessen
Collectorvalidierung.

Der Off-Sentinel-Beleg verlangt nun das kanonische abgeschlossene Request-Window mit Quellrevision, Beginnanker und Logdigests. Ein erhaltener Metadatenbeleg weist nach der Rohlogbereinigung das Fehlen von Zielinterventionen nach, einschließlich nach dem Anfrageintervall geschriebener Ereignisse. Roheingang, Collectorprojektion und Finalisierung weisen Interventionen für die Ziel-URI oder auditierte Zieltransaktion sowie geänderte Fenster, Belege oder Revisionen ab.

Die Lieferbasis wurde anschließend nach dem integrierten PR #203 auf Framework-master 5dd49e2 aktualisiert. Dessen NGINX-Änderungen zur Runtime-Evidenz bleiben erhalten; übernommen wird nur das Apache-Taskdelta. Das aktive Inventar und das Spezialarchiv wurden aus dem vereinigten Quellstand neu erzeugt und geprüft. Die abschließende Apache-H1-/H2-Hostvalidierung auf dem sauberen Liefercommit steht noch aus.

Der lokale Lieferbranch enthält außerdem Framework-master `2eb250a3ec35d80df5380ff9aea09701864ff535`. Dessen Envoy-H2-Registererweiterung erhält die neun Apache-H2-Fälle neben je zehn Fällen für beide Envoy-Profile; der gemeinsame Reset-Validator-Refaktor bewahrt den Vertrag für empfangene Frames und positiven Resetcode. Für die kombinierte Quelle stehen frische CI-, Cloud- und Hostprüfungen auf dem aktuellen Head aus.

Apache registriert außerdem `phase4_off`, `phase1_header`, `phase2_allow`,
`limit_reject`, `limit_partial`, `limit_at` und `limit_under` (15 Fälle).
Der ursprüngliche URI-Fall `phase1` bleibt von der Headerregel `1100001` getrennt.
Der legitime POST nutzt denselben Regelsatz wie P2-Deny und bindet die vollständige
Upstream-Requestentity durch Bytezahl, SHA-256 und Requestabschluss. Die P1/P3-
Nachbar- und Folgekontrollen nutzen dieselbe Konfiguration und weisen disruptive
Regelmatches ab. Native Limitfälle wählen `SecResponseBodyLimit 8` mit explizitem
Reject oder ProcessPartial, erhalten native Engine-Debugprovenienz und messen
Clientbytes und Streamabschluss. Reject nach einem freigegebenen Sieben-Byte-Präfix
verlangt einen positiven Zielreset; Partial-Weiterleitung verlangt die vollständige
synthetische Entity mit exakt acht Engine-Inspektionsbytes. At-/Under-Kontrollen
leiten acht/sieben Bytes weiter. Alle Fälle erhalten den gesunden Nachbar- und
Folgestream auf der ursprünglichen TLS-Verbindung sowie unabhängiges natives Cleanup.

Diese neuen Fälle benötigen eine frische Hostqualifikation. Der progressive
Apache-Pfad hat keine unterstützte Fixture, die Originalausgabe bis zum P4-EOS
zurückhält; ein Precommit-P4-Deny bleibt deshalb unqualifiziert. Ein echter API-Fault
ist eine eigene offene H2-Pflicht: `apache-i12/acceptance/fault_boundary.c` und
`build_observed_module.py` bieten dafür ein instrumentiertes Testmodul mit eigenen
Quell-/Build-/Capture-Receipts. Dieses Modul darf das native Component-Record-Modul
dieses Adapters nicht ersetzen. Upstreamreset, native Limitablehnung und Regel-Deny
behalten getrennte Ursachen.

Die kanonischen No-CRS-Schemas für Events, Fallresultate und aggregierte
P4-Resultate erhalten nun explizites `off` neben historischem `minimal`, `safe`
und `strict`. Die Case-CLI erhält diesen Modus aus nativen Metadaten. Unbekannte
Modi bleiben abgewiesen; die Schemaänderung qualifiziert keine Hostintervention
und leitet keine Aktion ab.
Auch die kanonische Fallnormalisierung erhält explizites `off` aus diesen Metadaten.

Kanonische Off-Belege benennen das originale Antwortartefakt in Datei- und
Digestzuordnung als `client_entity_artifact`. Der rohe Eingang erhält seinen
nativen Schlüssel `body`; der Collector prüft ihn vor der Projektion. Der
Projektionsprüfer verlangt den Alias in beiden Zuordnungen, weist doppelte oder
fehlende Namen ab und öffnet die Originalentity erneut für Digest- und
Sollbyteprüfung. Der Payloadfilter des Source-Publishers bleibt unverändert.
Sentinel- und Deny-Regressionen bestehen den echten Source-Payload-Validator und
weisen veränderte Originalbytes oder behauptete Digests ab.
