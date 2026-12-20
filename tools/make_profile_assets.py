#!/usr/bin/env python3
"""Generate the profile README art: animated hero banners, a terminal GIF, project cards.

    python tools/make_profile_assets.py

Everything is drawn locally with Pillow + numpy (no external service). Colours follow the
projects' own palettes: NestOfNET aurora, Cable Engine cyan, Stonefish teal, Sable violet,
DigCastle gold, W-Lan//Mask green, WYRM OS neon green on black.
"""
import math
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ASSETS = os.path.join(ROOT, "assets")
CARDS = os.path.join(ASSETS, "cards")
FONT_DIR = r"C:\Windows\Fonts"

SEGOE = "segoeui.ttf"
SEGOE_BOLD = "segoeuib.ttf"
SEGOE_LIGHT = "segoeuil.ttf"
CONSOLA = "consola.ttf"
CONSOLA_BOLD = "consolab.ttf"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


# --------------------------------------------------------------------------- background

def aurora(width, height, t, palette, seed=0.0):
    """Dark base with three slowly moving soft glows."""
    y, x = np.mgrid[0:height, 0:width].astype(np.float32)
    image = np.empty((height, width, 3), dtype=np.float32)
    image[..., 0] = 6
    image[..., 1] = 9
    image[..., 2] = 18

    def glow(cx, cy, radius, colour, power=2.0):
        d2 = (x - cx) ** 2 + (y - cy) ** 2
        mask = np.clip(1.0 - d2 / (radius * radius), 0.0, 1.0) ** power
        for channel in range(3):
            image[..., channel] += mask * colour[channel]

    a = math.sin(t * 0.05 + seed)
    b = math.cos(t * 0.04 + seed * 1.7)
    c = math.sin(t * 0.03 + seed * 0.6)
    glow(width * (0.12 + 0.04 * a), height * (0.20 + 0.10 * b), 620, palette[0])
    glow(width * (0.86 + 0.05 * b), height * (0.86 + 0.10 * c), 640, palette[1])
    glow(width * (0.52 + 0.06 * c), height * (0.10 + 0.06 * a), 480, palette[2])

    # faint grid
    grid = ((x.astype(np.int32) % 48 == 0) | (y.astype(np.int32) % 48 == 0)).astype(np.float32)
    image += grid[..., None] * 5.0

    # vignette
    vx = (x / width - 0.5) * 2
    vy = (y / height - 0.5) * 2
    vignette = np.clip(1.0 - 0.35 * (vx * vx + vy * vy), 0.0, 1.0)
    image *= vignette[..., None]

    return Image.fromarray(np.clip(image, 0, 255).astype(np.uint8), "RGB")


# --------------------------------------------------------------------------- hero GIF

HERO_TEXT = {
    "en": "tunnels  ·  engines  ·  language models  ·  vaults  ·  worlds",
    "tr": "tüneller  ·  motorlar  ·  dil modelleri  ·  kasalar  ·  dünyalar",
}


def make_hero(out_path, language):
    width, height = 1200, 340
    palette = [(10, 70, 140), (85, 30, 120), (0, 70, 80)]
    text = HERO_TEXT[language]

    title_font = font(SEGOE_BOLD, 104)
    handle_font = font(SEGOE, 24)
    tag_font = font(CONSOLA, 24)

    frames = []
    type_frames = len(text) // 2 + 1
    hold = 16
    background = aurora(width, height, 0.0, palette)

    for step in range(type_frames + hold):
        image = background.copy()
        draw = ImageDraw.Draw(image)

        draw.text((66, 74), "Edip", font=title_font, fill=(240, 246, 252))
        draw.text((70, 206), "@Edipcm-hash  ·  İzmir, Türkiye", font=handle_font,
                  fill=(139, 148, 158))

        typed = text[: min(step * 2, len(text))]
        draw.text((72, 268), typed, font=tag_font, fill=(88, 166, 255))
        # blinking cursor
        if (step // 3) % 2 == 0 or step < type_frames:
            cursor_x = 72 + int(draw.textlength(typed, font=tag_font)) + 4
            draw.rectangle([cursor_x, 268, cursor_x + 12, 296], fill=(88, 166, 255))
        frames.append(image)

    # one palette for every frame: identical pixels stay identical between frames, which is
    # what lets the GIF store only the changed rows
    master = frames[0].quantize(colors=64, method=Image.Quantize.MEDIANCUT)
    paletted = [frame.quantize(palette=master, dither=Image.Dither.NONE) for frame in frames]
    paletted[0].save(out_path, save_all=True, append_images=paletted[1:], duration=70, loop=0,
                     optimize=True, disposal=1)
    print(out_path, os.path.getsize(out_path) // 1024, "KB")


# --------------------------------------------------------------------------- terminal GIF

TERMINAL_SCRIPT = [
    ("$", "cargo tree", ["stonefish_ai v1.0.0"]),
    ("$", "cable.exe --selftest", ["76/76 passed"]),
    ("$", "cargo test", ["75 passed"]),
]


def make_terminal(out_path):
    width, height = 760, 360
    bar = 34
    bg = (13, 17, 23)
    frames = []

    lines_regular = font(CONSOLA, 21)
    lines_bold = font(CONSOLA_BOLD, 21)
    title_font = font(SEGOE, 15)

    history = []  # completed lines (text, colour)
    for prompt, command, outputs in TERMINAL_SCRIPT:
        for count in range(1, len(command) + 1):
            frames.append(render_terminal(width, height, bar, bg, title_font, lines_regular,
                                          lines_bold, history, prompt, command[:count], True))
        for _ in range(6):
            frames.append(render_terminal(width, height, bar, bg, title_font, lines_regular,
                                          lines_bold, history, prompt, command, True))
        history.append((prompt + " " + command, (201, 209, 217)))
        for output in outputs:
            history.append((output, (63, 185, 80)))
            for _ in range(8):
                frames.append(render_terminal(width, height, bar, bg, title_font, lines_regular,
                                              lines_bold, history, None, "", False))
    for _ in range(10):
        frames.append(render_terminal(width, height, bar, bg, title_font, lines_regular,
                                      lines_bold, history, None, "", False))

    palette_frames = [frame.convert("P", palette=Image.ADAPTIVE, colors=64) for frame in frames]
    palette_frames[0].save(out_path, save_all=True, append_images=palette_frames[1:],
                           duration=90, loop=0, optimize=True, disposal=2)
    print(out_path, os.path.getsize(out_path) // 1024, "KB", len(frames), "frames")


def render_terminal(width, height, bar, bg, title_font, regular, bold, history, prompt, typed, cursor):
    image = Image.new("RGB", (width, height), bg)
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle([0, 0, width - 1, height - 1], radius=12, outline=(48, 54, 61), width=2)
    draw.rectangle([1, 1, width - 2, bar], fill=(22, 27, 34))
    for index, colour in enumerate(((248, 81, 73), (210, 153, 34), (63, 185, 80))):
        cx = 20 + index * 20
        draw.ellipse([cx, bar // 2 - 5, cx + 10, bar // 2 + 5], fill=colour)
    draw.text((width // 2, bar // 2), "edip@izmir  —  cargo & cable", font=title_font,
              fill=(139, 148, 158), anchor="mm")

    y = bar + 22
    step = 30
    for text, colour in history:
        draw.text((24, y), text, font=regular, fill=colour)
        y += step
    if prompt is not None:
        draw.text((24, y), prompt + " " + typed, font=bold, fill=(201, 209, 217))
        if cursor:
            cx = 24 + int(draw.textlength(prompt + " " + typed, font=bold)) + 4
            draw.rectangle([cx, y + 2, cx + 10, y + 22], fill=(88, 166, 255))
    return image


# --------------------------------------------------------------------------- project cards

CARDS_DATA = [
    # slug, title, tagline, accent, second accent
    ("nestofnet", "NestOfNET", "C#  ·  Windows service  ·  split tunnel", (50, 190, 160), (30, 120, 200)),
    ("cable-engine", "Cable Engine", "C#  ·  WireGuard  ·  TUN  ·  TCP  ·  IPv6", (56, 182, 248), (40, 80, 190)),
    ("stonefish", "Stonefish", "Rust  ·  CUDA  ·  222M parameters, zero deps", (45, 212, 191), (10, 110, 120)),
    ("sable", "Sable", "Rust  ·  hybrid post-quantum  ·  ML-KEM-768", (150, 110, 255), (80, 40, 160)),
    ("digcastle", "DigCastle", "Rust  ·  post-quantum vault  ·  Windows/macOS/Linux", (238, 188, 101), (160, 96, 20)),
    ("wlan-mask", "W-Lan//Mask", "Kotlin  ·  Android  ·  no root, no telemetry", (61, 220, 151), (10, 130, 90)),
    ("wyrm-os", "WYRM OS", "JavaScript  ·  offline  ·  Android + Windows", (124, 255, 178), (20, 110, 70)),
]


def make_card(slug, title, tagline, accent, accent2):
    width, height = 880, 240
    image = Image.new("RGB", (width, height), (13, 17, 23))
    draw = ImageDraw.Draw(image)

    # glow background
    y, x = np.mgrid[0:height, 0:width].astype(np.float32)
    base = np.zeros((height, width, 3), dtype=np.float32)
    base[..., 0], base[..., 1], base[..., 2] = 13, 17, 23
    for cx, cy, radius, colour in ((width * 0.9, 0, 520, accent), (width * 0.05, height, 420, accent2)):
        mask = np.clip(1.0 - ((x - cx) ** 2 + (y - cy) ** 2) / (radius * radius), 0, 1) ** 2
        for channel in range(3):
            base[..., channel] += mask * colour[channel] * 0.45
    image = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), "RGB")
    draw = ImageDraw.Draw(image)

    # decorative rings
    for radius in (70, 120, 170):
        draw.ellipse([width - 110 - radius, -60 - radius // 2, width - 110 + radius, -60 + radius * 2],
                     outline=(255, 255, 255), width=1)

    draw.rounded_rectangle([0, 0, width - 1, height - 1], radius=16, outline=(48, 54, 61), width=2)
    draw.rectangle([0, 0, 8, height - 1], fill=accent)

    title_font = font(SEGOE_BOLD, 54)
    tag_font = font(SEGOE, 21)
    url_font = font(CONSOLA, 16)

    draw.text((44, 46), title, font=title_font, fill=(240, 246, 252))
    draw.text((46, 138), tagline, font=tag_font, fill=(170, 180, 192))
    draw.text((46, 196), "github.com/Edipcm-hash/" + slug, font=url_font, fill=(110, 118, 129))

    image.save(os.path.join(CARDS, slug + ".png"), "PNG", optimize=True)
    print("card", slug, os.path.getsize(os.path.join(CARDS, slug + ".png")) // 1024, "KB")


def main():
    os.makedirs(CARDS, exist_ok=True)
    make_hero(os.path.join(ASSETS, "hero-en.gif"), "en")
    make_hero(os.path.join(ASSETS, "hero-tr.gif"), "tr")
    make_terminal(os.path.join(ASSETS, "terminal.gif"))
    for slug, title, tagline, accent, accent2 in CARDS_DATA:
        make_card(slug, title, tagline, accent, accent2)


if __name__ == "__main__":
    main()
