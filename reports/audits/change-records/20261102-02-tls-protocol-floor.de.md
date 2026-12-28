# Change Record: explizite TLS-Protokolluntergrenze

**Sprache:** [English](20261102-02-tls-protocol-floor.md) | Deutsch

## Identität

| Feld | Wert |
| --- | --- |
| Change-ID | 20261102-02-tls-protocol-floor |
| UTC-Datum | 2026-11-02 |
| Framework-Basisrevision | `f11d4617ff98ad615c72c1b6672fc386394db41e` |
| Issue oder Pull Request | GitHub-CodeQL-Meldungen #17–#21; Kandidaten-PR beim Entwurf dieses Records noch nicht erstellt |

## Motivation und Problemstellung

Die fünf verbleibenden offenen `py/insecure-protocol`-Meldungen betreffen SSL-Kontexte ohne explizite Protokolluntergrenze. Frühere Prüfungen des tatsächlichen Hosts wiesen altes TLS bereits durch Plattformvorgaben ab. Diese Änderung legt einen expliziten Quellvertrag fest; sie behauptet keinen zuvor ausnutzbaren alten Handshake auf diesem Host.

## Betroffene Komponenten und Sicherheitsgrenzen

Die Grenze umfasst zwei Framework-eigene HAProxy-Harness-Clientkontexte und drei Serverkontexte von Loopback-Fixtures. Clients behalten CA-Prüfung und Hostnamenprüfung. Parent-Produktquellen und Framework-Gitlink bleiben unverändert; MRTS bleibt `default_read_only`. Frühere einzelne Meldungseinstufungen bleiben unangetastet.

## Akzeptanzkriterien

Alle fünf tatsächlichen Kontexte verlangen explizit TLS 1.2, behalten ihre unbeschränkte Obergrenze und unterstützen TLS 1.2/1.3. Die tatsächlichen Kontexte müssen TLS 1.0/1.1 abweisen, nachdem permissive Peers diese Protokolle als Positivkontrolle erfolgreich ausgehandelt haben. Clients müssen falsche Hostnamen und nicht vertrauenswürdige Zertifikate abweisen. Die eigenständige native Clientkopie sowie bestehende tatsächliche Loopback-/Kindprozesskontrollen bleiben nutzbar. Native Metadaten, Dokumentation, Sicherheitsverträge, unabhängiges Review und Hosted-Prüfungen des exakten Heads müssen bestehen. Unverändertes natives CodeQL muss die fünf betroffenen Ergebnisse weglassen und die übrigen Rohergebnisse erhalten. Die Schließung auf Master benötigt gesondert autorisierte Integration und anschließende Analyse.

## Untersuchte Alternativen

Die Abhängigkeit von aktuellen OpenSSL-Vorgaben lässt den Quellvertrag implizit. Dismissal, Unterdrückung, Ausschlüsse oder abgeschwächte Abfragen setzen die gewünschte Korrektur nicht um. Ein gemeinsam importiertes Kontextmodul würde den Vertrag der eigenständigen Quellkopie des nativen Clients verletzen. Eine TLS-1.2-Obergrenze würde TLS 1.3 unnötig deaktivieren. Fünf kleine lokale Kontextfabriken vermeiden diese Änderungen.

## Implementierungsentscheidung

Jeden bestehenden Konstruktor in eine lokale Fabrik auslagern, `context.minimum_version = ssl.TLSVersion.TLSv1_2` setzen und die Fabrik an der bisherigen Laufzeit-Aufrufstelle nutzen. Zertifikatladen, CA-Prüfung, Hostnamenprüfung, Socket-Behandlung und strikte EOF-Behandlung bleiben erhalten. Keine Obergrenze setzen und keinen externen Import in den kopierten nativen Client einführen.

Die Regression nutzt echte `ssl.MemoryBIO`-Peers und tatsächliche Anwendungsbytes mit begrenzter Handshake-Schleife. Bewusst permissive alte Peers existieren ausschließlich in socketfreien Positivkontrollen; die tatsächlich geprüften Kontexte werden niemals abgeschwächt. Nicht verfügbare alte Kontrollen scheitern explizit. Die verpflichtende CI-Ausführung behandelt jeden Skip als blockiert.

Das gewählte [CodeQL-SSL-Modell](https://github.com/github/codeql/blob/6e9f9e38390175c41b99070a423c875f450759ca/python/ql/src/Security/CWE-327/Ssl.qll#L130) modelliert diese Mindestversionszuweisung als Protokollbeschränkung. Diese Quellmodellevidenz benötigt weiterhin die Scannerbestätigung am exakten Kandidaten.

## Geänderte Dateien und Tests

- `connector_suite/adapters/haproxy/harness/i12_companion_host.py` und `i12_native_sequences.py`: explizite Fabriken für geprüfte Clientkontexte, die die tatsächlichen Pfade verwenden.
- `connector_suite/modsecurity_connector_tests/test_envoy_transport_hardening_contract.py`, `test_haproxy_htx_transaction_id.py` und `test_haproxy_i12_companion_host.py`: explizite Serverkontextfabriken für bestehende Fixtures. Die Kindprozess-Assertion des Companions ermittelt ihr erwartetes Skript über den bestehenden Auswahlvertrag `source_path` statt über einen veralteten Parent-Pfad.
- `tests/security_regression/test_tls_protocol_floor.py`: sieben Methoden, 32 expandierte Szenarien: fünf Quell-Untergrenzenprüfungen, zwei alte Positivkontrollen, zehn Abweisungen alter Protokolle, zehn moderne Positivkontrollen, vier negative clientseitige Zertifikats-/Hostnamenprüfungen und eine isolierte Prüfung der eigenständigen Kopie. Ausnahmen alter Positivkontrollen lassen den Test direkt scheitern; Subtest-Metadaten kennzeichnen eine nicht verfügbare Kontrolle als `BLOCKED`. Keine Ausnahme wird in PASS oder Skip umgewandelt.
- `.github/workflows/ci-findings-regressions.yml`: betroffene Pfade aufnehmen und die neue Regression zusammen mit drei bestehenden tatsächlichen Loopback-/Kindprozesskontrollen ohne zulässige Skips ausführen. Scanner-Abfragen, Kategorien, Ausschlüsse und Berechtigungen bleiben unverändert.
- Native Generatoren aktualisieren genau drei Inventar-Quellhashes, ergänzen sieben archivierte Definitionen (7.966 auf 7.973) und aktualisieren Quell-/Aufrufermetadaten der Migration. Alle Fall-IDs und Selektoren bleiben unverändert: Standard 100 Fälle/80 Ausführungen, optional 2.586/1.140 und 1.993 ursprüngliche IDs erhalten.

Die Subprozessargumente der Komponenten-Zertifikatshilfe rufen nun das installierte `openssl` direkt auf, passend zu den benachbarten Envoy-/HTX-Fixture-Hilfen. Shell-Prüfungen verwenden direkte native Befehle; keine Toolinstallation oder Authentifizierungsänderung wird eingeführt. Folgeprüfungen müssen den exakten resultierenden Head qualifizieren.

Der tatsächliche Client-Unterprozess erzwingt zusätzlich die feste zugelassene Speicherwurzel des Harnesses. CI verwendet eine private, laufbezogene `I12_TEST_ROOT` darunter, mit umask 077 erstellt, statt ihrer anderen Runner-Temporärwurzel. Ein negativer Direktaufruf mit einem Verzeichnis außerhalb der Grenze scheitert vor Capture-I/O; Quellpfad-/Zulassungsprüfungen bleiben erhalten. Prüfungen des finalen Heads müssen den gesamten Schritt abschließen.

## Befehle und Ergebnisse

Ausgeführte Befehle, Protokolle, Ausführungszahlen, Laufzeiten und Ergebnisse gehören zu den externen Laufartefakten. Die technischen Verträge und Akzeptanzkriterien dieses Quelldokuments bleiben davon getrennt.

- `make check-documentation check-canonical-common-pins check-canonical-python-pins check-canonical-workflow-pins check-canonical-crs-contract-pins`

## Sicherheitsauswirkung

Die fünf ursprünglichen Kontextpfade verbieten nun explizit Protokollversionen unter TLS 1.2. Die tatsächlichen Fabriken werden gegen beide alten Versionen geprüft; permissive Kontrollen belegen, dass der Fehler nicht nur fehlende Plattformunterstützung ist. Erfolgreiches TLS 1.2/1.3 und die unveränderte Obergrenze decken moderne Kompatibilität ab. Falsche Hostnamen und Zertifikate einer anderen Autorität werden weiterhin von beiden Clients abgewiesen. Kein produktives Sicherheitsniveau, keine Authentifizierungsanforderung und keine Scannerkontrolle wird reduziert.

## Dokumentation und Runtime-Evidenz

Dieses EN/DE-Paar bildet die lesergerichtete Dokumentationsänderung. Evidenz umfasst begrenzte echte TLS-Aushandlung im Speicher, tatsächliche geprüfte Loopback-Anfragen und einen echten Kindprozess; dies sind Framework-Komponentenprüfungen. Sie belegen keine historische I12-Qualifikation, Connector-Promotion oder vollständige Connector-Kampagne. Parent-Gitlink unverändert; MRTS bleibt im Task nur lesend. Kein Meldungs-Dismissal und keine Master-Integration werden vorgenommen.

## Nicht ausgeführte Prüfungen

Die vollständige historische I12-Kampagne liegt außerhalb dieser angefragten Änderung an fünf Kontexten. Das vollständige ältere pytest-Modul wird wegen lokal fehlendem pytest nicht als bestanden bezeichnet; quellenspezifische unittest-, Protokoll-/Kopie- und tatsächliche Loopback-/Kindprozesskontrollen liefern ausgewählte lokale Evidenz. Hosted-CI/CodeQL/Sonar des exakten Heads sind vor Commit ausstehend; Endergebnisse gehören in PR und externe Lifecycle-Evidenz.

## Einschränkungen und Restrisiko

Lokales Python ist 3.14.4; der CI-Pin ist 3.14.8. Lokale Prüfungen ersetzen keine Hosted-Prüfungen des exakten Heads. Ein CodeQL-kompatibles Quellmuster beweist allein kein Verschwinden: Unverändertes Kandidaten-SARIF muss mit identischen Regeln und gleichem Umfang verglichen werden. Branch-Evidenz und Meldungszustand auf Master bleiben getrennt; automatisches `Fixed` erfordert gesondert autorisierten Merge und erfolgreichen Master-Scan. Kein ausnutzbarer alter Handshake und keine vollständige Laufzeitqualifikation werden behauptet.

## Finaler Diff- und Review-Status
Quell-, Test-, Workflow- und generierte Änderungen sind auf diese Korrektur begrenzt. Unabhängiges Review fand keinen konkreten Bypass/Verhaltensfehler; Commit und Hosted-Lifecycle verbleiben zum abschließenden Abgleich. Dieser Record enthält keine Secrets, privaten Zertifikatschlüssel, Zugangsdaten, rohen Anfrage-/Antwortinhalte oder vollständigen Logs.
