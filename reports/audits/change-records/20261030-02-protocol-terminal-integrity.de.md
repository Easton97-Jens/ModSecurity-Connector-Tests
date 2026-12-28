# Integrität der Transferabschlüsse in Protokollartefakten

**Sprache:** [English](20261030-02-protocol-terminal-integrity.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | 20261030-02-protocol-terminal-integrity |
| UTC-Datum | 2026-10-30 |
| Framework-Basisrevision | `d3b47aec9410f7adc3bb40df1ea413c00c438e89` |
| Issue oder Pull Request | Separater Framework-Draft-Nachfolger des gemergten PR #112; Auslieferung im zugehörigen PR dokumentiert |

### Nachtrag nach dem Testumzug — 2026-11-01

Der Nutzer hat die Arbeit fortgesetzt und nach dem Umzug neue Tests ausdrücklich
freigegeben. Draft #143 übernimmt Framework-Master
`d503ddbea1a3b6df7766edc247b0a9886ff10668` durch einen normalen Branch-Merge,
nicht durch einen PR-Merge. Er bleibt unabhängig von Draft #144; Parent und
MRTS bleiben unverändert. Die ursprünglichen Aussagen ohne neue Tests unten
beschreiben ausschließlich den30.Oktober.

Zwölf neue Selbsttestmethoden ergeben **51 explizite Varianten**: 47 negative
und vier positive Kontrollen. Sie prüfen ganzzahlige Primär-/Follow-up-Schemas,
fehlende/falsch typisierte/fehlgeschlagene Abschlussmetadaten, Statuskonsistenz
bei HTTP-Ablehnung, strikte bekannte/unzugeordnete fehlgeschlagene Exit-Codes,
optionale normale Follow-ups und gültigen Erfolg/Ablehnung ohne bekannte
Inhaltslänge. Dies sind explizit ausgewählte Framework-Selbsttests, keine
zusätzlichen Standardfälle. Das migrierte Standardinventar bleibt bei100 Fällen;
Selektoren, Bindungen, Archiv und generierte Migrationszuordnung ändern sich nicht.

Drei negative Follow-up-Schema-Kontrollen lehnte
bereits der alte Prüfer ab. Vier positive Varianten bleiben akzeptiert.
Dies belegt Artefaktannahme, keinen echten H2-/H3-Verkehr, keine Hostqualifikation
und keine authentifizierte Attestierung.

Der erste Dokumentationslauf lehnte eine
zusätzliche Überschrift zweiter Ebene ab; als Unterabschnitt erfüllt sie den
Vorlagenvertrag wieder. Unabhängiger finaler Test-/EN-DE-Review ohne Blocker.

## Motivation und Problemstellung

Der Protokollartefakt-Prüfer vertraute einem normalen `PASS`, ohne den
Curl-Transferabschluss zu prüfen. Ein widersprüchlicher fehlgeschlagener
Transfer konnte deshalb seine Protokoll- und Herkunftsprüfungen bestehen.
Die primäre Schema-Version blieb ungeprüft; auch dem erfolgreichen unabhängigen
Follow-up strikter Evidence fehlte die Prüfung des Transferabschlusses.
Die Lücken wurden im Produzenten-/Aufrufercode nachgewiesen, nicht durch einen
neuen Runtime-Lauf.

## Betroffene Komponenten und Sicherheitsgrenzen

Framework-eigene Annahme von Protokollartefakten einschließlich des bestehenden
kanonischen No-CRS-Verbrauchers. Parent-Source und Framework-Gitlink bleiben
unverändert. MRTS ist read-only und unberührt. Die Protokollunterstützung der
Connectoren ändert sich dadurch nicht.

## Akzeptanzkriterien

Ganzzahlige Schema-Version1 verlangen; fehlende, falsch typisierte oder
widersprüchliche erfolgreiche Transferabschlüsse ablehnen. HTTP-Ablehnungen
mit Curl22/`http_response_error`, gewöhnlichen Erfolg ohne bekannte Inhaltslänge
und strikte fehlgeschlagene Primär-/Reset-Evidence erhalten. Jedes
`PASS`-Follow-up benötigt Curl0/`none`. Die ursprüngliche Implementierung vom
30.Oktober ergänzte während des Umbaus keine Tests; der autorisierte Nachtrag
vom1.November ergänzt die oben beschriebene fokussierte Regressionserfassung.

## Untersuchte Alternativen

Vertrauen auf `PASS` lässt den Widerspruch ungeprüft. Curl0 als Pflicht für die
Primärbeobachtung verwirft gültige WAF-Ablehnungen. `response_complete: true`
als Pflicht verwirft unterstützte Curl-Write-out-Formate ohne Inhaltslänge.
Ein Parent-Gitlink-Update oder eine Kopie der Prüferlogik im Parent würde
Repository-Grenzen überschreiten.

## Implementierungsentscheidung

Erfolgreiche Transferabschlüsse bei der Artefaktannahme prüfen; den
wiederverwendbaren reinen Protokollbeobachtungsprüfer nicht verändern.
Ganzzahligen Exit-Code, passende Transportfehlerkategorie und beobachteten
HTTP-Status verlangen; Curl22 benötigt zusätzlich einen HTTP-Fehlerstatus.
Die Erfolgsprüfung gilt für normale Primärbeobachtungen und `PASS`-Follow-ups,
auch optionale Follow-ups. Primäre und Follow-up-Schema-Version müssen
ganzzahlig1 sein, keine JSON-Booleans oder Fließkommazahlen. Strikte
Primär-Evidence benötigt zusätzlich einen ganzzahligen fehlgeschlagenen
Exit-Code außer0/22 mit bekannter Produzenten-Kategorie oder begrenzter
stderr-abgeleiteter Fehlerkategorie bei unbekannten/Signal-Ausgängen. Ihre
Commit-/Teilantwort-/Reset-/Follow-up-Bedingungen bleiben getrennt und zwingend.

## Geänderte Dateien und Tests

Geändert wurden `ci/checks/protocol/check_protocol_evidence.py`, die zweisprachige
Testing-/Evidence-Dokumentation und dieser gepaarte Record. Zwei bestehende
Positivbeobachtungen in
`tests/protocol_client/test_check_protocol_evidence.py` und
`tests/no_crs/test_no_crs_baseline.py` erhalten nur bereits vom Produzenten
geschriebene Abschlussmetadaten für ihre bestehende HTTP403-Ablehnung.
Am30.Oktober wurde keine Testdefinition oder Assertion ergänzt oder verändert.
Der Nachtrag vom1.November ergänzt die12 Methoden und die Factory für normale
Erfolgsbeobachtungen in derselben Protokollevidenz-Testdatei.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

## Sicherheitsauswirkung

Stärkt die Evidence-Integrität, ohne Authentifizierung, Isolation, Quality Gates
oder Scanner-Einstellungen zu ändern. Dies ist eine Konsistenzkorrektur,
keine authentifizierte Attestierung und kein behaupteter Connector-Sicherheits-
befund. Am30.Oktober wurden keine neuen negativen Regressionsfälle geschrieben.
Der Nachtrag vom1.November liefert nun die oben aufgeführten expliziten
Negativnachweise und gültigen Kontrollen.

## Dokumentation und Runtime-Evidenz

Das EN/DE-Paar `docs/testing-and-evidence` erklärt Transferabschlüsse,
HTTP-Ablehnungskompatibilität und Abschlusssemantik ohne bekannte Inhaltslänge.
Keine Live-Host-, HTTP2-/HTTP3-Transport- oder Connector-Lifecycle-Qualifikation
wurde erhoben.

## Nicht ausgeführte Prüfungen

Keine vollständige Runtime-Matrix, nativen Connector-Builds, Dependency-Audits
oder neue Runtime-Qualifikationskampagne. Die fokussierten Selbsttests
entsprechen dem Umfang dieses Python-Prüfers. Hosted CI/Sonar
benötigen eine veröffentlichte Revision und werden getrennt berichtet.
Das optionale lokale Gitleaks-Programm ist nicht verfügbar und wurde nicht
installiert. Der begrenzte Source-/Dokumentationsdiff wurde manuell auf neu
hinzugefügte Secrets geprüft.

## Einschränkungen und Restrisiko

Konsistente externe Beobachtungen werden dadurch nicht authentifiziert.
Bestehende Run-/Case-/Transaktions-/Stream- und Prüfsummenbindung bleibt nötig.
Der Parent behält seinen Framework-Pin bis zu einer separat autorisierten
Integration. Der übergeordnete Protokollparitäts-Workstream bleibt offen.

## Finaler Diff- und Review-Status

Nur aufgabeneigener Framework-Arbeitsbaum; keine Hauptcheckout-Änderung, kein
PR-Merge, History-Rewrite, Default-Branch-Push oder Parent-Gitlink-Update.
Finaler begrenzter Diff, Whitespace-Prüfung, unabhängiger Review und
revisionsgebundene Auslieferung werden vor Übergabe extern dokumentiert.
