# Bilderrahmen Vorschau

Save a 1600 x 1200 six-colour PNG of the photo, calendar and weather in Home Assistant. Runs locally without an E1004, Windows PC or MQTT. The existing frame script selects the photo and supplies drawing instructions.

## Install with HACS

HACS requires a public repository. While this repository is private, GitHub releases are available only to authorized users and HACS cannot install it.

[Add this repository to HACS](https://my.home-assistant.io/redirect/hacs_repository/?owner=ChristophWeigert&repository=bilderrahmen-preview&category=integration)

1. In HACS, open Custom repositories and add `https://github.com/ChristophWeigert/bilderrahmen-preview` as **Integration**.
2. Download **Bilderrahmen Vorschau** (v1.1.1 or later) and restart Home Assistant. Remove any old YAML prototype entry before restarting.
3. Go to Settings > Devices & services > Add integration > **Bilderrahmen Vorschau** and confirm the source image.
4. Run **Bilderrahmen aktualisieren** with **Neues Foto** off. Check Media > My Media > Bilderrahmen > Vorschau > YYYY-MM.

## Releases

A new version in the integration manifest on main triggers validation and publication of a matching GitHub release. The HACS asset `bilderrahmen_preview.zip` contains the component files directly at the archive root.

## Operation

The existing automation controls the schedule. Each `bilderrahmen_vorschau` event carries a boolean `photo` and an `elements` list of OpenDisplay text, icon, rectangle, line and circle instructions. The integration retrieves the photo from the selected HA image entity. It never sends images to hardware. Previews are simulations using panel type 66, Burkes dithering, 50% tone compression and refinement.

Local media must be enabled. PNGs contain private information and accumulate until removed. To diagnose a missing preview check the integration is loaded, then search Settings > System > Logs for bilderrahmen_preview. A completed script run only confirms that the event was sent.

## Test

Install the dependencies listed in the integration manifest with Python 3.14 and run `python -I -m unittest discover -s tests`. The tests use artificial content only.
