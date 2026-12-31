"""Bounded literal payloads from canonical Framework workflows.

This module never executes run blocks, imports candidate workflow code, changes
source roots, or selects a contract by a caller-provided digest alone.
"""
from __future__ import annotations

import ast
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import types
from functools import lru_cache
from collections.abc import Mapping
from types import MappingProxyType

import yaml
from yaml.nodes import MappingNode, ScalarNode, SequenceNode
from yaml.tokens import AliasToken, AnchorToken, TagToken

MAX_WORKFLOW_BYTES = 1024 * 1024
MAX_PAYLOAD_FILES = 64
MAX_PAYLOAD_BYTES = 512 * 1024
_APPROVED_CONTRACT_HASHES = frozenset({'bf5ed010dfcab68b4bad83e7c28bf9e022cd5ca79b5ea173aec0075bc96d2d59'})

class WorkflowPayloadError(ValueError):
    """A canonical workflow payload or immutable contract differs."""

def _canonical_workflow(workflow_name: str) -> str:
    if re.fullmatch(r"[a-z0-9][a-z0-9-]*\.ya?ml", workflow_name) is None:
        raise WorkflowPayloadError("workflow name must be one canonical file")
    root = Path(__file__).absolute().parents[1]
    if any(part.is_symlink() for part in (root, *root.parents)):
        raise WorkflowPayloadError("canonical package root must not be symlinked")
    descriptor = os.open(root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        for name in (".github", "workflows"):
            child = os.open(name, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=descriptor)
            os.close(descriptor)
            descriptor = child
        leaf = os.open(workflow_name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=descriptor)
        with os.fdopen(leaf, "rb") as stream:
            before = os.fstat(stream.fileno())
            if not stat.S_ISREG(before.st_mode) or before.st_size > MAX_WORKFLOW_BYTES:
                raise WorkflowPayloadError("canonical workflow must be a bounded regular file")
            data = stream.read(MAX_WORKFLOW_BYTES + 1)
            after = os.fstat(stream.fileno())
        signature = lambda item: (item.st_dev, item.st_ino, item.st_size, item.st_mtime_ns, item.st_ctime_ns)
        if len(data) > MAX_WORKFLOW_BYTES or len(data) != before.st_size or signature(before) != signature(after):
            raise WorkflowPayloadError("canonical workflow changed during the bounded read")
        return data.decode("utf-8")
    except (OSError, UnicodeError) as error:
        raise WorkflowPayloadError("canonical workflow is unavailable") from error
    finally:
        os.close(descriptor)

def _workflow_literal_files(environment):
    """Decode only bounded, expression-inert, canonical literal JSON data."""
    prefix = "WORKFLOW_FILES_"
    if not isinstance(environment, Mapping) or any(type(key) is not str for key in environment):
        raise ValueError("workflow payload environment must be a string-keyed mapping")
    if environment.get(prefix + "FORMAT") != "literal-json-chunks-v1":
        raise ValueError("workflow payload transport format differs")
    count_text = environment.get(prefix + "PARTS")
    if type(count_text) is not str or re.fullmatch(r"[1-9][0-9]?", count_text) is None:
        raise ValueError("workflow payload part count must be canonical decimal data")
    count = int(count_text)
    if not 1 <= count <= 64:
        raise ValueError("workflow payload part count exceeds its bound")
    names = [prefix + f"{index:03d}" for index in range(count)]
    expected = {prefix + "FORMAT", prefix + "PARTS", *names}
    if {key for key in environment if key.startswith(prefix)} != expected:
        raise ValueError("workflow payload parts are missing or undeclared")
    parts = [environment[name] for name in names]
    if any(type(part) is not str or not part.isascii() or "$" in part
           or not 1 <= len(part) <= 8000 for part in parts):
        raise ValueError("workflow payload part is not bounded inert ASCII data")
    if any(len(part) != 8000 for part in parts[:-1]):
        raise ValueError("workflow payload chunk boundaries differ")
    text = "".join(parts)
    if len(text) > 512000:
        raise ValueError("workflow payload transport exceeds its source bound")

    def unique_object(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("duplicate workflow payload path")
            result[key] = value
        return result

    files = json.loads(text, object_pairs_hook=unique_object)
    if type(files) is not dict or not 1 <= len(files) <= 64:
        raise ValueError("workflow payload must be a bounded nonempty dictionary")
    for name, value in files.items():
        if (type(name) is not str or type(value) is not str or name.startswith("/")
                or "\\" in name or any(part in {"", ".", "..", ".git"} for part in name.split("/"))
                or len(value.encode("utf-8")) > 512 * 1024):
            raise ValueError("workflow payload path, value or size differs")
    canonical = json.dumps(files, ensure_ascii=True, separators=(",", ":"))
    canonical = canonical[:1] + canonical[1:].replace("{", r"\u007b")
    canonical = canonical.replace("$", r"\u0024").replace("[", r"\u005b").replace("@", r"\u0040")
    if text != canonical:
        raise ValueError("workflow payload JSON is not canonical inert literal data")
    return files


def _field(node, key):
    if not isinstance(node, MappingNode):
        raise WorkflowPayloadError("workflow structure must use mappings")
    return next((value for name, value in node.value if name.value == key), None)

def _unique(node):
    if isinstance(node, MappingNode):
        names = [name.value for name, _ in node.value if isinstance(name, ScalarNode)]
        if len(names) != len(node.value) or len(set(names)) != len(names):
            raise WorkflowPayloadError("duplicate or complex workflow key")
        for _, value in node.value: _unique(value)
    elif isinstance(node, SequenceNode):
        for value in node.value: _unique(value)

@lru_cache(maxsize=4)
def _payloads(text, job_id, step_id):
    try:
        if len(text.encode("utf-8")) > MAX_WORKFLOW_BYTES:
            raise WorkflowPayloadError("workflow exceeds the source limit")
        if any(isinstance(token, (AliasToken, AnchorToken, TagToken)) for token in yaml.scan(text)):
            raise WorkflowPayloadError("workflow aliases, anchors and tags are not admitted")
        document = yaml.compose(text, Loader=yaml.BaseLoader)
        _unique(document)
        jobs = _field(document, "jobs")
        job = _field(jobs, job_id)
        steps = _field(job, "steps")
        if not isinstance(steps, SequenceNode):
            raise WorkflowPayloadError("workflow payload requires a steps sequence")
        matches = [step for step in steps.value if isinstance(_field(step, "id"), ScalarNode)
                   and _field(step, "id").value == step_id]
        if len(matches) != 1:
            raise WorkflowPayloadError("workflow payload step must occur exactly once")
        run = _field(matches[0], "run")
        if not isinstance(run, ScalarNode):
            raise WorkflowPayloadError("workflow payload run must be one scalar")
        lines = run.value.splitlines(keepends=True)
        starts = [i for i,line in enumerate(lines) if line.rstrip("\r\n") in
                  ("python3 - <<'PY_WORKFLOW_FILES'", ": <<'PY_WORKFLOW_FILES'")]
        if len(starts) != 1:
            raise WorkflowPayloadError("workflow payload requires one fixed literal heredoc")
        ends = [i for i,line in enumerate(lines) if i > starts[0] and line.rstrip("\r\n") == "PY_WORKFLOW_FILES"]
        if len(ends) != 1:
            raise WorkflowPayloadError("workflow payload heredoc must end exactly once")
        tree = ast.parse("".join(lines[starts[0]+1:ends[0]]))
        assignments = [node for node in ast.walk(tree) if isinstance(node, (ast.Assign, ast.AnnAssign, ast.AugAssign))
            and any(isinstance(target, ast.Name) and target.id == "FILES"
                    for target in (node.targets if isinstance(node, ast.Assign) else [node.target]))]
        if (len(assignments) != 1 or assignments[0] not in tree.body
                or not isinstance(assignments[0], ast.Assign) or len(assignments[0].targets) != 1
                ):
            raise WorkflowPayloadError("FILES must be one explicit top-level dictionary literal")
        literal = assignments[0].value
        env_node = _field(matches[0], "env")
        environment = {}
        if env_node is not None:
            if not isinstance(env_node, MappingNode) or any(not isinstance(value, ScalarNode) for _, value in env_node.value):
                raise WorkflowPayloadError("workflow payload environment must contain scalar values")
            environment = {key.value: value.value for key, value in env_node.value}
        if any(key.startswith("WORKFLOW_FILES_") for key in environment):
            admitted = ast.parse("_workflow_literal_files(os.environ)", mode="eval").body
            if ast.dump(literal, include_attributes=False) != ast.dump(admitted, include_attributes=False):
                raise WorkflowPayloadError("chunked FILES must use the exact reviewed literal decoder")
            result = _workflow_literal_files(environment)
        else:
            if (not isinstance(literal, ast.Dict) or not literal.keys or len(literal.keys) > MAX_PAYLOAD_FILES
                    or any(not isinstance(key, ast.Constant) or type(key.value) is not str for key in literal.keys)
                    or any(not isinstance(value, ast.Constant) or type(value.value) is not str for value in literal.values)):
                raise WorkflowPayloadError("FILES contains nonliteral or nonstring entries")
            keys = [key.value for key in literal.keys]
            if len(set(keys)) != len(keys):
                raise WorkflowPayloadError("FILES contains duplicate paths")
            result = ast.literal_eval(literal)
        for name, value in result.items():
            path = PurePosixPath(name)
            if (path.is_absolute() or "\\" in name or any(part in {"", ".", "..", ".git"} for part in name.split("/"))
                    or len(value.encode("utf-8")) > MAX_PAYLOAD_BYTES):
                raise WorkflowPayloadError("payload path or size is not admitted")
        return MappingProxyType(result)
    except (yaml.YAMLError, SyntaxError, RecursionError, TypeError, ValueError) as error:
        raise WorkflowPayloadError("workflow payload is not unambiguous literal data") from error

def trusted_workflow_files(workflow_name="sonarqube.yml", *, job_id="sonarqube", step_id="support-payload") -> Mapping[str, str]:
    """Inspect only the workflow belonging to this canonical Framework package."""
    return _payloads(_canonical_workflow(workflow_name), job_id, step_id)

def trusted_workflow_contract(workflow_name, payload_path, expected_sha256, *, job_id="sonarqube", step_id="support-payload"):
    """Execute only previously reviewed exact contract bytes, never a run block."""
    if expected_sha256 not in _APPROVED_CONTRACT_HASHES:
        raise WorkflowPayloadError("contract digest is not in the reviewed immutable allowlist")
    files = trusted_workflow_files(workflow_name, job_id=job_id, step_id=step_id)
    if payload_path not in files:
        raise WorkflowPayloadError("contract payload is absent")
    source = files[payload_path]
    if hashlib.sha256(source.encode("utf-8")).hexdigest() != expected_sha256:
        raise WorkflowPayloadError("contract differs from previously reviewed exact bytes")
    module = types.ModuleType("modsecurity_test_framework._trusted_workflow_contract")
    module.__package__ = __package__
    module.__dict__["__builtins__"] = __builtins__
    module.__dict__["__contract_sha256__"] = expected_sha256
    module.__file__ = "canonical-workflow:" + workflow_name + ":" + payload_path
    exec(compile(source, module.__file__, "exec"), module.__dict__)
    return module


def main():
    """Expose canonical literal data for independent unprivileged test callers."""
    import argparse
    import json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workflow", required=True)
    parser.add_argument("--job", required=True)
    parser.add_argument("--step", required=True)
    args = parser.parse_args()
    print(json.dumps(dict(trusted_workflow_files(args.workflow, job_id=args.job, step_id=args.step))))


if __name__ == "__main__":
    main()
