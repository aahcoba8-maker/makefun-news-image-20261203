"""Render the one-image summary of Thursday 3 December 2026 world news.

Layout (1024 x 1024, deterministic, no network, no clock, no randomness):
  masthead -> 3 named leads -> world map with 40 numbered pins
  -> 13 drawn scenes -> timeline strip -> why-it-matters band
  -> IN BRIEF (all 40 stories) -> sources footer.
Every pin comes from the lat/lon table in stories.py, and a deterministic
collision pass keeps pins readable; pin count == story count.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

from stories import (
    LEADS,
    REGIONS,
    SCENES,
    SOURCES_LINE,
    STORIES,
    TIMELINE,
    WHY_IT_MATTERS,
)

W = H = 1024

PAPER = (246, 241, 230)
INK = (28, 28, 28)
MUTED = (96, 96, 92)
NAVY = (20, 38, 77)
NAVY2 = (30, 58, 110)
GOLD = (201, 162, 39)
GOLD_SOFT = (232, 205, 120)
RED = (192, 57, 43)
RED_DARK = (150, 40, 30)
OCEAN = (217, 232, 238)
LAND = (183, 198, 162)
LAND_EDGE = (143, 160, 122)
GRID = (190, 205, 212)
CARD = (255, 255, 255)
CARD_EDGE = (214, 206, 188)
SCENE_BG = (233, 228, 214)

_HERE = os.path.dirname(os.path.abspath(__file__))


def _load_font(name, size):
    """Repo-bundled fonts first (deterministic anywhere), then system fonts."""
    candidates = [
        os.path.join(_HERE, "fonts", name),
        os.path.join("/usr/share/fonts/truetype/dejavu", name),
        os.path.join("/usr/share/fonts/truetype/liberation", name),
    ]
    for path in candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                continue
    return None


def F(size, bold=False, oblique=False):
    if bold:
        return _load_font("DejaVuSans-Bold.ttf", size) or _load_font(
            "DejaVuSans.ttf", size) or ImageFont.load_default()
    if oblique:
        return _load_font("LiberationSans-Italic.ttf", size) or _load_font(
            "DejaVuSans.ttf", size) or ImageFont.load_default()
    return _load_font("DejaVuSans.ttf", size) or ImageFont.load_default()


def wrap(d, text, font, width):
    """Greedy word wrap by pixel width; returns a list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, lines, font, fill, leading=None, align="left", width=None):
    """Draw lines of text; returns the y just below the block."""
    if leading is None:
        leading = font.size + 3
    for line in lines:
        if align == "center" and width is not None:
            lx = x + (width - d.textlength(line, font=font)) // 2
        elif align == "right" and width is not None:
            lx = x + width - d.textlength(line, font=font)
        else:
            lx = x
        d.text((lx, y), line, font=font, fill=fill)
        y += leading
    return y


# ---------------------------------------------------------------- continents
# Rough but recognisable outlines, as (lon, lat) pairs. Drawn equirectangular
# inside the map panel with an independent vertical squash (wide-map look).
NORTH_AMERICA = [
    (-168, 66), (-165, 60), (-158, 58), (-152, 60), (-140, 60), (-135, 58),
    (-130, 54), (-125, 49), (-124, 42), (-120, 34), (-117, 32), (-110, 29),
    (-105, 22), (-97, 16), (-94, 17), (-90, 14), (-86, 12), (-83, 9),
    (-80, 8), (-79, 9), (-77, 8), (-80, 10), (-82, 13), (-84, 16),
    (-87, 15), (-88, 18), (-90, 21), (-91, 19), (-94, 19), (-97, 22),
    (-97, 26), (-93, 30), (-89, 30), (-84, 30), (-81, 26), (-80, 32),
    (-76, 35), (-74, 40), (-70, 42), (-68, 44), (-65, 44), (-60, 46),
    (-55, 47), (-53, 49), (-60, 52), (-64, 58), (-68, 58), (-72, 62),
    (-78, 62), (-85, 66), (-92, 66), (-95, 69), (-110, 68), (-125, 70),
    (-140, 70), (-155, 71), (-165, 68),
]
GREENLAND = [
    (-58, 64), (-52, 60), (-43, 60), (-40, 64), (-32, 68), (-22, 70),
    (-25, 74), (-30, 76), (-45, 76), (-55, 74), (-58, 70),
]
SOUTH_AMERICA = [
    (-80, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
    (-70, -23), (-70, -30), (-73, -37), (-73, -44), (-70, -50), (-68, -54),
    (-65, -55), (-66, -50), (-62, -45), (-58, -38), (-52, -32), (-48, -27),
    (-41, -22), (-39, -17), (-35, -9), (-35, -6), (-40, -3), (-44, -2),
    (-50, 0), (-53, 4), (-58, 6), (-62, 9), (-68, 11), (-72, 12),
    (-75, 10), (-78, 8),
]
AFRICA = [
    (-17, 15), (-16, 20), (-15, 27), (-10, 31), (-5, 35), (0, 36),
    (10, 37), (11, 34), (20, 32), (30, 31), (32, 31), (35, 28),
    (37, 22), (39, 18), (40, 15), (43, 12), (48, 11), (51, 12),
    (48, 10), (44, 5), (42, 0), (40, -4), (40, -10), (38, -18),
    (35, -22), (32, -28), (28, -33), (20, -35), (17, -32), (15, -27),
    (13, -18), (12, -10), (9, -1), (9, 4), (4, 6), (-2, 5), (-8, 5),
    (-13, 8), (-17, 12),
]
MADAGASCAR = [
    (44, -16), (47, -15), (50, -16), (49, -20), (47, -24),
    (44, -25), (43, -21), (44, -17),
]
EURASIA = [
    (-10, 36), (-9, 38), (-9, 43), (-2, 44), (-1, 46), (-4, 48),
    (-2, 50), (0, 51), (3, 53), (8, 55), (8, 57), (10, 59),
    (5, 60), (5, 62), (12, 64), (18, 69), (25, 71), (30, 70),
    (35, 68), (40, 68), (45, 68), (55, 69), (65, 69), (70, 72),
    (75, 73), (80, 73), (90, 75), (100, 76), (110, 74), (120, 73),
    (130, 72), (140, 72), (150, 70), (160, 70), (170, 67), (178, 65),
    (178, 62), (170, 60), (162, 58), (158, 52), (155, 55), (150, 59),
    (142, 55), (140, 50), (138, 45), (135, 43), (132, 43), (128, 38),
    (127, 35), (122, 38), (120, 32), (122, 28), (120, 24), (118, 22),
    (110, 20), (108, 18), (105, 10), (103, 8), (100, 7), (98, 10),
    (97, 15), (94, 17), (92, 21), (89, 22), (86, 20), (82, 17),
    (80, 13), (77, 8), (75, 12), (72, 20), (68, 22), (66, 25),
    (62, 25), (58, 26), (56, 27), (52, 28), (50, 29), (48, 30),
    (44, 29), (40, 30), (38, 31), (36, 36), (33, 36), (30, 36),
    (27, 37), (23, 36), (22, 38), (19, 40), (16, 40), (14, 38),
    (12, 42), (10, 44), (8, 44), (3, 43), (0, 40), (-2, 37),
    (-6, 36), (-9, 37),
]
BRITAIN = [
    (-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51),
]
JAPAN = [
    (130, 31), (132, 33), (134, 34), (137, 35), (139, 36), (140, 38),
    (141, 40), (142, 42), (144, 44), (142, 44), (140, 42), (138, 38),
    (136, 36), (133, 35), (131, 33),
]
AUSTRALIA = [
    (113, -22), (114, -30), (115, -33), (118, -35), (124, -33), (129, -32),
    (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
    (153, -32), (153, -27), (150, -22), (146, -19), (142, -15), (142, -11),
    (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17),
    (118, -20),
]
NEW_ZEALAND = [
    (167, -45), (170, -43), (173, -41), (175, -38), (177, -38),
    (175, -40), (172, -42), (168, -46),
]
INDONESIA = [
    (95, 5), (98, 4), (101, 0), (104, -2), (106, -6), (110, -7),
    (114, -8), (118, -9), (120, -10), (122, -9), (125, -9), (128, -8),
    (130, -5), (132, -2), (134, -2), (136, -2), (138, -3), (140, -4),
    (141, -5), (138, -7), (135, -4), (132, -1), (130, 0), (128, 1),
    (126, 1), (124, 0), (122, 1), (120, 1), (118, 0), (116, 2),
    (114, 1), (112, 2), (110, 0), (108, -2), (106, -3), (104, 1),
    (102, 3), (100, 2), (97, 5),
]
PHILIPPINES = [
    (120, 18), (122, 18), (122, 16), (124, 14), (126, 12),
    (125, 9), (123, 8), (121, 10), (120, 14),
]
ICELAND = [
    (-22, 64), (-18, 63), (-15, 64), (-14, 66), (-18, 66), (-22, 65),
]
CONTINENTS = [
    NORTH_AMERICA, GREENLAND, SOUTH_AMERICA, AFRICA, MADAGASCAR,
    EURASIA, BRITAIN, JAPAN, AUSTRALIA, NEW_ZEALAND, INDONESIA,
    PHILIPPINES, ICELAND,
]

# Map panel geometry (equirectangular crop, lat 84..-60, lon -180..180).
MAP_X0, MAP_Y0, MAP_X1, MAP_Y1 = 14, 232, 1010, 496
MAP_LAT_TOP, MAP_LAT_BOT = 84.0, -60.0


def project(lon, lat):
    x = MAP_X0 + (lon + 180.0) / 360.0 * (MAP_X1 - MAP_X0)
    y = MAP_Y0 + (MAP_LAT_TOP - lat) / (MAP_LAT_TOP - MAP_LAT_BOT) * (MAP_Y1 - MAP_Y0)
    return x, y


# ---------------------------------------------------------------- map + pins
def _collision_pass(points, min_dist=28.0):
    """Deterministic pin placement.

    points: list of (x, y) true positions, in story order. Returns a list of
    (dx, dy, moved) display positions. A pin that would sit within min_dist
    of an already placed pin is shifted along fixed spiral offsets (no RNG)
    until it clears, staying inside the map panel; a leader line then joins
    the true spot to the pin.
    """
    placed = []
    out = []
    # Fixed spiral: 8 compass directions, radii growing outward.
    offsets = []
    for radius in (28, 40, 52, 66, 80, 96):
        for k in range(8):
            ang = k * math.pi / 4.0
            offsets.append((radius * math.cos(ang), radius * math.sin(ang)))
    for (x, y) in points:
        chosen = (x, y)
        ok = all((x - px) ** 2 + (y - py) ** 2 >= min_dist * min_dist
                 for (px, py, _) in placed)
        if not ok:
            for (ox, oy) in offsets:
                cx, cy = x + ox, y + oy
                if not (MAP_X0 + 12 <= cx <= MAP_X1 - 12):
                    continue
                if not (MAP_Y0 + 12 <= cy <= MAP_Y1 - 12):
                    continue
                if all((cx - px) ** 2 + (cy - py) ** 2 >= min_dist * min_dist
                       for (px, py, _) in placed):
                    chosen = (cx, cy)
                    break
        placed.append((chosen[0], chosen[1], chosen != (x, y)))
        out.append((chosen[0], chosen[1], chosen != (x, y), (x, y)))
    return out


def draw_map(d):
    """Ocean, graticule, continents, region labels, pins, legend."""
    d.rectangle([MAP_X0, MAP_Y0, MAP_X1, MAP_Y1], fill=OCEAN, outline=CARD_EDGE)
    # Graticule every 30 degrees.
    for lon in range(-150, 181, 30):
        x = MAP_X0 + (lon + 180.0) / 360.0 * (MAP_X1 - MAP_X0)
        d.line([(x, MAP_Y0), (x, MAP_Y1)], fill=GRID, width=1)
    for lat in range(-60, 85, 30):
        y = MAP_Y0 + (MAP_LAT_TOP - lat) / (MAP_LAT_TOP - MAP_LAT_BOT) * (MAP_Y1 - MAP_Y0)
        d.line([(MAP_X0, y), (MAP_X1, y)], fill=GRID, width=1)
    for poly in CONTINENTS:
        pts = [project(lon, lat) for (lon, lat) in poly]
        d.polygon(pts, fill=LAND, outline=LAND_EDGE)
    # Region labels, small and grey, placed over ocean or empty land.
    lab = F(9, bold=True)
    for label, lon, lat in [
        ("NORTH AMERICA", -115, 60), ("SOUTH AMERICA", -60, -20),
        ("EUROPE", -30, 62), ("AFRICA", 8, -18), ("ASIA", 95, 48),
        ("OCEANIA", 135, -35), ("ATLANTIC", -30, 10), ("PACIFIC", -150, -25),
    ]:
        x, y = project(lon, lat)
        d.text((x, y), label, font=lab, fill=(110, 120, 118))
    # Pins: true positions first, then the deterministic collision pass.
    true_pts = [project(lon, lat) for (_, _, lat, lon, _, _, _) in STORIES]
    placed = _collision_pass(true_pts)
    lead_numbers = {1, 2, 3}
    for (n, _, _, _, _, _, _), (dx, dy, moved, (tx, ty)) in zip(STORIES, placed):
        if moved:
            d.line([(tx, ty), (dx, dy)], fill=RED_DARK, width=1)
            d.ellipse([tx - 2, ty - 2, tx + 2, ty + 2], fill=RED_DARK)
        r = 10 if n in lead_numbers else 9
        d.ellipse([dx - r, dy - r, dx + r, dy + r], fill=RED,
                  outline=GOLD if n in lead_numbers else (255, 255, 255), width=2)
        num = str(n)
        nf = F(8 if len(num) > 1 else 9, bold=True)
        tw = d.textlength(num, font=nf)
        th = nf.size
        d.text((dx - tw / 2, dy - th / 2 - 1), num, font=nf, fill=(255, 255, 255))
    # Legend, bottom-left inside the ocean (south Atlantic is empty).
    lx, ly = MAP_X0 + 10, MAP_Y1 - 26
    d.ellipse([lx, ly, lx + 14, ly + 14], fill=RED, outline=(255, 255, 255), width=2)
    d.text((lx + 7 - d.textlength("1", font=F(8, bold=True)) / 2, ly + 2),
           "1", font=F(8, bold=True), fill=(255, 255, 255))
    d.text((lx + 19, ly + 2), "One pin = one story  \u00b7  40 pins  \u00b7  Gold ring = lead story",
           font=F(9), fill=(60, 70, 78))


# ---------------------------------------------------------------- drawn scenes
# Each painter draws one small flat illustration inside (x0, y0, w, h).
def _scene_kyiv(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(38, 44, 68))
    d.polygon([(x0 + 8, y0 + h), (x0 + 8, y0 + 30), (x0 + 20, y0 + 30),
               (x0 + 20, y0 + 22), (x0 + 30, y0 + 22), (x0 + 30, y0 + 30),
               (x0 + 42, y0 + 30), (x0 + 42, y0 + h)], fill=(24, 26, 40))
    d.polygon([(x0 + 46, y0 + h), (x0 + 46, y0 + 40), (x0 + 62, y0 + 40),
               (x0 + 62, y0 + h)], fill=(24, 26, 40))
    d.polygon([(x0 + 30, y0 + 22), (x0 + 38, y0 + 6), (x0 + 46, y0 + 22)],
              fill=(255, 170, 40))
    d.polygon([(x0 + 34, y0 + 22), (x0 + 38, y0 + 12), (x0 + 42, y0 + 22)],
              fill=(255, 220, 90))
    d.ellipse([x0 + 50, y0 + 8, x0 + 58, y0 + 16], fill=(120, 120, 130))
    d.ellipse([x0 + 56, y0 + 4, x0 + 62, y0 + 10], fill=(140, 140, 150))


def _scene_buffett(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(232, 222, 200))
    d.polygon([(x0 + 18, y0 + h), (x0 + 24, y0 + 44), (x0 + 47, y0 + 44),
               (x0 + 53, y0 + h)], fill=(20, 38, 77))
    d.polygon([(x0 + 31, y0 + 44), (x0 + 35, y0 + 54), (x0 + 40, y0 + 44)],
              fill=(255, 255, 255))
    d.polygon([(x0 + 35, y0 + 48), (x0 + 38, y0 + 48), (x0 + 36, y0 + h),
               (x0 + 33, y0 + h)], fill=(192, 57, 43))
    d.ellipse([x0 + 22, y0 + 12, x0 + 49, y0 + 40], fill=(232, 195, 154))
    d.pieslice([x0 + 22, y0 + 10, x0 + 49, y0 + 30], 180, 360, fill=(225, 225, 225))
    d.ellipse([x0 + 25, y0 + 24, x0 + 33, y0 + 32], outline=(40, 40, 40), width=2)
    d.ellipse([x0 + 38, y0 + 24, x0 + 46, y0 + 32], outline=(40, 40, 40), width=2)
    d.line([(x0 + 33, y0 + 28), (x0 + 38, y0 + 28)], fill=(40, 40, 40), width=2)
    d.arc([x0 + 30, y0 + 32, x0 + 41, y0 + 38], 0, 180, fill=(120, 60, 40), width=2)


def _scene_train(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(214, 226, 232))
    d.rectangle([x0, y0 + 44, x0 + w, y0 + h], fill=(120, 150, 110))
    d.line([(x0, y0 + 58), (x0 + w, y0 + 58)], fill=(90, 90, 90), width=2)
    d.line([(x0, y0 + 62), (x0 + w, y0 + 62)], fill=(90, 90, 90), width=2)
    d.rectangle([x0 + 8, y0 + 18, x0 + 50, y0 + 44], fill=(178, 34, 34))
    d.rectangle([x0 + 50, y0 + 24, x0 + 64, y0 + 44], fill=(150, 28, 28))
    d.rectangle([x0 + 14, y0 + 23, x0 + 24, y0 + 31], fill=(200, 230, 240))
    d.rectangle([x0 + 28, y0 + 23, x0 + 38, y0 + 31], fill=(200, 230, 240))
    d.rectangle([x0 + 53, y0 + 28, x0 + 61, y0 + 35], fill=(200, 230, 240))
    d.ellipse([x0 + 14, y0 + 44, x0 + 22, y0 + 52], fill=(30, 30, 30))
    d.ellipse([x0 + 28, y0 + 44, x0 + 36, y0 + 52], fill=(30, 30, 30))
    d.ellipse([x0 + 52, y0 + 44, x0 + 60, y0 + 52], fill=(30, 30, 30))
    d.polygon([(x0 + 58, y0 + 6), (x0 + 58, y0 + 18), (x0 + 68, y0 + 12)],
              fill=(201, 162, 39))


def _scene_gavel(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(238, 232, 218))
    d.rectangle([x0 + 12, y0 + 48, x0 + 58, y0 + 56], fill=(120, 82, 50))
    d.rectangle([x0 + 26, y0 + 52, x0 + 44, y0 + 58], fill=(90, 60, 36))
    d.line([(x0 + 18, y0 + 42), (x0 + 46, y0 + 18)], fill=(90, 60, 36), width=5)
    d.rectangle([x0 + 14, y0 + 30, x0 + 30, y0 + 46], fill=(150, 104, 62))
    d.rectangle([x0 + 40, y0 + 8, x0 + 56, y0 + 24], fill=(150, 104, 62))
    d.text((x0 + 46, y0 + 34), "9", font=F(16, bold=True), fill=(192, 57, 43))


def _scene_flood(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(206, 224, 232))
    d.polygon([(x0, y0 + h), (x0 + 20, y0 + 10), (x0 + 44, y0 + h)],
              fill=(120, 130, 150))
    d.polygon([(x0 + 14, y0 + 20), (x0 + 20, y0 + 10), (x0 + 26, y0 + 20)],
              fill=(255, 255, 255))
    d.polygon([(x0 + 30, y0 + h), (x0 + 52, y0 + 22), (x0 + w, y0 + h)],
              fill=(100, 112, 134))
    d.polygon([(x0, y0 + 46), (x0 + 18, y0 + 38), (x0 + 36, y0 + 46),
               (x0 + 54, y0 + 38), (x0 + w, y0 + 46), (x0 + w, y0 + h),
               (x0, y0 + h)], fill=(52, 110, 165))
    d.polygon([(x0, y0 + 54), (x0 + 22, y0 + 48), (x0 + 44, y0 + 54),
               (x0 + w, y0 + 50), (x0 + w, y0 + h), (x0, y0 + h)],
              fill=(38, 92, 145))
    d.rectangle([x0 + 8, y0 + 40, x0 + 18, y0 + 48], fill=(150, 100, 60))
    d.polygon([(x0 + 7, y0 + 40), (x0 + 13, y0 + 34), (x0 + 19, y0 + 40)],
              fill=(120, 60, 40))


def _scene_boat(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(190, 214, 226))
    d.polygon([(x0 + 6, y0 + 34), (x0 + 20, y0 + 22), (x0 + 52, y0 + 22),
               (x0 + 64, y0 + 34), (x0 + 56, y0 + 38), (x0 + 14, y0 + 38)],
              fill=(120, 72, 40))
    d.rectangle([x0 + 30, y0 + 16, x0 + 34, y0 + 24], fill=(90, 54, 30))
    d.ellipse([x0 + 48, y0 + 40, x0 + 64, y0 + 56], outline=(230, 110, 30),
              width=4)
    d.arc([x0, y0 + 44, x0 + 24, y0 + 58], 0, 180, fill=(38, 92, 145), width=3)
    d.arc([x0 + 22, y0 + 50, x0 + 46, y0 + 62], 0, 180, fill=(38, 92, 145), width=3)
    d.arc([x0 + 44, y0 + 44, x0 + 68, y0 + 58], 0, 180, fill=(38, 92, 145), width=3)


def _scene_thermo(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(244, 230, 200))
    d.ellipse([x0 + 38, y0 + 6, x0 + 66, y0 + 34], fill=(230, 120, 40))
    for k in range(8):
        ang = k * math.pi / 4.0
        x1 = 52 + 20 * math.cos(ang)
        yy1 = 20 + 20 * math.sin(ang)
        x2 = 52 + 26 * math.cos(ang)
        yy2 = 20 + 26 * math.sin(ang)
        d.line([(x0 + x1, y0 + yy1), (x0 + x2, y0 + yy2)], fill=(230, 120, 40),
               width=2)
    d.rectangle([x0 + 14, y0 + 12, x0 + 22, y0 + 52], fill=(255, 255, 255),
                outline=(120, 120, 120))
    d.rectangle([x0 + 16, y0 + 26, x0 + 20, y0 + 52], fill=(192, 57, 43))
    d.ellipse([x0 + 10, y0 + 48, x0 + 26, y0 + 64], fill=(192, 57, 43))
    d.text((x0 + 34, y0 + 46), "2\u00b0C", font=F(13, bold=True), fill=(150, 40, 30))


def _scene_tents(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(196, 208, 200))
    d.polygon([(x0 + 6, y0 + 44), (x0 + 16, y0 + 22), (x0 + 26, y0 + 44)],
              fill=(220, 220, 210))
    d.polygon([(x0 + 24, y0 + 44), (x0 + 36, y0 + 18), (x0 + 48, y0 + 44)],
              fill=(200, 205, 190))
    d.polygon([(x0 + 46, y0 + 44), (x0 + 56, y0 + 26), (x0 + 66, y0 + 44)],
              fill=(220, 220, 210))
    d.polygon([(x0, y0 + 44), (x0 + w, y0 + 44), (x0 + w, y0 + h),
               (x0, y0 + h)], fill=(52, 110, 165))
    d.line([(x0 + 4, y0 + 50), (x0 + 30, y0 + 50)], fill=(160, 200, 225), width=2)
    d.line([(x0 + 36, y0 + 56), (x0 + 66, y0 + 56)], fill=(160, 200, 225), width=2)
    d.line([(x0 + 10, y0 + 60), (x0 + 40, y0 + 60)], fill=(160, 200, 225), width=2)


def _scene_ballot(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(228, 232, 226))
    d.rectangle([x0 + 14, y0 + 26, x0 + 56, y0 + 58], fill=(90, 110, 150))
    d.rectangle([x0 + 26, y0 + 22, x0 + 44, y0 + 27], fill=(70, 88, 124))
    d.rectangle([x0 + 22, y0 + 8, x0 + 46, y0 + 20], fill=(255, 255, 255),
                outline=(60, 60, 60))
    d.text((x0 + 30, y0 + 9), "\u2713", font=F(12, bold=True), fill=(40, 120, 60))
    d.text((x0 + 16, y0 + 38), "81-25", font=F(13, bold=True), fill=(255, 255, 255))


def _scene_elephant(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(232, 222, 196))
    d.ellipse([x0 + 44, y0 + 46, x0 + 66, y0 + 58], fill=(120, 150, 190))
    d.line([(x0 + 4, y0 + 58), (x0 + 20, y0 + 52)], fill=(150, 110, 70), width=2)
    d.line([(x0 + 20, y0 + 52), (x0 + 30, y0 + 60)], fill=(150, 110, 70), width=2)
    d.line([(x0 + 30, y0 + 60), (x0 + 44, y0 + 54)], fill=(150, 110, 70), width=2)
    d.ellipse([x0 + 10, y0 + 28, x0 + 52, y0 + 54], fill=(150, 150, 155))
    d.ellipse([x0 + 8, y0 + 30, x0 + 24, y0 + 46], fill=(135, 135, 140))
    d.ellipse([x0 + 44, y0 + 28, x0 + 62, y0 + 48], fill=(165, 165, 170))
    d.line([(x0 + 60, y0 + 38), (x0 + 66, y0 + 56)], fill=(150, 150, 155), width=4)
    d.rectangle([x0 + 16, y0 + 52, x0 + 22, y0 + 62], fill=(140, 140, 145))
    d.rectangle([x0 + 40, y0 + 52, x0 + 46, y0 + 62], fill=(140, 140, 145))
    d.line([(x0 + 62, y0 + 46), (x0 + 68, y0 + 50)], fill=(255, 255, 255), width=2)


def _scene_marbles(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(222, 232, 236))
    d.ellipse([x0 + 12, y0 + 12, x0 + 26, y0 + 26], fill=(192, 57, 43))
    d.ellipse([x0 + 28, y0 + 8, x0 + 42, y0 + 22], fill=(52, 110, 165))
    d.ellipse([x0 + 44, y0 + 14, x0 + 58, y0 + 28], fill=(60, 140, 80))
    d.ellipse([x0 + 20, y0 + 22, x0 + 34, y0 + 36], fill=(201, 162, 39))
    d.ellipse([x0 + 36, y0 + 26, x0 + 50, y0 + 40], fill=(120, 80, 160))
    d.pieslice([x0 + 8, y0 + 30, x0 + 62, y0 + 66], 0, 180, fill=(90, 110, 150))
    d.rectangle([x0 + 8, y0 + 30, x0 + 62, y0 + 34], fill=(70, 88, 124))


def _scene_heat(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(252, 236, 200))
    d.ellipse([x0 + 20, y0 + 6, x0 + 50, y0 + 36], fill=(235, 90, 30))
    for k in range(8):
        ang = k * math.pi / 4.0
        x1 = 35 + 19 * math.cos(ang)
        yy1 = 21 + 19 * math.sin(ang)
        x2 = 35 + 25 * math.cos(ang)
        yy2 = 21 + 25 * math.sin(ang)
        d.line([(x0 + x1, y0 + yy1), (x0 + x2, y0 + yy2)], fill=(235, 90, 30),
               width=2)
    d.rectangle([x0, y0 + 46, x0 + w, y0 + h], fill=(190, 120, 60))
    d.rectangle([x0 + 54, y0 + 40, x0 + 60, y0 + 60], fill=(255, 255, 255),
                outline=(120, 120, 120))
    d.rectangle([x0 + 56, y0 + 48, x0 + 58, y0 + 60], fill=(192, 57, 43))
    d.text((x0 + 4, y0 + 48), "40\u00b0", font=F(12, bold=True), fill=(150, 40, 30))


def _scene_parliament(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(226, 230, 236))
    d.rectangle([x0 + 10, y0 + 46, x0 + 60, y0 + 52], fill=(120, 110, 96))
    d.rectangle([x0 + 14, y0 + 26, x0 + 56, y0 + 46], fill=(200, 192, 172))
    for cx in (16, 26, 36, 46):
        d.rectangle([x0 + cx, y0 + 28, x0 + cx + 5, y0 + 46], fill=(240, 236, 224))
    d.polygon([(x0 + 10, y0 + 26), (x0 + 35, y0 + 10), (x0 + 60, y0 + 26)],
              fill=(150, 140, 122))
    d.rectangle([x0 + 52, y0 + 52, x0 + 68, y0 + 58], fill=(170, 30, 30))
    d.rectangle([x0 + 52, y0 + 54, x0 + 68, y0 + 56], fill=(255, 210, 60))
    d.line([(x0 + 52, y0 + 58), (x0 + 52, y0 + 64)], fill=(90, 90, 90), width=2)


SCENE_PAINTERS = {
    "kyiv": _scene_kyiv,
    "buffett": _scene_buffett,
    "train": _scene_train,
    "gavel": _scene_gavel,
    "flood": _scene_flood,
    "boat": _scene_boat,
    "thermo": _scene_thermo,
    "tents": _scene_tents,
    "ballot": _scene_ballot,
    "elephant": _scene_elephant,
    "marbles": _scene_marbles,
    "heat": _scene_heat,
    "parliament": _scene_parliament,
}


# ---------------------------------------------------------------- layout
def _section_title(d, x, y, title, note=None):
    d.text((x, y), title, font=F(13, bold=True), fill=NAVY)
    d.rectangle([x, y + 19, x + 44, y + 21], fill=GOLD)
    if note:
        nx = x + d.textlength(title, font=F(13, bold=True)) + 16
        d.text((nx, y + 2), note, font=F(10), fill=MUTED)
    return y + 26


def _masthead(d):
    d.rectangle([0, 0, W, 74], fill=NAVY)
    d.rectangle([0, 74, W, 77], fill=GOLD)
    d.text((20, 8), "THE WORLD IN ONE IMAGE", font=F(33, bold=True),
           fill=(255, 255, 255))
    d.text((20, 48), "ONE DAY'S WORLD NEWS, IN ONE IMAGE",
           font=F(11, bold=True), fill=GOLD_SOFT)
    date = "THURSDAY 3 DECEMBER 2026"
    d.text((W - 20 - d.textlength(date, font=F(19, bold=True)), 10), date,
           font=F(19, bold=True), fill=GOLD_SOFT)
    sub = "40 STORIES  \u00b7  13 REGIONS  \u00b7  DATE-CHECKED"
    d.text((W - 20 - d.textlength(sub, font=F(10, bold=True)), 40), sub,
           font=F(10, bold=True), fill=(255, 255, 255))


def _leads(d):
    y0, card_h, card_w, gap = 82, 124, 328, 6
    for i, lead in enumerate(LEADS):
        x0 = 14 + i * (card_w + gap)
        d.rectangle([x0, y0, x0 + card_w, y0 + card_h], fill=CARD,
                    outline=CARD_EDGE)
        d.rectangle([x0, y0, x0 + card_w, y0 + 3], fill=GOLD)
        px = x0 + 10
        inner = card_w - 20
        d.text((px, y0 + 7), lead["kicker"], font=F(10, bold=True), fill=RED)
        dw = d.textlength(lead["date"], font=F(9))
        d.text((x0 + card_w - 10 - dw, y0 + 8), lead["date"], font=F(9),
               fill=MUTED)
        head = wrap(d, lead["headline"], F(15, bold=True), inner)
        text_block(d, px, y0 + 22, head[:2], F(15, bold=True), NAVY, leading=17)
        summ = wrap(d, lead["summary"], F(11), inner)
        text_block(d, px, y0 + 58, summ[:3], F(11), INK, leading=13)
        why = wrap(d, lead["why"], F(10, oblique=True), inner)
        text_block(d, px, y0 + 99, why[:2], F(10, oblique=True), (70, 70, 70),
                   leading=12)


def _scenes(d):
    y0 = 500
    _section_title(d, 14, y0, "DRAWN FROM THE DAY \u2014 13 SCENES",
                   "Each scene is drawn from one numbered story.")
    panel_w, panel_h, gap = 71, 64, 6
    top = 526
    for i, (num, key, caption) in enumerate(SCENES):
        x0 = 14 + i * (panel_w + gap)
        d.rectangle([x0, top, x0 + panel_w, top + panel_h], fill=SCENE_BG,
                    outline=CARD_EDGE)
        SCENE_PAINTERS[key](d, x0 + 1, top + 1, panel_w - 2, panel_h - 2)
        d.ellipse([x0 - 3, top - 3, x0 + 11, top + 11], fill=RED,
                  outline=(255, 255, 255), width=1)
        ns = str(num)
        nf = F(7, bold=True)
        d.text((x0 + 4 - d.textlength(ns, font=nf) / 2, top + 1), ns,
               font=nf, fill=(255, 255, 255))
        cap = wrap(d, caption, F(8), panel_w)
        text_block(d, x0, top + panel_h + 3, cap[:2], F(8), INK, leading=10,
                   align="center", width=panel_w)


def _timeline(d):
    y0 = 606
    _section_title(d, 14, y0, "THE DAY IN TIME \u2014 1\u20133 DECEMBER 2026")
    line_y = 642
    d.line([(30, line_y), (994, line_y)], fill=NAVY, width=2)
    centers = [110, 305, 505, 705, 905]
    for (date, head, places), cx in zip(TIMELINE, centers):
        d.ellipse([cx - 6, line_y - 6, cx + 6, line_y + 6], fill=GOLD,
                  outline=NAVY, width=2)
        dw = d.textlength(date, font=F(10, bold=True))
        d.text((cx - dw / 2, line_y + 8), date, font=F(10, bold=True), fill=RED)
        lines = wrap(d, head, F(9), 176)
        text_block(d, cx - 88, line_y + 22, lines[:2], F(9), INK, leading=11,
                   align="center", width=176)
        pw = d.textlength(places, font=F(8))
        d.text((cx - pw / 2, line_y + 46), places, font=F(8), fill=MUTED)


def _why(d):
    y0 = 698
    d.rectangle([14, y0, 1010, y0 + 30], fill=NAVY)
    head = "WHY IT MATTERS  \u2014  "
    rest = WHY_IT_MATTERS.split(" \u2014 ", 1)[1]
    d.text((24, y0 + 8), head, font=F(11, bold=True), fill=GOLD_SOFT)
    hx = 24 + d.textlength(head, font=F(11, bold=True))
    d.text((hx, y0 + 8), rest, font=F(11), fill=(255, 255, 255))


def _in_brief(d):
    y0 = 732
    _section_title(d, 14, y0, "IN BRIEF \u2014 ALL 40 STORIES",
                   "Number = map pin  \u00b7  One line each, in story order.")
    row_y, pitch = 758, 12.4
    for i, story in enumerate(STORIES):
        n, city, _lat, _lon, headline, _date, _src = story
        col = 0 if i < 20 else 1
        row = i if i < 20 else i - 20
        x = 14 if col == 0 else 514
        y = row_y + row * pitch
        num = "%02d" % n
        d.text((x, y), num, font=F(11, bold=True), fill=RED)
        d.text((x + 26, y), headline, font=F(11), fill=INK)


def _footer(d):
    d.text((14, 1008), SOURCES_LINE, font=F(9), fill=MUTED)


def render():
    """Build the 1024x1024 image. Pure function of the data: no clock,
    no network, no unseeded randomness, so two runs are byte-identical."""
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    _masthead(d)
    _leads(d)
    _section_title(d, 14, 210, "WHERE IT HAPPENED \u2014 40 STORIES, 40 PINS",
                   "13 regions  \u00b7  Every pin is one numbered story.")
    draw_map(d)
    _scenes(d)
    _timeline(d)
    _why(d)
    _in_brief(d)
    _footer(d)
    d.rectangle([0, 0, W - 1, H - 1], outline=NAVY, width=2)
    return img
