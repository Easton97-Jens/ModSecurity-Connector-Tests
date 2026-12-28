#!/bin/sh
# Reserve a unique, private destination for one runtime-environment snapshot.
# The provisioner later replaces this placeholder atomically, so consumers
# never observe a partially written export file.
set -eu

output_root=${1:?runtime report output root is required}

case "$output_root" in
    /*) ;;
    *)
        echo "FAIL: runtime report output root must be absolute: $output_root" >&2
        exit 2
        ;;
esac
case "$output_root" in
    *"/../"*|*/..|..|*"/./"*)
        echo "FAIL: runtime report output root contains traversal segments: $output_root" >&2
        exit 2
        ;;
esac

: "${TEST_ROOT:?TEST_ROOT is required explicitly}"
: "${CONNECTOR_ROOT:?CONNECTOR_ROOT is required explicitly}"
PYTHONPATH="$TEST_ROOT:$TEST_ROOT/connector_suite" "${PYTHON:-python3}" -P -B -c 'import os, sys; from pathlib import Path; from modsecurity_connector_ci.lib.report_output_paths import resolve_external_output_root; resolve_external_output_root(sys.argv[1], connector_root=Path(os.environ["CONNECTOR_ROOT"]), framework_root=Path(os.environ["TEST_ROOT"]))' "$output_root" || exit 77
umask 077
mktemp "$output_root/runtime-env-snapshot.XXXXXX.sh"
