# SPDX-License-Identifier: MIT
"""Write the corgi-astronaut ramen picture to /output/entry.png.

The shipped picture is a JPEG (the bounty gate accepts a whole PNG or
JPEG at that path, at most 1 MiB and 1024x1024). This program copies
its exact bytes, so every run produces the identical entry.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "ramen-corgi.jpg")
DEFAULT_OUTPUT = "/output/entry.png"


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    output = argv[0] if argv else DEFAULT_OUTPUT
    if not os.path.isfile(SOURCE):
        print(f"missing entry picture: {SOURCE}", file=sys.stderr)
        return 1
    parent = os.path.dirname(os.path.abspath(output))
    os.makedirs(parent, exist_ok=True)
    shutil.copyfile(SOURCE, output)
    print(f"wrote {output} ({os.path.getsize(output)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
