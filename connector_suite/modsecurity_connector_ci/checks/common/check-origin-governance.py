#!/usr/bin/env python3
"""Check that the generated origin governance documents exist."""
from modsecurity_test_framework.connector_context import connector_root, source_path
ROOT = connector_root()
required = [
    source_path('docs/generated/origin-governance.md', root=ROOT),
    source_path('docs/generated/origin-governance.de.md', root=ROOT),
]
missing = [str(p.relative_to(ROOT)) for p in required if not p.exists()]
if missing:
    for item in missing: print(f"missing origin governance document: {item}")
    raise SystemExit(1)
print("origin-governance: generated documents present")
