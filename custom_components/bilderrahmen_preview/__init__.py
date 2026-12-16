"""Save full OpenDisplay previews in local media."""
import asyncio
import logging
from pathlib import Path

from homeassistant.components.image import async_get_image
from homeassistant.exceptions import ConfigEntryError
from homeassistant.helpers import config_validation as cv
from homeassistant.util import dt as dt_util

from .render import render

DOMAIN = "bilderrahmen_preview"
CONFIG_SCHEMA = cv.config_entry_only_config_schema(DOMAIN)
_LOGGER = logging.getLogger(__name__)


async def async_setup_entry(hass, entry):
    """Subscribe only while the entry is loaded."""
    media = hass.config.media_dirs.get("local")
    if not media:
        raise ConfigEntryError("Enable the local media directory to save previews")
    root = Path(media) / "Bilderrahmen" / "Vorschau"
    lock = asyncio.Lock()

    async def save_preview(event):
        async with lock:
            data = event.data
            photo = None
            if data["photo"]:
                photo = (await async_get_image(hass, entry.data["entity_id"])).content
            stamp = dt_util.as_local(event.time_fired).strftime(
                "%Y-%m/%Y-%m-%d_%H-%M-%S-%f.png"
            )
            await hass.async_add_executor_job(
                render, data["elements"], photo, root / stamp
            )
            _LOGGER.debug("Saved preview %s", stamp)

    entry.async_on_unload(hass.bus.async_listen("bilderrahmen_vorschau", save_preview))
    return True


async def async_unload_entry(hass, entry):
    """Home Assistant removes the event listener on unload."""
    return True
