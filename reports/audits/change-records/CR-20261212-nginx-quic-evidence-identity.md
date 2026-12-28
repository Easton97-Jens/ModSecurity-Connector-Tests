# Keep NGINX host connection numbers out of QUIC evidence

**Language:** English | [Deutsch](CR-20261212-nginx-quic-evidence-identity.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | CR-20261212-nginx-quic-evidence-identity |
| Date (UTC) | 2026-12-12 |
| Base revision | `6a0e4037c009ad9970676a0c2d4eec7809eb2a7e` |

## Motivation and problem statement

The projection must distinguish the process-local NGINX identifier
`nginx-<number>` from the QUIC connection identifier. Historical source inputs
Parent `dae4edfa` and Framework `b24dbe79` establish no current H3 qualification.

## Affected components and security boundaries

The Framework case projection and original packet receipt share the same validator boundary. Native packet data contributes only its verified metadata.

## Acceptance criteria

- Reopen each original H3 receipt and reproduce the canonical projection without the host number.
- Retain the original native event bytes and the hashed packet evidence.
- Keep the fallback, selection and evidence-mutation controls.

## Alternatives considered

The packet reader already verifies hashed identifiers. Retaining those original hashes avoids adding a new derived connection identity.

## Implementation decision

For verified NGINX QUIC evidence, leave the optional canonical field empty when its source is the NGINX host number. The retained native events still hold the original number. The validated packet bundle supplies the hashed QUIC metadata. The independent identifier checks continue to reject raw QUIC identifiers.

Integration maintenance extracts the protocol-semantic projection, downstream-protocol requirement and configuration-receipt completeness checks into small helpers. Their decisions and error order remain unchanged. The NGINX number pattern uses `\d` with `re.ASCII`, preserving the original ASCII-only match while addressing the two PR findings and the two existing complexity findings in this validator.

## Changed files and tests

Canonical No-CRS reader, NGINX protocol fixtures, inventory bindings and the generated specialist archive.

## Commands and results

Executed commands, logs, execution counts, timings and outcomes belong in external run artifacts. The technical contracts and acceptance criteria in this source document remain separate.

## Security impact

The canonical field accepts the existing QUIC identifier format. The projection avoids attributing an NGINX process-local number to QUIC.

## Documentation and runtime evidence

The original interface and packet evidence is from the exact published Parent and pinned Framework. The development readback records all eight projected cases. It does not update the original result or its acceptance status.

## Checks not run

A fresh integrated-pair H3 run requires the official pin. The proposed reader was verified against the retained source-matched originals.

## Limitations and residual risk

The current canonical executor covers eight of the 17 H3-specific catalogue cases. The extended preparation bundles retain separate admission and validation.

Exact CI, a Framework integration, the separate Parent pin and a fresh canonical H3 run are required for an official result.

## Final diff and review status

The change is limited to the bounded NGINX host identifier format and its regression coverage. The remaining fixtures use current selection counts and explicit connector identity.

The generated-file merge conflicts retain master's inventory selection and regenerate source bindings and the specialist archive with their existing generators. The additional validator refactoring changes no runtime inputs, selection policies or evidence requirements. Parent files, its Framework gitlink and MRTS sources remain unchanged.
