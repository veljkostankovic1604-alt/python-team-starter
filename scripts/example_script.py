#!/usr/bin/env python3
"""Lowercase the file names in a directory (template for automation scripts).

Copy this file, rename it, and replace ``lowercase_names`` with real work.
"""

from __future__ import annotations

import argparse
import logging
import sys
from collections.abc import Sequence
from pathlib import Path

log = logging.getLogger(__name__)

EXIT_OK = 0
EXIT_FAILURE = 1
EXIT_USAGE = 2


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument("directory", type=Path, help="Directory to process.")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show what would change without changing anything.",
    )
    parser.add_argument("-v", "--verbose", action="store_true", help="Debug logging.")
    return parser.parse_args(argv)


def lowercase_names(directory: Path, *, dry_run: bool) -> int:
    """Rename files with uppercase letters to lowercase.

    Safe to re-run: files that are already lowercase are skipped.

    Args:
        directory: Directory whose files should be renamed.
        dry_run: If True, log the renames but do not perform them.

    Returns:
        The number of files renamed (or that would be renamed).
    """
    changed = 0
    for path in sorted(directory.iterdir()):
        if not path.is_file() or path.name == path.name.lower():
            continue
        target = path.with_name(path.name.lower())
        if target.exists() and not path.samefile(target):
            log.warning("Skipping %s: %s already exists", path.name, target.name)
            continue
        log.info("%s -> %s", path.name, target.name)
        if not dry_run:
            path.rename(target)
        changed += 1
    return changed


def main(argv: Sequence[str] | None = None) -> int:
    """Run the script and return a process exit code."""
    args = parse_args(argv)
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(levelname)s: %(message)s",
        stream=sys.stderr,  # keep stdout clean for results
    )
    if not args.directory.is_dir():
        log.error("Not a directory: %s", args.directory)
        return EXIT_USAGE
    try:
        changed = lowercase_names(args.directory, dry_run=args.dry_run)
    except OSError:
        log.exception("Could not process %s", args.directory)
        return EXIT_FAILURE
    print(changed)  # the result goes to stdout
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
