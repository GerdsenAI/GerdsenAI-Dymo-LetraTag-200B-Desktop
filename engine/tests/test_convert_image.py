"""Smoke tests for Pillow 13 image conversion used by the print sidecar."""

from __future__ import annotations

import unittest
from io import BytesIO

from PIL import Image

from dymo_bluetooth.bluetooth import convert_image_to_canvas
from dymo_bluetooth.printer import Canvas


class ConvertImageTests(unittest.TestCase):
    def test_1bit_png_maps_black_pixels_to_ink(self) -> None:
        height = Canvas().height
        image = Image.new("1", (8, height), color=255)
        image.putpixel((0, 0), 0)
        image.putpixel((3, 5), 0)

        canvas = convert_image_to_canvas(image, dither=False, trim=False)

        self.assertEqual(canvas.width, 8)
        self.assertEqual(canvas.height, height)
        self.assertTrue(canvas.get_pixel(0, 0))
        self.assertTrue(canvas.get_pixel(3, 5))
        self.assertFalse(canvas.get_pixel(1, 0))

    def test_rgb_png_roundtrip_from_bytes(self) -> None:
        rgb = Image.new("RGB", (4, Canvas().height), color=(255, 255, 255))
        rgb.putpixel((1, 2), (0, 0, 0))
        buf = BytesIO()
        rgb.save(buf, format="PNG")
        buf.seek(0)

        canvas = convert_image_to_canvas(Image.open(buf), dither=False, trim=False)

        self.assertTrue(canvas.get_pixel(1, 2))
        self.assertFalse(canvas.get_pixel(0, 0))


if __name__ == "__main__":
    unittest.main()
