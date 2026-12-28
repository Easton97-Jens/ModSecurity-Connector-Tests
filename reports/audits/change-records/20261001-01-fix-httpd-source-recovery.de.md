# Change Record: Wiederherstellung gepinnter HTTPD-Quellen

**Sprache:** [English](20261001-01-fix-httpd-source-recovery.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | 20261001-01-fix-httpd-source-recovery |
| UTC-Datum | 2026-10-01 |
| Framework-Basisrevision | 9181dc77dfb0685d87fa109e6800dc6052d77cc9 |
| Issue oder Pull Request | [Framework PR #133](https://github.com/Easton97-Jens/ModSecurity-test-Framework/pull/133); externer Integrationsverbraucher: Parent PR #370 |

## Motivation und Problemstellung

Der kanonische Archiv-Endpunkt für HTTPD 2.4.68 liefert HTTP 404, während das
offizielle Apache-Archiv denselben Release mit der freigegebenen literalen
Prüfsumme vorhält. Der Framework-Apache-Preparer löschte zuvor ein bereits
geprüftes bereitgestelltes Archiv vor dem erneuten Zugriff auf die nicht
verfügbare URL. Dieser Framework-eigene Bezugsfehler blockiert den externen
Apache-Quellenbuild-Verbraucher im Parent.

## Betroffene Komponenten und Sicherheitsgrenzen

`ci/provisioning/prepare-apache-build.sh` besitzt die HTTPD-Grenze zwischen
Download und Extraktion. Netzwerk- und Cache-Bytes müssen die kanonische
geprüfte Quellidentität, erforderliche Prüfsumme, sichere Root-Begrenzung und
TLS-Prüfung erhalten. Gemeinsames Downloader-Verhalten, Upstream-Pins,
APR-util-Provenienz und MRTS bleiben unverändert.

## Akzeptanzkriterien

Freigegebene vorhandene HTTPD-Archive werden ohne Netzwerkzuschreibung erneut
geprüft; ein fehlendes Archiv darf ausschließlich nach direktem kanonischem
HTTP 404 vom selben offiziellen Archivdateinamen wiederhergestellt werden.
Andere Fehler bleiben blockierend. Literale und kanonische Metadatenprüfsummen
gehen der erneuten Prüfung der privaten Kopie und der Extraktion voraus.
Fokussierte Positiv-, Negativ- und Aufrufer-Regressionsprüfungen müssen bestehen;
Framework-Delivery-Prüfungen des exakten Heads bleiben von Host-Runtime-Abnahme
getrennt.

## Untersuchte Alternativen

Kanonische Pins zu ändern oder Prüfsummenmetadaten abzuschalten würde die
geprüfte Identität verändern oder die Validierung schwächen. Ein generischer
Fallback würde Vertrauensgrenzen anderer Komponenten erweitern. Framework-
Provisioner-Logik in den Parent zu kopieren würde die Repository-Zuständigkeit
verletzen. Die schmale Apache-HTTPD-Grenze vermeidet diese Änderungen.

## Implementierungsentscheidung

Das geprüfte Tupel bleibt unverändert und wird vor Cache-/Download-Operationen
validiert. Nur ein sicheres reguläres Archiv mit passender erforderlicher
literaler Prüfsumme wird wiederverwendet; jeder neue Download wird unabhängig
klassifiziert. Nur direktes kanonisches HTTP 404 erlaubt den offiziellen
Recovery-Endpunkt desselben Dateinamens. Cache-Wiederverwendung oder tatsächlicher
Transfer werden getrennt von der kanonischen Identität dokumentiert.
Metadatenprüfungen bleiben erhalten; vor der Extraktion wird das Archiv im
task-lokalen Build-Root eingefroren und erneut geprüft. APR- und APR-util-Bezug
bleiben unverändert.

## Geänderte Dateien und Tests

Apache-Preparer; fokussierte `tests/security_regression/test_httpd_source_recovery.py`;
nativer Make-Target und Lint-Einbindung; gepaarte `docs/development.md` /
`docs/development.de.md`; dieser gepaarte Change Record. Tests decken kanonische
und wiederhergestellte Downloads, Cache-Integrität, Fehlerklassifikation,
Provenienz-/Pfad-Grenzen, verpflichtende Metadaten und die produktive Aufrufkette
ab.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

## Sicherheitsauswirkung

Verfügbarkeitskorrektur an einer vorhandenen sicherheitsrelevanten Bezugsgrenze,
keine Remediation einer validierten remote ausnutzbaren Schwachstelle. Kein
Kontrollmechanismus wird unterdrückt. Erforderliche Negativprüfungen umfassen
unsichere Pfade, ersetzte Inhalte, veraltete Fehlerklassifikation, Nicht-404-
Fehler und abweichende Metadaten.

## Dokumentation und Runtime-Evidenz

Entwicklungsanleitung und dieser Change Record besitzen vollständige englische/
deutsche Partner. Diese Framework-Änderung erfasst keine Connector-Host-Runtime-
oder vollständige Lifecycle-Evidenz; externe Parent-Runtime-CI ist ein separater
Integrationsschritt. Keine Connector-Reife-Hochstufung wird behauptet.

## Nicht ausgeführte Prüfungen
Das vollständige lokale `make lint` enthält NGINX-spezifische Regressionen
außerhalb des aktuell vom Benutzer gewählten Umfangs; fokussierte Nicht-NGINX-
Targets werden ohne Abschwächung der CI verwendet. Vollständige Connector-
Runtime- und G1–G9-Kampagnen sind keine Framework-Abnahmeevidenz und bleiben
externe Parent-Verantwortung. Generierte Berichte bleiben unverändert. die
bereits im Parent-Profil verwendete sichere Einstellung `TAR_OPTIONS=--no-same-owner`
ermöglichte den dokumentierten Build-Retry. Kein Root-Worker- oder Runtime-
Berechtigungsworkaround wurde eingeführt.

## Einschränkungen und Restrisiko

Beide freigegebenen Upstream-Endpunkte können nicht verfügbar werden;
Nicht-404-Fehler bleiben blockierend. Cache-Wiederverwendung beweist keinen neuen
Transfer. Framework-Quellen, Tests und CI beweisen für sich nicht das
Host-Verhalten des externen Verbrauchers.

## Finaler Diff- und Review-Status
Finaler scoped Diff und Whitespace wurden geprüft; keine Änderungen
an Pins, gemeinsamem Downloader, APR-util, NGINX oder MRTS liegen vor. Separate
Framework-Commit-/Push-/PR-Delivery existiert mit PR #133. Der erste veröffentlichte
Head war `1dc8e3e29017fd8cb7f424ba127bc00cb8bc4695`;
Hosted-Checks liefen bei dieser Record-Aktualisierung noch; dieser Dokumentations-
Follow-up benötigt seine eigene frische Verifikation des exakten Heads. Externe
Parent-Integration bleibt ausstehend. Kein Merge
wurde durchgeführt. Nur task-eigene Framework-Änderungen werden gestaged;
Secrets, rohe Bodies oder unbegrenzte Logs werden hier nicht erfasst.
