# Bilderrahmen Vorschau

Checks (what CI's Validate workflow runs in its `render` job; it also runs hassfest): install the requirements listed
in `custom_components/bilderrahmen_preview/manifest.json`, then run
`python -I -m compileall -q custom_components && python -I -m unittest discover -s tests`.

A new `version` in that manifest publishes a GitHub release as soon as it reaches main, so bump it only when you mean
to release.
