"""Pure copied-source identity/context controls; compiler proof is build-only."""
from modsecurity_test_framework.connector_context import connector_root, source_path, load_source
from modsecurity_test_framework.storage import storage_root

import importlib.util
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch


ROOT = connector_root()
from contextlib import ExitStack
from modsecurity_test_framework.storage import storage_root
from modsecurity_test_framework.workflow_payloads import trusted_workflow_contract
from modsecurity_test_framework.workflow_test_payloads import materialized_workflow_files

_PAYLOAD_CONTRACT_SHA256 = '2ec098ab2af477400c3d333659c751052c8bcb53eb99e91f468940da58f6a368'
_PAYLOAD_CONTRACT = trusted_workflow_contract(
    "sonarqube.yml", "contracts/private-diagnostics.py", _PAYLOAD_CONTRACT_SHA256,
    job_id="sonarqube", step_id="support-payload")
_PAYLOAD_PATHS = {'ci/checks/analysis/sonar-native-security/go_provenance.py': 'connector_suite/modsecurity_connector_ci/checks/analysis/sonar-native-security/go_provenance.py', 'ci/checks/analysis/sonar-native-security/build-target.py': 'connector_suite/modsecurity_connector_ci/checks/analysis/sonar-native-security/build-target.py', 'ci/checks/analysis/sonar-native-security/validate.py': 'connector_suite/modsecurity_connector_ci/checks/analysis/sonar-native-security/validate.py', 'private-path-routing': 'connector_suite/modsecurity_connector_ci/checks/analysis/sonar_support_paths.py'}
_PAYLOAD_STACK = ExitStack()
_PAYLOAD_TREE = _PAYLOAD_STACK.enter_context(materialized_workflow_files(
    "sonarqube.yml", tuple(_PAYLOAD_PATHS.values()),
    {**_PAYLOAD_CONTRACT.EXPECTED_PAYLOADS, "contracts/private-diagnostics.py": _PAYLOAD_CONTRACT_SHA256},
    parent=storage_root(create=False)))
_PAYLOAD_ROOT = _PAYLOAD_TREE.root
unittest.addModuleCleanup(_PAYLOAD_STACK.close)


def payload_source(logical):
    """Return one explicitly selected workflow test input, never a product alias."""
    return _PAYLOAD_ROOT / _PAYLOAD_PATHS[logical]


from modsecurity_connector_ci.lib import native_source_mapping as MAPPING
GO_PROVENANCE = _PAYLOAD_TREE.load_source(payload_source('ci/checks/analysis/sonar-native-security/go_provenance.py'))
BUILDER = _PAYLOAD_TREE.load_source(payload_source(
    'ci/checks/analysis/sonar-native-security/build-target.py'))


class LighttpdRuntimeSourceNamesTest(unittest.TestCase):
    def test_native_lighttpd_producers_use_relative_runtime_names(self):
        validator = _PAYLOAD_TREE.load_source(payload_source('ci/checks/analysis/sonar-native-security/validate.py'))
        from modsecurity_test_framework.connector_context import test_root
        framework = test_root()
        with patch.object(BUILDER._PATHS, "framework_source", side_effect=lambda relative: framework / relative) as actual_source:
            names = BUILDER.runtime_source_names(ROOT)
        actual_source.assert_called_once_with(
            "connector_suite/modsecurity_connector_ci/lib/common_runtime_source.py")
        self.assertIn("common/runtime/msconnector_runtime.c", names)
        for target in ("lighttpd-patched-module", "lighttpd-stock-sidecar"):
            with self.subTest(target=target):
                accepted = validator._declared_sources(
                    {"target": target, "sources": names}, ROOT)
                self.assertEqual(accepted, {str(ROOT / name) for name in names})


class NativeSourceMappingTest(unittest.TestCase):
    def setUp(self):
        storage = storage_root()
        self.temporary = tempfile.TemporaryDirectory(prefix="sonar-source-map-unit-", dir=storage)
        self.addCleanup(self.temporary.cleanup)
        root = Path(self.temporary.name)
        checkout, copied_root = root / "checkout", root / "copied"
        checkout.mkdir()
        copied_root.mkdir()
        self.source = checkout / "product.c"
        self.header = checkout / "product.h"
        self.copied_source = copied_root / "renamed-product.c"
        self.copied_header = copied_root / "product.h"
        self.source.write_text('#include "product.h"\nint product(void) { return VALUE; }\n')
        self.header.write_text("#define VALUE 0\n")
        self.copied_source.write_bytes(self.source.read_bytes())
        self.copied_header.write_bytes(self.header.read_bytes())
        producer = checkout / "native-producer.sh"
        producer.write_text("# unit-only producer identity fixture\n")
        archive = root / "unit-archive"
        archive.write_bytes(b"unit-only pinned context identity")
        self.manifest = {"schema": 1, "checkout": str(checkout), "copy_root": str(copied_root),
                         "producer": {"path": str(producer), "sha256": MAPPING.digest(producer)},
                         "context_files": {str(archive): MAPPING.digest(archive)},
                         "files": {str(self.copied_source): {"original": str(self.source),
                                                               "sha256": MAPPING.digest(self.source)},
                                   str(self.copied_header): {"original": str(self.header),
                                                               "sha256": MAPPING.digest(self.header)}}}
        self.root = root

    def test_original_source_and_header_context_admitted(self):
        MAPPING.verify_dependency_context([self.copied_source, self.copied_header],
                                          [self.source, self.header], self.manifest)

    def test_altered_copied_header_rejected(self):
        self.copied_header.write_text("#define VALUE 1\n")
        with self.assertRaisesRegex(ValueError, "copied source/header identity mismatch"):
            MAPPING.verify_dependency_context([self.copied_source, self.copied_header],
                                              [self.source, self.header], self.manifest)

    def test_shared_writable_ancestor_rejected(self):
        shared = self.root / "shared-parent"
        shared.mkdir()
        shared.chmod(0o777)
        output = shared / "not-created-parent/fresh-run"
        with self.assertRaisesRegex(ValueError, "untrusted shared writes"):
            BUILDER.verify_build_output_ancestry(output)
        self.assertFalse(output.exists())
        self.assertFalse(output.parent.exists())


if os.environ.get("ON_DEMAND_TESTS") != "1":
    def load_tests(loader, standard_tests, pattern):
        from modsecurity_connector_ci.lib.active_test_inventory import module_load_tests
        return module_load_tests(loader, standard_tests, pattern)


if __name__ == "__main__":
    unittest.main()
