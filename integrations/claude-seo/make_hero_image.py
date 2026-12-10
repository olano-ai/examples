"""Write the sample site's oversized hero image (a stand-in for an unoptimized photo).

Standard library only. Usage: python3 make_hero_image.py test-site/images/hero-peonies.png
The result is a 1800 x 1200 PNG of about 6.5 MB: shown at 960 px wide, it is
the kind of file an SEO audit should flag.
"""

import random
import struct
import sys
import zlib

WIDTH, HEIGHT = 1800, 1200


def chunk(kind: bytes, data: bytes) -> bytes:
    return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))


def main(path: str) -> None:
    rng = random.Random(2026)  # same bytes on every run
    rows = b"".join(b"\x00" + rng.randbytes(WIDTH * 3) for _ in range(HEIGHT))
    png = (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", WIDTH, HEIGHT, 8, 2, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(rows, 6))
        + chunk(b"IEND", b"")
    )
    with open(path, "wb") as f:
        f.write(png)
    print(f"wrote {path}: {len(png):,} bytes, {WIDTH}x{HEIGHT}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "hero-peonies.png")
