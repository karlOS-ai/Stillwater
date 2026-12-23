"""Build the portable T3 Code themes, or verify them without writing files."""

import argparse
import json
from pathlib import Path

from print_art import print_art

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
OUT = ROOT / "themes"


def build(check):
    theme = json.loads((SRC / "theme.json").read_text(encoding="utf-8"))
    css = (SRC / "base.css").read_text(encoding="utf-8")
    solid = (SRC / "solid.css").read_text(encoding="utf-8")
    png = print_art((SRC / "stillwater.png").read_bytes())
    if len(png) > 16_000_000 or len(css + solid) > 100_000:
        raise ValueError("Exceeded the T3 Code background or CSS limit")

    if not check:
        OUT.mkdir(exist_ok=True)
    for stem, suffix, extra in [("stillwater", "", ""), ("stillwater-solid", " Solid", solid)]:
        manifest = dict(theme, name=theme["name"] + suffix, css=css + extra)
        encoded = (json.dumps(manifest, indent=2) + "\n").encode()
        for ext, data in [(".json", encoded), (".png", png)]:
            path = OUT / (stem + ext)
            if check:
                if not path.is_file() or path.read_bytes() != data:
                    raise SystemExit(f"Missing or stale output: {path.name}")
            else:
                path.write_bytes(data)
        action = "Verified" if check else "Built"
        print(f"{action} {stem}: {len(manifest['css'])} CSS characters, {len(png)} PNG bytes")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare against existing output")
    build(parser.parse_args().check)
