"""Package the signed iSnow app in its drag-to-install disk image."""

import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw, ImageOps

WIDTH, HEIGHT = 680, 400
ICON_LOCATIONS = {"iSnow.app": (198, 197), "Applications": (482, 197)}
ICON_SIZE = 106
LABEL_WIDTHS = {"iSnow.app": 76, "Applications": 120}
BACKGROUND = Path(__file__).resolve().parent.parent / "Resources/Installer.jpg"


def frosted_label(width):
    # Render each plate once at Retina scale, then downsample for the 1x background.
    size = (width * 2, 42)
    gradient = Image.linear_gradient("L").resize(size)
    ice = ImageOps.colorize(gradient, "#effdff", "#94ccec")
    surface = ImageDraw.Draw(ice, "RGBA")

    # Keep frost fractures near the edges, away from the native black text.
    right = size[0] - 1
    for points in [
        [(0, 24), (15, 17), (29, 16), (40, 7)],
        [(15, 17), (22, 6), (28, 2)],
        [(7, 34), (21, 26), (30, 28)],
        [(right, 16), (right - 15, 20), (right - 32, 33), (right - 50, 40)],
        [(right - 15, 20), (right - 25, 11), (right - 39, 8)],
        [(right - 10, 40), (right - 23, 35), (right - 32, 33)],
    ]:
        surface.line(points, fill=(255, 255, 255, 155), width=2)
    mask = Image.new("L", size)
    bounds = (0, 0, size[0] - 1, size[1] - 1)
    ImageDraw.Draw(mask).rounded_rectangle(bounds, radius=20, fill=255)
    surface.rounded_rectangle(bounds, radius=20, outline=(240, 252, 255, 220), width=2)
    ice.putalpha(mask)
    return ice


def render_background(artwork, scale):
    backdrop = artwork.resize((WIDTH * scale, HEIGHT * scale), Image.Resampling.LANCZOS)
    for name, (x, y) in ICON_LOCATIONS.items():
        # Finder centers the native filename below its icon, including the label gap.
        label_y = y + ICON_SIZE // 2 + 17
        width = LABEL_WIDTHS[name]
        plate = frosted_label(width)
        if scale == 1:
            plate = plate.resize((width, 21), Image.Resampling.LANCZOS)
        backdrop.paste(plate, ((x - width // 2) * scale, (label_y - 10) * scale), plate)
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
