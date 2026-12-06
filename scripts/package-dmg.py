"""Package the signed iSnow app in its drag-to-install disk image."""

import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image

WIDTH, HEIGHT = 680, 400
ICON_LOCATIONS = {"iSnow.app": (198, 197), "Applications": (482, 197)}
BACKGROUND = Path(__file__).resolve().parent.parent / "Resources/Installer.jpg"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("app", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    app = args.app.resolve()
    output = args.output.resolve()
    icon = app / "Contents/Resources/AppIcon.icns"
    if app.name != "iSnow.app" or not icon.is_file():
        parser.error("expected a built iSnow.app with AppIcon.icns")

    import dmgbuild

    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory() as temp:
        background = Path(temp) / "Installer.png"
        with Image.open(BACKGROUND) as artwork:
            artwork.resize((WIDTH, HEIGHT), Image.Resampling.LANCZOS).save(background)
            artwork.save(background.with_stem("Installer@2x"))
        dmgbuild.build_dmg(
            filename=str(output),
            volume_name="iSnow",
            settings={
                "format": "UDZO",
                "files": [str(app)],
                "symlinks": {"Applications": "/Applications"},
                "icon": str(icon),
                "background": str(background),
                "window_rect": ((180, 150), (WIDTH, HEIGHT)),
                "icon_locations": ICON_LOCATIONS,
                "icon_size": 106,
            },
        )


if __name__ == "__main__":
    main()
