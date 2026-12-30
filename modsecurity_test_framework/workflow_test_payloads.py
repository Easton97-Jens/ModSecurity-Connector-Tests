"""Materialize declared canonical workflow test inputs in a private external tree.

This is unprivileged test support. It does not execute workflow run blocks, alter
source ownership, discover inputs, or select source roots from the working directory.
"""
from __future__ import annotations

from contextlib import contextmanager
import builtins
import hashlib
import os
from pathlib import Path, PurePosixPath
import re
import stat
import tempfile
import sys
import types
from collections.abc import Mapping, Sequence

from .workflow_payloads import trusted_workflow_files


def _private_parent(value: Path) -> Path:
    from .connector_context import connector_root
    parent = Path(value)
    framework = Path(__file__).absolute().parents[1]
    product = connector_root()
    if (not parent.is_absolute() or parent.resolve(strict=True) != parent
            or any(parent.is_relative_to(root) or root.is_relative_to(parent)
                   for root in (framework, product))):
        raise ValueError("test payload parent must be an explicit external canonical directory")
    for entry in (parent, *parent.parents):
        try:
            info = entry.lstat()
        except FileNotFoundError:
            continue
        sticky_root = info.st_uid == 0 and bool(info.st_mode & stat.S_ISVTX)
        if (not stat.S_ISDIR(info.st_mode) or stat.S_ISLNK(info.st_mode)
                or info.st_uid not in (0, os.getuid())
                or info.st_mode & 0o022 and not sticky_root):
            raise ValueError("test payload parent has untrusted ancestry")
    if parent.exists() and parent.stat().st_uid != os.getuid():
        raise ValueError("test payload parent must be user-owned")
    return parent


class WorkflowTestSources:
    """One explicit unprivileged capability, separate from the generic source loader."""
    def __init__(self, root, expected_sha256):
        self.root = root
        self._expected = dict(expected_sha256)
        self._modules = {}

    def _checked_bytes(self, source):
        path = Path(source)
        if not path.is_absolute() or path.resolve(strict=True) != path:
            raise ValueError("test module must be an exact materialized physical file")
        try:
            relative = path.relative_to(self.root).as_posix()
        except ValueError as error:
            raise ValueError("test module is outside this declared payload capability") from error
        if relative not in self._expected or not relative.endswith(".py"):
            raise ValueError("test module is not a selected Python payload")
        descriptor = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
        with os.fdopen(descriptor, "rb") as stream:
            before = os.fstat(stream.fileno())
            if (not stat.S_ISREG(before.st_mode) or before.st_uid != os.getuid()
                    or before.st_nlink != 1 or before.st_mode & 0o077):
                raise ValueError("materialized test module is not one private regular file")
            data = stream.read(512 * 1024 + 1)
            after = os.fstat(stream.fileno())
        signature = lambda info: (info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns)
        if (len(data) > 512 * 1024 or len(data) != before.st_size
                or signature(before) != signature(after)
                or hashlib.sha256(data).hexdigest() != self._expected[relative]):
            raise ValueError("materialized test module changed or differs from its reviewed declaration")
        return path, data

    def _companion_source(self, source):
        from .connector_context import load_source
        path = Path(source)
        if path.is_absolute() and path.is_relative_to(self.root):
            return self.load_source(path)
        # Ordinary sources still pass through the unchanged canonical source-root guard.
        return load_source(source)

    def _import(self, name, globals=None, locals=None, fromlist=(), level=0):
        module = builtins.__import__(name, globals, locals, fromlist, level)
        if level == 0 and name == "modsecurity_test_framework.connector_context" and "load_source" in fromlist:
            proxy = types.ModuleType(name)
            proxy.__dict__.update(vars(module))
            proxy.load_source = self._companion_source
            return proxy
        return module

    def load_source(self, source):
        """Load only exact bytes selected for this capability, with closed companions."""
        path, data = self._checked_bytes(source)
        if path in self._modules:
            return self._modules[path]
        name = "_workflow_test_" + hashlib.sha256(str(path).encode()).hexdigest()
        if name in sys.modules:
            raise ValueError("private test module identity is already occupied")
        module = types.ModuleType(name)
        module.__file__ = str(path)
        module.__package__ = None
        module.__dict__["__builtins__"] = {**vars(builtins), "__import__": self._import}
        self._modules[path] = module
        sys.modules[name] = module
        try:
            exec(compile(data, str(path), "exec"), module.__dict__)
        except BaseException:
            self._modules.pop(path, None)
            if sys.modules.get(name) is module:
                del sys.modules[name]
            raise
        return module

    def close(self):
        for module in self._modules.values():
            if sys.modules.get(module.__name__) is module:
                del sys.modules[module.__name__]
        self._modules.clear()


@contextmanager
def materialized_workflow_files(
    workflow_name: str,
    names: Sequence[str],
    expected_sha256: Mapping[str, str],
    *,
    parent: Path,
    job_id: str = "sonarqube",
    step_id: str = "support-payload",
):
    """Yield only exactly selected, hash-bound literal files; always clean them up."""
    parent = _private_parent(parent)
    if (isinstance(names, (str, bytes)) or not names or len(set(names)) != len(names)
            or not isinstance(expected_sha256, Mapping)):
        raise ValueError("test payload selection must be one explicit unique inventory")
    files = trusted_workflow_files(workflow_name, job_id=job_id, step_id=step_id)
    if set(files) != set(expected_sha256) or not set(names) <= set(files):
        raise ValueError("test payload inventory differs from its reviewed declaration")
    for name,value in files.items():
        expected = expected_sha256[name]
        if (type(expected) is not str or re.fullmatch(r"[a-f0-9]{64}", expected) is None
                or hashlib.sha256(value.encode("utf-8")).hexdigest() != expected):
            raise ValueError("test payload identity differs from its reviewed declaration")
    # The validated existing parent remains unchanged; only mkdtemp creates a private leaf.
    with tempfile.TemporaryDirectory(prefix="workflow-test-payload-", dir=parent) as directory:
        root = Path(directory)
        for name in names:
            relative = PurePosixPath(name)
            if (relative.is_absolute() or "\\" in name
                    or any(part in {"", ".", "..", ".git"} for part in name.split("/"))):
                raise ValueError("test payload path is not a declared relative file")
            destination = root.joinpath(*relative.parts)
            destination.parent.mkdir(parents=True, mode=0o700, exist_ok=True)
            descriptor = os.open(destination, os.O_CREAT | os.O_EXCL | os.O_WRONLY | os.O_NOFOLLOW, 0o600)
            with os.fdopen(descriptor, "wb") as stream:
                stream.write(files[name].encode("utf-8"))
        capability = WorkflowTestSources(root, {name: expected_sha256[name] for name in names})
        try:
            yield capability
        finally:
            capability.close()
