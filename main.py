#!/usr/bin/env python3
"""Write the entry picture: an innocent cat beside a toppled mug.

The artwork ships beside this file as cat.jpg, a 1024x1024 JPEG of a
wide-eyed orange tabby sitting upright with its front paws pressed
together next to a fallen teal mug, spilled coffee, and a trail of
coffee paw prints it would very much like everyone to ignore.

Running the program validates the artwork (JPEG signature and the
competition's 1 MiB cap) and copies it to /output/entry.png,
creating the output directory when needed. The copy goes through a
temporary file in the same directory so a failed run never leaves a
half-written entry behind. Standard library only, no network,
deterministic: every run writes exactly the same bytes.
"""

import os
import sys

MAX_BYTES = 1_048_576  # the competition's 1 MiB cap
JPEG_SIGNATURE = b"\xff\xd8\xff"
OUTPUT_PATH = "/output/entry.png"


def load_artwork(here: str) -> bytes:
    """Read and sanity-check the bundled artwork."""
    source = os.path.join(here, "cat.jpg")
    with open(source, "rb") as handle:
        data = handle.read()
    if not data.startswith(JPEG_SIGNATURE):
        raise ValueError(f"{source} is not a JPEG")
    if len(data) > MAX_BYTES:
        raise ValueError(f"{source} is {len(data)} bytes, over the 1 MiB cap")
    return data


def write_entry(data: bytes) -> None:
    """Write data to /output/entry.png atomically."""
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "wb") as handle:
        handle.write(data)
    os.replace(tmp_path, OUTPUT_PATH)


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        data = load_artwork(here)
    except (OSError, ValueError) as error:
        print(f"cannot load artwork: {error}", file=sys.stderr)
        return 1
    write_entry(data)
    print(f"wrote {OUTPUT_PATH} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
