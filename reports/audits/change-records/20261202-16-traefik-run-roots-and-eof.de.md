# Änderungsnachweis

**Sprache:** Deutsch | [English](20261202-16-traefik-run-roots-and-eof.md)

## Identität

| Feld | Wert |
| --- | --- |
| Change ID | 20261202-16-traefik-run-roots-and-eof |
| UTC date | 2026-12-02 |
| Framework base revision | 5c99e0fcb8604c77abbd0bf3d087c478797a3e94 |
| Issue or pull request | [Framework #222](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/222) |

## Motivation und Problemstellung
Zwei bewahrte H1-Versuche auf Framework `2cab372585c4b932734b8e201ffd7d724564a268` zeigten unabhängige Framework-Grenzen. Die ursprüngliche Überschreibung wurde unabhängig reproduziert; kein Clientfall oder Vertragsergebnis wurde erzeugt.

Die Fehlerdarstellung darf einen `RuntimeError` aus einem `OSError` nicht als
Nachweis eines konkreten Untertyps oder einer Timeout-Ursache behandeln.
EOF-/Timeout-Regressionen prüfen ihre definierten Fehlerbedingungen; sie stellen
keine nachträgliche Diagnose eines historischen Laufs dar.

## Betroffene Komponenten und Sicherheitsgrenzen

Betroffen sind Framework-CRS-Orchestrierung und die Abschlussbeobachtung des Native-H1-Testclients. Parent-Produktcode und Gitlink bleiben unverändert; MRTS bleibt read-only. Begrenzung auf vorbereitete Roots, gepinnte CRS-Provenienz, echtes Peer-EOF und kanonische Evidenzgates bleiben erforderlich.

## Akzeptanzkriterien

Frische runabgeleitete CRS-Pfade müssen trotz widersprüchlicher Snapshotdefaults den Child erreichen; fehlende oder leere Pfade und falscher Snapshotcache/-target müssen vor Make-Dispatch scheitern. Nicht-CRS-Ausführung muss Snapshotdefaults behalten. EOF-Timeoutbehandlung darf nur auf demselben Socket bis zur vorhandenen Requestdeadline warten; Zusatzbytes, Reset, fehlerhafte oder unvollständige Bodies müssen Fehler bleiben. Native generierte Bindungen und gepaarte Dokumentation müssen zur integrierten Quelle passen.

## Untersuchte Alternativen

CRS-Includebegrenzung zu lockern, Cachepfade als frische Runquelle zu akzeptieren, Timeout als EOF zu behandeln oder den Request während des Abschlusses erneut zu senden würde Provenienz oder Transaktionsidentität beeinträchtigen. Diese Alternativen wurden verworfen.

## Implementierungsentscheidung

Integrierter Commit `0fcee582` leitet nach frischer CRS-Beschaffung `SOURCE_ROOT`, `CRS_SOURCE_DIR` und `CRS_RUNTIME_DIR` ab und exportiert sie. Der Dispatcher erfasst sie für eine explizite CRS-Runtime und stellt sie nach seinen vorhandenen Snapshotcache/-target-Prüfungen wieder her. Der native Provenienzverifier bleibt maßgeblich.

Integrierter Commit `5c99e0fc` übergibt die vorhandene 15-Sekunden-Requestdeadline an den physischen EOF-Helper. Nur `TimeoutError` erlaubt einen weiteren Empfang auf demselben Abschlusssocket. Tatsächliches `recv() == b""` bleibt erforderlich. Extra-Tail- und Resetfehler bleiben sofortige Fehler; Response, Verbindung und duplizierter Socket schließen weiterhin im vorhandenen Ressourcencleanup.

## Geänderte Dateien und Tests
`run-with-crs-no-mrts.sh`, `run-remaining-connector-target.sh` und `test_with_crs_no_mrts_runtime.py` prüfen frische Bindungen, fehlende/widersprüchliche Umgebungswerte, fehlende/leere Pfade, falschen Snapshotcache/-target und unverändertes Nicht-CRS-Verhalten. `runtime_native_smoke.py` und `test_traefik_native_local_plugin.py` prüfen Timeout gefolgt von FIN mit genau einem Request/Socket, begrenzten dauerhaften Timeout und sofortiges Scheitern bei Extra-Tail/Reset. Native Generatoren erneuern zwei Quelldigests und Testquellhashes/Methodendefinitionen im Archiv ohne Erweiterung der aktiven Auswahl. Record16 und beide Indizes bilden die EN/DE-Dokumentationsänderung.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

## Sicherheitsauswirkung

Dies repariert Evidenz-/Orchestrierungskorrektheit; ein ausnutzbarer Kontrollbruch wurde nicht nachgewiesen. Der alte CRS-Pfad scheitert geschlossen an der Provenienzprüfung. Der Fix erhält diesen Verifier und die Snapshotvalidierung. EOF-Abschluss verlangt weiterhin tatsächliches Peerclose und erzeugt keinen weiteren Request oder keine weitere Transaktion. Unabhängige lesende Quellreviews fanden keinen konkreten Sicherheitsblocker; fokussierte Tests sind von einem frischen Hostergebnis getrennt.

## Dokumentation und Runtime-Evidenz

Gepaarter Record und Indizes dokumentieren diese Framework-Änderungen. Bewahrte Fehlversuche behalten ihre tatsächliche Quellrevision. Der koordinierende Task bewahrt Native-H1- und H1-CRS-Hostbelege, die an `8617f586` gebunden sind; dieser Record überträgt sie nicht auf den später synchronisierten Head.

Der EOF-Text liegt jetzt in einer Modulkonstante; der erste Warteaufruf bleibt wegen seiner Abschlusswirkung erhalten, und nur das zweite Ergebnis wird `events` zugewiesen. Damit bleiben die physische EOF-Prüfung und beide Transaktions-Wartepunkte bestehen. Die zwei geänderten Skript-Digests wurden mit dem nativen Inventargenerator erneuert, anschließend das Archiv nativ regeneriert.

Ein normaler Framework-Masterabgleich erhält die neuen Upstream-Ausführungsidentitäten und erneuert die zusammengeführten Inventarbindungen. Der öffentliche Katalogzählungsfix behält die expliziten Mitgliedschaftsprüfungen des Sentinel-Falls. Gehostete CI und SonarCloud müssen auf dem endgültigen PR-Head erneut laufen; die zwei früheren Befunde werden vor dieser Analyse nicht als geschlossen gemeldet.

## Nicht ausgeführte Prüfungen

Frische kanonische Native-H1-/CRS-Wiederholungen auf dem synchronisierten Quellpaar und gehostete aktuelle Head-CI/SonarCloud stehen im koordinierenden Task aus. Gehostetes Ziel bleiben bestandene aktuelle Head-Gates, null neue offene/bestätigte Issues und null neue Hotspots. Lokale Sonar-CLI/Hooks sind gemäß Nutzeranweisung ausgesetzt; ein lokaler Secrets-PASS wird nicht behauptet.

## Einschränkungen und Restrisiko

Der ursprüngliche Native-Fehlersubtyp ist unbekannt; ein frischer Hostretake muss das neue Verhalten prüfen. Vollständige Matrix, separate Hostruntime-Attestierung, terminale RELEASE-/FINISH-ACK-Evidenz und Produktionsreife bleiben unabhängige Anforderungen. Diese Framework-Fixes ändern keine Produktfähigkeitsclaims.

## Finaler Diff- und Review-Status

Begrenzte generierte Outputs und gepaarte Dokumentation wurden gegen die zwei integrierten Fixes geprüft. Validierungsergebnisse und Dokumentationscommit werden an den koordinierenden Task übergeben. Keine Rawpayloads, sensiblen Logs oder Zugangsdaten sind erfasst. Hier erfolgen weder Remoteupdate noch Parent-Gitlinkänderung oder Mastermerge.
