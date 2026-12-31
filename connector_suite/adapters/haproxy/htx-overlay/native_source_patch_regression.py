"""Explicit on-demand regressions for the Parent native source-patch contract."""

from __future__ import annotations

import argparse
import difflib
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest import mock


class NativeSourcePatchContractTest(unittest.TestCase):
    connector_root: Path
    output_root: Path

    def setUp(self) -> None:
        fixture = Path(tempfile.mkdtemp(prefix="native-patch-", dir=self.output_root))
        specification = fixture / "specification"
        specification.mkdir()
        overlay = self.connector_root / "connectors/haproxy/htx-overlay"
        module_path = specification / "version_contract.py"
        shutil.copyfile(overlay / module_path.name, module_path)
        module_spec = importlib.util.spec_from_file_location("native_patch_fixture", module_path)
        assert module_spec is not None and module_spec.loader is not None
        self.module = importlib.util.module_from_spec(module_spec)
        module_spec.loader.exec_module(self.module)
        self.worktree = fixture / "worktree"
        (self.worktree / "src").mkdir(parents=True)
        self.source = self.worktree / "src/fixture.c"
        self.before = b"int fixture = 1;\n"
        self.after = b"int fixture = 2;\n"
        self.source.write_bytes(self.before)
        self.patch = specification / "fixture.patch"
        self.patch.write_bytes(self.diff("src/fixture.c", self.before, self.after))
        self.contract_path = specification / "version-contract.json"
        self.document = json.loads((overlay / "version-contract.json").read_text(encoding="utf-8"))
        self.document["native_source_patch"] = {
            "file": self.patch.name,
            "sha256": hashlib.sha256(self.patch.read_bytes()).hexdigest(),
            "source_files": {"src/fixture.c": {
                "before": hashlib.sha256(self.before).hexdigest(),
                "after": hashlib.sha256(self.after).hexdigest(),
            }},
        }

    @staticmethod
    def diff(name: str, before: bytes, after: bytes) -> bytes:
        return b"".join(difflib.diff_bytes(
            difflib.unified_diff, before.splitlines(keepends=True), after.splitlines(keepends=True),
            fromfile=("a/" + name).encode(), tofile=("b/" + name).encode(),
        ))

    def contract(self) -> dict:
        self.contract_path.write_text(json.dumps(self.document), encoding="utf-8")
        return self.module.load_contract(self.contract_path)

    @unittest.skipUnless(shutil.which("patch"), "GNU patch is required for real patch application")
    def test_real_application_matches_the_selected_result(self) -> None:
        self.module.apply_native_source_patch(self.contract(), self.worktree)
        self.assertEqual(self.source.read_bytes(), self.after)

    def test_changed_source_fails_before_any_patch_process(self) -> None:
        changed = b"int fixture = 3;\n"
        self.source.write_bytes(changed)
        with mock.patch.object(self.module.subprocess, "run") as process:
            with self.assertRaisesRegex(ValueError, "before digest mismatch"):
                self.module.apply_native_source_patch(self.contract(), self.worktree)
            process.assert_not_called()
        self.assertEqual(self.source.read_bytes(), changed)

    def test_changed_patch_bytes_fail_before_any_patch_process(self) -> None:
        self.patch.write_bytes(self.patch.read_bytes() + b"\n")
        with mock.patch.object(self.module.subprocess, "run") as process:
            with self.assertRaisesRegex(ValueError, "patch digest mismatch"):
                self.module.apply_native_source_patch(self.contract(), self.worktree)
            process.assert_not_called()
        self.assertEqual(self.source.read_bytes(), self.before)

    def test_unlisted_file_is_rejected_even_with_a_matching_patch_digest(self) -> None:
        extra = self.worktree / "src/unlisted.c"
        extra.write_bytes(self.before)
        self.patch.write_bytes(self.patch.read_bytes() + self.diff("src/unlisted.c", self.before, self.after))
        self.document["native_source_patch"]["sha256"] = hashlib.sha256(self.patch.read_bytes()).hexdigest()
        with mock.patch.object(self.module.subprocess, "run") as process:
            with self.assertRaisesRegex(ValueError, "patch paths differ"):
                self.module.apply_native_source_patch(self.contract(), self.worktree)
            process.assert_not_called()
        self.assertEqual(self.source.read_bytes(), self.before)
        self.assertEqual(extra.read_bytes(), self.before)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--connector-root", type=Path, required=True)
    parser.add_argument("--output-root", type=Path, required=True)
    args, unittest_args = parser.parse_known_args()
    connector = args.connector_root.resolve(strict=True)
    output = args.output_root.absolute()
    framework = Path(__file__).resolve().parents[4]
    if output.is_relative_to(connector) or output.is_relative_to(framework):
        parser.error("output must be outside both source repositories")
    output.mkdir(parents=True, exist_ok=False)
    if output.resolve() != output:
        parser.error("output must not resolve through a symlink")
    NativeSourcePatchContractTest.connector_root = connector
    NativeSourcePatchContractTest.output_root = output
    unittest.main(argv=[__file__, *unittest_args])
