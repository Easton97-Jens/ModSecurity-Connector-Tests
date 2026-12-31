# Change Record: CR-20261231-sonar-pinned-haproxy-patch

**Sprache:** [English](CR-20261231-sonar-pinned-haproxy-patch.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | CR-20261231-sonar-pinned-haproxy-patch |
| Datum (UTC) | 2026-12-31 |
| Basisrevision | `7cc749c69a17e482e895931a66ebaae25089af0b` |

## Motivation und Problemstellung

Die native Sonar-Analyse des HAProxy-HTX-Ziels verlangt, dass jede kompilierte Upstream-Quelle ihrer gepinnten Archivdatei entspricht. Die Parent-Änderung für zurückgehaltene Uploads patcht 39 HAProxy-Dateien absichtlich. Deshalb bricht diese Analyse vor dem Scan ab.

## Betroffene Komponenten und Sicherheitsgrenzen

Die workflow-eigenen Nutzdaten `build-target.py` und `validate.py` ändern sich, zusammen mit den daraus abgeleiteten Prüfsummen. Der HTX-Versionsvertrag des Parents bleibt die einzige Quelle für die Prüfsummen von Archiv, Patch und Dateien. MRTS bleibt unverändert.

## Akzeptanzkriterien

Eine Quelle ohne gepinnten Patch-Eintrag muss weiterhin ihrer Archivdatei entsprechen. Eine Quelle mit Eintrag wird nur zugelassen, wenn die Archivdatei die gepinnte Prüfsumme `before` und die kompilierte Datei die gepinnte Prüfsumme `after` hat. Jede andere Kombination wird abgelehnt.

## Untersuchte Alternativen

Den Vergleich für das HTX-Ziel auszulassen oder trotz des roten Checks zu mergen, würde die Herkunftsprüfung für alle HAProxy-Quellen entfernen.

## Implementierungsentscheidung

Builder und Validator wenden dieselbe Regel unabhängig voneinander an. Der Validator liest das Archiv erneut und vertraut dem Beleg des Builders nicht. Der Aufbau des Belegs bleibt gleich.

## Geänderte Dateien und Tests

Es ändern sich der Nutzdatentransport in `sonarqube.yml`, die geprüfte Vertragsprüfsumme und alle exakten Verwender dieser Prüfsumme. Zwei neue Tests decken zugelassene und abgelehnte Quellen in beiden Programmen ab. Inventarbindungen und Testarchiv wurden mit ihren Werkzeugen neu erzeugt.

## Befehle und Ergebnisse

- `python -m unittest modsecurity_connector_tests.test_sonar_native_security`: 13 Tests bestehen.
- Mit dem echten Archiv von HAProxy 3.2.29 und dem Parent-Patch lassen beide Programme alle 226 Dateien in `src/*.c` zu, davon 28 gepatchte. Mit dem Vertrag des aktuellen Parent-`main` werden die gepatchten Quellen weiterhin abgelehnt.
- Die übrigen Module zu Sonar-Nutzdaten, Workflow-Quellen und kanonischen Pins liefern dieselben Ergebnisse wie die Basis. Ausgenommen ist der unten beschriebene Test zur Parent-Übergabe.

## Sicherheitsauswirkung

Die Prüfung bleibt verpflichtend. Die zugelassene Abweichung ist auf exakte Dateiprüfsummen im Parent-Vertrag begrenzt, der bereits die Archivprüfsumme festlegt. Ein anderes Patch-Ergebnis braucht eine geprüfte Vertragsänderung.

## Dokumentation und Runtime-Evidenz

Dieser Nachweis beschreibt CI-Verhalten. Es wurden keine Laufzeitbelege erhoben oder behauptet.

## Nicht ausgeführte Prüfungen

Der vollständige native HTX-Build mit Scan lief nicht lokal. Er läuft nach dem Submodul-Update in der Parent-CI.

## Einschränkungen und Restrisiko

`test_ci_security_workflows.py` legt den geprüften Inhalt beider Sonar-Workflows des Parents fest. Ein Folge-Pull-Request setzt diese zwei Prüfsummen auf den Inhalt des Submodul-Updates im Parent.

Auch der Parent speichert die geprüfte Vertragsprüfsumme. `test_sonar_support_bootstrap_identities_match_the_canonical_sources` schlägt deshalb gegen den aktuellen Parent fehl, bis dessen Submodul-Update die neue Prüfsumme übernimmt. Die Regel gilt für kompilierte Quelldateien. Gepatchte Header prüft der Parent-Producer beim Anwenden des Patches.

## Finaler Diff- und Review-Status

Die Lieferung erfolgt über einen eigenen Framework-Pull-Request. Gitlink und Prüfsummen des Parents folgen in einem eigenen Parent-Pull-Request.
