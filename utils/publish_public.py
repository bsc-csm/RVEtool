#!/usr/bin/env python3

"""
Create a sanitized public copy of RVEtool.

This script:
  1. Reads public_export.yml.
  2. Copies the repository to a temporary public directory.
  3. Excludes configured private files/directories.
  4. Removes blocks between:

       # <RVEtool:private>
       ...
       # </RVEtool:private>

  5. Checks the syntax of exported Python files.

It does NOT:
  - modify the current Git branch,
  - commit anything,
  - push anything to GitLab/GitHub.
"""

from __future__ import annotations

import compileall
import shutil
import sys
from pathlib import Path

import yaml


# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------

SCRIPT_PATH = Path(__file__).resolve()
REPO_ROOT = SCRIPT_PATH.parent.parent
CONFIG_FILE = REPO_ROOT / "public_export.yml"


# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

def load_config() -> dict:
    """Load the public export configuration."""

    if not CONFIG_FILE.exists():
        raise FileNotFoundError(
            f"Configuration file not found: {CONFIG_FILE}"
        )

    with CONFIG_FILE.open("r", encoding="utf-8") as f:
        config = yaml.safe_load(f)

    if not isinstance(config, dict):
        raise ValueError("Invalid public_export.yml")

    return config


# ---------------------------------------------------------------------------
# Exclusion
# ---------------------------------------------------------------------------

def is_excluded(relative_path: Path, exclude: list[str]) -> bool:
    """Return True if a path must not be exported."""

    path = relative_path.as_posix()

    for pattern in exclude:
        pattern = pattern.rstrip("/")

        if path == pattern or path.startswith(pattern + "/"):
            return True

    # Always exclude Git metadata
    if ".git" in relative_path.parts:
        return True

    # Always exclude Python caches
    if "__pycache__" in relative_path.parts:
        return True

    if relative_path.suffix in {".pyc", ".pyo"}:
        return True

    return False


# ---------------------------------------------------------------------------
# Private blocks
# ---------------------------------------------------------------------------

def strip_private_blocks(
    text: str,
    begin_marker: str,
    end_marker: str,
    filename: Path,
) -> str:
    """Remove private blocks from a text file."""

    output = []
    inside_private_block = False

    for line_number, line in enumerate(
        text.splitlines(keepends=True),
        start=1,
    ):

        stripped = line.strip()

        if stripped == begin_marker:
            if inside_private_block:
                raise RuntimeError(
                    f"Nested private block in {filename}:{line_number}"
                )

            inside_private_block = True
            continue

        if stripped == end_marker:
            if not inside_private_block:
                raise RuntimeError(
                    f"Private end marker without begin marker "
                    f"in {filename}:{line_number}"
                )

            inside_private_block = False
            continue

        if not inside_private_block:
            output.append(line)

    if inside_private_block:
        raise RuntimeError(
            f"Unclosed private block in {filename}"
        )

    return "".join(output)


# ---------------------------------------------------------------------------
# File processing
# ---------------------------------------------------------------------------

def is_text_file(path: Path) -> bool:
    """
    Determine whether a file should be processed for private markers.

    Binary files such as .npz, images, etc. are copied directly.
    """

    text_extensions = {
        ".py",
        ".md",
        ".txt",
        ".yaml",
        ".yml",
        ".sh",
        ".json",
        ".toml",
        ".cfg",
        ".ini",
    }

    return path.suffix.lower() in text_extensions


def export_repository(config: dict) -> Path:
    """Create the sanitized public repository."""

    exclude = config.get("exclude", [])

    output_directory = config.get(
        "output_directory",
        "build/public",
    )

    markers = config.get("markers", {})

    begin_marker = markers.get(
        "begin",
        "# <RVEtool:private>",
    )

    end_marker = markers.get(
        "end",
        "# </RVEtool:private>",
    )

    destination = REPO_ROOT / output_directory

    print(f"Repository : {REPO_ROOT}")
    print(f"Destination: {destination}")
    print()

    # Remove previous export
    if destination.exists():
        print(f"Removing previous export: {destination}")
        shutil.rmtree(destination)

    destination.mkdir(parents=True)

    # Copy repository
    for source in REPO_ROOT.rglob("*"):

        relative = source.relative_to(REPO_ROOT)

        # Avoid copying the output directory into itself
        try:
            source.relative_to(destination)
            continue
        except ValueError:
            pass

        if is_excluded(relative, exclude):
            continue

        target = destination / relative

        if source.is_dir():
            target.mkdir(parents=True, exist_ok=True)
            continue

        target.parent.mkdir(parents=True, exist_ok=True)

        if is_text_file(source):

            try:
                text = source.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                shutil.copy2(source, target)
                continue

            sanitized = strip_private_blocks(
                text,
                begin_marker,
                end_marker,
                relative,
            )

            target.write_text(
                sanitized,
                encoding="utf-8",
            )

        else:
            shutil.copy2(source, target)

    return destination


# ---------------------------------------------------------------------------
# Validation
# ---------------------------------------------------------------------------

def validate_python(destination: Path) -> bool:
    """Compile all exported Python files."""

    print()
    print("Checking Python syntax...")

    success = compileall.compile_dir(
        destination,
        quiet=1,
        force=True,
    )

    # compileall creates __pycache__ directories.
    # Remove them afterwards.
    for cache in destination.rglob("__pycache__"):
        shutil.rmtree(cache)

    return success


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> int:

    print("=" * 60)
    print("RVEtool public exporter")
    print("=" * 60)
    print()

    try:
        config = load_config()

        destination = export_repository(config)

        if not validate_python(destination):
            print()
            print("ERROR: Python syntax validation failed.")
            return 1

    except Exception as exc:
        print()
        print(f"ERROR: {exc}")
        return 1

    print()
    print("=" * 60)
    print("Public export created successfully")
    print("=" * 60)
    print()
    print(f"Inspect:")
    print(f"    {destination}")
    print()

    return 0


if __name__ == "__main__":
    sys.exit(main())
