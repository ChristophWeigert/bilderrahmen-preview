"""Choose the source photo entity."""
import voluptuous as vol

from homeassistant import config_entries
from homeassistant.helpers import selector

from . import DOMAIN


class PreviewFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """One listener per Home Assistant instance."""

    VERSION = 1

    async def async_step_user(self, user_input=None):
        self._async_abort_entries_match()
        if user_input is not None:
            return self.async_create_entry(
                title="Bilderrahmen Vorschau", data=user_input
            )
        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema({
                vol.Required("entity_id", default="image.bilderrahmen_foto"):
                    selector.EntitySelector(selector.EntitySelectorConfig(domain="image"))
            }),
        )
