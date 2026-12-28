# Change Record

**Sprache:** [English](20261102-01-framework-python315-source-bootstrap.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | 20261102-01-framework-python315-source-bootstrap |
| UTC-Datum | 2026-11-02 |
| Framework-Basisrevision | `91145b7ba721bdec4e89af754cf40bf496fd2a08` |
| Issue oder Pull Request | Lokale Implementierungsübergabe; bei Vorbereitung noch kein Migrations-PR erstellt |

## Motivation und Problemstellung
Framework-Interpreter und geplanter Patch-Updater wechseln von CPython 3.14 auf
3.15; der vertrauenswürdige OSV-Basis-Bootstrap bleibt erhalten. Für offizielles
PyYAML 6.0.3 fehlt ein geprüftes CP315-Wheel;
Der Nutzer autorisierte den Build des verifizierten offiziellen Quellcodes
anstelle eines inoffiziellen Wheels.

## Betroffene Komponenten und Sicherheitsgrenzen

Betroffen sind kanonische Python-/PyYAML-Pins, generierte Selektor-/Lock-Ansichten,
Installer, Build-Tool-Lock, Updater-Workflows, exakte Sicherheitsverträge,
Validierungs-Snapshots, Analyse-Baselines und gepaarte Dokumentation. Build-
Backend-Ausführung bleibt von Runtime-Installation und geerbten Credentials
getrennt. OSV führt ausschließlich Bootstrap-Code der vertrauenswürdigen Basis
aus. Parent-Gitlink und Connector-Runtime liegen außerhalb dieses Records;
MRTS bleibt schreibgeschützt behandelt.

## Akzeptanzkriterien

Kanonischer Selektor und Updater akzeptieren nur stabile ASCII-Patchversionen
von CPython 3.15. Kandidat, Runtime und feste Publisher-Identität stimmen überein.
Der Quellbuild verifiziert offizielle Quellen und vier exakte Build-Wheels,
baut offline ohne LibYAML, installiert nur PyYAML und besteht die
Abhängigkeitsprüfungen. OSV erlaubt historische binäre Bootstraps nur für die
exakten gepinnten SHA-/Versionspaare; aktuelle Basen verwenden ihren
vertrauenswürdigen Helper. Snapshot-Validierung enthält alle neuen
Hash-gebundenen Installer-Eingaben. Die Dokumentation trennt lokale Prüfungen,
tatsächliche 3.15-Quellbuilds, Advisory-Momentaufnahmen und nicht ausgeführte
gehostete Validierung.

## Untersuchte Alternativen

3.14 beizubehalten erfüllt den Migrationsauftrag nicht. Floating-Versionen,
inoffizielle CP315-Wheels, ungepinnte Build-Tools, indexbasierte Build-Isolation
oder Bootstrap-Code vom PR-Head würden die Provenienz schwächen. Der verifizierte
Quellbuild mit expliziten isolierten Build-Abhängigkeiten erfüllt den Umfang.

## Implementierungsentscheidung

Der argumentlose Shell-Installer delegiert an einen Standardbibliothek-Python-
Helper. Offizielles Quellarchiv und vier geprüfte reine Python-Build-Wheels
werden vor der Verwendung SHA-256-verifiziert. Eine temporäre venv baut ein
reines PyYAML-Wheel ohne LibYAML; Build und Installation laufen mit bereinigter
Umgebung, ohne Index und ohne Abhängigkeitsauflösung. Das lokal gebaute Wheel
erhält vor der Runtime-Installation einen Hash-Lock. Build-Tools bleiben
außerhalb der Runtime. Ziele müssen eine venv oder das verifizierte
setup-python-Präfix von GitHub Actions sein. Temporäre Ausgaben und Wheel-/Hash-
Locks bleiben im externen Runner-/Build-Temporärspeicher und werden beim
Verlassen entfernt. Historische Wheel-Installationen bleiben unterstützt.

OSV erhält ausschließlich `f73f8842f45318e2df8aff1d31855eeb7c20a22f` / `3.13.14`
und `91145b7ba721bdec4e89af754cf40bf496fd2a08` / `3.14.10` und `68ca7b411db12ed96ee6208aa792b43e8043470c` / `3.14.10` und `ff7cae78e085e179950c4b871bbf1d5327c69069` / `3.14.10`. Nur das erste Tupel
darf eine fehlende Datei ersetzen. Andere Basen benötigen strikt 3.15 und ihren
ausgecheckten zentralen Helper; fehlende Helper lösen keinen Ersatzpfad aus.
Beide historischen Env-Zuordnungen und das bedingte Programm sind reviewgebunden.

## Geänderte Dateien und Tests

Die Implementierung umfasst `ci/lib/common.sh`, `.python-version`,
`requirements-ci.lock`, `ci/pyyaml-build-tools.lock.json`, zentrale Shell-/Python-
Installer, kanonische Python-/Workflow-Synchronisierer, Python-Updater,
Workflow-Tool-Snapshot-Eingaben, CI-Workflows/-Sicherheitsprüfer und Analyse-
Konfiguration. Tests prüfen strikte Versionsgrammatik, Metadaten/Readiness,
Quell-/Hash-/Build-Isolation, zugelassene Ziele, einzeln manipulierte Bootstrap-
Eingaben, historische Pfade, bösartige Workflow-Änderungen und vorgeschlagene
Bäume. Beide gepflegten englisch/deutschen Sicherheitsleitfäden wurden angepasst.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

## Sicherheitsauswirkung

Es wird keine Schwachstellenbehebung behauptet. Die Migration erhält
unveränderliche Pins, Prüfsummen, begrenzte Veröffentlichungspfade/-Rechte und
Trusted-Base-Ausführung. Quellbuilds ergänzen Backend-Ausführung; verifizierte
Artefakte, isolierte Build-Tools, bereinigte Umgebung und Offline-Build/-Install
begrenzen diese Oberfläche. Tests weisen manipulierte Hashes, historische
Identitäten, Helper-Befehle und Bootstrap-Reihenfolgen zurück.

## Dokumentation und Runtime-Evidenz

Beide Sprachpaare von `docs/security/ci-security-tooling` und
`docs/github-actions-workflow-security` dokumentieren 3.15, Build-Grenzen,
historische Ausnahmen und Scanabdeckung. Tatsächliche Quellbuild-Evidenz unter
3.15.2 bleibt von Contract-Test-Evidenz unter 3.14 getrennt. Connector-Host-
Runtime- oder Produktionsreife-Evidenz wurde nicht erhoben.

## Nicht ausgeführte Prüfungen
Gehostete CI, veröffentlichte Migrations-PR-Prüfungen und Quality Gates waren
bei dieser lokalen Übergabe nicht ausgeführt. Vollständige Repository-Integration bleibt bis zu frischer Evidenz Sache
des Koordinators; Connector-Runtime-Suiten und MRTS-Ausführung waren für diese
Framework-Änderung nicht erforderlich.

Lokales Pyright war mangels installiertem Node-Executable nicht ausführbar; der unverändert gepinnte gehostete Node-/Pyright-Pfad bleibt erforderlich. Ein optionales vollständiges Provenienz-Regressionsmodul zeigte einen bestehenden ModSecurity-Release-Listen-Fixture-Widerspruch außerhalb dieser Python-Migration;

FIFO-Child-Startup-Readiness und Ablehnung der FIFO sind getrennte Anforderungen.
Timeout- und Ablehnungsgrenzen bleiben unverändert. Lokale und gehostete
Prüfungen benötigen eigene externe Laufartefakte.

## Einschränkungen und Restrisiko

Der OSV-Workflow scannt derzeit zwei benannte Manifeste und erkennt den
benutzerdefinierten JSON-Build-Tool-Lock nicht automatisch. Die manuelle Abfrage
exakter Versionen ist eine Advisory-Momentaufnahme und keine laufende Workflow-
Scanabdeckung. Ein Build geprüfter Quellen führt zusätzlichen Code aus und
belegt weder zukünftige Artefaktverfügbarkeit noch Schwachstellenfreiheit.
Tatsächliche gehostete Actions-setup-python-Ausführung und Publisher-Verhalten
benötigen nachfolgende CI-Evidenz.

## Finaler Diff- und Review-Status

Der unstaged Implementierungsdiff und Whitespace wurden lokal geprüft. Der
Dokumentations-/Contract-Worker führte weder breites Staging noch Git-Delivery
aus. Credentials oder sensible Rohlogs sind nicht enthalten. Dieser Record ist
eine lokale Übergabe und keine Behauptung abgeschlossener PR-/CI-/Merge-Arbeit.
Der Koordinator verantwortet integriertes Review, Dokumentationsprüfungen und
Delivery-Status.
