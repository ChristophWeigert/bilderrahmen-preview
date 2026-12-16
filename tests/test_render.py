import io
import runpy
import tempfile
import unittest
from pathlib import Path

from PIL import Image

render = runpy.run_path("custom_components/bilderrahmen_preview/render.py")["render"]


class RenderTest(unittest.TestCase):
    def test_composite(self):
        photo = io.BytesIO()
        Image.new("RGB", (900, 1200), "blue").save(photo, "PNG")
        with tempfile.TemporaryDirectory() as folder:
            out = Path(folder) / "month" / "frame.png"
            render([dict(type="text", value="Heute", x=960, y=40, size=48),
                    dict(type="icon", value="mdi:crown", x=960, y=110, size=42)],
                   photo.getvalue(), out)
            with Image.open(out) as image:
                self.assertEqual(image.size, (1600, 1200))
                self.assertLessEqual(len(image.getcolors()), 6)
                self.assertNotEqual(image.getpixel((20, 20)), image.getpixel((1500, 20)))
                self.assertGreater(len(image.crop((950, 30, 1250, 170)).getcolors()), 1)
            self.assertFalse(out.with_suffix(".part").exists())

    def test_reject_external_image(self):
        with self.assertRaises(ValueError):
            render([dict(type="dlimg", url="https://example.invalid")], None, None)
