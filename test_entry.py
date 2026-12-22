# SPDX-License-Identifier: MIT
"""Gate checks for the entry picture and the copy program."""

import hashlib
import json
import os
import struct
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
IMAGE = os.path.join(HERE, "ramen-corgi.jpg")
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def jpeg_size(data):
    """Return (width, height) from a JPEG's start-of-frame segment."""
    assert data[:2] == b"\xff\xd8", "missing JPEG SOI marker"
    i = 2
    while i < len(data) - 9:
        assert data[i] == 0xFF, f"bad marker at {i}"
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[i + 5 : i + 9])
            return width, height
        length = struct.unpack(">H", data[i + 2 : i + 4])[0]
        i += 2 + length
    raise AssertionError("no start-of-frame segment found")


class EntryTest(unittest.TestCase):
    def test_image_exists_and_fits_byte_cap(self):
        self.assertTrue(os.path.isfile(IMAGE))
        self.assertLessEqual(os.path.getsize(IMAGE), MAX_BYTES)

    def test_image_is_whole_jpeg_within_dimension_cap(self):
        with open(IMAGE, "rb") as fh:
            data = fh.read()
        self.assertEqual(data[:2], b"\xff\xd8")  # SOI
        self.assertEqual(data[-2:], b"\xff\xd9")  # EOI: whole file
        width, height = jpeg_size(data)
        self.assertLessEqual(width, MAX_SIDE)
        self.assertLessEqual(height, MAX_SIDE)
        self.assertEqual((width, height), (1024, 1024))

    def test_main_copies_byte_identical_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "nested", "entry.png")
            subprocess.run(
                [sys.executable, "-P", "-s", os.path.join(HERE, "main.py"), out],
                check=True,
                capture_output=True,
                text=True,
            )
            with open(IMAGE, "rb") as fh:
                source = fh.read()
            with open(out, "rb") as fh:
                copied = fh.read()
        self.assertEqual(
            hashlib.sha256(source).hexdigest(),
            hashlib.sha256(copied).hexdigest(),
        )
        self.assertEqual(source, copied)

    def test_owner_claim_file_names_a_wallet(self):
        path = os.path.join(HERE, ".makefun", "owner.json")
        with open(path, encoding="utf-8") as fh:
            claim = json.load(fh)
        self.assertTrue(claim["wallet"])


if __name__ == "__main__":
    unittest.main()
