"""Package the signed iSnow app in its drag-to-install disk image."""

import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw

WIDTH, HEIGHT = 680, 400
ICON_LOCATIONS = {"iSnow.app": (198, 197), "Applications": (482, 197)}
ICON_SIZE = 106
LABEL_WIDTHS = {"iSnow.app": 76, "Applications": 120}
BACKGROUND = Path(__file__).resolve().parent.parent / "Resources/Installer.jpg"


def render_background(artwork, scale):
    backdrop = artwork.resize((WIDTH * scale, HEIGHT * scale), Image.Resampling.LANCZOS)
    draw = ImageDraw.Draw(backdrop, "RGBA")
    for name, (x, y) in ICON_LOCATIONS.items():
        # Finder centers the native filename below its icon, including the label gap.
        label_y = y + ICON_SIZE // 2 + 17
        half_width = LABEL_WIDTHS[name] // 2
        bounds = (x - half_width, label_y - 12, x + half_width, label_y + 12)
        shadow = (bounds[0], bounds[1] + 2, bounds[2], bounds[3] + 2)
        draw.rounded_rectangle(tuple(value * scale for value in shadow), radius=12 * scale,
                               fill=(0, 8, 25, 115))
        draw.rounded_rectangle(tuple(value * scale for value in bounds), radius=12 * scale,
                               fill=(207, 232, 250, 245), outline=(250, 255, 255, 185),
                               width=scale)
    return backdrop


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
            render_background(artwork, scale=1).save(background)
            render_background(artwork, scale=2).save(background.with_stem("Installer@2x"))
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
                "icon_size": ICON_SIZE,
            },
        )


if __name__ == "__main__":
    main()
