# Change Record: CR-20261231-active-common-code-only

**Language:** English | [Deutsch](CR-20261231-active-common-code-only.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | CR-20261231-active-common-code-only |
| Date (UTC) | 2026-12-31 |
| Base revision | `ecce3d114adc153872e4dc9674d05bed4f95a30e` |

## Motivation and problem statement

The connector repository keeps only code in `common` that a connector uses. The Framework still required and tested modules that no connector calls, so they could not be removed.

## Affected components and security boundaries

Common contract checks, the Common helper smoke, the C standard checks of three connectors, and the active test inventory. No security boundary is weakened: the policy checks for remote rules, limits, and payload-free events stay.

## Acceptance criteria

The changed checks pass against the connector revision with the unused modules and against the revision without them.

## Alternatives considered

Guarding each module with `__has_include` would keep tests for code that nobody uses.

## Implementation decision

- The checks no longer require the unused modules, the C++ wrappers, or the helper functions without a caller.
- The smoke builds the late P4 abort event itself, so all checks of the JSON writer stay.
- `connector_source_paths` drops the 35 unused product files.
- Two smoke expectations were outdated and failed on the base as well: an oversized header now maps to 431, and an unsafe client transaction ID is replaced by the fallback ID.

## Changed files and tests

`check-common-helpers.sh`, `check-common-sdk-contract.py`, `check-adapter-contracts.py`, `check-build-contracts.py`, `check-origin-governance.py`, the C standard checks of Apache, NGINX, and HAProxy, the catalog smokes, `test_remote_rules_disabled.py`, `generate-common-docs.py`, the common-structure action, `active-cases.json`, and the generated test archive.

## Commands and results

- The 13 affected checks were run with the base Framework and with this change, each against connector `main`, and with this change against the reduced `common`. The helper smoke failed before and passes now. All others give the same result as the base.
- `update-inventory-bindings.py --apply` and `update-test-archive.py`: inventory verified.

## Security impact

No security remediation was performed. The remote-rule rejection stays covered for the configuration, the loader, and the runtime.

## Documentation and runtime evidence

The generated Common overview text no longer names removed parts. No runtime evidence was collected.

## Checks not run

Live host profiles were not run. This change does not touch them.

## Limitations and residual risk

`test_apache_and_nginx_directives_fail_before_native_conversion` already fails on the base, because the NGINX connector no longer contains the expected message. This change does not alter that. Between this change and the removal in the connector repository, the unused modules have no test.

## Final diff and review status

Reviewed as a complete diff. No secrets or payloads were added.
