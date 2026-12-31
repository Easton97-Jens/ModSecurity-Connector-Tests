# Change Record: CR-20261230-ci-origin-contracts

**Language:** English | [Deutsch](CR-20261230-ci-origin-contracts.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | CR-20261230-ci-origin-contracts |
| Date (UTC) | 2026-12-30 |
| Base revision | `df014d3b0c6da8a3a06de2eaffbe4319b67fc59a` |

## Motivation and problem statement

The independent Parent uses its new repository identity, workflow-owned analysis support and `main`. Existing CI contracts still describe the earlier source layout. Generated German source documents also lack the companion notice required by the existing bilingual check.

## Affected components and security boundaries

Framework-owned workflow inspection, copied pin fixtures, CI regression contracts and source documentation generation change. The Parent synchronizer is a separate dependency. MRTS remains read-only and uninitialized.

## Acceptance criteria

Recognize the two complete fixed repository identities, retain exact immutable pins and closed workflow admission, and verify the current analysis project bindings and token boundaries. Restore the required German notice through the generator. Preserve automatic test selection and all independent analysis gates.

## Alternatives considered

Keep the existing validators and update their source models. Copying an older complete test snapshot would lose later Go-version and repository-identity regressions. Disabling token checks or accepting arbitrary same-owner actions would lose the intended boundary.

## Implementation decision

Adopt the prepared Sonar controls selectively. Bind complete normalized workflows only after semantic checks and an independent owner-rendered source comparison. Native scanner admission requires its complete fixed step in the exact native workflow and job; other token-bearing roles retain the existing frozen contract. Copied support pins track ordinary integration revisions while frozen provider pins remain separate. Apply the German companion notice as reader-facing content so an existing output is refreshed when the notice is absent.

## Changed files and tests

Changes cover `workflow_sources.py`, its adapter regressions, the CI-security and pin-synchronizer contracts, the copied SHA fixture, the case-matrix generator and its regressions. Owner-generated source documents and inventory/archive bindings are regenerated when affected. This record is maintained as an English/German pair.

## Commands and results

Focused Sonar and maintenance contracts, the complete CI-security contracts, every pin-synchronizer method, workflow-source regressions, generator regressions, complete Parent bilingual/link checks and Framework record checks pass in the private native test area. Pin methods retain the active host secret hook; only interrupted fixture commits receive a larger bounded deadline. Generated source documents and owner inventory/archive bindings are produced by their owners without changing automatic selection. Final selected-source secrets, paired record/link checks and working-diff checks pass. Pinned Ruff introduces no new diagnostics; unchanged baseline diagnostics remain. Hosted current-head checks are required after publication. Logs and receipts stay external.

## Security impact

The native scanner is admitted as exact reviewed data, including its provider, environment, settings source, project and SCM arguments. Duplicate scanners, changed providers, extra environment fields, altered arguments and wrong workflow/job identities are rejected. Parent project allowlists, same-repository guards, late credentials, source scope and Quality Gates remain required.

## Documentation and runtime evidence

Generated documentation describes source definitions only. It contains no measured run results and does not establish connector host support. Parent documentation and its dedicated Framework handoff are separate delivery units.

## Checks not run

Hosted checks require the published commit and will run for its exact head. Connector runtime, transport, sanitizer and release checks are outside this Framework maintenance change.

## Limitations and residual risk

Parent integration requires its separately reviewed synchronizer correction, official Framework main selection and exact candidate checks. Passing static workflow inspection does not prove execution of every native analysis target or production readiness.

## Final diff and review status

The scoped source and generated outputs pass native final admission. Delivery uses a separate Framework PR; exact-head hosted checks must pass before integration. No Parent gitlink or MRTS change is part of this Framework commit.
