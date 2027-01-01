"""Preserve connector integration authority without borrowing native pin policy."""

from __future__ import annotations
import hashlib
import json
import os
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import textwrap
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
PINS = runpy.run_path(str(ROOT / "ci/checks/security/connector_action_pins.py"))
CANONICAL = runpy.run_path(str(ROOT / "ci/tools/check-common-versions.py"))
SOURCE = ".github/workflows/connector-protected-nginx-exact-head.yml"
AMENDED = ".github/actions/connector-ci/test-connectors-with-crs-no-mrts/connector-mode/action.yml"
NO_MRTS_AGGREGATE = ".github/actions/connector-ci/test-connectors-with-crs-no-mrts/aggregate-with-crs-no-mrts/action.yml"
NO_CRS_AMENDED = (
    ".github/actions/connector-ci/reusable-five-connectors-profile/no-crs/action.yml"
)
COMMON_STRUCTURE_AMENDED = (
    ".github/actions/connector-ci/test-common/common-structure/action.yml"
)
MATRIX_AMENDED = (
    ".github/actions/connector-ci/quick-framework-check/quick-check/action.yml"
)
LIGHTTPD_NAMESPACE_AMENDED = (
    ".github/workflows/connector-trusted-lighttpd-namespace.yml"
)
AGGREGATE_AMENDED = (
    ".github/actions/connector-ci/reusable-five-connectors-profile/aggregate/action.yml"
)


class ConnectorActionPinsTests(unittest.TestCase):
    def fixture(self):
        temporary = tempfile.TemporaryDirectory(dir=os.environ.get("RUNNER_TEMP"))
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name)
        for relative in (PINS["LOCK"], *PINS["load_lock"](ROOT)["sources"]):
            path = root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes((ROOT / relative).read_bytes())
        return root

    def canonical_findings(self, root):
        return CANONICAL["active_consumer_pin_literals"](
            ROOT / "ci/lib/common.sh", root
        )

    def test_all_reviewed_sources_validate_without_connector_checkout(self):
        lock = PINS["load_lock"](ROOT)
        for relative in lock["sources"]:
            with self.subTest(source=relative):
                self.assertEqual(PINS["validate_source"](ROOT, relative), [])
        self.assertEqual(self.canonical_findings(ROOT), [])

    def test_renewed_bootstrap_source_contract_rejects_gate_and_order_tampering(self):
        root = self.fixture()
        lock = PINS["load_lock"](ROOT)
        reviewed = [
            relative
            for relative in lock["sources"]
            if relative.startswith(".github/actions/connector-ci/")
            and "Verify Framework checkout before Python bootstrap"
            in (root / relative).read_text()
        ]
        self.assertEqual(len(reviewed), 18)
        for relative in reviewed:
            path = root / relative
            original = path.read_text()
            mutations = (
                ('test "$actual" = "$committed"', "true # skip checkout identity"),
                (
                    'test "$committed" = "$EXPECTED_FRAMEWORK_REVISION"',
                    "true # skip selected source identity",
                ),
                ("python-version-file: .python-version", "python-version: 3.15"),
            )
            for old, new in mutations:
                with self.subTest(source=relative, mutation=old):
                    self.assertIn(old, original)
                    path.write_text(original.replace(old, new, 1))
                    self.assertTrue(
                        any(
                            "reviewed migration contract" in error
                            for error in PINS["validate_source"](root, relative)
                        )
                    )
            path.write_text(original)

    def test_wrong_action_sha_is_rejected(self):
        root = self.fixture()
        path = root / SOURCE
        original = path.read_text()
        path.write_text(
            original.replace(
                "actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1",
                "actions/checkout@" + "0" * 40,
                1,
            )
        )
        self.assertTrue(PINS["validate_source"](root, SOURCE))
        self.assertTrue(
            any(
                SOURCE in error and "reviewed migration contract" in error
                for error in self.canonical_findings(root)
            )
        )

    def test_coordinated_workflow_and_lock_rewrite_cannot_reauthorize_itself(self):
        root = self.fixture()
        path = root / SOURCE
        path.write_text(
            path.read_text().replace(
                "actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1",
                "actions/checkout@" + "0" * 40,
                1,
            )
        )
        lock_path = root / PINS["LOCK"]
        lock = json.loads(lock_path.read_text())
        lock["sources"][SOURCE] = hashlib.sha256(path.read_bytes()).hexdigest()
        lock["actions"]["actions/checkout"]["sha"] = "0" * 40
        lock_path.write_text(json.dumps(lock))
        self.assertTrue(
            any(
                "immutable migration snapshot" in error
                for error in PINS["validate_source"](root, SOURCE)
            )
        )
        self.assertTrue(
            any(
                "immutable migration snapshot" in error
                for error in self.canonical_findings(root)
            )
        )

    def test_protected_runner_and_permission_changes_are_rejected(self):
        root = self.fixture()
        path = root / SOURCE
        path.write_text(
            path.read_text().replace("protected-exact-head-nginx", "ubuntu-26.04")
        )
        self.assertTrue(PINS["validate_source"](root, SOURCE))
        self.assertTrue(
            any(
                SOURCE in error and "reviewed migration contract" in error
                for error in self.canonical_findings(root)
            )
        )

    def test_unknown_source_path_cannot_borrow_the_integration_authority(self):
        root = self.fixture()
        unknown = ".github/workflows/connector-unregistered.yml"
        (root / unknown).write_bytes((root / SOURCE).read_bytes())
        self.assertTrue(
            any(
                "closed integration registry" in error
                for error in PINS["validate_source"](root, unknown)
            )
        )
        self.assertTrue(
            any(
                unknown in error and "CI_ACTION_CHECKOUT_REPOSITORY" in error
                for error in self.canonical_findings(root)
            )
        )

    def test_current_amendments_retain_exact_immutable_migration_anchors(self):
        reviewed = {
            LIGHTTPD_NAMESPACE_AMENDED: (
                "e3ce730eac85162fcf68dfda70ecf6f84407cee5469dc72f332761c1df0b824f",
                "1da61526058b9e236f7f0c4b110888cfa397eef09c936ed6973caf01f1a490dc",
            ),
            MATRIX_AMENDED: (
                "8b3ffdefc58a7a729e1183e2ea8373ef8a837dd22e04cb267017db8db7675ecb",
                "7debcbce070b0ffa06a6708f5ad2268798b8cef88e814e2c433148b6e7bb8bb0",
            ),
            AMENDED: (
                "748352eec501d6c8220cb64b405ebbd5ba1e6e2aa10d265d59610894685372c3",
                "bec8de1eddb3ca069bfc85e05c8f75fad3962f194ffd7b05aec89b0254a6614c",
            ),
            NO_MRTS_AGGREGATE: (
                "00d7026f0d1d807f45883d3bfca1e7ab6afad7d4fa9971f4bcff7850e13e812b",
                "7af50eaf3d04d0c7e2269f95b2aac3ca3a0704d062f1336ae11c28e1ad3d2584",
            ),
            NO_CRS_AMENDED: (
                "8e3b30d2fadb3ff858dd2d75dc55f0af48109696f6786c2fbdbcf3e27812cd41",
                "f63cd3940fce5a47b02fa39f779e7025d979f853c3b527a8be037cb7a7216b47",
            ),
            AGGREGATE_AMENDED: (
                "ee594515c0485bdfe396bc104434f6b843bc77791da07cf9a09556b079551c7d",
                "bb7f4fb8d69b8456b08e73a2d51c0ab83c72fbc5a25dfa978dc4e82e38d924d4",
            ),
            COMMON_STRUCTURE_AMENDED: (
                "994b7c995961d9be71fafc55ff95fc1fb171308e330e0a2b4be62da039c52285",
                "3da9bd7de8192b811115cf2bf25ff9b8f8171043df47a6f8a159fc6de62b1420",
            ),
        }
        amendments = PINS["REVIEWED_CURRENT_SOURCE_AMENDMENTS"]
        self.assertEqual(set(amendments), set(reviewed))
        lock = PINS["load_lock"](ROOT)
        self.assertEqual(len(lock["sources"]), 24)
        for relative, (baseline, current) in reviewed.items():
            with self.subTest(source=relative):
                self.assertEqual(lock["sources"][relative], baseline)
                self.assertEqual(amendments[relative]["baseline_sha256"], baseline)
                self.assertEqual(amendments[relative]["current_sha256"], current)
                self.assertEqual(PINS["validate_source"](ROOT, relative), [])

    def test_no_mrts_preflight_amendments_preserve_exact_revision_checks(self):
        root = self.fixture()
        for relative in (AMENDED, NO_MRTS_AGGREGATE):
            path = root / relative
            original = path.read_text()
            self.assertEqual(original.count("--no-mrts-runtime"), 1)
            for old, new in (
                ("--no-mrts-runtime ", ""),
                ('--parent-sha "$EXPECTED_PARENT_SHA"', "--parent-sha HEAD"),
            ):
                with self.subTest(source=relative, mutation=old):
                    self.assertIn(old, original)
                    path.write_text(original.replace(old, new, 1))
                    self.assertTrue(PINS["validate_source"](root, relative))
            path.write_text(original)
            self.assertEqual(PINS["validate_source"](root, relative), [])

    def run_no_crs_build_step(self, connector):
        """Run the reviewed build step with a recording make stand-in."""
        source = (ROOT / NO_CRS_AMENDED).read_text()
        marker = "    - name: Build connector\n"
        self.assertEqual(source.count(marker), 1)
        step = source.split(marker, 1)[1].split("\n    - name:", 1)[0]
        self.assertIn("      shell: bash -e {0}\n", step)
        script = textwrap.dedent(step.split("      run: |\n", 1)[1])
        temporary = tempfile.TemporaryDirectory(dir=os.environ.get("RUNNER_TEMP"))
        self.addCleanup(temporary.cleanup)
        base = Path(temporary.name)
        tools = base / "bin"
        tools.mkdir()
        record = base / "make.env"
        fake_make = tools / "make"
        fake_make.write_text(
            "#!/bin/sh\n"
            "{ printf 'ARGS=%s\\n' \"$*\"; env | grep '^LIGHTTPD_' || :; }"
            ' > "$MAKE_RECORD"\n'
        )
        fake_make.chmod(0o700)
        environment = {
            "PATH": f"{tools}:/usr/bin:/bin",
            "HOME": str(base),
            "CONNECTOR": connector,
            "FRAMEWORK_ROOT": str(ROOT),
            "BUILD_ROOT": str(base / "build"),
            "VERIFIED_RUN_ROOT": str(base / "run"),
            "CONNECTOR_COMPONENT_CACHE": str(base / "cache"),
            "MAKE_RECORD": str(record),
        }
        subprocess.run(
            ["bash", "-e", "-c", script], cwd=base, env=environment, check=True
        )
        recorded = dict(
            line.split("=", 1)
            for line in record.read_text().splitlines()
            if "=" in line
        )
        return base, recorded

    def test_no_crs_build_step_exports_staged_lighttpd_paths(self):
        base, recorded = self.run_no_crs_build_step("lighttpd")
        self.assertEqual(recorded["ARGS"], "build-lighttpd")
        connector_build = f"{base}/build/lighttpd-connector"
        source_dir = recorded["LIGHTTPD_SOURCE_DIR"]
        self.assertTrue(source_dir.startswith(f"{connector_build}/src/lighttpd-"))
        self.assertTrue(
            recorded["LIGHTTPD_BUILD_ROOT"].startswith(
                f"{connector_build}/build/lighttpd-"
            )
        )
        self.assertEqual(recorded["LIGHTTPD_INCLUDE_DIR"], f"{source_dir}/src")
        self.assertEqual(recorded["LIGHTTPD_MODULE_DIR"], f"{connector_build}/modules")

    def test_no_crs_build_step_keeps_other_connectors_unchanged(self):
        for connector in ("apache", "envoy", "haproxy", "traefik"):
            with self.subTest(connector=connector):
                _, recorded = self.run_no_crs_build_step(connector)
                self.assertEqual(recorded, {"ARGS": f"build-{connector}"})

    def run_haproxy_report_context(
        self, *, omit_report=False, wrong_report=False, unsafe_root=None
    ):
        """Execute the actual clean-environment assignments and real output guard."""
        source = (ROOT / AMENDED).read_text()
        marker = "    - name: Run selected real with-CRS no-MRTS runtime\n"
        self.assertEqual(source.count(marker), 1)
        step = source.split(marker, 1)[1].split("\n    - name:", 1)[0]
        script = textwrap.dedent(step.split("      run: |\n", 1)[1])
        declaration = next(
            line
            for line in script.splitlines()
            if line.strip().startswith("expected_report_root=")
        )
        binding = next(
            line
            for line in script.splitlines()
            if 'test "$RUNTIME_REPORT_OUTPUT_ROOT"' in line
        )
        clean_marker = "-- /usr/bin/env -i \\\n"
        self.assertEqual(script.count(clean_marker), 1)
        command = (
            '/usr/bin/python3 -P "$GITHUB_WORKSPACE/modules/ModSecurity-test-Framework/'
            'connector_suite/modsecurity_connector_ci/tools/run-active-tests.py" --group runtime-crs-haproxy'
        )
        transport = "/usr/bin/env -i \\\n" + script.split(clean_marker, 1)[1]
        self.assertEqual(transport.count(command), 1)
        transport = (
            transport.split(command, 1)[0]
            + '"$SETUP_PYTHON_PATH" -P -c "$REPORT_ROOT_PROBE"\n'
        )
        if omit_report:
            assignment = next(
                line
                for line in transport.splitlines(keepends=True)
                if "RUNTIME_REPORT_OUTPUT_ROOT=" in line
            )
            transport = transport.replace(assignment, "", 1)
        temporary = tempfile.TemporaryDirectory(dir=os.environ.get("RUNNER_TEMP"))
        self.addCleanup(temporary.cleanup)
        base = Path(temporary.name).resolve()
        workspace = base / "checkout"
        framework = workspace / "modules/ModSecurity-test-Framework"
        package = framework / "connector_suite/modsecurity_connector_ci/lib"
        package.mkdir(parents=True)
        (package.parent / "__init__.py").write_text("")
        (package / "__init__.py").write_text("")
        guard = "connector_suite/modsecurity_connector_ci/lib/report_output_paths.py"
        (package / "report_output_paths.py").write_bytes((ROOT / guard).read_bytes())
        build = (workspace if unsafe_root == "source" else base / "external") / "build"
        report = build / "runtime-component-reports"
        report.mkdir(mode=0o700, parents=True)
        if unsafe_root == "symlink":
            report.rmdir()
            target = base / "real-report"
            target.mkdir(mode=0o700)
            report.symlink_to(target, target_is_directory=True)
        environment = {
            "PATH": "/usr/bin:/bin",
            "HOME": str(base),
            "GITHUB_WORKSPACE": str(workspace),
            "SETUP_PYTHON_PATH": sys.executable,
            "TRUSTED_RUNNER_TEMP": str(base),
            "TRUSTED_CRS_RUNTIME_RUN_ID": "report-context",
            "RUNTIME_PARENT_SHA": "1" * 40,
            "RUNTIME_FRAMEWORK_SHA": "2" * 40,
            "RUNTIME_MRTS_SHA": "3" * 40,
            "expected_build_root": str(build),
            "expected_tmp_root": str(base / "tmp"),
            "expected_verified_root": str(base / "external"),
            "expected_crs_source_root": str(base / "crs"),
            "expected_crs_source_dir": str(base / "crs/coreruleset"),
            "expected_log_root": str(base / "logs"),
            "expected_cache_root": str(base / "cache"),
            "expected_component_cache": str(base / "cache/shared"),
            "expected_pycache_root": str(base / "pycache"),
            "RUNTIME_REPORT_OUTPUT_ROOT": str(
                base / "wrong-report" if wrong_report else report
            ),
            "REPORT_ROOT_PROBE": (
                "import os; from pathlib import Path; "
                "from modsecurity_connector_ci.lib.report_output_paths import resolve_external_output_root; "
                "print(resolve_external_output_root(os.environ.get('RUNTIME_REPORT_OUTPUT_ROOT'), "
                "connector_root=Path(os.environ['CONNECTOR_ROOT']), framework_root=Path(os.environ['TEST_ROOT'])))"
            ),
        }
        process = subprocess.run(
            ["bash", "-e", "-c", declaration + "\n" + binding + "\n" + transport],
            cwd=base,
            env=environment,
            capture_output=True,
            text=True,
            check=False,
        )
        return report, process

    def test_haproxy_runtime_keeps_private_report_root_across_clean_environment(self):
        report, process = self.run_haproxy_report_context()
        self.assertEqual(process.returncode, 0, process.stderr)
        self.assertEqual(process.stdout.strip(), str(report))

    def test_haproxy_runtime_missing_or_wrong_report_root_is_rejected(self):
        for options in ({"omit_report": True}, {"wrong_report": True}):
            with self.subTest(options=options):
                _, process = self.run_haproxy_report_context(**options)
                self.assertNotEqual(process.returncode, 0)
                self.assertEqual(process.stdout, "")

    def test_haproxy_runtime_report_root_validation_remains_required(self):
        for kind in ("source", "symlink"):
            with self.subTest(kind=kind):
                _, process = self.run_haproxy_report_context(unsafe_root=kind)
                self.assertNotEqual(process.returncode, 0)
                self.assertEqual(process.stdout, "")

    def test_amended_source_cannot_return_to_baseline_without_diagnostics(self):
        root = self.fixture()
        path = root / AMENDED
        current = path.read_text()
        block = (
            "        path: |\n"
            "          ${{ env.VERIFIED_RUN_ROOT }}/failure-receipt.json\n"
            "          ${{ env.VERIFIED_RUN_ROOT }}/apache-build-failure\n"
        )
        self.assertEqual(current.count(block), 1)
        baseline = current.replace(
            block, "        path: ${{ env.VERIFIED_RUN_ROOT }}/failure-receipt.json\n"
        )
        path.write_text(baseline)
        self.assertTrue(PINS["validate_source"](root, AMENDED))
        # Reconstruct the immutable migration source, predating both reviewed
        # amendments. Neither losing diagnostics nor losing output allocation
        # may be accepted as the current source.
        for line in current.splitlines(keepends=True):
            if (
                'report_root="$verified_root/build/runtime-component-reports"' in line
                or "create_external_output_root(sys.argv[1]" in line
                or '"RUNTIME_REPORT_OUTPUT_ROOT=$report_root"' in line
                or 'expected_report_root="$expected_build_root/runtime-component-reports"'
                in line
                or 'test "$RUNTIME_REPORT_OUTPUT_ROOT" = "$expected_report_root"'
                in line
                or 'RUNTIME_REPORT_OUTPUT_ROOT="$expected_report_root"' in line
            ):
                self.assertEqual(baseline.count(line), 1)
                baseline = baseline.replace(line, "", 1)
        self.assertEqual(baseline.count("--no-mrts-runtime "), 1)
        baseline = baseline.replace("--no-mrts-runtime ", "", 1)
        self.assertEqual(
            hashlib.sha256(baseline.encode()).hexdigest(),
            PINS["load_lock"](root)["sources"][AMENDED],
        )
        path.write_text(baseline)
        self.assertTrue(PINS["validate_source"](root, AMENDED))

    def test_amendment_cannot_broaden_paths_or_change_security_boundaries(self):
        root = self.fixture()
        path = root / AMENDED
        original = path.read_text()
        mutations = (
            (
                "${{ env.VERIFIED_RUN_ROOT }}/apache-build-failure",
                "${{ env.VERIFIED_RUN_ROOT }}",
            ),
            (
                "${{ env.VERIFIED_RUN_ROOT }}/apache-build-failure",
                "${{ env.VERIFIED_RUN_ROOT }}/apache-build-failure\n          /etc",
            ),
            ("steps.runtime.outcome != 'success'", "true"),
            ("create_external_output_root(sys.argv[1]", "print(sys.argv[1]"),
            (
                '"RUNTIME_REPORT_OUTPUT_ROOT=$report_root"',
                '"RUNTIME_REPORT_OUTPUT_ROOT=$GITHUB_WORKSPACE"',
            ),
            (
                "actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9",
                "actions/upload-artifact@" + "0" * 40,
            ),
        )
        for before, after in mutations:
            with self.subTest(mutation=before):
                self.assertIn(before, original)
                path.write_text(original.replace(before, after, 1))
                self.assertTrue(PINS["validate_source"](root, AMENDED))
        path.write_text(original)
        self.assertEqual(PINS["validate_source"](root, AMENDED), [])

    def test_current_amendment_rejects_wrong_immutable_baseline_anchor(self):
        root = self.fixture()
        namespace = PINS["validate_source"].__globals__
        for relative in (AMENDED, NO_MRTS_AGGREGATE, NO_CRS_AMENDED, MATRIX_AMENDED):
            wrong = dict(
                PINS["REVIEWED_CURRENT_SOURCE_AMENDMENTS"][relative],
                baseline_sha256="0" * 64,
            )
            with (
                self.subTest(source=relative),
                patch.dict(
                    namespace["REVIEWED_CURRENT_SOURCE_AMENDMENTS"], {relative: wrong}
                ),
            ):
                self.assertTrue(
                    any(
                        "amendment baseline" in error
                        for error in PINS["validate_source"](root, relative)
                    )
                )
