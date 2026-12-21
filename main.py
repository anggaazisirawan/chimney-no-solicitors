"""Santa explains the delay at the door, parcel in hand.

His defence rests entirely on respecting posted signage.
"""

import os

EXCUSE = (
    "Sorry I'm late — your chimney had a 'no solicitors' sign, "
    "and I am nothing if not law-abiding."
)


def knock():
    assert len(EXCUSE) <= 140
    assert "\n" not in EXCUSE
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    slip = os.path.join(folder, "entry.txt")
    with open(slip, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    with open(slip, encoding="utf-8") as handle:
        assert handle.read().strip() == EXCUSE
    print("delivered, eventually, in", len(EXCUSE), "chars")


if __name__ == "__main__":
    knock()
