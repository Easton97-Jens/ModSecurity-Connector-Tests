#!/bin/sh
set -u

SCRIPT_DIR=$(CDPATH= cd "$(dirname "$0")" && pwd)
. "$SCRIPT_DIR/../lib/path-bootstrap.sh"
CONNECTOR_ROOT="${CONNECTOR_ROOT:?CONNECTOR_ROOT is required explicitly}"
BUILD_ROOT="${BUILD_ROOT:-/src/ModSecurity-conector-build}"
RESULTS_ROOT="${RESULTS_ROOT:-$BUILD_ROOT/results}"
TMP_ROOT="${TMP_ROOT:-$BUILD_ROOT/tmp/haproxy-runtime-matrix}"
LOG_ROOT="${LOG_ROOT:-$BUILD_ROOT/logs}"
PYTHON_BIN="${PYTHON:-python3}"
MATRIX_VARIANT="${HAPROXY_MATRIX_VARIANT:-all}"
FORCE_ALL_CASES="${FORCE_ALL_CASES:-0}"
export FORCE_ALL_CASES
COMMON_SH="$FRAMEWORK_ROOT/ci/lib/common.sh"
if [ -f "$COMMON_SH" ]; then
    REPO_ROOT="$CONNECTOR_ROOT"
    . "$COMMON_SH"
fi

assert_safe_runtime_path "$BUILD_ROOT" BUILD_ROOT || exit 77
assert_safe_runtime_path "$RESULTS_ROOT" RESULTS_ROOT || exit 77
assert_safe_runtime_path "$TMP_ROOT" TMP_ROOT || exit 77
assert_safe_runtime_path "$LOG_ROOT" LOG_ROOT || exit 77

if [ ! -d "$BUILD_ROOT" ]; then
    echo "haproxy-runtime-matrix: existing prepared BUILD_ROOT is required" >&2
    exit 77
fi
PYTHONPATH="$FRAMEWORK_ROOT:$FRAMEWORK_ROOT/connector_suite" \
    "$PYTHON_BIN" -B -P - "$BUILD_ROOT" "$FRAMEWORK_ROOT" "$CONNECTOR_ROOT" <<'PY' || exit 77
from pathlib import Path
import sys
from modsecurity_connector_ci.lib.report_output_paths import resolve_external_output_parent

try:
    resolve_external_output_parent(
        Path(sys.argv[1]), framework_root=Path(sys.argv[2]), connector_root=Path(sys.argv[3])
    )
except (OSError, ValueError) as error:
    raise SystemExit(f"haproxy-runtime-matrix: invalid report build parent: {error}")
PY
MATRIX_REPORT_OUTPUT_ROOT=$(
    umask 077
    mktemp -d "$BUILD_ROOT/haproxy-runtime-matrix-reports.XXXXXX"
) || exit 77
mkdir -m 700 "$MATRIX_REPORT_OUTPUT_ROOT/reports" || exit 77
mkdir -m 700 "$MATRIX_REPORT_OUTPUT_ROOT/reports/testing" || exit 77
PYTHONPATH="$FRAMEWORK_ROOT:$FRAMEWORK_ROOT/connector_suite" \
    "$PYTHON_BIN" -B -P - "$MATRIX_REPORT_OUTPUT_ROOT" "$FRAMEWORK_ROOT" "$CONNECTOR_ROOT" <<'PY' || exit 77
from pathlib import Path
import sys
from modsecurity_connector_ci.lib.report_output_paths import report_root_for

try:
    report_root_for(
        Path(sys.argv[1]), framework_root=Path(sys.argv[2]), connector_root=Path(sys.argv[3]),
        framework_report_dir="docs/testing", connector_report_dir="reports/testing",
        require_external=True,
    )
except (OSError, ValueError) as error:
    raise SystemExit(f"haproxy-runtime-matrix: invalid private report output: {error}")
PY
printf 'haproxy-runtime-matrix: report artifacts: %s/reports/testing\n' "$MATRIX_REPORT_OUTPUT_ROOT"

prepare_crs_if_needed() {
    MODSECURITY_RULE_PREAMBLE_FILE="${MODSECURITY_RULE_PREAMBLE_FILE:-$BUILD_ROOT/crs/modsecurity-crs-preamble.conf}"
    export MODSECURITY_RULE_PREAMBLE_FILE
    if [ -f "$MODSECURITY_RULE_PREAMBLE_FILE" ]; then
        return 0
    fi
    if [ ! -f "$FRAMEWORK_ROOT/ci/provisioning/prepare-crs.sh" ]; then
        echo "haproxy-runtime-matrix: prepare-crs helper missing" >&2
        return 77
    fi
    SOURCE_ROOT="${SOURCE_ROOT:-/src}" \
        BUILD_ROOT="$BUILD_ROOT" \
        TMP_ROOT="${TMP_ROOT:-$BUILD_ROOT/tmp}" \
        LOG_ROOT="$LOG_ROOT" \
        CONNECTOR_ROOT="$CONNECTOR_ROOT" \
        FRAMEWORK_ROOT="$FRAMEWORK_ROOT" \
        sh "$FRAMEWORK_ROOT/ci/provisioning/prepare-crs.sh"
}

run_variant() {
    variant=$1
    out_dir=$2
    assert_safe_runtime_path "$out_dir" "HAProxy matrix results dir" || return 77
    mkdir -p "$out_dir"
    if [ "$variant" = "with-crs" ]; then
        prepare_crs_if_needed || return $?
    fi
    echo "haproxy-runtime-matrix: running make smoke-haproxy variant=$variant results=$out_dir"
    set +e
    FRAMEWORK_ROOT="$FRAMEWORK_ROOT" \
        CONNECTOR_ROOT="$CONNECTOR_ROOT" \
        BUILD_ROOT="$BUILD_ROOT" \
        RESULTS_DIR="$out_dir" \
        MODSECURITY_TEST_VARIANT="$variant" \
        MODSECURITY_RULE_PREAMBLE_FILE="${MODSECURITY_RULE_PREAMBLE_FILE:-}" \
        SKIP_RUNTIME_COMPONENT_PREPARE=1 \
        make -C "$CONNECTOR_ROOT" smoke-haproxy
    rc=$?
    set -e
    echo "haproxy-runtime-matrix: smoke-haproxy variant=$variant exit=$rc"
    return "$rc"
}

update_snapshot() {
    snapshot_force_args=
    haproxy_command="make runtime-matrix-haproxy"
    haproxy_exit_code="$matrix_rc"
    if [ "$FORCE_ALL_CASES" = "1" ]; then
        snapshot_force_args="--force-all"
        haproxy_command="FORCE_ALL_CASES=1 make runtime-matrix-haproxy"
        haproxy_exit_code="$matrix_rc"
    fi
    "$PYTHON_BIN" "$FRAMEWORK_ROOT/ci/reporting/update-runtime-snapshot.py" \
        --framework-root "$FRAMEWORK_ROOT" \
        --connector-root "$CONNECTOR_ROOT" \
        --output-root "$MATRIX_REPORT_OUTPUT_ROOT" \
        --build-root "$BUILD_ROOT" \
        --haproxy-exit-code "$haproxy_exit_code" \
        --haproxy-command "$haproxy_command" \
        $snapshot_force_args
    return $?
}

mkdir -p "$RESULTS_ROOT" "$TMP_ROOT"

matrix_rc=0
if [ "$FORCE_ALL_CASES" = "1" ]; then
    run_variant no-crs "$RESULTS_ROOT/force-all" || matrix_rc=$?
    update_snapshot || {
        rc=$?
        if [ "$matrix_rc" -eq 0 ]; then
            matrix_rc=$rc
        fi
    }
    exit "$matrix_rc"
fi

case "$MATRIX_VARIANT" in
    no-crs)
        run_variant no-crs "$RESULTS_ROOT/no-crs" || matrix_rc=$?
        ;;
    with-crs)
        run_variant with-crs "$RESULTS_ROOT/with-crs" || matrix_rc=$?
        ;;
    all)
        run_variant no-crs "$RESULTS_ROOT/no-crs" || matrix_rc=$?
        run_variant with-crs "$RESULTS_ROOT/with-crs" || {
            rc=$?
            if [ "$matrix_rc" -eq 0 ]; then
                matrix_rc=$rc
            fi
        }
        update_snapshot || matrix_rc=$?
        ;;
    *)
        echo "haproxy-runtime-matrix: unsupported HAPROXY_MATRIX_VARIANT=$MATRIX_VARIANT" >&2
        exit 2
        ;;
esac

exit "$matrix_rc"
