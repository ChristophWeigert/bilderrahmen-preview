# Review instructions

Failure in this repo means Home Assistant can't load the integration, or a broken version ships: a new manifest
version publishes a release (and the HACS update) as soon as it reaches main. That's always Important.

- A claim about behavior needs a file and a line as evidence.
- If a bug is part of a pattern, say so, so every case gets fixed.
- When `manifest.json` changes, check the requirement pins against what Home Assistant ships, and that `build.py`
  still packs the component files at the archive root.
- Skip lockfiles, generated code, and anything CI already checks.
- Style and naming are a Nit. Report five of those at most.
