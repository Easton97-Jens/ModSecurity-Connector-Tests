"""Closed diagnostic-role controls independent of the scanner's execution tests."""
from __future__ import annotations

from copy import deepcopy
from pathlib import Path
import tempfile
import unittest

from modsecurity_test_framework.workflow_payloads import trusted_workflow_contract, trusted_workflow_files

_DIAGNOSTICS = trusted_workflow_contract(
    "sonarqube.yml", "contracts/private-diagnostics.py",
    "bf5ed010dfcab68b4bad83e7c28bf9e022cd5ca79b5ea173aec0075bc96d2d59", job_id="sonarqube", step_id="support-payload")
ACTION_PATH, COMMIT = _DIAGNOSTICS.ACTION_PATH, _DIAGNOSTICS.COMMIT
PARENT_REFERENCES, PREVIOUS_COMMIT = _DIAGNOSTICS.PARENT_REFERENCES, _DIAGNOSTICS.PREVIOUS_COMMIT
REFERENCE, UPSTREAM = _DIAGNOSTICS.REFERENCE, _DIAGNOSTICS.UPSTREAM
canonical_role, scanner_allowed, scanner_step = _DIAGNOSTICS.canonical_role, _DIAGNOSTICS.scanner_allowed, _DIAGNOSTICS.scanner_step
validate_frozen_metadata = _DIAGNOSTICS.validate_frozen_metadata

from modsecurity_test_framework.workflow_sources import (
    WorkflowSourceError, expand_workflow_source,
)
import yaml

ROOT = Path(__file__).resolve().parents[2]


class DiagnosticCallerTests(unittest.TestCase):
    def test_two_complete_paths_preserve_original_scope(self):
        immutable = _DIAGNOSTICS.immutable_runtime_action_pins()
        self.assertEqual(set(immutable), {"SETUP_NODE"})
        role = immutable["SETUP_NODE"]
        self.assertEqual(role["node_version"], "24")
        immutable["SETUP_NODE"]["node_version"] = "unreviewed"
        self.assertEqual(_DIAGNOSTICS.immutable_runtime_action_pins()["SETUP_NODE"]["node_version"], "24")
        role = _DIAGNOSTICS.immutable_runtime_action_pins()["SETUP_NODE"]
        for owner in ("parent", "framework"):
            runtime = _DIAGNOSTICS.runtime_steps(owner)
            node = [item for item in runtime if item.get("uses", "").startswith(role["repository"] + "@")]
            self.assertEqual(len(node), 1)
            self.assertEqual(node[0]["uses"], role["repository"] + "@" + role["immutable_commit"])
            self.assertEqual(node[0]["with"], {"node-version": role["node_version"], "check-latest": "false"})
            from unittest.mock import patch
            for latest in ("missing", "true", False):
                changed = deepcopy(_DIAGNOSTICS.RUNTIME_STEPS)
                changed_node = next(item for item in changed[owner]
                                    if item.get("uses", "").startswith(role["repository"] + "@"))
                if latest == "missing":
                    del changed_node["with"]["check-latest"]
                else:
                    changed_node["with"]["check-latest"] = latest
                with self.subTest(owner=owner, check_latest=latest), patch.object(
                        _DIAGNOSTICS, "RUNTIME_STEPS", changed), self.assertRaises(ValueError):
                    _DIAGNOSTICS.immutable_runtime_action_pins()
            with self.assertRaises(ValueError):
                scanner_step(owner, wrapped=False)
            step = scanner_step(owner)
            self.assertTrue(scanner_allowed(step, owner))
            self.assertTrue(_DIAGNOSTICS.runtime_steps_allowed(_DIAGNOSTICS.runtime_steps(owner), owner))
            mutations = []
            for field,value in (("uses", "./.github/actions/sonar-private"),
                                ("run", "echo unsafe"), ("continue-on-error", True)):
                mutant=deepcopy(step);mutant[field]=value;mutations.append(mutant)
            for field,value in (("INPUT_SCANNERVERSION", "latest"),
                                ("INPUT_ARGS", step["env"]["INPUT_ARGS"]+" -Dsonar.exclusions=**"),
                                ("INPUT_OWNER-MODE", "unrelated"),
                                ("INPUT_UPSTREAM-ACTION", "other/scanner@"+"a"*40)):
                mutant=deepcopy(step);mutant["env"][field]=value;mutations.append(mutant)
            mutant=deepcopy(step);mutant["env"]["OTHER_TOKEN"]="extra";mutations.append(mutant)
            for mutant in mutations:
                with self.subTest(owner=owner,mutant=mutant):
                    self.assertFalse(scanner_allowed(mutant,owner))
            sequence=_DIAGNOSTICS.runtime_steps(owner)
            sequence.insert(0, {"run":"echo unsafe","env":{"SONAR_TOKEN":"extra"}})
            self.assertFalse(_DIAGNOSTICS.runtime_steps_allowed(sequence,owner))

    def test_role_is_not_a_generic_repository_pin(self):
        data={"repository":_DIAGNOSTICS.REPOSITORY,"workflow_path":ACTION_PATH,"commit":COMMIT}
        self.assertEqual(canonical_role(data),REFERENCE)
        for field in data:
            mutant=dict(data);mutant[field]+="other"
            with self.assertRaises(ValueError):canonical_role(mutant)
        with self.assertRaises(ValueError):
            canonical_role({"CI_SONAR_DIAGNOSTIC_REPOSITORY":data["repository"],
                            "CI_SONAR_DIAGNOSTIC_ACTION_PATH":ACTION_PATH,"CI_SONAR_DIAGNOSTIC_COMMIT":COMMIT})

    def test_frozen_metadata_and_main_are_exact(self):
        read=lambda base,relative:(base/relative).read_text(encoding="utf-8")
        validate_frozen_metadata(ROOT,ACTION_PATH,read)
        from unittest.mock import patch
        from types import MappingProxyType
        from modsecurity_test_framework import workflow_payloads as payloads
        payloads._payloads.cache_clear()
        with patch.object(payloads, "_canonical_workflow", wraps=payloads._canonical_workflow) as current_source:
            first = payloads.trusted_workflow_files(
                "sonar-trusted-runtime-v2.yml", job_id="bootstrap", step_id="trusted-wrapper")
            second = payloads.trusted_workflow_files(
                "sonar-trusted-runtime-v2.yml", job_id="bootstrap", step_id="trusted-wrapper")
            self.assertEqual(current_source.call_count, 2)
            self.assertIs(first, second)
            self.assertIsInstance(first, MappingProxyType)
            self.assertEqual(payloads._payloads.cache_info().hits, 1)
            with self.assertRaises(TypeError):
                first["unreviewed.py"] = "pass"
            before = payloads._payloads.cache_info().misses
            with self.assertRaises(payloads.WorkflowPayloadError):
                payloads.trusted_workflow_files(
                    "sonar-trusted-runtime-v2.yml", job_id="bootstrap", step_id="unreviewed")
            self.assertEqual(current_source.call_count, 3)
            self.assertEqual(payloads._payloads.cache_info().misses, before + 1)
            before = payloads._payloads.cache_info().misses
            with self.assertRaises(payloads.WorkflowPayloadError):
                payloads.trusted_workflow_files(
                    "sonar-trusted-runtime-v2.yml", job_id="unreviewed", step_id="trusted-wrapper")
            self.assertEqual(current_source.call_count, 4)
            self.assertEqual(payloads._payloads.cache_info().misses, before + 1)
        original_text = (ROOT / ACTION_PATH).read_text(encoding="utf-8")
        data_header = "          : <<'PY_WORKFLOW_FILES'\n"
        python_header = "          python3 - <<'PY_WORKFLOW_FILES'\n"
        self.assertEqual(original_text.count(data_header), 1)
        python_data = original_text.replace(data_header, python_header, 1)
        self.assertEqual(dict(payloads._payloads(python_data, "bootstrap", "trusted-wrapper")), dict(first))
        self.assertFalse(_DIAGNOSTICS.validate_bootstrap_source(python_data))
        for header in ("          bash <<'PY_WORKFLOW_FILES'\n",
                       "          python3 -u - <<'PY_WORKFLOW_FILES'\n",
                       data_header + python_header):
            with self.subTest(unreviewed_header=header), self.assertRaises(payloads.WorkflowPayloadError):
                payloads._payloads(original_text.replace(data_header, header, 1),
                                  "bootstrap", "trusted-wrapper")
        before = payloads._payloads.cache_info().misses
        changed_text = original_text + "\n# exact text identity changed\n"
        self.assertEqual(dict(payloads._payloads(changed_text, "bootstrap", "trusted-wrapper")), dict(first))
        self.assertEqual(payloads._payloads.cache_info().misses, before + 1)
        self.assertFalse(_DIAGNOSTICS.validate_bootstrap_source(changed_text))
        for index in range(6):
            payloads._payloads(original_text + "\n# bounded literal input " + str(index) + "\n",
                              "bootstrap", "trusted-wrapper")
        self.assertEqual(payloads._payloads.cache_info().maxsize, 4)
        self.assertEqual(payloads._payloads.cache_info().currsize, 4)
        first_contract = payloads.trusted_workflow_contract(
            "sonarqube.yml", "contracts/private-diagnostics.py",
            "bf5ed010dfcab68b4bad83e7c28bf9e022cd5ca79b5ea173aec0075bc96d2d59", job_id="sonarqube", step_id="support-payload")
        second_contract = payloads.trusted_workflow_contract(
            "sonarqube.yml", "contracts/private-diagnostics.py",
            "bf5ed010dfcab68b4bad83e7c28bf9e022cd5ca79b5ea173aec0075bc96d2d59", job_id="sonarqube", step_id="support-payload")
        self.assertIsNot(first_contract, second_contract)
        files=dict(trusted_workflow_files("sonar-trusted-runtime-v2.yml",job_id="bootstrap",step_id="trusted-wrapper"))
        _DIAGNOSTICS.validate_frozen_runtime(files)
        for name in files:
            mutant=dict(files);mutant[name]+="\n"
            with self.subTest(payload=name),self.assertRaises(ValueError):
                _DIAGNOSTICS.validate_frozen_runtime(mutant)
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary);role=root/ACTION_PATH;role.parent.mkdir(parents=True)
            original=(ROOT/ACTION_PATH).read_bytes();role.write_bytes(original)
            validate_frozen_metadata(root,ACTION_PATH,read)
            role.write_bytes(original+b"\n")
            with self.assertRaises(ValueError):validate_frozen_metadata(root,ACTION_PATH,read)
            role.write_bytes(original)
            with self.assertRaises(ValueError):validate_frozen_metadata(root,ACTION_PATH.replace(".yml",".yaml"),read)
            role.unlink();role.symlink_to(ROOT/ACTION_PATH)
            with self.assertRaises((ValueError,OSError)):validate_frozen_metadata(root,ACTION_PATH,read)


        # A4 survives only as an exact passive source; it is not the current runtime.
        predecessor = _DIAGNOSTICS.PASSIVE_PREDECESSOR_PATH
        previous = (ROOT / predecessor).read_bytes()
        self.assertFalse(_DIAGNOSTICS.validate_bootstrap_source(previous.decode("utf-8")))
        self.assertTrue(_DIAGNOSTICS.validate_passive_bootstrap_source(previous.decode("utf-8"), predecessor))
        self.assertFalse(_DIAGNOSTICS.validate_passive_bootstrap_source(original_text, predecessor))
        self.assertFalse(_DIAGNOSTICS.validate_passive_bootstrap_source(previous.decode("utf-8"), ACTION_PATH))
        with tempfile.TemporaryDirectory() as temporary:
            selected = Path(temporary)
            historical = selected / predecessor
            historical.parent.mkdir(parents=True)
            historical.write_bytes(previous)
            validate_frozen_metadata(selected, predecessor, read)
            historical.write_bytes(previous + b"\n")
            with self.assertRaises(ValueError):
                validate_frozen_metadata(selected, predecessor, read)
            historical.write_bytes(previous)
            with self.assertRaises(ValueError):
                validate_frozen_metadata(selected, predecessor.replace(".yml", ".yaml"), read)
            with self.assertRaises(ValueError):
                validate_frozen_metadata(selected, ".github/workflows/nested/sonar-trusted-runtime.yml", read)
            historical.unlink()
            historical.symlink_to(ROOT / predecessor)
            with self.assertRaises((ValueError, OSError)):
                validate_frozen_metadata(selected, predecessor, read)

    def test_parent_may_call_the_previous_reviewed_revision_during_the_transition(self):
        # Keep this existing selector; A4 is a passive predecessor, never a current runtime role.
        self.assertEqual(PREVIOUS_COMMIT, "a5e199705f6fb4753abddad0233335a3f50cf1a1")
        self.assertEqual(PARENT_REFERENCES,(REFERENCE,))
        predecessor_reference = (_DIAGNOSTICS.REPOSITORY + "/" + _DIAGNOSTICS.PASSIVE_PREDECESSOR_PATH + "@" + PREVIOUS_COMMIT)
        for owner in ("parent", "framework"):
            with self.assertRaises(ValueError):
                scanner_step(owner, reference=predecessor_reference)
            with self.assertRaises(ValueError):
                scanner_step(owner, reference=REFERENCE.rsplit("@", 1)[0] + "@" + PREVIOUS_COMMIT)
        for reference in (REFERENCE.rsplit("@",1)[0]+"@"+"b"*40,
                          REFERENCE.rsplit("@",1)[0]+"@main",
                          REFERENCE.replace("sonar-trusted-runtime","other-runtime"),
                          "Easton97-Jens/ModSecurity-test-Framework/.github/actions/sonar-private@"+"a"*40):
            for owner in ("parent","framework"):
                with self.subTest(reference=reference,owner=owner),self.assertRaises(ValueError):
                    scanner_step(owner,reference=reference)

    def test_expander_preserves_only_the_complete_parent_role(self):
        with tempfile.TemporaryDirectory() as temporary:
            for selected in (COMMIT,"a"*40):
                steps=_DIAGNOSTICS.runtime_steps("parent")
                document={"name":"Source fixture","on":"push","jobs":{"analysis":{"steps":steps}}}
                text=yaml.safe_dump(document,sort_keys=False)
                self.assertEqual(expand_workflow_source(text,framework_root=Path(temporary),
                    framework_revision=selected,workflow_name="sonarqube.yml"),text)
                for mutation in ("wrong-sha","wrong-path","wrong-profile","wrong-upstream","scope"):
                    mutant=deepcopy(document);sequence=mutant["jobs"]["analysis"]["steps"];target=sequence[-1]
                    if mutation=="wrong-sha":sequence[1]["env"]["TRUSTED_BOOTSTRAP_COMMIT"]="b"*40
                    elif mutation=="wrong-path":sequence[1]["run"]=sequence[1]["run"].replace(".github/workflows/sonar-trusted-runtime-v2.yml",".github/workflows/other.yml")
                    elif mutation=="wrong-profile":target["env"]["INPUT_OWNER-MODE"]="framework"
                    elif mutation=="wrong-upstream":target["env"]["INPUT_UPSTREAM-ACTION"]=UPSTREAM[:-40]+"b"*40
                    else:target["env"]["INPUT_ARGS"]+=" -Dsonar.sources=unrelated"
                    with self.subTest(mutation=mutation),self.assertRaises(WorkflowSourceError):
                        expand_workflow_source(yaml.safe_dump(mutant),framework_root=Path(temporary),
                            framework_revision=selected,workflow_name="sonarqube.yml")
                with self.assertRaises(WorkflowSourceError):
                    expand_workflow_source(text,framework_root=Path(temporary),framework_revision=selected,
                                           workflow_name="different.yml")
