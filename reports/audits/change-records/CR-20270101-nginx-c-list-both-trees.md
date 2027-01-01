# Change Record: CR-20270101-nginx-c-list-both-trees

**Language:** English | [Deutsch](CR-20270101-nginx-c-list-both-trees.de.md)

## Identity

| Field | Value |
| --- | --- |
| Change ID | CR-20270101-nginx-c-list-both-trees |
| Date (UTC) | 2027-01-01 |
| Base revision | `fd8d75acac1e1bd9a38f77d023194cf476a64374` |

## Motivation and problem statement

The previous change removed `redaction.c` and `crs.c` from the fixed NGINX C standard list. Connector `main` still builds both files, and a check requires the list to match the NGINX build exactly. The connector repository can therefore not move to the new Framework commit, and it needs that commit before it can remove the files.

## Affected components and security boundaries

The NGINX C standard check and its wiring check. No security boundary is affected.

## Acceptance criteria

Both checks pass with a connector that still has the two files and with one that no longer has them.

## Alternatives considered

Restoring the two names unconditionally would only move the failure to the connector change that removes them.

## Implementation decision

The script adds the two files while they exist in the connector. The wiring check ignores them only when they do not exist. A file that exists but is missing from the NGINX build is still reported.

## Changed files and tests

`check-nginx-c-standards.sh`, `check-nginx-c-standard-wiring.py`, and the new test `tests/ci_security/test_nginx_c_standard_sources.py`.

## Commands and results

- `test_nginx_c_standard_sources.py`: 3 tests pass.
- `make check-nginx-c-standards` with NGINX sources, against connector `main` and against the connector branch without the files: C17 and C23 compile; C2y is skipped because the local compiler does not support it.
- All 125 `check-*` targets against connector `main`: the only new failure is `check-python-version-contract`, because the workflow pins still name the previous Framework commit in this local combination. The connector update changes these pins.

## Security impact

No security remediation was performed.

## Documentation and runtime evidence

No documentation besides this record. No runtime evidence was collected.

## Checks not run

Live host profiles were not run. This change does not touch them.

## Limitations and residual risk

The condition can be removed once no supported connector revision has the two files.

## Final diff and review status

Reviewed as a complete diff. No secrets or payloads were added.
