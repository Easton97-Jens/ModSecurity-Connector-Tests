#!/usr/bin/env python3
"""Shared resolution rules for Framework-owned report output locations."""

from __future__ import annotations

import os
from pathlib import Path
import stat


def resolve_root(root: str | Path, *, label: str) -> Path:
    try:
        return Path(root).expanduser().resolve()
    except Exception as exc:
        raise ValueError(f"{label} is not a valid path: {root}") from exc


def resolve_under_root(root: Path, candidate: Path, *, label: str) -> Path:
    root = root.resolve()
    candidate = candidate.resolve()
    try:
        candidate.relative_to(root)
    except ValueError as exc:
        raise ValueError(f"{label} must stay under {root}: {candidate}") from exc
    return candidate


def _external_path(value: str | Path | None) -> Path:
    if value is None:
        raise ValueError("external output root must be selected explicitly")
    try:
        path = Path(value)
    except (TypeError, ValueError) as exc:
        raise ValueError("external output root must be an absolute path") from exc
    if (
        not path.is_absolute()
        or path.anchor != "/"
        or ".." in path.parts
        or any(part.casefold() == ".git" for part in path.parts)
    ):
        raise ValueError("external output root must be absolute, without parent or Git paths")
    broad = {
        Path("/"), Path("/tmp"), Path("/var/tmp"), Path("/home"), Path("/root"),
        Path("/usr"), Path("/var"), Path("/opt"), Path("/srv"), Path("/run"),
        Path("/dev"), Path("/etc"), Path("/proc"), Path("/sys"), Path("/mnt"),
        Path("/media"), Path.home(),
    }
    if len(path.parts) < 3 or path in broad:
        raise ValueError("external output root must be a dedicated private directory")
    return path


def _trusted_directory(
    info: os.stat_result, path: Path, *, leaf: bool, private_leaf: bool = True
) -> None:
    if not stat.S_ISDIR(info.st_mode):
        raise ValueError("external output paths must contain real directories")
    uid = os.geteuid()
    if leaf:
        if info.st_uid != uid or info.st_mode & 0o022:
            raise ValueError("external output directory must be current-user-owned without shared writes")
        if private_leaf and stat.S_IMODE(info.st_mode) != 0o700:
            raise ValueError("external output directory must be current-user-owned with mode 0700")
        return
    if info.st_uid not in {0, uid}:
        raise ValueError("external output ancestry has a foreign owner")
    if info.st_mode & 0o022:
        shared_temporary_ancestor = (
            info.st_uid == 0
            and bool(info.st_mode & stat.S_ISVTX)
            and path in {Path("/tmp"), Path("/var/tmp")}
        )
        if not shared_temporary_ancestor:
            raise ValueError("external output ancestry permits untrusted writes")


def _verify_private_directory(path: Path, *, private_leaf: bool = True) -> None:
    """Verify every existing component through non-following directory descriptors.

    Validation does not reserve the path for later writes. Writers must retain
    their own descriptor-relative, non-following creation/replacement guards.
    """
    # A launcher may intentionally expose a root-owned 0711 ancestor for
    # traversal without directory enumeration. Metadata checks need no read
    # authority; retain every ownership, mode and inode check below.
    access = getattr(os, "O_PATH", os.O_RDONLY)
    flags = access | os.O_DIRECTORY | os.O_NOFOLLOW | getattr(os, "O_CLOEXEC", 0)
    descriptors: list[int] = []
    components: list[tuple[int, Path, bool]] = []
    links: list[tuple[int, str, int]] = []
    try:
        current = Path("/")
        descriptor = os.open("/", flags)
        descriptors.append(descriptor)
        components.append((descriptor, current, False))
        _trusted_directory(os.fstat(descriptor), current, leaf=False)
        for index, name in enumerate(path.parts[1:]):
            child = os.open(name, flags, dir_fd=descriptor)
            descriptors.append(child)
            links.append((descriptor, name, child))
            current /= name
            leaf = index == len(path.parts) - 2
            components.append((child, current, leaf))
            _trusted_directory(os.fstat(child), current, leaf=leaf, private_leaf=private_leaf)
            descriptor = child
        # Keep parent descriptors open until the complete chain is checked.
        for parent, name, child in links:
            entry = os.stat(name, dir_fd=parent, follow_symlinks=False)
            opened = os.fstat(child)
            if (
                not stat.S_ISDIR(entry.st_mode)
                or (entry.st_dev, entry.st_ino) != (opened.st_dev, opened.st_ino)
            ):
                raise ValueError("external output ancestry changed during validation")
        for descriptor, current, leaf in components:
            _trusted_directory(
                os.fstat(descriptor), current, leaf=leaf, private_leaf=private_leaf
            )
    except OSError as exc:
        raise ValueError("external output directory must already exist without symlinks") from exc
    finally:
        for descriptor in reversed(descriptors):
            os.close(descriptor)


def _selected_external_output_path(
    output_root: str | Path | None,
    *,
    framework_root: Path,
    connector_root: Path,
) -> Path:
    """Validate the location before any output directory can be allocated."""
    if (
        os.name != "posix"
        or not getattr(os, "O_DIRECTORY", 0)
        or not getattr(os, "O_NOFOLLOW", 0)
        or os.open not in os.supports_dir_fd
        or os.stat not in os.supports_dir_fd
        or os.stat not in os.supports_follow_symlinks
    ):
        raise ValueError("external output requires POSIX non-following directory descriptors")
    requested = _external_path(output_root)
    for source_root in (framework_root, connector_root):
        try:
            lexical_source = Path(source_root).absolute()
            physical_source = Path(source_root).resolve(strict=True)
            if not physical_source.is_dir():
                raise ValueError("source root is not a directory")
        except (OSError, TypeError, ValueError) as exc:
            raise ValueError("external output requires existing source roots") from exc
        for source in (lexical_source, physical_source):
            if requested.is_relative_to(source) or source.is_relative_to(requested):
                raise ValueError("external output must be disjoint from both source roots")
    return requested


def _resolve_external_output_directory(
    output_root: str | Path | None,
    *,
    framework_root: Path,
    connector_root: Path,
    private_leaf: bool,
) -> Path:
    """Share physical-path and ownership checks for roots and existing parents."""
    requested = _selected_external_output_path(
        output_root, framework_root=framework_root, connector_root=connector_root
    )
    _verify_private_directory(requested, private_leaf=private_leaf)
    return requested


def resolve_external_output_root(
    output_root: str | Path | None,
    *,
    framework_root: Path,
    connector_root: Path,
) -> Path:
    """Select an existing current-user-owned 0700 runtime output root."""
    return _resolve_external_output_directory(
        output_root,
        framework_root=framework_root,
        connector_root=connector_root,
        private_leaf=True,
    )


def create_external_output_root(
    output_root: str | Path | None,
    *,
    framework_root: Path,
    connector_root: Path,
) -> Path:
    """Allocate one explicit private root through the existing guarded writer."""
    requested = _selected_external_output_path(
        output_root, framework_root=framework_root, connector_root=connector_root
    )
    from modsecurity_connector_ci.lib.runtime_path_utils import ensure_safe_runtime_directory

    ensure_safe_runtime_directory(requested, private=True)
    return resolve_external_output_root(
        requested, framework_root=framework_root, connector_root=connector_root
    )


def resolve_external_output_parent(
    output_root: str | Path | None,
    *,
    framework_root: Path,
    connector_root: Path,
) -> Path:
    """Validate an existing owned build parent before allocating a private root.

    An existing 0755 parent is permitted; group/world write access is not.
    This function never makes the parent a valid private runtime output root.
    """
    return _resolve_external_output_directory(
        output_root,
        framework_root=framework_root,
        connector_root=connector_root,
        private_leaf=False,
    )


def _external_report_root(
    output_root: Path,
    *,
    framework_root: Path,
    connector_root: Path,
    connector_report_dir: str,
) -> Path:
    root = resolve_external_output_root(
        output_root, framework_root=framework_root, connector_root=connector_root
    )
    if (
        not isinstance(connector_report_dir, str)
        or not connector_report_dir
        or "\\" in connector_report_dir
        or Path(connector_report_dir).is_absolute()
        or any(
            part in {"", ".", ".."} or part.casefold() == ".git"
            for part in connector_report_dir.split("/")
        )
    ):
        raise ValueError("external report directory must be a canonical relative path")
    return resolve_external_output_root(
        root / connector_report_dir,
        framework_root=framework_root,
        connector_root=connector_root,
    )


def resolve_allowed_output_root(
    output_root: str | Path | None,
    *,
    framework_root: Path,
    connector_root: Path,
    allow_external: bool = False,
    require_external: bool = False,
) -> Path:
    if require_external:
        return resolve_external_output_root(
            output_root, framework_root=framework_root, connector_root=connector_root
        )
    requested = (
        resolve_root(output_root, label="output root")
        if output_root is not None
        else connector_root
    )
    if requested == framework_root:
        return framework_root
    if requested == connector_root:
        return connector_root
    if allow_external:
        return resolve_external_output_root(
            output_root, framework_root=framework_root, connector_root=connector_root
        )
    raise ValueError(
        "output root must resolve exactly to the framework root "
        f"({framework_root}) or connector root ({connector_root}): {requested}"
    )


def report_root_for(
    output_root: Path,
    *,
    framework_root: Path,
    connector_root: Path,
    framework_report_dir: str,
    connector_report_dir: str,
    allow_external: bool = False,
    require_external: bool = False,
) -> Path:
    if require_external:
        return _external_report_root(
            output_root,
            framework_root=framework_root,
            connector_root=connector_root,
            connector_report_dir=connector_report_dir,
        )
    if output_root == framework_root:
        return resolve_under_root(
            framework_root,
            framework_root / framework_report_dir,
            label="framework report root",
        )
    if output_root == connector_root:
        return resolve_under_root(
            connector_root,
            connector_root / connector_report_dir,
            label="connector report root",
        )
    if allow_external:
        return _external_report_root(
            output_root,
            framework_root=framework_root,
            connector_root=connector_root,
            connector_report_dir=connector_report_dir,
        )
    raise ValueError(f"unsupported output root: {output_root}")
