#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path

from typing import Any

from modsecurity_connector_ci.lib.generated_report_utils import report_path_from_root


SAFE_ROOTS: set[Path] = set()


def _is_relative_to(path: Path, root: Path) -> bool:
    try:
        path.relative_to(root)
    except ValueError:
        return False
    return True


def add_safe_roots(*roots: Path | str | None) -> None:
    for root in roots:
        if root is None:
            continue
        root_text = str(root)
        if not root_text or "\0" in root_text:
            continue
        try:
            SAFE_ROOTS.add(Path(root_text).expanduser().resolve(strict=False))
        except OSError:
            continue


def _add_parent_root(path_value: Any) -> None:
    if not path_value:
        return
    resolved = safe_path(path_value, must_exist=False)
    if resolved is not None:
        add_safe_roots(resolved.parent)


def _add_run_roots(run: dict[str, Any]) -> None:
    for key in ("log_path", "runtime_summary_path"):
        _add_parent_root(run.get(key))


def add_full_matrix_roots(full_matrix: dict[str, Any]) -> None:
    for key in ("build_root", "log_root"):
        value = full_matrix.get(key)
        if value:
            add_safe_roots(str(value))
    _add_parent_root(full_matrix.get("manifest"))
    for run in full_matrix.get("runs", []):
        if isinstance(run, dict):
            _add_run_roots(run)


def add_report_roots(report_dir: Path) -> None:
    add_safe_roots(report_dir)
    matrix_path = safe_existing_file(report_path_from_root(report_dir, "full_runtime_matrix", "json"))
    if matrix_path is None:
        return
    matrix = read_json_file(matrix_path)
    if isinstance(matrix, dict):
        add_full_matrix_roots(matrix)


def resolve_output_dir(connector_root: Path, output_dir: Path | str | None,
                       report_dir: Path | str, *, runtime: bool = False) -> Path:
    connector = Path(connector_root).resolve(strict=False)
    if runtime:
        root = runtime_output_root()
        default_report_dir = runtime_output_path(root / Path(report_dir), directory=True)
        candidate = (default_report_dir if output_dir is None else
                     runtime_output_path(output_dir, directory=True))
        if candidate != default_report_dir and not _is_relative_to(candidate, default_report_dir):
            raise ValueError("output directory must be inside reports/testing/generated")
        return runtime_output_path(candidate, directory=True, create=True)
    default_report_dir = (connector / Path(report_dir)).resolve(strict=False)
    if output_dir is None:
        return default_report_dir
    candidate = Path(output_dir).expanduser().resolve(strict=False)
    if candidate != default_report_dir and not _is_relative_to(candidate, default_report_dir):
        raise ValueError("output directory must be inside reports/testing/generated")
    return candidate


def safe_path(path: Path | str | None, *, must_exist: bool) -> Path | None:
    if path is None:
        return None
    path_text = str(path)
    if not path_text or "\0" in path_text:
        return None
    try:
        resolved = Path(path_text).expanduser().resolve(strict=False)
    except OSError:
        return None
    if SAFE_ROOTS and not any(_is_relative_to(resolved, root) for root in SAFE_ROOTS):
        return None
    if must_exist and not resolved.is_file():
        return None
    return resolved


def safe_existing_file(path: Path | str | None) -> Path | None:
    return safe_path(path, must_exist=True)


def _safe_write_path(path: Path | str) -> Path:
    if runtime_report_root() is not None:
        return runtime_output_path(path)
    if not SAFE_ROOTS:
        raise ValueError("safe roots must be configured before writing reports")
    resolved = safe_path(path, must_exist=False)
    if resolved is None:
        raise ValueError(f"unsafe output path: {path}")
    if resolved == resolved.parent:
        raise ValueError(f"unsafe output path: {path}")
    if resolved.exists() and not resolved.is_file():
        raise ValueError(f"unsafe output path: {path}")
    return resolved


def _write_file_contents(path: Path | str, text: str) -> None:
    resolved = _safe_write_path(path)
    if runtime_report_root() is not None:
        runtime_output_path(resolved.parent, directory=True, create=True)
        from ci.lib.generated_report_utils import write_generated_report_file
        write_generated_report_file(resolved.parent, resolved.name, text)
        return
    resolved.parent.mkdir(parents=True, exist_ok=True)
    with resolved.open("w", encoding="utf-8") as output:
        output.write(text)


def read_json_file(path: Path | str | None) -> dict[str, Any]:
    resolved = safe_existing_file(path)
    if resolved is None:
        return {}
    try:
        loaded = json.loads(resolved.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    return loaded if isinstance(loaded, dict) else {}


def read_text_file(path: Path | str | None) -> str:
    resolved = safe_existing_file(path)
    if resolved is None:
        return ""
    try:
        return resolved.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""


def write_json_file(path: Path | str, value: dict[str, Any]) -> None:
    _write_file_contents(path, json.dumps(value, indent=2, sort_keys=True) + "\n")


def write_text_file(path: Path | str, text: str) -> None:
    _write_file_contents(path, text)


# Runtime writes have a separate authority from SAFE_ROOTS (read authority).
import argparse
from functools import wraps
import os
import stat
import sys

from modsecurity_connector_ci.lib.generated_report_utils import (
    GENERATED_REPORTS, GENERATED_ROOT, runtime_report_root,
    runtime_report_scope, runtime_report_sources as runtime_report_sources,
)


def _external_guard(value: Path | str, connector_root: Path, framework_root: Path) -> Path:
    canonical = Path(__file__).resolve().parents[3]
    package_root = canonical / "connector_suite"
    if str(package_root) not in sys.path:
        sys.path.insert(0, str(package_root))
    from modsecurity_connector_ci.lib.report_output_paths import resolve_external_output_root
    root = resolve_external_output_root(
        value, connector_root=connector_root, framework_root=framework_root
    )
    # The executing framework is a source root even with an explicit input tree.
    resolve_external_output_root(
        root, connector_root=connector_root, framework_root=canonical
    )
    return root


def runtime_output_path(path: Path | str, *, directory: bool = False,
                        create: bool = False) -> Path:
    """Confine a runtime output to the named runroot without following links."""
    root = runtime_report_root(required=True)
    candidate = Path(path)
    if ".." in candidate.parts or ".git" in candidate.parts:
        raise ValueError("runtime output contains a forbidden path component")
    if not candidate.is_absolute():
        candidate = root / candidate
    try:
        relative = candidate.relative_to(root)
    except ValueError as exc:
        raise ValueError("runtime output must stay inside reports/testing/generated or the named EVIDENCE_ROOT") from exc
    if not relative.parts and not directory:
        raise ValueError("runtime output must name a file below EVIDENCE_ROOT")
    if not hasattr(os, "O_NOFOLLOW") or not hasattr(os, "O_DIRECTORY"):
        raise ValueError("runtime output requires POSIX directory descriptors")
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    descriptor = os.open(root, flags)
    try:
        components = relative.parts if directory else relative.parts[:-1]
        for component in components:
            if create:
                try:
                    os.mkdir(component, 0o700, dir_fd=descriptor)
                except FileExistsError:
                    pass
            try:
                child = os.open(component, flags, dir_fd=descriptor)
            except FileNotFoundError:
                if not create:
                    return candidate
                raise
            except OSError as exc:
                raise ValueError("runtime output directory must not contain symlinks") from exc
            os.close(descriptor)
            descriptor = child
            details = os.fstat(descriptor)
            if (not stat.S_ISDIR(details.st_mode) or details.st_uid != os.geteuid()
                    or stat.S_IMODE(details.st_mode) & 0o022):
                raise ValueError("runtime output directories must be owned and not group/world writable")
        if not directory:
            try:
                details = os.stat(relative.name, dir_fd=descriptor, follow_symlinks=False)
            except FileNotFoundError:
                details = None
            if details is not None and (
                    not stat.S_ISREG(details.st_mode) or details.st_uid != os.geteuid()
                    or details.st_nlink != 1):
                raise ValueError("runtime output must be an owned regular file")
    finally:
        os.close(descriptor)
    return candidate


def runtime_input_path(path: Path | str) -> Path:
    """Resolve existing files or directories under the explicit runroot, read-only."""
    try:
        return runtime_output_path(path, directory=True)
    except (OSError, ValueError):
        return runtime_output_path(path)


def runtime_output_root() -> Path:
    return runtime_report_root(required=True)


def runtime_input_roots(*roots: Path) -> tuple[Path, ...]:
    root = runtime_report_root()
    return tuple(roots) if root is None else (*roots, root)


def runtime_report_entrypoint(function):
    """Select one explicit external runroot for a CLI and its child commands."""
    @wraps(function)
    def run(*args, **kwargs):
        if "--help" in sys.argv[1:] or "-h" in sys.argv[1:]:
            return function(*args, **kwargs)
        parser = argparse.ArgumentParser(add_help=False, allow_abbrev=False)
        parser.add_argument("--connector-root", default=str(Path.cwd()))
        parser.add_argument("--framework-root", default=None)
        parser.add_argument("--output-root", default=None)
        parser.add_argument("--output-dir", default=None)
        for option in ("--output", "--output-json", "--output-md", "--output-md-de", "--stage-root"):
            parser.add_argument(option, default=None)
        known, _unknown = parser.parse_known_args()
        connector = Path(known.connector_root).resolve()
        framework = (Path(known.framework_root).resolve() if known.framework_root
                     else connector / "modules/ModSecurity-test-Framework")
        selected = (known.output_root if known.output_root is not None else
                    os.environ.get("RUNTIME_REPORT_OUTPUT_ROOT") or os.environ.get("EVIDENCE_ROOT"))
        if not selected:
            raise ValueError("runtime reports require --output-root or EVIDENCE_ROOT")
        root = _external_guard(selected, connector, framework)
        with runtime_report_scope(root, connector, framework):
            # Reject all explicit output overrides before creating anything.
            directories = [known.output_dir]
            staging = known.stage_root
            files = [known.output, known.output_json, known.output_md, known.output_md_de]
            for value in directories:
                if value:
                    runtime_output_path(value, directory=True)
            if staging:
                runtime_output_path(staging, directory=True)
            for value in files:
                if value:
                    runtime_output_path(value)
            fixed = [
                root / "reports", root / "reports/testing",
                root / GENERATED_ROOT,
                *(root / GENERATED_ROOT / report.category for report in GENERATED_REPORTS.values()),
            ]
            for directory in fixed:
                runtime_output_path(directory, directory=True, create=True)
            for value in directories:
                if value:
                    runtime_output_path(value, directory=True, create=True)
            for value in files:
                if value:
                    runtime_output_path(Path(value).parent, directory=True, create=True)
            if staging:
                runtime_output_path(Path(staging).parent, directory=True, create=True)
            # Keep leaf semantics consistent for consumers of parsed Path values.
            output_options = {"--output-dir", "--output", "--output-json", "--output-md", "--output-md-de", "--stage-root"}
            original_argv = sys.argv
            scoped_argv = list(sys.argv)
            for index in range(1, len(scoped_argv)):
                option, separator, value = scoped_argv[index].partition("=")
                if option not in output_options:
                    continue
                if separator:
                    scoped_argv[index] = option + "=" + str(runtime_output_path(value, directory=option in {"--output-dir", "--stage-root"}))
                elif index + 1 < len(scoped_argv):
                    scoped_argv[index + 1] = str(runtime_output_path(scoped_argv[index + 1], directory=option in {"--output-dir", "--stage-root"}))
            previous_safe_roots = set(SAFE_ROOTS)
            add_safe_roots(connector, framework, root)
            sys.argv = scoped_argv
            try:
                return function(*args, **kwargs)
            finally:
                sys.argv = original_argv
                SAFE_ROOTS.clear()
                SAFE_ROOTS.update(previous_safe_roots)
    return run
