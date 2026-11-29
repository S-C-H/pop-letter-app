#!/usr/bin/env python3
"""Create a sanitized Cloudflare Pages upload directory from an explicit allowlist."""

from __future__ import annotations

import os
import shutil
import stat
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "dist"
FILES = (
    "index.html",
    "support/index.html",
    "how-to-play/index.html",
    "acknowledgements/index.html",
    "privacy/index.html",
    "styles.css",
    "licenses/SCOWL-Copyright-2020.12.07.txt",
    "licenses/SCOWL-Copyright.txt",
    "licenses/SCOWL-README.txt",
)


def source_file(relative: str) -> Path:
    """Return an allowlisted regular source file, refusing symlinks in its path."""
    path = ROOT
    for part in Path(relative).parts:
        path = path / part
        try:
            mode = path.lstat().st_mode
        except FileNotFoundError as error:
            raise RuntimeError(f"Required source file is missing: {relative}") from error
        if stat.S_ISLNK(mode):
            raise RuntimeError(f"Symlinks are not allowed in source paths: {relative}")
    if not stat.S_ISREG(mode):
        raise RuntimeError(f"Source is not a regular file: {relative}")
    return path


def validate_existing_output(path: Path, expected_files: set[str]) -> None:
    """Only replace a prior generated dist with the exact expected tree."""
    if path.is_symlink() or not path.is_dir():
        raise RuntimeError("dist exists but is not a plain directory; refusing to replace it")

    found_files: set[str] = set()
    found_directories: set[str] = set()
    for current, directories, files in os.walk(path, followlinks=False):
        current_path = Path(current)
        for name in directories:
            child = current_path / name
            if child.is_symlink() or not child.is_dir():
                raise RuntimeError("dist contains a symlink or non-directory; refusing to replace it")
            found_directories.add(child.relative_to(path).as_posix())
        for name in files:
            child = current_path / name
            if child.is_symlink() or not child.is_file():
                raise RuntimeError("dist contains a symlink or non-file; refusing to replace it")
            found_files.add(child.relative_to(path).as_posix())

    expected_directories = {
        parent.as_posix()
        for name in expected_files
        for parent in Path(name).parents
        if parent.as_posix() != "."
    }
    if found_files != expected_files or found_directories != expected_directories:
        raise RuntimeError("dist contains unexpected files; refusing to replace it")


def main() -> None:
    expected_files = set(FILES)
    sources = [(relative, source_file(relative)) for relative in FILES]
    temporary = Path(tempfile.mkdtemp(prefix=".dist-staging-", dir=ROOT))
    backup = ROOT / ".dist-staging-backup"
    try:
        for relative, source in sources:
            destination = temporary / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, destination, follow_symlinks=False)

        if backup.exists() or backup.is_symlink():
            raise RuntimeError("staging backup path already exists; refusing to continue")
        if OUTPUT.exists() or OUTPUT.is_symlink():
            validate_existing_output(OUTPUT, expected_files)
            os.replace(OUTPUT, backup)
        try:
            os.replace(temporary, OUTPUT)
        except Exception:
            if backup.exists():
                os.replace(backup, OUTPUT)
            raise
        if backup.exists():
            shutil.rmtree(backup)
    finally:
        if temporary.exists():
            shutil.rmtree(temporary)

    print(f"Staged {len(expected_files)} files in {OUTPUT.relative_to(ROOT)}/")


if __name__ == "__main__":
    try:
        main()
    except (OSError, RuntimeError) as error:
        raise SystemExit(f"stage_site.py: {error}") from error
