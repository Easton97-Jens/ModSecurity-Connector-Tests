"""Default source authority and explicit private runtime-output regression cases."""
from __future__ import annotations

import os
from pathlib import Path
import stat
import tempfile
import unittest
from unittest import mock

from modsecurity_connector_ci.lib import report_output_paths as output_paths


class ReportOutputFixture(unittest.TestCase):
    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory(prefix="report-output-paths-")
        self.addCleanup(temporary.cleanup)
        self.base = Path(temporary.name).resolve()
        self.framework = self.base / "framework"
        self.connector = self.base / "connector"
        self.runtime = self.base / "runtime"
        for path in (self.framework, self.connector, self.runtime):
            path.mkdir(mode=0o700)

    def roots(self) -> dict[str, Path]:
        return {"framework_root": self.framework, "connector_root": self.connector}

    def layout(self) -> dict:
        return {
            **self.roots(),
            "framework_report_dir": "docs/testing",
            "connector_report_dir": "reports/testing",
        }

    def names(self) -> set[str]:
        return {path.relative_to(self.base).as_posix() for path in self.base.rglob("*")}

    def rejected_without_creation(self, callback) -> None:
        before = self.names()
        with self.assertRaises(ValueError):
            callback()
        self.assertEqual(self.names(), before)


class LegacyReportOutputTests(ReportOutputFixture):
    def test_default_authority_still_selects_only_exact_source_roots(self) -> None:
        self.assertEqual(
            output_paths.resolve_allowed_output_root(None, **self.roots()), self.connector
        )
        for source in (self.framework, self.connector):
            self.assertEqual(
                output_paths.resolve_allowed_output_root(source, **self.roots()), source
            )
        self.rejected_without_creation(
            lambda: output_paths.resolve_allowed_output_root(self.runtime, **self.roots())
        )
        self.rejected_without_creation(
            lambda: output_paths.report_root_for(self.runtime, **self.layout())
        )

    def test_allow_external_does_not_change_source_root_branches(self) -> None:
        self.assertEqual(
            output_paths.resolve_allowed_output_root(
                None, allow_external=True, **self.roots()
            ),
            self.connector,
        )
        for source, suffix in (
            (self.framework, "docs/testing"),
            (self.connector, "reports/testing"),
        ):
            expected = source / suffix
            self.assertFalse(expected.exists())
            for options in ({}, {"allow_external": True}):
                self.assertEqual(
                    output_paths.report_root_for(source, **options, **self.layout()),
                    expected,
                )
            self.assertFalse(expected.exists())


@unittest.skipUnless(
    os.name == "posix" and getattr(os, "O_NOFOLLOW", 0) and getattr(os, "O_DIRECTORY", 0),
    "external runtime output requires POSIX non-following directory descriptors",
)
class ExternalReportOutputTests(ReportOutputFixture):
    def test_explicit_creation_allocates_missing_private_components(self) -> None:
        selected = self.runtime / "new-build" / "runtime-component-reports"
        self.assertEqual(
            output_paths.create_external_output_root(selected, **self.roots()), selected
        )
        for path in (selected.parent, selected):
            self.assertEqual(stat.S_IMODE(path.stat().st_mode), 0o700)
            self.assertEqual(path.stat().st_uid, os.geteuid())
        self.assertEqual(
            output_paths.resolve_external_output_root(selected, **self.roots()), selected
        )

    def test_creation_rejects_invalid_locations_before_writing(self) -> None:
        for path in (
            self.framework / "missing", self.connector / "missing", self.base,
            self.runtime / ".git" / "missing", self.runtime / ".." / "missing",
            Path("relative-output"), Path("/tmp"),
        ):
            with self.subTest(path=path):
                self.rejected_without_creation(
                    lambda: output_paths.create_external_output_root(path, **self.roots())
                )

    def test_creation_does_not_repair_nonprivate_existing_leaf(self) -> None:
        self.runtime.chmod(0o755)
        self.rejected_without_creation(
            lambda: output_paths.create_external_output_root(self.runtime, **self.roots())
        )
        self.assertEqual(stat.S_IMODE(self.runtime.stat().st_mode), 0o755)

    def test_creation_does_not_follow_an_ancestor_symlink(self) -> None:
        link = self.base / "runtime-link"
        link.symlink_to(self.runtime, target_is_directory=True)
        self.rejected_without_creation(
            lambda: output_paths.create_external_output_root(link / "missing", **self.roots())
        )

    def test_explicit_private_external_directory_and_existing_report_tree(self) -> None:
        report_parent = self.runtime / "reports"
        report_parent.mkdir(mode=0o700)
        report = report_parent / "testing"
        report.mkdir(mode=0o700)
        before = self.names()
        self.assertEqual(
            output_paths.resolve_external_output_root(self.runtime, **self.roots()),
            self.runtime,
        )
        for options in ({"allow_external": True}, {"require_external": True}):
            self.assertEqual(
                output_paths.resolve_allowed_output_root(
                    self.runtime, **options, **self.roots()
                ),
                self.runtime,
            )
            self.assertEqual(
                output_paths.report_root_for(self.runtime, **options, **self.layout()),
                report,
            )
        self.assertEqual(self.names(), before)

    def test_existing_0755_build_parent_is_allowed_but_is_not_an_output_root(self) -> None:
        self.runtime.chmod(0o755)
        before = self.names()
        self.assertEqual(
            output_paths.resolve_external_output_parent(self.runtime, **self.roots()),
            self.runtime,
        )
        self.assertEqual(stat.S_IMODE(self.runtime.stat().st_mode), 0o755)
        self.rejected_without_creation(
            lambda: output_paths.resolve_external_output_root(
                self.runtime, **self.roots()
            )
        )
        self.rejected_without_creation(
            lambda: output_paths.report_root_for(
                self.runtime, require_external=True, **self.layout()
            )
        )
        self.assertEqual(self.names(), before)

    def test_group_writable_build_parent_is_rejected_without_repair(self) -> None:
        self.runtime.chmod(0o770)
        self.rejected_without_creation(
            lambda: output_paths.resolve_external_output_parent(
                self.runtime, **self.roots()
            )
        )
        self.assertEqual(stat.S_IMODE(self.runtime.stat().st_mode), 0o770)

    def test_required_external_mode_rejects_implicit_relative_and_repo_roots(self) -> None:
        for candidate in (None, Path("runtime"), self.framework, self.connector):
            with self.subTest(candidate=candidate):
                self.rejected_without_creation(
                    lambda: output_paths.resolve_allowed_output_root(
                        candidate, require_external=True, **self.roots()
                    )
                )
        for source in (self.framework, self.connector):
            self.rejected_without_creation(
                lambda: output_paths.report_root_for(
                    source, require_external=True, **self.layout()
                )
            )

    def test_missing_file_parent_escape_git_and_broad_roots_are_rejected(self) -> None:
        file_path = self.runtime / "not-a-directory"
        file_path.write_text("fixture", encoding="utf-8")
        git_directory = self.runtime / ".git"
        git_directory.mkdir(mode=0o700)
        for candidate in (
            self.runtime / "missing",
            file_path,
            self.runtime / ".." / "another",
            git_directory,
            Path("/"),
            Path("/tmp"),
            Path("/var/tmp"),
            Path.home(),
        ):
            with self.subTest(candidate=candidate):
                self.rejected_without_creation(
                    lambda: output_paths.resolve_external_output_root(
                        candidate, **self.roots()
                    )
                )

    def test_output_must_not_contain_or_be_inside_source_roots(self) -> None:
        nested = self.framework / "private-output"
        nested.mkdir(mode=0o700)
        for candidate in (nested, self.base, self.framework, self.connector):
            with self.subTest(candidate=candidate):
                self.rejected_without_creation(
                    lambda: output_paths.resolve_external_output_root(
                        candidate, **self.roots()
                    )
                )

    def test_leaf_and_ancestor_symlinks_are_rejected(self) -> None:
        leaf_link = self.base / "runtime-link"
        leaf_link.symlink_to(self.runtime, target_is_directory=True)
        private_child = self.runtime / "child"
        private_child.mkdir(mode=0o700)
        for candidate in (leaf_link, leaf_link / "child"):
            with self.subTest(candidate=candidate):
                self.rejected_without_creation(
                    lambda: output_paths.resolve_external_output_root(
                        candidate, **self.roots()
                    )
                )

    def test_leaf_requires_exact_private_mode_without_repair(self) -> None:
        for mode in (0o755, 0o770, 0o777, 0o1700):
            with self.subTest(mode=oct(mode)):
                self.runtime.chmod(mode)
                self.rejected_without_creation(
                    lambda: output_paths.resolve_external_output_root(
                        self.runtime, **self.roots()
                    )
                )
                self.assertEqual(stat.S_IMODE(self.runtime.stat().st_mode), mode)
        self.runtime.chmod(0o700)

    def test_foreign_ownership_is_rejected_without_chown(self) -> None:
        actual = os.geteuid()
        foreign = actual + 100000
        with mock.patch.object(output_paths.os, "geteuid", return_value=foreign):
            self.rejected_without_creation(
                lambda: output_paths.resolve_external_output_root(
                    self.runtime, **self.roots()
                )
            )

    def test_writable_or_arbitrary_sticky_ancestor_is_rejected(self) -> None:
        ancestor = self.base / "shared"
        ancestor.mkdir(mode=0o700)
        child = ancestor / "private"
        child.mkdir(mode=0o700)
        for mode in (0o777, 0o1777):
            with self.subTest(mode=oct(mode)):
                ancestor.chmod(mode)
                self.rejected_without_creation(
                    lambda: output_paths.resolve_external_output_root(
                        child, **self.roots()
                    )
                )
                self.assertEqual(stat.S_IMODE(ancestor.stat().st_mode), mode)
        ancestor.chmod(0o700)

    def test_report_directory_must_exist_and_cannot_redirect(self) -> None:
        self.rejected_without_creation(
            lambda: output_paths.report_root_for(
                self.runtime, require_external=True, **self.layout()
            )
        )
        for suffix in ("../outside", "/tmp", "reports/../outside", ".git", "reports//testing"):
            options = {**self.layout(), "connector_report_dir": suffix}
            with self.subTest(suffix=suffix):
                self.rejected_without_creation(
                    lambda: output_paths.report_root_for(
                        self.runtime, require_external=True, **options
                    )
                )
        link = self.runtime / "reports"
        link.symlink_to(self.connector, target_is_directory=True)
        self.rejected_without_creation(
            lambda: output_paths.report_root_for(
                self.runtime, require_external=True, **self.layout()
            )
        )

    def test_missing_descriptor_capability_does_not_fall_back(self) -> None:
        with mock.patch.object(output_paths.os, "O_NOFOLLOW", 0):
            self.rejected_without_creation(
                lambda: output_paths.resolve_external_output_root(
                    self.runtime, **self.roots()
                )
            )


if __name__ == "__main__":
    unittest.main()
