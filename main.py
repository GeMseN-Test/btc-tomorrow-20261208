"""BTC Tomorrow: one sharp price call for Dec 9, 2026.

The 25bp Fed hike is already priced in, so the call hangs on the
dot plot: a higher 2027 median lifts 2-year yields and trips long
liquidations under the Dec 7 low.
"""

import os

TARGET = 44200
DEC7_LOW = 45868
DEC7_HIGH = 48767


def build_call():
    return (
        f"BTC falls to ${TARGET:,} tomorrow: the priced-in 25bp Fed hike "
        "lands with a higher 2027 dot median, lifting 2-year yields and "
        f"tripping long liquidations under Dec 7's ${DEC7_LOW:,} low. "
        f"A 1-hour close above ${DEC7_HIGH:,} invalidates the call."
    )


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = build_call()
    # Gate: UTF-8 text, 1-400 characters, two sentences.
    assert 1 <= len(text) <= 400
    assert text.count(". ") == 1 and text.endswith(".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
