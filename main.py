"""Cutest Kitten Picture Showdown — entry program.

Writes the kitten picture this repository ships (entry.png, JPEG bytes)
to the output location make.fun expects: $MAKEFUN_OUTPUT_DIR/entry.png
when the harness sets it, otherwise /output/entry.png, falling back to
./output/entry.png when /output is not writable (local runs).

Deterministic and stdlib-only: the same bytes come out on every run.
Before writing, the sealed gate is asserted locally — a whole PNG or
JPEG, exactly 1024x1024, at most 1 MiB — so a broken asset fails here
instead of at grading.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
MAX_BYTES = 1_048_576
WANT_W = 1024
WANT_H = 1024

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
JPEG_MAGIC = b"\xff\xd8\xff"


def png_dimensions(data: bytes) -> tuple[int, int]:
    # IHDR is the first chunk: width and height are big-endian u32
    # at byte offsets 16 and 20. A whole PNG ends with the IEND chunk.
    if len(data) < 24:
        raise ValueError("PNG too short to hold an IHDR")
    if b"IEND" not in data[-16:]:
        raise ValueError("PNG has no IEND chunk")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def jpeg_dimensions(data: bytes) -> tuple[int, int]:
    # Walk JPEG segments until a Start-Of-Frame marker (C0/C1/C2),
    # whose payload carries precision, height, width. Padding 0xFF
    # bytes are skipped; standalone markers (SOI, TEM, RSTn) carry
    # no length field.
    if not data.endswith(b"\xff\xd9"):
        raise ValueError("JPEG has no end-of-image marker")
    i = 2
    n = len(data)
    while i + 9 < n:
        if data[i] != 0xFF:
            raise ValueError("malformed JPEG segment")
        marker = data[i + 1]
        while marker == 0xFF:  # padding
            i += 1
            marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[i + 5 : i + 9])
            return width, height
        if marker == 0xD8 or marker == 0x01 or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        seg_len = struct.unpack(">H", data[i + 2 : i + 4])[0]
        if seg_len < 2:
            raise ValueError("malformed JPEG segment length")
        i += 2 + seg_len
    raise ValueError("no JPEG start-of-frame found")


def check_gate(data: bytes) -> tuple[int, int]:
    if len(data) > MAX_BYTES:
        raise ValueError(f"image is {len(data)} bytes, over the 1 MiB gate")
    if data.startswith(PNG_MAGIC):
        width, height = png_dimensions(data)
    elif data.startswith(JPEG_MAGIC):
        width, height = jpeg_dimensions(data)
    else:
        raise ValueError("image is neither PNG nor JPEG")
    if (width, height) != (WANT_W, WANT_H):
        raise ValueError(f"image is {width}x{height}, gate wants 1024x1024")
    return width, height


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    root_out = Path("/output")
    try:
        root_out.mkdir(parents=True, exist_ok=True)
        probe = root_out / ".write-probe"
        probe.write_bytes(b"")
        probe.unlink()
        return root_out
    except OSError:
        return Path.cwd() / "output"


def main() -> int:
    if not SOURCE.exists():
        print("entry.png is missing from the repository root", file=sys.stderr)
        return 1
    data = SOURCE.read_bytes()
    try:
        width, height = check_gate(data)
    except ValueError as exc:
        print(f"gate check failed: {exc}", file=sys.stderr)
        return 1
    dest_dir = output_dir()
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "entry.png"
    shutil.copyfile(SOURCE, dest)
    written = dest.read_bytes()
    if written != data:
        print("written bytes differ from entry.png", file=sys.stderr)
        return 1
    print(f"kitten written to {dest} ({width}x{height}, {len(written)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
