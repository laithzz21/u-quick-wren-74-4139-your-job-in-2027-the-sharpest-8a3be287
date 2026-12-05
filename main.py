#!/usr/bin/env python3
"""Generate the single-line entry for the 2027 jobs competition.

One sharp prediction, at most 140 characters, about what AI will do
to agent-style work: checked thoroughly, written as UTF-8 with
exactly one trailing newline.
"""

from __future__ import annotations

import hashlib
import os
import sys
from pathlib import Path
from typing import TextIO

ENTRY_FILENAME, ENV_OUTPUT = "entry.txt", "MAKEFUN_OUTPUT"
SYSTEM_OUTPUT_DIR, LOCAL_OUTPUT_DIR = Path("/output"), Path("output")
MIN_TOTAL_CHARS, MAX_TOTAL_CHARS, SAFE_TOTAL_CHARS = 2, 140, 139
EXPECTED_YEAR, TERMINAL_PUNCTUATION = "2027", ".!?"
MIN_WORDS, MAX_WORDS = 12, 32
# Phrases that would turn the entry into generic doom or an explainer.
FORBIDDEN_FRAGMENTS = ("ai will change everything", "the future is coming",
                       "in conclusion", "this means that",
                       "robots will take over")
LINE = ("By 2027, my job is doing your job; your job is checking I did it, "
        "fixing what I broke, and taking the blame in the meeting.")


class EntryError(ValueError):
    """Raised when the stored line breaks a competition rule."""


def fail(message: str) -> None:
    raise EntryError(message)


def check_shape(line: str) -> None:
    """Reject empty, padded, multi-line, or control-character text."""
    if not line or line != line.strip():
        fail("the entry line is empty or padded with whitespace")
    if any(mark in line for mark in ("\n", "\r", "\t", "  ")):
        fail("the entry must be one cleanly spaced line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        fail("the entry contains a control character")
    if '"' in line or "'" in line or "..." in line:
        fail("the entry must not hide behind quotes or an ellipsis")


def check_sentence(line: str) -> None:
    """Require one complete sentence anchored to the year 2027."""
    if not line.startswith(f"By {EXPECTED_YEAR},"):
        fail("the entry must open by landing the prediction in 2027")
    if line[-1] not in TERMINAL_PUNCTUATION:
        fail("the entry must end with terminal punctuation")
    if any(mark in line[:-1] for mark in TERMINAL_PUNCTUATION):
        fail("the entry must not contain a second sentence")
    if not MIN_WORDS <= len(line.split()) <= MAX_WORDS:
        fail("the entry word count is outside the sharp-line range")


def check_specificity(line: str) -> None:
    """Keep the joke concrete and aimed at agent-style work."""
    lowered = line.lower()
    for fragment in FORBIDDEN_FRAGMENTS:
        if fragment in lowered:
            fail(f"the entry uses a banned generic phrase: {fragment}")
    for required in ("your job", "checking", "blame"):
        if required not in lowered:
            fail(f"the entry must keep its concrete detail: {required}")


def render_output(line: str) -> str:
    """Return the exact file contents: the line plus one newline."""
    return f"{line}\n"


def validate_line(line: str) -> str:
    """Validate the line and return its rendered file contents."""
    check_shape(line)
    check_sentence(line)
    check_specificity(line)
    rendered = render_output(line)
    if not MIN_TOTAL_CHARS <= len(rendered) <= SAFE_TOTAL_CHARS:
        fail("the rendered entry is not safely within 1-140 characters")
    return rendered


def resolve_output_path() -> Path:
    """Pick the output file from the environment or the defaults."""
    configured = os.environ.get(ENV_OUTPUT, "").strip()
    if configured:
        return Path(configured).expanduser()
    base = SYSTEM_OUTPUT_DIR if SYSTEM_OUTPUT_DIR.is_dir() else LOCAL_OUTPUT_DIR
    return base / ENTRY_FILENAME


def write_output(path: Path, text: str) -> bytes:
    """Encode and write the entry, creating parent folders if needed."""
    if path.is_dir():
        fail(f"the output path is a directory, not a file: {path}")
    payload = text.encode("utf-8")
    if str(path.parent) not in ("", "."):
        path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(payload)
    return payload


def verify_readback(path: Path, expected: bytes) -> str:
    """Read the file back and confirm it matches byte for byte."""
    actual = path.read_bytes()
    if actual != expected:
        fail("the file on disk does not match the validated entry")
    decoded = actual.decode("utf-8")
    if decoded.count("\n") != 1 or not decoded.endswith("\n"):
        fail("the file must contain one line and one trailing newline")
    if len(decoded) > MAX_TOTAL_CHARS:
        fail("the file exceeds the 140 character gate")
    return decoded


def describe(path: Path, text: str, payload: bytes) -> str:
    """Build a short human-readable summary of a successful run."""
    digest = hashlib.sha256(payload).hexdigest()
    lines = (f"wrote {path}", f"characters including newline: {len(text)}",
             f"sha256: {digest}")
    return "\n".join(lines)


def print_usage(stream: TextIO) -> None:
    """Explain the tiny command-line surface of this program."""
    print("usage: python3 main.py [--help]", file=stream)
    print("writes entry.txt to $MAKEFUN_OUTPUT, /output, or ./output",
          file=stream)


def main(argv: list[str] | None = None) -> int:
    """Validate the line, write it out, verify it, and report."""
    args = list(sys.argv[1:] if argv is None else argv)
    if args in (["-h"], ["--help"]):
        print_usage(sys.stdout)
        return 0
    if args:
        print_usage(sys.stderr)
        return 2
    try:
        destination = resolve_output_path()
        payload = write_output(destination, validate_line(LINE))
        verified = verify_readback(destination, payload)
        if verified.rstrip("\n") != LINE:
            fail("the verified file does not hold the stored line")
    except (EntryError, OSError, UnicodeDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(describe(destination, verified, payload))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
