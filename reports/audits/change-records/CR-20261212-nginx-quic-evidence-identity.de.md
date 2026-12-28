# NGINX-Verbindungsnummern aus der QUIC-Projektion heraushalten

**Sprache:** [English](CR-20261212-nginx-quic-evidence-identity.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | CR-20261212-nginx-quic-evidence-identity |
| Datum (UTC) | 2026-12-12 |
| Basis-Revision | `6a0e4037c009ad9970676a0c2d4eec7809eb2a7e` |

## Motivation und Problemstellung

Die Projektion muss die prozesslokale NGINX-Nummer `nginx-<number>` von der
QUIC-Verbindungskennung unterscheiden. Die historischen Quellinputs Parent
`dae4edfa` und Framework `b24dbe79` begründen keine aktuelle H3-Qualifikation.

## Betroffene Komponenten und Sicherheitsgrenzen

Die Framework-Fallprojektion verwendet die belegten originalen Paketmetadaten. Die Prüfung umfasst die Verbindung zwischen Originalbeleg und Fallzeile.

## Akzeptanzkriterien

- Jedes H3-Original erneut öffnen und die kanonische Projektion ohne Hostnummer bestätigen.
- Native Originalereignisse und gehashte Paketbelege erhalten.
- Negativkontrollen zu Fallback, Auswahl und Belegänderungen erhalten.

## Untersuchte Alternativen

Der Paketleser prüft bereits gehashte Kennungen. Diese Originalwerte genügen für die bestehende QUIC-Evidenz.

## Implementierungsentscheidung

Bei verifizierter NGINX-QUIC-Evidenz bleibt das optionale kanonische Feld leer, wenn sein Ursprung die NGINX-Hostnummer ist. Die behaltenen nativen Ereignisse enthalten die ursprüngliche Nummer. Das validierte Paketbündel liefert gehashte QUIC-Metadaten. Die unabhängigen Kennungsprüfungen verwerfen weiterhin rohe QUIC-Kennungen.

Die Integrationspflege lagert die Projektion der Protokollsemantik, die Downstream-Protokollanforderung und die Vollständigkeitsprüfung von Konfigurationsbelegen in kleine Helper aus. Entscheidungen und Fehlerreihenfolge bleiben erhalten. Das Muster für NGINX-Nummern verwendet `\d` mit `re.ASCII` und erhält damit die ursprüngliche Beschränkung auf ASCII-Ziffern. Dies adressiert die zwei PR-Befunde und die zwei vorhandenen Komplexitätsbefunde in diesem Validator.

## Geänderte Dateien und Tests

Kanonischer No-CRS-Leser, NGINX-Protokoll-Fixtures, Inventarbindungen und generiertes Spezialtestarchiv.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

## Sicherheitsauswirkung

Das kanonische Feld verwendet das bestehende Format für QUIC-Kennungen. Die Projektion behandelt die prozesslokale NGINX-Nummer als Hostmetadatum.

## Dokumentation und Runtime-Evidenz

Client-, Host- und Paketoriginale stammen vom exakten veröffentlichten Parent mit gepinntem Framework. Der Entwicklungsleser bestätigt acht projizierte Fallzeilen. Das ursprüngliche Paket und sein Abnahmestatus bleiben erhalten.

## Nicht ausgeführte Prüfungen

Ein H3-Vollauf auf dem final integrierten Paar benötigt den offiziellen Pin. Der vorgeschlagene Leser wurde anhand der vorhandenen quellgebundenen Originale geprüft.

## Einschränkungen und Restrisiko

Der aktuelle kanonische Runner deckt acht der 17 H3-spezifischen Katalogfälle ab. Die Prüfungen der erweiterten Vorbereitungsbelege folgen ihrem eigenen Vertrag.

Für das offizielle Ergebnis stehen exakte CI, Framework-Integration, der separate Parent-Pin und ein frischer kanonischer H3-Lauf aus.

## Finaler Diff- und Review-Status

Die Änderung ist auf das begrenzte NGINX-Hostnummerformat und die zugehörigen Regressionen zugeschnitten. Die übrigen Fixtures verwenden aktuelle Auswahlzahlen und eine explizite Connector-Identität.

Die Konflikte in generierten Dateien wurden durch Erhalt der Inventarauswahl aus master und Neuerzeugung von Quellenbindungen und Spezialarchiv mit den bestehenden Generatoren gelöst. Die zusätzliche Validator-Umstrukturierung verändert weder Runtime-Eingaben noch Auswahlregeln oder Evidenzanforderungen. Parent-Dateien, dessen Framework-Gitlink und MRTS-Quellen bleiben unverändert.
