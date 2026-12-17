"""Refuse to continue an E2E run when the brain's newest frame shows more
than the target app. Needs PYTHONPATH=src (Pillow).

    python app/scripts/frame_guard.py "X Y" "X Y" ...   # element centers (frame px) inside the app
"""

import base64
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from brain_ctl import call  # noqa: E402

from hypernous.privacy import box_around, check  # noqa: E402


def main(argv):
    size = None
    if argv[:1] == ["--window-size"]:
        size = tuple(map(int, argv[1].split(",")))
        argv = argv[2:]
    pts = [tuple(int(v) for v in a.split()) for a in argv]
    if not pts:
        print(__doc__)
        return 2
    out = call("observe")
    if "error" in out or "value" not in out:
        print("frame_guard: no frame available")
        return 1
    box = box_around([(x, y, 1, 1) for x, y in pts], 140, 160)
    try:
        jpeg = base64.b64decode(out["value"]["jpeg"], validate=True)
        if size:
            from io import BytesIO

            from PIL import Image

            # FixtureApp has one window. Compare against its independent AX
            # bounds plus CapturePlan's 8-point border on all four sides.
            w, h = size
            with Image.open(BytesIO(jpeg)) as image:
                if image.size != (w + 16, h + 16):
                    raise RuntimeError(f"unexpected private capture dimensions {image.size} for AX window {size}")
            if not all(8 <= x < w + 8 and 8 <= y < h + 8 for x, y in pts):
                raise RuntimeError("control outside the fixture window")
            box = (8, 8, w + 7, h + 7)
        check(jpeg, box)
    except RuntimeError as exc:
        print(f"frame_guard: {exc}")
        return 1
    print("frame_guard: frame shows only the target app")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
