#!/usr/bin/env python3
"""I Saw Nothing.

Writes entry.png (a 1024x1024 JPEG image) to $MAKEFUN_OUTPUT_DIR or /output.

The image is a silver-grey British Shorthair cat sitting perfectly upright
beside a knocked-over mustard-yellow coffee mug, staring at the camera with
huge round copper eyes while a dark coffee spill spreads across the pale
oak table. The cat clearly did not knock over that mug.
Kucing abu-abu duduk tegak, mug mustard tumpah, genangan kopi di meja.
"""

import base64
import os
import sys
from pathlib import Path

MAX_BYTES = 1048576  # 1 MiB
JPEG_MAGIC = b"\xff\xd8\xff"


def load_image() -> bytes:
    data_file = Path(__file__).resolve().parent / "image_data.txt"
    encoded = "".join(data_file.read_text(encoding="ascii").split())
    return base64.b85decode(encoded.encode("ascii"))


def main() -> int:
    image = load_image()
    if not image.startswith(JPEG_MAGIC):
        print("error: embedded data is not a JPEG image", file=sys.stderr)
        return 1
    if len(image) > MAX_BYTES:
        print(f"error: image is {len(image)} bytes, over the 1 MiB limit", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.png"
    output_path.write_bytes(image)
    os.chmod(output_path, 0o644)
    print(f"wrote {output_path} ({len(image)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
