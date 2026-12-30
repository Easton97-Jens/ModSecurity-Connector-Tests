from __future__ import annotations

import importlib.util
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock


ROOT = Path(__file__).resolve().parents[2]
TOOL = ROOT / "ci/tools/sync-canonical-workflow-pins.py"
spec = importlib.util.spec_from_file_location("canonical_workflow_pins", TOOL)
if spec is None or spec.loader is None:
    raise RuntimeError("cannot load canonical workflow pins tool")
MODULE = importlib.util.module_from_spec(spec)
spec.loader.exec_module(MODULE)


class CanonicalWorkflowPinsTest(unittest.TestCase):
    def write_canonical_common(
        self, root: Path, overrides: dict[str, str] | None = None
    ) -> Path:
        values: dict[str, str] = {}
        for name in MODULE.canonical_names():
            if name.endswith("_REPOSITORY"):
                values[name] = "example/repository"
            elif name.endswith("_COMMIT"):
                values[name] = "a" * 40
            elif name.endswith("_SHA256"):
                values[name] = "b" * 64
            elif name.endswith("_SHA"):
                values[name] = "a" * 40
            elif name.endswith("_ASSET_NAME"):
                values[name] = "asset.tar.gz"
            elif name == "CI_CANONICAL_NODE_VERSION":
                values[name] = "24.18.0"
            elif name == "CI_CANONICAL_PYTHON_VERSION":
                values[name] = "3.14.6"
            else:
                values[name] = "v1.2.3"
        values.update(overrides or {})
        common = root / "ci/lib/common.sh"
        common.parent.mkdir(parents=True)
        common.write_text(
            "\n".join(f'{name}="{value}"' for name, value in values.items()) + "\n",
            encoding="utf-8",
        )
        return common

    def test_direct_invocation_needs_neither_cwd_nor_pythonpath(self) -> None:
        # The maintenance workflow runs the tool as a script. Without its own
        # import root the check fails and every version update stays blocked.
        environment = {
            name: value for name, value in os.environ.items() if name != "PYTHONPATH"
        }
        with tempfile.TemporaryDirectory() as directory:
            result = subprocess.run(
                [sys.executable, str(TOOL), "--check", "--root", str(ROOT)],
                cwd=directory,
                env=environment,
                capture_output=True,
                text=True,
                timeout=60,
                check=False,
            )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_record_field_replacement_is_scoped_to_record(self) -> None:
        text = "actions:\n  a:\n    version: old\n  b:\n    version: keep\n"
        result = MODULE.replace_record_field(text, "actions", "a", "version", "new")
        self.assertIn("  a:\n    version: new", result)
        self.assertIn("  b:\n    version: keep", result)

    def test_diagnostic_role_is_exact_and_separate_from_release_actions(self):
        import copy

        contract = MODULE._workflow_contract()
        self.assertEqual(contract.API_VERSION, 2)
        self.assertEqual(
            contract.ACTION_PATH, ".github/workflows/sonar-trusted-runtime-v2.yml"
        )
        self.assertEqual(contract.COMMIT, "3bc1beed461791f43abf3c9c0ce37122c63d04e2")
        self.assertEqual(contract.PARENT_REFERENCES, (contract.REFERENCE,))
        self.assertEqual(
            contract.PREVIOUS_COMMIT, "a5e199705f6fb4753abddad0233335a3f50cf1a1"
        )
        self.assertFalse(
            any(
                n.startswith(("CI_SONAR_DIAGNOSTIC_", "CI_ACTION_SONARQUBE_SCAN_"))
                for n in MODULE.canonical_names()
            )
        )
        line = "        uses: " + contract.UPSTREAM + "\n"
        self.assertEqual(MODULE._rewrite_remote_action_line(line, {}), (line, None))
        self.assertTrue(contract.immutable_action_reference(contract.UPSTREAM))
        self.assertFalse(contract.immutable_action_reference(contract.REFERENCE))
        for ref in (
            contract.REFERENCE,
            contract.REFERENCE.replace(contract.COMMIT, "a" * 40),
            contract.REFERENCE.replace(contract.COMMIT, "main"),
            contract.UPSTREAM.replace(contract.UPSTREAM.rsplit("@", 1)[1], "b" * 40),
        ):
            with self.subTest(reference=ref):
                self.assertIsNotNone(
                    MODULE._rewrite_remote_action_line("uses: " + ref + "\n", {})[1]
                )
        steps = contract.runtime_steps("framework")
        self.assertEqual(steps[-1], contract.scanner_step("framework"))
        self.assertTrue(contract.runtime_steps_allowed(steps, "framework"))
        self.assertFalse(contract.runtime_steps_allowed(steps, "parent"))
        for mode in ("node", "node-action", "bootstrap", "token", "duplicate"):
            altered = copy.deepcopy(steps)
            if mode == "node":
                altered[0]["with"]["node-version"] = "26"
            elif mode == "node-action":
                altered[0]["uses"] = "actions/setup-node@" + "a" * 40
            elif mode == "bootstrap":
                altered[1]["env"]["TRUSTED_BOOTSTRAP_COMMIT"] = "b" * 40
            elif mode == "token":
                altered[1]["env"]["SONAR_TOKEN"] = "unexpected"
            else:
                altered.append(copy.deepcopy(altered[1]))
            with self.subTest(mode=mode):
                self.assertFalse(contract.runtime_steps_allowed(altered, "framework"))
        previous = (ROOT / contract.PASSIVE_PREDECESSOR_PATH).read_text(
            encoding="utf-8"
        )
        self.assertFalse(contract.validate_bootstrap_source(previous))
        with tempfile.TemporaryDirectory() as temporary:
            selected = Path(temporary)
            historical = selected / contract.PASSIVE_PREDECESSOR_PATH
            historical.parent.mkdir(parents=True)
            historical.write_text(previous, encoding="utf-8")
            errors, outputs = MODULE.workflow_values(
                selected, MODULE.source_common(ROOT)
            )
            self.assertEqual((errors, outputs), ([], []))
            historical.write_text(previous + "\n", encoding="utf-8")
            errors, outputs = MODULE.workflow_values(
                selected, MODULE.source_common(ROOT)
            )
            self.assertTrue(
                any(
                    "immutable runtime data source changed" in error for error in errors
                )
            )
            self.assertEqual(outputs, [])
        bootstrap = (ROOT / contract.ACTION_PATH).read_text(encoding="utf-8")
        self.assertTrue(contract.validate_bootstrap_source(bootstrap))
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            path = root / contract.ACTION_PATH
            path.parent.mkdir(parents=True)
            path.write_text(bootstrap, encoding="utf-8")
            errors, outputs = MODULE.workflow_values(root, MODULE.source_common(ROOT))
            self.assertEqual((errors, outputs), ([], []))
            altered = bootstrap + "\n# changed immutable bootstrap\n"
            path.write_text(altered, encoding="utf-8")
            errors, outputs = MODULE.workflow_values(root, MODULE.source_common(ROOT))
            self.assertTrue(
                any(
                    "immutable runtime data source changed" in error for error in errors
                )
            )
            self.assertEqual(outputs, [])
            self.assertEqual(path.read_text(encoding="utf-8"), altered)

    def test_native_lock_producer_emits_and_checks_diagnostic_role(self):
        values = MODULE.source_common(ROOT)
        contract = MODULE._workflow_contract()
        self.assertFalse(
            any(
                n.startswith(("CI_SONAR_DIAGNOSTIC_", "CI_ACTION_SONARQUBE_SCAN_"))
                for n in values
            )
        )
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            path = root / "ci/tooling/security-tools.lock.yml"
            path.parent.mkdir(parents=True)
            path.write_bytes((ROOT / "ci/tooling/security-tools.lock.yml").read_bytes())
            expected = MODULE.lock_values(root, values)
            parsed = MODULE.yaml.safe_load(expected)
            self.assertNotIn("diagnostic_actions", parsed)
            self.assertNotIn("SonarSource/sonarqube-scan-action", parsed["actions"])
            provider = contract.readonly_action_pins()[
                "SonarSource/sonarqube-scan-action"
            ]
            self.assertEqual(
                provider["immutable_commit"], contract.UPSTREAM.rsplit("@", 1)[1]
            )
            node = parsed["actions"]["actions/setup-node"]
            self.assertEqual(node["version"], "v7.2.0")
            self.assertEqual(
                node["immutable_commit"], "8fccf151e3ba8038c300f83b40c8fd1e94f9c5ce"
            )
            changed = dict(values)
            for role, version, commit in (
                ("CHECKOUT", "v99.0.0", "c" * 40),
                ("SETUP_PYTHON", "v98.0.0", "d" * 40),
            ):
                changed["CI_ACTION_" + role + "_VERSION"] = version
                changed["CI_ACTION_" + role + "_COMMIT"] = commit
            updated = MODULE.lock_values(root, changed)
            generated = MODULE.yaml.safe_load(updated)
            for repo, version, commit in (
                ("actions/checkout", "v99.0.0", "c" * 40),
                ("actions/setup-python", "v98.0.0", "d" * 40),
            ):
                self.assertEqual(generated["actions"][repo]["version"], version)
                self.assertEqual(generated["actions"][repo]["immutable_commit"], commit)
            self.assertEqual(generated["actions"]["actions/setup-node"], node)
            self.assertNotIn("diagnostic_actions", generated)
            self.assertNotIn("SonarSource/sonarqube-scan-action", generated["actions"])
            path.write_bytes(updated)
            self.assertEqual(MODULE.lock_values(root, changed), updated)
            for section in (
                b"diagnostic_actions: {}\n",
                b"diagnostic_actions: []\n",
                b"diagnostic_actions: invalid\n",
                b"diagnostic_actions:\n  sonar-private:\n    immutable_commit: "
                + b"a" * 40
                + b"\n",
                b"diagnostic_actions: {}\ndiagnostic_actions: {}\n",
            ):
                corrupted = expected + b"\n" + section
                path.write_bytes(corrupted)
                with self.subTest(section=section), self.assertRaises(MODULE.PinError):
                    MODULE.lock_values(root, values)
                self.assertEqual(path.read_bytes(), corrupted)

    def test_source_discovery_rejects_incomplete_new_group(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            common = self.write_canonical_common(root)
            common.write_text(
                common.read_text(encoding="utf-8")
                + 'CI_ACTION_NEW_REPOSITORY="example/new"\n',
                encoding="utf-8",
            )
            with self.assertRaisesRegex(MODULE.PinError, "incomplete canonical group"):
                MODULE.source_common(root)

    def test_workflow_generation_updates_pin_and_comment(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            workflow_dir = root / ".github/workflows"
            workflow_dir.mkdir(parents=True)
            workflow = workflow_dir / "test.yml"
            workflow.write_text(
                "steps:\n  - uses: actions/checkout@" + "0" * 40 + " # v0.0.0\n",
                encoding="utf-8",
            )
            values = {
                "CI_ACTION_CHECKOUT_REPOSITORY": "actions/checkout",
                "CI_ACTION_CHECKOUT_COMMIT": "a" * 40,
                "CI_ACTION_CHECKOUT_VERSION": "v7.0.1",
            }
            errors, outputs = MODULE.workflow_values(root, values)
            self.assertEqual(errors, [])
            self.assertEqual(len(outputs), 1)
            self.assertIn(
                "actions/checkout@" + "a" * 40 + " # v7.0.1", outputs[0][1].decode()
            )

    def test_unknown_remote_action_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            workflow_dir = root / ".github/workflows"
            workflow_dir.mkdir(parents=True)
            (workflow_dir / "unknown.yml").write_text(
                "steps:\n  - uses: example/action@main\n", encoding="utf-8"
            )
            errors, _ = MODULE.workflow_values(root, {})
            self.assertTrue(any("unknown or unsupported" in error for error in errors))

    def test_codeql_subaction_uses_repository_pin(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            workflow_dir = root / ".github/workflows"
            workflow_dir.mkdir(parents=True)
            (workflow_dir / "codeql.yml").write_text(
                "steps:\n  - uses: github/codeql-action/init@"
                + "0" * 40
                + " # v0.0.0\n",
                encoding="utf-8",
            )
            values = {
                "CI_ACTION_CODEQL_REPOSITORY": "github/codeql-action",
                "CI_ACTION_CODEQL_COMMIT": "b" * 40,
                "CI_ACTION_CODEQL_VERSION": "v4.37.6",
            }
            errors, outputs = MODULE.workflow_values(root, values)
            self.assertEqual(errors, [])
            self.assertIn(
                "github/codeql-action/init@" + "b" * 40 + " # v4.37.6",
                outputs[0][1].decode(),
            )

    def test_canonical_common_is_parsed_without_executing_injected_command(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            marker = root / "unexpected-command-marker"
            self.write_canonical_common(
                root,
                {"CI_CANONICAL_NODE_VERSION": f"$(touch {marker})"},
            )
            with self.assertRaises(MODULE.PinError):
                MODULE.source_common(root)
            self.assertFalse(marker.exists())

    def test_asset_name_allows_only_its_own_version_expansion(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.write_canonical_common(
                root,
                {
                    "CI_SECURITY_TOOL_SCORECARD_VERSION": "v5.5.0",
                    "CI_SECURITY_TOOL_SCORECARD_ASSET_NAME": "scorecard_${CI_SECURITY_TOOL_SCORECARD_VERSION#v}_linux_amd64.tar.gz",
                },
            )
            values = MODULE.source_common(root)
            self.assertEqual(
                values["CI_SECURITY_TOOL_SCORECARD_ASSET_NAME"],
                "scorecard_5.5.0_linux_amd64.tar.gz",
            )

    def test_asset_name_rejects_an_unapproved_expansion(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.write_canonical_common(
                root,
                {"CI_SECURITY_TOOL_SCORECARD_ASSET_NAME": "$CI_CANONICAL_NODE_VERSION"},
            )
            with self.assertRaises(MODULE.PinError):
                MODULE.source_common(root)

    def test_node_version_is_generated_from_the_canonical_literal(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            workflow_dir = root / ".github/workflows"
            workflow_dir.mkdir(parents=True)
            (workflow_dir / "node.yml").write_text(
                "steps:\n"
                "  - uses: actions/setup-node@" + "0" * 40 + " # v0.0.0\n"
                "    with:\n"
                '      node-version: "0.0.0"\n',
                encoding="utf-8",
            )
            values = {
                "CI_ACTION_SETUP_NODE_REPOSITORY": "actions/setup-node",
                "CI_ACTION_SETUP_NODE_COMMIT": "c" * 40,
                "CI_ACTION_SETUP_NODE_VERSION": "v7.0.0",
                "CI_CANONICAL_NODE_VERSION": "25.0.0",
            }
            errors, outputs = MODULE.workflow_values(root, values)
            self.assertEqual(errors, [])
            output = outputs[0][1].decode()
            self.assertIn("actions/setup-node@" + "c" * 40 + " # v7.0.0", output)
            self.assertIn('node-version: "25.0.0"', output)

        # Normal pin rotation is independent of the exact analysis runtime role.
        contract = MODULE._workflow_contract()
        text = (ROOT / ".github/workflows/sonarqube.yml").read_text(encoding="utf-8")
        values = MODULE.source_common(ROOT)
        values.update(
            CI_ACTION_CHECKOUT_VERSION="v99.0.0",
            CI_ACTION_CHECKOUT_COMMIT="c" * 40,
            CI_ACTION_SETUP_PYTHON_VERSION="v98.0.0",
            CI_ACTION_SETUP_PYTHON_COMMIT="d" * 40,
            CI_CANONICAL_NODE_VERSION="99.0.0",
        )
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            path = root / ".github/workflows/sonarqube.yml"
            path.parent.mkdir(parents=True)
            path.write_text(text, encoding="utf-8")
            errors, outputs = MODULE.workflow_values(root, values)
            self.assertEqual(errors, [])
            self.assertEqual(len(outputs), 1)
            changed = outputs[0][1].decode()
            actions = {
                "CHECKOUT": "actions/checkout@" + "c" * 40,
                "SETUP_PYTHON": "actions/setup-python@" + "d" * 40,
            }
            self.assertTrue(
                contract.framework_workflow_allowed(changed, canonical_actions=actions)
            )
            steps = MODULE.yaml.load(changed, Loader=MODULE.yaml.BaseLoader)["jobs"][
                "sonarqube"
            ]["steps"]
            i = next(
                i for i, step in enumerate(steps) if step.get("id") == "trusted-wrapper"
            )
            self.assertEqual(steps[i - 1 : i + 2], contract.runtime_steps("framework"))
            self.assertEqual(steps[i - 1]["with"]["node-version"], "24")
            altered = text.replace(
                "actions/setup-node@8fccf151e3ba8038c300f83b40c8fd1e94f9c5ce",
                "actions/setup-node@" + "f" * 40,
                1,
            )
            self.assertNotEqual(altered, text)
            path.write_text(altered, encoding="utf-8")
            errors, outputs = MODULE.workflow_values(root, values)
            self.assertTrue(
                any(
                    "complete reviewed runtime workflow changed" in error
                    for error in errors
                )
            )
            self.assertEqual(outputs, [])
            self.assertEqual(path.read_text(encoding="utf-8"), altered)
        # Offline resolver checks: the fixed Node tuple never reaches release APIs.
        spec = importlib.util.spec_from_file_location(
            "_canonical_pins_runtime_updater",
            ROOT / "ci/tools/update-workflow-tools.py",
        )
        assert spec is not None
        assert spec.loader is not None
        updater = importlib.util.module_from_spec(spec)
        with mock.patch.dict(sys.modules, {spec.name: updater}):
            spec.loader.exec_module(updater)
            _, data, _ = updater.load_lock(ROOT)
            name = "actions/setup-node"
            baseline = data["actions"][name]
            with mock.patch.object(updater, "selected_action_release") as resolver:
                self.assertIsNone(updater.action_candidate(name, baseline))
                with self.assertRaisesRegex(
                    updater.UpdateError,
                    "setup-node baseline differs from the frozen workflow runtime tuple",
                ):
                    updater.action_candidate(
                        name, dict(baseline, immutable_commit="f" * 40)
                    )
                resolver.assert_not_called()
            unchanged = {
                key: baseline[key]
                for key in ("version", "immutable_commit", "upstream_release")
            }
            self.assertIsNone(
                updater.validate_changed_record("actions", name, baseline, unchanged)
            )
            changed = dict(
                unchanged,
                version="v99.0.0",
                immutable_commit="f" * 40,
                upstream_release="https://github.com/actions/setup-node/releases/tag/v99.0.0",
            )
            with self.assertRaisesRegex(
                updater.UpdateError,
                "frozen runtime setup-node tuple requires explicit workflow contract review",
            ):
                updater.validate_changed_record("actions", name, baseline, changed)
            for repo in ("actions/checkout", "actions/setup-python"):
                with (
                    mock.patch.object(
                        updater,
                        "selected_action_release",
                        return_value={
                            "tag_name": "v99.0.0",
                            "draft": False,
                            "prerelease": False,
                        },
                    ),
                    mock.patch.object(
                        updater, "release_tag_commit", return_value="e" * 40
                    ),
                ):
                    candidate = updater.action_candidate(repo, data["actions"][repo])
                self.assertEqual(candidate["version"], "v99.0.0")
                self.assertEqual(candidate["immutable_commit"], "e" * 40)

    def test_osv_legacy_compatibility_tuple_is_generated_from_common(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            workflow_dir = root / ".github/workflows"
            workflow_dir.mkdir(parents=True)
            (workflow_dir / "ci-security-osv.yml").write_text(
                "jobs:\n  pull-request-head:\n    steps:\n      - env:\n"
                "          OSV_LEGACY_BASE_SHA: " + "0" * 40 + "\n"
                "          OSV_LEGACY_BASE_VERSION: 0.0.0\n"
                "          OSV_PY314_BASE_SHA: " + "0" * 40 + "\n"
                "          OSV_PY314_BASE_VERSION: 0.0.0\n"
                "          OSV_PY314_MAINTENANCE_BASE_SHA: " + "0" * 40 + "\n"
                "          OSV_PY314_TOOLING_BASE_SHA: " + "0" * 40 + "\n"
                "      - env:\n"
                "          OSV_PY314_BASE_SHA: " + "0" * 40 + "\n"
                "          OSV_PY314_BASE_VERSION: 0.0.0\n"
                "          OSV_PY314_MAINTENANCE_BASE_SHA: " + "0" * 40 + "\n"
                "          OSV_PY314_TOOLING_BASE_SHA: " + "0" * 40 + "\n",
                encoding="utf-8",
            )
            values = {
                "CI_OSV_LEGACY_BASE_SHA": "a" * 40,
                "CI_OSV_LEGACY_BASE_VERSION": "3.13.14",
                "CI_OSV_PY314_BASE_SHA": "b" * 40,
                "CI_OSV_PY314_BASE_VERSION": "3.14.10",
                "CI_OSV_PY314_MAINTENANCE_BASE_SHA": "c" * 40,
                "CI_OSV_PY314_TOOLING_BASE_SHA": "d" * 40,
            }
            errors, outputs = MODULE.workflow_values(root, values)
            self.assertEqual(errors, [])
            output = outputs[0][1].decode()
            self.assertIn("OSV_LEGACY_BASE_SHA: " + "a" * 40, output)
            self.assertIn("OSV_LEGACY_BASE_VERSION: 3.13.14", output)
            self.assertEqual(output.count("OSV_PY314_BASE_SHA: " + "b" * 40), 2)
            self.assertEqual(output.count("OSV_PY314_BASE_VERSION: 3.14.10"), 2)
            self.assertEqual(
                output.count("OSV_PY314_MAINTENANCE_BASE_SHA: " + "c" * 40), 2
            )
            self.assertEqual(output.count("OSV_PY314_TOOLING_BASE_SHA: " + "d" * 40), 2)

    def test_write_validates_unknown_action_before_writing_generated_drift(
        self,
    ) -> None:
        """An invalid workflow must not leave a partially regenerated checkout."""

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            paths = [
                root / "ci/tooling/security-tools.lock.yml",
                root / ".github/workflows/unknown.yml",
                root / "docs/github-actions-workflow-security.md",
                root / "docs/github-actions-workflow-security.de.md",
            ]
            for path in paths:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(b"original\n")
            generated = [(paths[1], b"generated\n")]
            documentation = [(paths[2], b"generated\n"), (paths[3], b"generated\n")]
            with (
                mock.patch.object(MODULE, "source_common", return_value={}),
                mock.patch.object(MODULE, "lock_values", return_value=b"generated\n"),
                mock.patch.object(
                    MODULE,
                    "workflow_values",
                    return_value=(
                        ["unknown or unsupported remote Action example/action@main"],
                        generated,
                    ),
                ),
                mock.patch.object(
                    MODULE, "documentation_values", return_value=documentation
                ),
            ):
                result = MODULE.main(["--write", "--root", str(root)])
            self.assertEqual(result, 2)
            self.assertEqual(
                [path.read_bytes() for path in paths], [b"original\n"] * len(paths)
            )

    def test_write_rejects_symlinked_generated_output(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            lock = root / "ci/tooling/security-tools.lock.yml"
            outside = root.parent / "workflow-pins-outside.yml"
            lock.parent.mkdir(parents=True)
            outside.write_bytes(b"outside\n")
            lock.symlink_to(outside)
            with self.assertRaises(MODULE.PinError):
                MODULE.validate_managed_path(root, lock)
            outside.unlink()


if __name__ == "__main__":
    unittest.main()
