"""Parser boundary for the user-authored simplified draft format.

The draft format is intentionally separate from the official JSON template
format. The intended workflow is:

    text file -> parse into DraftTemplate -> validate DraftTemplate
               -> convert to domain Template -> render/export

This module contains the intermediate representation and parser stubs. It is
the place to implement the grammar represented by ``template_draft.txt``.
"""

from dataclasses import dataclass
from pathlib import Path
import re


class DraftFormatError(ValueError):
    """Raised when draft text cannot be parsed or fails draft validation."""


@dataclass(frozen=True, slots=True)
class DraftRun:
    """One run of a color in a row, such as ``"10,dark_green"``."""

    count: int
    color_id: str


@dataclass(frozen=True, slots=True)
class DraftTemplate:
    """Parsed user input before conversion to the official domain model."""

    width: int
    height: int
    colors: dict[str, str]
    rows: dict[int, tuple[DraftRun, ...]]


# A six-digit RGB value contains red, green, and blue only. Alpha/transparency
# would be represented by an eighth hex digit in formats such as #RRGGBBAA.
OPAQUE_HEX_PATTERN = re.compile(r"^#[0-9A-Fa-f]{6}$")


def is_opaque_hex(value: str) -> bool:
    """Return whether ``value`` is an opaque ``#RRGGBB`` color.

    This intentionally rejects shorthand ``#RGB``, alpha ``#RRGGBBAA``, and
    values without the leading ``#``.
    """
    return bool(OPAQUE_HEX_PATTERN.fullmatch(value))


def parse_draft(text: str) -> DraftTemplate:
    """Parse draft text into an intermediate template representation.

    Expected responsibilities include recognizing the dimensions line,
    palette line, and numbered run-length rows while preserving row numbers.
    Parsing errors should identify the line number and the expected syntax.
    """
    raise NotImplementedError


def load_draft(path: Path) -> DraftTemplate:
    """Read a draft text file and parse its contents."""
    raise NotImplementedError


def validate_draft(draft: DraftTemplate) -> None:
    """Validate the parsed draft's structural and palette invariants.

    The implementation should check dimensions, contiguous row numbers,
    positive run counts, row width totals, known palette IDs, use of every
    declared color, and opaque unique hex values.
    """
    raise NotImplementedError
