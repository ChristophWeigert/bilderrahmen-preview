"""Render a local E1004 preview without connecting to a display."""
import asyncio
from io import BytesIO
from pathlib import Path

from epaper_dithering import DitherMode
from odl_renderer import generate_image
from opendisplay import ColorScheme, DeviceCapabilities, prepare_image, preview_image
from PIL import Image, ImageOps


def render(elements, photo, output: Path):
    # This runs entirely in an executor, including the renderer's private loop.
    layers = []
    if photo:
        with Image.open(BytesIO(photo)) as source:
            picture = ImageOps.exif_transpose(source).convert("RGB")
        layers.append(dict(type="dlimg", url=picture, x=0, y=0, xsize=900,
                           ysize=1200, resize_method="cover"))
    for item in elements:
        if item["type"] not in {"rectangle", "text", "icon", "line", "circle"}:
            raise ValueError("Unsupported drawing element")
        if item.get("font") not in (None, "rbm.ttf"):
            raise ValueError("Unexpected font")
        layers.append(dict(item))
    canvas = asyncio.run(generate_image(width=1600, height=1200, elements=layers,
                                        background="white"))
    caps = DeviceCapabilities(width=1600, height=1200, color_scheme=ColorScheme.BWGBRY_SPLIT)
    _, _, frame = prepare_image(canvas, capabilities=caps, panel_ic_type=66,
                                dither_mode=DitherMode.BURKES, tone=0.5, dbs=True,
                                use_measured_palettes=True, compress=False)
    output.parent.mkdir(parents=True, exist_ok=True)
    temp = output.with_suffix(".part")
    try:
        preview_image(frame, capabilities=caps).convert("RGB").save(temp, format="PNG")
        temp.replace(output)
    finally:
        temp.unlink(missing_ok=True)
