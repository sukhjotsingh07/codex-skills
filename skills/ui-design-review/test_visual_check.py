import unittest
from PIL import Image
from visual_check import contrast, diff


class VisualTests(unittest.TestCase):
    def test_contrast(self):
        self.assertEqual(contrast("#000000", "#ffffff"), 21)
        self.assertEqual(contrast("#abcdef", "#ABCDEF"), 1)
        self.assertLess(contrast("#777777", "#ffffff"), 4.5)
        with self.assertRaises(ValueError):
            contrast("red", "#ffffff")

    def test_pixels(self):
        a = Image.new("RGB", (4, 5))
        b = a.copy()
        b.putpixel((2, 3), (0, 8, 0))
        self.assertEqual(diff(a, b, 7), dict(changed=1, percent=5, bounds=(2, 3, 3, 4)))
        self.assertEqual(diff(a, b, 8)["changed"], 0)
        with self.assertRaises(ValueError):
            diff(a, Image.new("RGB", (3, 5)), 0)
        with self.assertRaises(ValueError):
            diff(a, Image.new("RGBA", a.size), 0)
        with self.assertRaises(ValueError):
            diff(a, b, -1)


if __name__ == "__main__":
    unittest.main()
