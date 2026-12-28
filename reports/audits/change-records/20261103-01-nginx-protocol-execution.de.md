# Native NGINX-Protokollexecutoren und Quellkontextfixtures

[English](20261103-01-nginx-protocol-execution.md)

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | 20261103-01-nginx-protocol-execution |
| UTC-Datum | 2026-11-03 |
| Framework-Basisrevision | bb6c7580208a05c17d6d6674571731b6a71028cb |
| Issue oder Pull Request | Taskbranch codex/runtime-protocols-20261103; Lieferung separat koordiniert |

## Motivation und Problemstellung
Den bestehenden H2/H3-Katalogfällen fehlten ausführbare native
NGINX-Deskriptoren. Gerenderte TLS-/QUIC-Listener und eine optionale nicht
promovierende Probe konnten Allow/Block und Fallbackfreiheit nicht qualifizieren.

## Betroffene Komponenten und Sicherheitsgrenzen

Framework-Auswahl, native Protokolldisposition, Quellsammlung, kanonische
Übernahme und unabhängige Nachweisprüfung. Der gewöhnliche Hosted-Lauf verwendet
frischen Preflight und bestehendes Cleanup eigener Prozesse. Geschützter Broker
und Connector-Produktfähigkeiten bleiben eigene Grenzen.

## Akzeptanzkriterien

Bestehende unterstützte moderne Fälle wählen echte Executoren. Falsche
HTTP-Version, fehlendes/falsches unabhängig beobachtetes Server-ALPN,
widersprüchliches Client-ALPN, fehlende Streamidentität, unbeobachtetes
QUIC, fremde native Transaktion oder fehlgeschlagenes Cleanup verhindern PASS.
Native Originalevents bleiben unverändert. Der 100-Fälle-Standardumfang wächst
nicht.

## Untersuchte Alternativen

Buildflags zu promovieren, eine fremde optionale Probe zu verwenden,
Clientfakten in native Events einzufügen oder fehlende Resets/Multiplexing als
erfolgreich zu melden würde den Runtimevertrag nicht belegen.

## Implementierungsentscheidung

Geschlossene Executoren senden eigenständige Allow- und Vertragsrequests über
echte TLS-/H2- oder QUIC-/H3-Listener. Ein gemeinsamer Reader prüft originale
gehashte Bytes, exakte Quellidentitäten, native Access-/Rulekorrelation,
erzwungene Clientaushandlung und bidirektionale QUIC-Metadaten. Kanonische
Records benennen unabhängige Hostfakten ausdrücklich und öffnen ihre Nachweise
zur Validierung erneut. H1-Operationen bleiben bei modernen Aufrufen
unausgeführt; ihr Nennwert bleibt bestehen. Produktresets, Multiplexing, h2c
und moderne First-Byte-Verträge bleiben nicht unterstützt beziehungsweise
unimplementiert.

Wenn ein curl-H3-Trace kein akzeptiertes Client-ALPN enthält, erhält der Parser
diesen Wert als fehlend. Der Abschlussnachweis verlangt weiterhin passendes
`$ssl_alpn_protocol` in beiden originalen Accessrecords; ausdrücklich
widersprüchliches Client-ALPN scheitert. Herkunftsfelder benennen
`alpn_source=nginx_access_ssl_alpn_protocol`, `client_alpn_observed` sowie
den tatsächlichen Clientwert `client_alpn` oder null. Kein Serverwert wird
als Clientbeobachtung ausgegeben.

Der korrigierte Reader verlangt originale saubere Allow-Completion, tatsächliche Denyabsicht und Interventionsstatus, exakte committete Safe-Semantik und beobachtete Ergebnisse. Die Libraryprüfung erfolgt vor Backend-Allokation. Kein Erwartungsfeld liefert ein beobachtetes Ergebnis.

## Geänderte Dateien und Tests

Neu sind `tests/runners/nginx_protocol.py`, native Einzel-/Auswahlrunner,
gezielte On-demand-Regressionen und zweisprachige Protokolldokumentation.
Kanonische Sammlung/Auswahl/Übernahme, Ergebnis-Schema, Hostdisposition und
Wiringfixture sind angepasst. Das Quellfixture erstellt ein echtes Gitcheckout
mit aktuellen Produktversionsverträgen.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

## Sicherheitsauswirkung

Fehlende Herkunft wird abgelehnt. QUIC-Beobachtung speichert weder Nutzlast noch
rohe Verbindungskennungen. Temporäres TLS-Material wird mit eigenen Prozessen
bereinigt. Scanner, Preflight, native Capabilities und Repositoryschutz werden
nicht abgeschwächt.

## Dokumentation und Runtime-Evidenz

Der zweisprachige Leitfaden nennt Voraussetzungen, Operationen und Grenzen.
Selbsttests belegen nur Quellverträge und Fehlererkennung. Frischer Lauf mit
zugelassenen Artefakten und exaktes Quellpaar bleiben separate
Koordinatornachweise; dieser Record behauptet keine Gesamt-Abnahme.

## Nicht ausgeführte Prüfungen

Keine vollständige Profil-/Protokollkampagne oder geschützte Brokeroperation
durch diesen Änderungsumfang. Lokales Sonar ist auf aktuelle ausdrückliche
Nutzeranweisung ausgesetzt; GitHub-Sonar/CodeQL bleiben unverändert. Frische
Hostnachweise und Lieferung meldet der Integrationskoordinator separat.

## Einschränkungen und Restrisiko

H3 benötigt HTTP3-fähiges curl und genehmigte Paketbeobachtung. Neue
Reset-/Multiplex-Produktfähigkeiten erfordern eigene Implementierung. Bestehende
Autoritätsfixture-Kontextfehler bleiben separate Regressionen, kein Protokoll-PASS.

## Finaler Diff- und Review-Status

Prüfbare Änderungen ausschließlich im Framework-Worktree; keine
Parent-Quell-/Gitlink- oder MRTS-Schreibaktion. Der Integrationskoordinator
verantwortet abschließende Gesamtprüfung, Inventarquellbindungen, Commit/PR
und tatsächliche Laufbereitschaftsaussagen.
