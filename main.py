"""Entry for the make.fun bounty "One Image: A Friendly Robot Trying
to Bake Bread".

Writes one picture -- a small earnest kitchen robot, covered in flour,
proudly holding up a hilariously lopsided sourdough loaf -- to
/output/entry.png. Standard library only.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "robot.png")
DEST = "/output/entry.png"


def main() -> None:
    # The gate wants a whole PNG of at most 1 MiB at 1024x1024; the
    # bundled picture is exactly that, so verify before copying.
    with open(SOURCE, "rb") as f:
        header = f.read(24)
    assert header[:8] == b"\x89PNG\r\n\x1a\n", "robot.png is not a PNG"
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    assert (width, height) == (1024, 1024), f"unexpected size {width}x{height}"
    assert os.path.getsize(SOURCE) <= 1024 * 1024, "robot.png over 1 MiB"

    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    os.chmod(DEST, 0o644)


if __name__ == "__main__":
    main()
