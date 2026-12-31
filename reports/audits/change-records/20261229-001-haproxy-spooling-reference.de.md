# HAProxy-Referenz für direkten Spool und terminale Antworten

**Sprache:** [English](20261229-001-haproxy-spooling-reference.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | `20261229-001-haproxy-spooling-reference` |
| UTC-Datum | 2026-12-29 |
| Framework-Basisrevision | `0c4b0c04bf29545a91857028539978b802c12412` |
| Issue oder Pull Request | Privater Framework-Kandidat; Lieferung wird extern verfolgt |

## Motivation und Problemstellung

Die alte Referenz lässt dateigestütztes Request-Gating aus und beschreibt direktes
Strict als unversuchten Abbruch. Eine Vorwärtsdeklaration lässt den alten
Quellprüfer außerdem einen fremden Körper statt der EOS-Definition untersuchen.

## Betroffene Komponenten und Sicherheitsgrenzen

Das Framework besitzt Konfigurationsrenderer und Quellregressionen. Parent
besitzt HTX-Implementierung, Beispiele, generierte Referenzen und Hostabnahme.
Der Parent-Gitlink bleibt unverändert, MRTS bleibt schreibgeschützt. Diese Änderung
aktiviert keine Tests und öffnet keine historische I12-Qualifikation erneut.

## Akzeptanzkriterien

Neue Beschreibungen für nativen Request-Spool und direktes Strict nur anhand
erkannter Parser-/Lifecycle-Quellen wählen. Bei alten Quellen die alte
Beschreibung erhalten; Teilumstellungen ablehnen. Bedingte Verzeichnisvorgaben,
separates Speicherbudget, Worker-Rechte, synchrone IO sowie die Trennung gültiger
Safe-Regelinterventionen von nativen Fehlern dokumentieren. SPOP getrennt halten.
Quellbeschreibungen verleihen keine Transport- oder Produktionsfähigkeit.

## Untersuchte Alternativen

Nur generiertes Markdown zu ändern verliert Quellnachvollziehbarkeit. Jede
Token-Erwähnung als Implementierung zu werten lässt Kommentare und Teilumstellungen zu.

## Implementierungsentscheidung

Die Funktionskörperextraktion wählt genau eine Definition nach einem Prototyp
und lehnt fehlende oder doppelte Definitionen ab. Dem tatsächlichen gemeinsamen
Streamabbruch-Helfer folgen, statt das Shutdown-Primitiv in jedem Aufrufer zu
verlangen. Fail-closed vor/nach Commit und hostgenerierte Korrelation erhalten.

## Geänderte Dateien und Tests

Konfigurationsreferenzgenerator, fokussiertes Regressionsmodul, HAProxy-HTX-
Quellprüfer und Response-Handle-Regressionen ändern sich gemeinsam. Der bestehende
native Binding-Lifecycle-Treiber prüft zusätzlich exakte Request-Versionsgrenzen
einschließlich der vom Host erzeugten HTTP/3-Version. Unbekannte, unvollständige
und präfixierte Werte bleiben abgelehnt. Er verwendet echte Transaktionen mit
Abort-Cleanup statt eines duplizierten Versionsprädikats. Der alte Product-Mapper
ist die Negativkontrolle für die zusätzliche unterstützte Version. Der zuständige
Generator erzeugt englische/deutsche Optionserläuterungen. Bestehende Quellbindungen
und Definitionsarchiv-Metadaten müssen nach den betroffenen Prüfungen durch ihre
Eigentümer erneuert werden; die Auswahl bleibt unverändert.
Der native Treiber hat keinen Inventar-Hashplatz; nur sein bestehender nativer
Archiveintrag wird erneuert. Die Default-Ausführungsselektoren bleiben unverändert.

`native_source_patch_regression.py` ergänzt ausdrücklich auf Abruf gestartete
Prüfungen der nativen Sourcepatch-Anwendung des Parents. Bei vorhandenem GNU
`patch` wird ein Patch tatsächlich angewandt. Geänderte Quelldaten, geänderte
Patchbytes und ein nicht aufgeführtes Ziel werden abgelehnt, auch bei passender
Patch-Prüfsumme. Fehlendes GNU `patch` gilt als unerfüllte Voraussetzung und
wird nicht durch simulierten Erfolg ersetzt. Fixtures und Laufausgaben bleiben
außerhalb beider Repositories. Der Befehl gehört nicht zur Default-Testauswahl
und verleiht keine Host-Runtime-Unterstützung.

## Befehle und Ergebnisse

Framework-eigenes Python mit ausdrücklichem Parent- und Framework-Kontext nutzen.
Fokussierte native Referenz-/Negativkontrollen und den bestehenden SPOP-Referenztest,
HTX-Quellprüfer und Response-Handle-Regressionen, fixiertes Ruff, Bindungs-/
Archivprüfungen, Dokumentations-/Linkprüfungen und `git diff --check` ausführen.
Für die Versionsgrenzen den bestehenden Make-Einstieg `framework-native-selftest`
mit ausdrücklichem Ziel `haproxy-modsecurity-binding`, Lifecycle-Regeln, SDK und
externem Ausgabeverzeichnis verwenden.
Tatsächliche Status, Logs, Anzahlen und Hostartefakte bleiben außerhalb des
Repositories. Ausstehende Prüfungen bleiben im externen Ausführungsprotokoll offen.

## Sicherheitsauswirkung

Keine Scannerregel, Abhängigkeit, Engine-Policy oder automatische Testauswahl
ändert sich. Der statische Vertrag erhält Fail-closed-Routing und trennt
technische Speicherkapazität von nativen Inspection-Limits.

## Dokumentation und Runtime-Evidenz

Das Dokumentpaar und die generierten EN/DE-Optionen beschreiben Quellverhalten.
Tatsächliche Hostartefakte und Messwerte bleiben außerhalb des Repositories.
Diese Framework-Änderung erzeugt oder qualifiziert selbst keine Runtime-Evidenz.

## Nicht ausgeführte Prüfungen

Historische I12-Kampagnen, MRTS-Aufgaben und Produktionsabnahme gehören nicht zu
dieser Framework-Änderung. Gehostete Prüfungen folgen getrennt freigegebener Veröffentlichung.

## Einschränkungen und Restrisiko

Die neue Quellvariante hängt von einer getrennten Parent-Implementierung ab.
Diese Framework-Änderung aktualisiert weder diese Implementierung noch den
Parent-Pin. Sie qualifiziert weder HTTP/3, TLS, SSE, gRPC, SPOP-Strict,
Nebenläufigkeit noch Produktion.

## Finaler Diff- und Review-Status

Der aktuelle Auftrag erlaubt Veröffentlichung und saubere Integration nach den
Pflichtprüfungen. Isolierter Quelldiff und erneuerte Metadaten benötigen aktuelle
Head-CI und die getrennte Parent-Übergabe. Keine Secrets oder Rohdaten enthalten.
