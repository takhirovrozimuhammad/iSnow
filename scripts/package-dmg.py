"""Package the signed iSnow app in its drag-to-install disk image."""

import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw, ImageFont

WIDTH, HEIGHT = 680, 390
ICON_SIZE = 112
ICON_LOCATIONS = {"iSnow.app": (202, 225), "Applications": (478, 225)}
FONT_DIR = Path("/System/Library/Fonts/Supplemental")


def draw_background(destination, scale):
    background = Image.new("RGB", (WIDTH, HEIGHT))
    background.putdata([
        (int(5 + 15 * light), int(10 + 27 * light), int(22 + 47 * light))
        for y in range(HEIGHT)
        for x in range(WIDTH)
        for light in [(0.30 * x / WIDTH + 0.70 * y / HEIGHT) ** 1.7]
    ])
    background = background.resize((WIDTH * scale, HEIGHT * scale), Image.Resampling.BICUBIC)
    draw = ImageDraw.Draw(background)

    def font(size, bold=False):
        name = "Arial Bold.ttf" if bold else "Arial.ttf"
        path = FONT_DIR / name
        if path.is_file():
            return ImageFont.truetype(str(path), size * scale)
        return ImageFont.load_default(size=size * scale)

    def line(points, color, width):
        draw.line([(x * scale, y * scale) for x, y in points], fill=color, width=width * scale)

    def center_text(y, text, size, color, bold=False):
        draw.text((WIDTH * scale / 2, y * scale), text, font=font(size, bold),
                  fill=color, anchor="mm")

    # Keep the falling snow along the edges so it never obscures the drop targets.
    for x, y, radius in [
        (36, 71, 1), (65, 124, 2), (112, 58, 1), (85, 281, 1), (35, 325, 2),
        (139, 338, 1), (231, 357, 1), (562, 56, 1), (617, 94, 2),
        (640, 151, 1), (626, 292, 1), (583, 326, 2), (514, 355, 1),
    ]:
        draw.ellipse(((x - radius) * scale, (y - radius) * scale,
                      (x + radius) * scale, (y + radius) * scale), fill="#334b65")

    center_text(71, "iSnow", 46, "#f1f7ff", bold=True)
    arrow_color = "#a3c8e8"
    arrow_y = ICON_LOCATIONS["iSnow.app"][1]
    line([(310, arrow_y), (370, arrow_y)], arrow_color, 2)
    line([(358, arrow_y - 12), (370, arrow_y), (358, arrow_y + 12)], arrow_color, 2)
    center_text(323, "Drag iSnow to Applications", 16, "#d1e1f2")
    background.save(destination)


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
        draw_background(background, scale=1)
        draw_background(background.with_stem("Installer@2x"), scale=2)
        dmgbuild.build_dmg(
            filename=str(output),
            volume_name="iSnow",
            settings={
                "format": "UDZO",
                "files": [str(app)],
                "symlinks": {"Applications": "/Applications"},
                "hide_extensions": [app.name],
                "icon": str(icon),
                "background": str(background),
                "window_rect": ((180, 150), (WIDTH, HEIGHT)),
                "icon_locations": ICON_LOCATIONS,
                "icon_size": ICON_SIZE,
            },
        )


if __name__ == "__main__":
    main()
