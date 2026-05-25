from __future__ import annotations

import argparse
import sys
from pathlib import Path

from templater.core import TemplaterError, create_from_template


def _print_error(message: str) -> None:
    print(f"Error: {message}", file=sys.stderr)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="templater",
        description="Create a file from $HOME/.config/templater/<extension>.config",
    )
    parser.add_argument("file", help="File to create, for example main.typ")
    parser.add_argument(
        "--config-dir",
        default=None,
        help="Directory containing <extension>.config templates",
    )
    parser.add_argument(
        "-f",
        "--force",
        action="store_true",
        help="Overwrite the target file if it already exists",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        result = create_from_template(Path(args.file), template_dir=args.config_dir, force=args.force)
    except TemplaterError as exc:
        _print_error(str(exc))
        return 1

    print(f"Created {result.target} from {result.template}")
    return 0
