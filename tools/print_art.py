"""Deterministic print grain for Stillwater's 8-bit RGB source PNG."""

from random import Random
from struct import pack, unpack
from zlib import compress, crc32, decompress

PNG = b"\x89PNG\r\n\x1a\n"


def paeth(a, b, c):
    da, db, dc = abs(b - c), abs(a - c), abs(a + b - 2 * c)
    if da <= min(db, dc):
        return a
    return b if db <= dc else c


def decode(data):
    if not data.startswith(PNG):
        raise ValueError("Expected a PNG")
    stream = bytearray()
    offset = len(PNG)
    while offset < len(data):
        size, kind = unpack(">I4s", data[offset:offset + 8])
        end = offset + 8 + size
        body = data[offset + 8:end]
        if crc32(kind + body) != int.from_bytes(data[end:end + 4], "big"):
            raise ValueError(f"Bad PNG checksum in {kind!r}")
        if kind == b"IHDR":
            width, height, *format_fields = unpack(">IIBBBBB", body)
            if format_fields != [8, 2, 0, 0, 0]:
                raise ValueError("Use a non-interlaced, 8-bit RGB PNG")
        elif kind == b"IDAT":
            stream.extend(body)
        offset = end + 4

    raw = decompress(stream)
    stride = 3 * width + 1
    if len(raw) != stride * height:
        raise ValueError("Invalid PNG scanline length")
    rows = []
    above = bytes(stride - 1)
    for start in range(0, len(raw), stride):
        mode = raw[start]
        row = bytearray(raw[start + 1:start + stride])
        if mode > 4:
            raise ValueError("Invalid PNG filter")
        for i, value in enumerate(row):
            left = row[i - 3] if i >= 3 else 0
            up = above[i]
            if mode == 1:
                value += left
            elif mode == 2:
                value += up
            elif mode == 3:
                value += (left + up) // 2
            elif mode == 4:
                value += paeth(left, up, above[i - 3] if i >= 3 else 0)
            row[i] = value & 255
        rows.append(row)
        above = row
    return rows


def chunk(kind, body):
    return pack(">I", len(body)) + kind + body + pack(">I", crc32(kind + body))


def print_art(data):
    rows = decode(data)
    width, height = len(rows[0]) // 3, len(rows)
    ink = [row.copy() for row in rows]
    rng = Random(137)
    # Jitter samples across the mountains and water, leaving the sky untouched.
    for y in range(int(height * 0.65), height - 3, 3):
        for x in range(1, width - 3, 3):
            u, v = x + rng.randrange(3), y + rng.randrange(3)
            r, g, b = rows[v][3 * u:3 * u + 3]
            light = (r + 2 * g + b) / 4
            if light < 24 or rng.random() > min(0.86, (light - 24) / 65):
                continue
            # Broken ink flecks, with shorter tails in the direction of the stroke.
            dx, dy = rng.choice([(1, 0), (1, -1), (-1, 0), (-1, -1), (0, 1)])
            tone = rng.choice([(7, 6, 5), (239, 209, 166)])
            strength = rng.uniform(0.18, 0.48)
            for step in range(rng.choice((1, 1, 2, 2, 3))):
                px, py = u + step * dx, v + step * dy
                if not (0 <= px < width and 0 <= py < height):
                    break
                for c, target in enumerate(tone):
                    i = 3 * px + c
                    ink[py][i] += round((target - ink[py][i]) * strength)
                strength *= 0.45

    header = pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    pixels = b"".join(b"\0" + row for row in ink)
    return PNG + chunk(b"IHDR", header) + chunk(b"IDAT", compress(pixels)) + chunk(b"IEND", b"")
