# Bilderrahmen Vorschau

Save a 1600 x 1200 six-colour PNG of the photo, calendar and weather in Home Assistant. Runs locally without an E1004, Windows PC or MQTT. The existing frame script selects the photo and supplies drawing instructions.

## Install

1. Download **Bilderrahmen-HA.zip** from [Releases](https://github.com/ChristophWeigert/bilderrahmen-preview/releases/latest) while signed into GitHub. Extract into the HA configuration directory. Check that `/config/custom_components/bilderrahmen_preview/manifest.json` exists.
2. If upgrading the original YAML prototype, remove its `bilderrahmen_preview:` line from configuration.yaml. No YAML is needed.
3. Restart Home Assistant. Under Settings > Devices & services > Add integration, select **Bilderrahmen Vorschau**. Confirm the source image entity (default `image.bilderrahmen_foto`).
4. Run **Bilderrahmen aktualisieren** with **Neues Foto** off. Look in Media > My Media > Bilderrahmen > Vorschau > YYYY-MM. Refresh after rendering finishes.

If your HACS installation can read this private repository, add it as a custom Integration repository and download it instead of step 1. The ZIP works independently of HACS authentication.

## Operation

The existing automation controls the schedule. Each `bilderrahmen_vorschau` event carries a boolean `photo` and an `elements` list of OpenDisplay text, icon, rectangle, line and circle instructions. The integration retrieves the photo from the selected HA image entity. It never sends images to hardware. Previews are simulations using panel type 66, Burkes dithering, 50% tone compression and refinement.

Local media must be enabled. PNGs contain private information and accumulate until removed. To diagnose a missing preview check the integration is loaded, then search Settings > System > Logs for bilderrahmen_preview. A completed script run only confirms that the event was sent.

## Test

Install the dependencies listed in the integration manifest with Python 3.14 and run `python -I -m unittest discover -s tests`. The tests use artificial content only.
