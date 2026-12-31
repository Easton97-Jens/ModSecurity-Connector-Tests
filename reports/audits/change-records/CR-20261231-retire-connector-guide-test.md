# Change record: CR-20261231-retire-connector-guide-test

**Language:** English | [Deutsch](CR-20261231-retire-connector-guide-test.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | CR-20261231-retire-connector-guide-test |
| UTC date | 2026-12-31 |
| Framework base revision | `7cc749c69a17e482e895931a66ebaae25089af0b` |
| Issue or pull request | None at the time of writing |

## Motivation and problem statement

The Parent wants to delete `scripts/generate_connector_guides.py`. Nothing runs that generator any more; only this Framework test loads it. The Parent also renames its default branch from `master` to `main` in its policies, which changes the digests that this repository pins.

## Affected components and security boundaries

`connector_suite/` test selection and `.codex/inheritance-manifest.toml`. No security boundary is affected.

## Acceptance criteria

The Parent can delete the generator without a failing Framework target. The archive check passes. The inherited digests match the updated Parent policies.

## Alternatives considered

Keeping the test would keep an unused generator alive. Skipping it when the script is missing would hide a real loss of source.

## Implementation decision

Remove the test, its `check-connector-guides` make target, and its source-map entry, and regenerate the test archive. The frozen migration baseline keeps its historical entry. The digests were written by the Parent's own update tool.

## Changed files and tests

`connector_suite/connector.mk`, `connector_suite/source-map.json`, the generated test archive, the source digest in `connector_suite/config/testing/active-cases.json`, `.codex/inheritance-manifest.toml`, and this record pair changed; `connector_suite/modsecurity_connector_tests/test_connector_guides.py` was removed. `test_compiler_guides.py` still covers the guides that the Parent publishes.

## Commands and results

| Command | Exit code | Concise result | Run ID or approved evidence path |
| --- | --- | --- | --- |
| `python connector_suite/modsecurity_connector_ci/tools/update-test-archive.py` | 0 | archive regenerated | None |
| `python connector_suite/modsecurity_connector_ci/tools/update-test-archive.py --check` | 0 | archive current | None |
| `python -P connector_suite/modsecurity_connector_ci/tools/update-inventory-bindings.py --check` | 0 | bindings verified after `--apply` | None |
| `python .codex/bin/update-codex-inheritance.py --target framework --write` (Parent) | 0 | eight digests updated | None |

## Security impact

No security remediation was performed and no security behavior changes.

## Documentation and runtime evidence

This record pair is the only documentation change. No runtime evidence was collected.

## Checks not run

Host runtime tests: the change touches no runtime path.

## Limitations and residual risk

The digests match only after the Parent change with the renamed branch is merged. Until then the Parent's local inheritance validator reports a difference; no workflow runs it.

## Final diff and review status

The diff was reviewed for scope, whitespace, and secrets. It awaits review as a draft pull request.
