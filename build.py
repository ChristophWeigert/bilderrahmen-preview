"""Build the HACS release from the committed integration files only."""
import json
from pathlib import Path
import subprocess
from zipfile import ZIP_DEFLATED, ZipFile

root = Path("custom_components/bilderrahmen_preview")
hacs = json.loads(Path("hacs.json").read_text())
version = json.loads((root / "manifest.json").read_text())["version"]
files = subprocess.check_output(["git", "ls-files", "--", str(root)], text=True)
with ZipFile(hacs["filename"], "w", ZIP_DEFLATED) as archive:
    for source in map(Path, files.splitlines()):
        archive.write(source, source.relative_to(root))
with ZipFile(hacs["filename"]) as archive:
    assert archive.testzip() is None
    assert {"manifest.json", "__init__.py", "config_flow.py", "render.py",
            "translations/de.json", "translations/en.json"} <= set(archive.namelist())
    for name in archive.namelist():
        if name.endswith(".json"):
            json.loads(archive.read(name))
    assert json.loads(archive.read("manifest.json"))["version"] == version
print("v" + version)
