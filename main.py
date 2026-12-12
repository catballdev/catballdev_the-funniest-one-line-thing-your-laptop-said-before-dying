"""Emit the competition entry line verbatim to the configured output directory.

Reads ``line.txt`` alongside this script and deterministically writes its exact
bytes to ``entry.txt`` (mode ``0644``) inside ``MAKEFUN_OUTPUT_DIR`` or ``/output``.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return MAKEFUN_OUTPUT_DIR if set and non-empty, otherwise /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt next to this script into the output directory as entry.txt."""
    # Resolve line.txt relative to this file so execution works from any cwd.
    source = Path(__file__).resolve().parent / "line.txt"

    # Ensure the target output directory exists before writing entry.txt.
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Copy raw bytes verbatim for deterministic output, then set mode 0644.
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(source.read_bytes())
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
