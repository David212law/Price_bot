#!/usr/bin/env python3
"""Read-only file tools restricted to the Sasan Mehregan Media project directory.

This module deliberately has no write, workflow-dispatch, shell, credential,
or network capabilities. It is an isolated local adapter for a checked-out
repository and fails closed on paths outside the media project.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path, PurePosixPath
import re
import sys
from typing import Iterable

PROJECT_ROOT = Path(__file__).resolve().parents[1]
MAX_FILE_BYTES = 256 * 1024
MAX_FILES_SCANNED = 300
MAX_QUERY_CHARS = 160
ALLOWED_SUFFIXES = {".md", ".txt", ".json", ".yaml", ".yml", ".csv", ".toml", ".py"}
DENIED_PARTS = {"secrets", "credentials", "private", "private_keys", "tokens"}
DENIED_SUFFIXES = {".pem", ".key", ".p12", ".pfx", ".keystore"}


def _is_denied_name(name: str) -> bool:
    lowered = name.lower()
    return (
        lowered in DENIED_PARTS
        or lowered == ".env"
        or lowered.startswith(".env.")
        or any(marker in lowered for marker in ("secret", "credential", "token"))
        or lowered.endswith(tuple(DENIED_SUFFIXES))
    )


def _safe_relative_path(raw_path: str) -> PurePosixPath:
    if not isinstance(raw_path, str):
        raise ValueError("Path must be a string.")
    raw = raw_path.strip()
    if not raw or "\x00" in raw or "\\" in raw:
        raise ValueError("Invalid project-relative path.")
    relative = PurePosixPath(raw)
    if relative.is_absolute() or any(part in {"", ".", ".."} for part in relative.parts):
        raise ValueError("Path traversal and absolute paths are not allowed.")
    if any(part.startswith(".") or _is_denied_name(part) for part in relative.parts):
        raise ValueError("Hidden or sensitive paths are not accessible.")
    if relative.suffix.lower() not in ALLOWED_SUFFIXES:
        raise ValueError("File type is not in the media read allowlist.")
    return relative


def _resolve_project_file(raw_path: str, project_root: Path = PROJECT_ROOT) -> Path:
    relative = _safe_relative_path(raw_path)
    root = Path(project_root).resolve(strict=True)
    candidate = root.joinpath(*relative.parts)

    current = root
    for part in relative.parts:
        current = current / part
        if current.is_symlink():
            raise ValueError("Symbolic links are not allowed in the media read scope.")

    resolved = candidate.resolve(strict=True)
    if not resolved.is_relative_to(root):
        raise ValueError("Requested file is outside the media project.")
    if not resolved.is_file():
        raise ValueError("Requested path is not a regular file.")
    if resolved.stat().st_size > MAX_FILE_BYTES:
        raise ValueError("File exceeds the media read size limit.")
    return resolved


def read_project_file(raw_path: str, project_root: Path = PROJECT_ROOT) -> dict:
    """Read one UTF-8 text file inside the media project; never writes."""
    path = _resolve_project_file(raw_path, project_root)
    try:
        content = path.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError("Only UTF-8 text files are readable.") from exc
    return {
        "path": PurePosixPath(raw_path).as_posix(),
        "content": content,
        "characters": len(content),
        "mode": "read_only",
    }


def _iter_project_files(project_root: Path = PROJECT_ROOT) -> Iterable[Path]:
    root = Path(project_root).resolve(strict=True)
    count = 0
    for current, dirs, filenames in os.walk(root, followlinks=False):
        current_path = Path(current)
        dirs[:] = [
            name for name in dirs
            if not name.startswith(".")
            and not _is_denied_name(name)
            and not (current_path / name).is_symlink()
        ]
        for filename in sorted(filenames):
            candidate = current_path / filename
            if candidate.is_symlink() or filename.startswith(".") or _is_denied_name(filename):
                continue
            if candidate.suffix.lower() not in ALLOWED_SUFFIXES:
                continue
            try:
                resolved = candidate.resolve(strict=True)
                if not resolved.is_relative_to(root) or not resolved.is_file():
                    continue
                if resolved.stat().st_size > MAX_FILE_BYTES:
                    continue
            except (OSError, RuntimeError):
                continue
            yield resolved
            count += 1
            if count >= MAX_FILES_SCANNED:
                return


def list_project_files(project_root: Path = PROJECT_ROOT) -> list[str]:
    """List only readable files within the media project."""
    root = Path(project_root).resolve(strict=True)
    return sorted(path.relative_to(root).as_posix() for path in _iter_project_files(root))


def search_project_files(query: str, project_root: Path = PROJECT_ROOT) -> list[dict]:
    """Search text only inside the media project; returns bounded snippets."""
    if not isinstance(query, str):
        raise ValueError("Search query must be text.")
    query = query.strip()
    if not query or len(query) > MAX_QUERY_CHARS:
        raise ValueError("Search query must contain 1 to 160 characters.")
    terms = [term.lower() for term in re.findall(r"[\w.-]+", query) if term]
    if not terms:
        raise ValueError("Search query has no searchable terms.")

    root = Path(project_root).resolve(strict=True)
    results = []
    for path in _iter_project_files(root):
        try:
            content = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        for line_number, line in enumerate(content.splitlines(), start=1):
            lowered = line.lower()
            if all(term in lowered for term in terms):
                results.append({
                    "path": path.relative_to(root).as_posix(),
                    "line": line_number,
                    "snippet": line[:240],
                })
                if len(results) >= 50:
                    return results
    return results


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Read-only Sasan Mehregan media project tools")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list", help="List readable project files")
    read_parser = sub.add_parser("read", help="Read one project file")
    read_parser.add_argument("--path", required=True)
    search_parser = sub.add_parser("search", help="Search text inside the media project")
    search_parser.add_argument("--query", required=True)
    args = parser.parse_args(argv)

    try:
        if args.command == "list":
            result = {"scope": "projects/sasan_mehregan_media", "mode": "read_only",
                      "files": list_project_files()}
        elif args.command == "read":
            result = read_project_file(args.path)
        else:
            result = {"scope": "projects/sasan_mehregan_media", "mode": "read_only",
                      "matches": search_project_files(args.query)}
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except (OSError, ValueError) as exc:
        print("MEDIA_SCOPE_ERROR: " + str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
