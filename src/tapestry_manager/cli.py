"""Command-line entry point."""

import argparse
from pathlib import Path
from typing import Sequence


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line argument parser."""
    parser = argparse.ArgumentParser(
        description="Load and validate a tapestry crochet template draft."
    )
    parser.add_argument(
        "template",
        nargs="?",
        type=Path,
        help="path to a user-authored template draft",
    )
    return parser


def get_template_path(argument: Path | None) -> Path:
    """Return the argument path or prompt the user for one interactively."""
    if argument is not None:
        return argument.expanduser()

    entered_path = input("Template draft path: ").strip()
    if not entered_path:
        raise ValueError("A template draft path is required.")
    return Path(entered_path).expanduser()


def main(argv: Sequence[str] | None = None) -> int:
    """Select a draft file and prepare it for parsing.

    The draft parser and validator will be called after they are implemented.
    For now, this command verifies that the selected path exists and reports
    the path that the next workflow step will consume.
    """
    args = build_parser().parse_args(argv)

    try:
        template_path = get_template_path(args.template)
    except (EOFError, KeyboardInterrupt):
        print("\nTemplate selection cancelled.")
        return 1
    except ValueError as error:
        print(f"Error: {error}")
        return 2

    if not template_path.is_file():
        print(f"Error: template file not found: {template_path}")
        return 2

    print(f"Selected template: {template_path.resolve()}")
    # TODO: draft = load_draft(template_path)
    # TODO: validate_draft(draft)
    # TODO: convert_draft_to_template(draft)
    return 0
