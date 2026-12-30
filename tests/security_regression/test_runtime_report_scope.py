"""External report selection preserves source identity and strict reader gates."""
from __future__ import annotations

import contextlib
import io
import json
import os
from pathlib import Path
import sys
import unittest
from unittest import mock

from ci.lib import generated_report_utils as legacy_reports
from modsecurity_connector_ci.lib import generated_report_utils as reports
from modsecurity_connector_ci.lib.evidence_inputs import EvidenceInputs
from modsecurity_test_framework.connector_context import connector_root, load_source, source_path
from tests.security_regression.test_report_output_paths import ReportOutputFixture


@unittest.skipUnless(os.name == "posix", "runtime reports require POSIX descriptors")
class RuntimeReportScopeTests(ReportOutputFixture):
    def manifest(self, payload: object) -> Path:
        path = self.runtime / "reports/testing/generated/manifest/verified-run-manifest.generated.json"
        path.parent.mkdir(parents=True, mode=0o700, exist_ok=True)
        path.write_text(json.dumps(payload), encoding="utf-8")
        path.chmod(0o600)
        return path

    def prior_id(self) -> str:
        return reports.previous_runtime_report_run_id(
            self.runtime, connector_root=self.connector, framework_root=self.framework
        )

    def test_scoped_references_bind_files_directories_and_restore_environment(self) -> None:
        proof = self.runtime / "proofs"
        proof.mkdir(mode=0o700)
        receipt = proof / "receipt.json"
        receipt.write_text("{}", encoding="utf-8")
        alias = self.runtime / "alias"
        alias.symlink_to(proof, target_is_directory=True)
        with mock.patch.dict(os.environ, {"EVIDENCE_ROOT": "raw-evidence", "RUNTIME_REPORT_OUTPUT_ROOT": "prior-reports"}):
            with reports.runtime_report_scope(self.runtime, self.connector, self.framework):
                self.assertEqual(os.environ["EVIDENCE_ROOT"], str(self.runtime))
                self.assertEqual(os.environ["RUNTIME_REPORT_OUTPUT_ROOT"], str(self.runtime))
                for suffix, expected in (("proofs", proof), ("proofs/receipt.json", receipt), ("", self.runtime)):
                    reference = "$EVIDENCE_ROOT" + ("/" + suffix if suffix else "")
                    self.assertEqual(reports.resolve_input_reference(reference, self.connector), expected)
                for reference in ("$EVIDENCE_ROOT/../connector", "$EVIDENCE_ROOT/alias/receipt.json"):
                    with self.assertRaises(ValueError):
                        reports.resolve_input_reference(reference, self.connector)
            self.assertEqual(os.environ["EVIDENCE_ROOT"], "raw-evidence")
            self.assertEqual(os.environ["RUNTIME_REPORT_OUTPUT_ROOT"], "prior-reports")
        self.assertIsNone(reports.runtime_report_root())
        with self.assertRaises(ValueError):
            reports.resolve_input_reference("$EVIDENCE_ROOT/proofs", self.connector)

    def test_only_runtime_scope_selects_modern_registry_layout(self) -> None:
        generated = self.runtime / "reports/testing/generated"
        before = legacy_reports.report_path_from_root(generated, "connector_work_queue", "json")
        self.assertEqual(before, generated / "canonical/connector_work_queue.generated.json")
        with reports.runtime_report_scope(self.runtime, self.connector, self.framework):
            selected = legacy_reports.report_path_from_root(generated, "connector_work_queue", "json")
            self.assertEqual(selected, generated / "work-queues/connector-work-queue.generated.json")
            self.assertEqual(selected, reports.report_path(self.connector, "connector_work_queue", "json"))
            with self.assertRaises(ValueError):
                legacy_reports.report_path_from_root(self.connector, "connector_work_queue", "json")
        self.assertEqual(legacy_reports.report_path_from_root(generated, "connector_work_queue", "json"), before)
        self.assertFalse(generated.exists())

    def test_prior_identity_uses_only_selected_external_manifest(self) -> None:
        source = self.connector / "reports/testing/generated/manifest/verified-run-manifest.generated.json"
        source.parent.mkdir(parents=True)
        source.write_text('{"verified_run_id":"source-run-must-not-be-selected"}', encoding="utf-8")
        self.assertEqual(self.prior_id(), "")
        self.manifest({"verified_run_id": "selected-run", "metadata": {"verified_run_id": "selected-run"}})
        self.assertEqual(self.prior_id(), "selected-run")
        self.assertIn("source-run-must-not-be-selected", source.read_text(encoding="utf-8"))
        self.assertIsNone(reports.runtime_report_root())

    def test_invalid_prior_identity_and_unsafe_manifest_fail_without_repair(self) -> None:
        for payload in ([], {}, {"verified_run_id": "../foreign"},
                        {"verified_run_id": "one", "metadata": {"verified_run_id": "another"}}):
            with self.subTest(payload=payload):
                self.manifest(payload)
                with self.assertRaises(ValueError):
                    self.prior_id()
        path = self.manifest({"verified_run_id": "selected-run"})
        path.chmod(0o666)
        with self.assertRaises(ValueError):
            self.prior_id()
        self.assertEqual(path.stat().st_mode & 0o777, 0o666)
        path.chmod(0o600)
        linked = path.with_name("linked.json")
        os.link(path, linked)
        with self.assertRaises(ValueError):
            self.prior_id()
        linked.unlink()
        path.unlink()
        path.symlink_to(self.connector / "absent.json")
        with self.assertRaises((OSError, ValueError)):
            self.prior_id()

    def test_disappearance_after_initial_identity_check_is_not_missing_input(self) -> None:
        path = self.manifest({"verified_run_id": "selected-run"})
        initial = path.stat()
        with mock.patch.object(EvidenceInputs, "stat", side_effect=[initial, FileNotFoundError("replaced")]):
            with self.assertRaisesRegex(ValueError, "disappeared"):
                self.prior_id()

    def test_strict_checker_requires_report_selection_and_never_creates_artifacts(self) -> None:
        checker_path = source_path("ci/checks/documentation/check-generated-report-layout.py", root=connector_root())
        checker = load_source(checker_path, fresh=False)
        arguments = [str(checker_path), "--connector-root", str(self.connector), "--framework-root", str(self.framework)]
        before = self.names()
        with mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop("EVIDENCE_ROOT", None)
            os.environ.pop("RUNTIME_REPORT_OUTPUT_ROOT", None)
            with mock.patch.object(sys, "argv", arguments), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(checker.main(), 1)
        critical = checker.critical_run_keys()
        self.assertGreater(len(critical), 1)
        with reports.runtime_report_scope(self.runtime, self.connector, self.framework):
            self.assertEqual(checker.critical_run_keys(), critical)
        with mock.patch.object(sys, "argv", [*arguments, "--report-root", str(self.runtime)]), contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(checker.main(), 1)
        self.assertEqual(self.names(), before)
