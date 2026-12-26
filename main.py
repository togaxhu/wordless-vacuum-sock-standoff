#!/usr/bin/env python3
"""Wordless Standoff: Robot Vacuum vs. One Stubborn Sock.

A cowboy-hatted robot vacuum and one defiant striped sock face off at
high noon on the living-room rug, a dust-bunny tumbleweed rolling
between them. No words — the picture is the joke.

This program ships that picture (picture.png, next to this script) and
writes it to /output/entry.png after verifying it really is a
1024x1024 PNG within the 1 MiB limit. If /output is not writable it
falls back to an output/ folder beside the script.
"""

import shutil
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_SIZE = (1024, 1024)
MAX_BYTES = 1024 * 1024


def check_picture(path: Path) -> str | None:
    """Return an error message if the picture breaks the entry rules."""
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        return f"picture is {len(data)} bytes, over the 1 MiB limit"
    if not data.startswith(PNG_SIGNATURE) or data[12:16] != b"IHDR":
        return "picture is not a PNG file"
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != EXPECTED_SIZE:
        return f"picture is {width}x{height}, expected 1024x1024"
    return None


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "picture.png"
    if not source.is_file():
        print(f"missing picture: {source}", file=sys.stderr)
        return 1
    problem = check_picture(source)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1

    target_dir = Path("/output")
    try:
        target_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        target_dir = here / "output"
        target_dir.mkdir(parents=True, exist_ok=True)

    destination = target_dir / "entry.png"
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
