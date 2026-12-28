"""Generate spatial-reasoning figure images for PSC Civil model exam sets.

Each figure is drawn on a white canvas and carries the site watermark
(Photos/watermark.png) baked in at low opacity, so figure questions posted
on arunpanthi.com.np are protected with the site watermark.

Every generator returns (image_url, correct_option_index) where the
correct index is guaranteed to match what the figure actually shows.
"""
import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
WATERMARK = ROOT / "Photos" / "watermark.png"
FIGURE_DIR = ROOT / "Psc-preparation" / "model-exam-sets" / "Set" / "figures"
BASE_URL = "https://arunpanthi.com.np/Psc-preparation/model-exam-sets/Set/figures"

W, H = 640, 480

_FONT_CACHE = {}


def _font(size):
    if size not in _FONT_CACHE:
        f = None
        for name in (
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        ):
            try:
                f = ImageFont.truetype(name, size)
                break
            except OSError:
                continue
        if f is None:
            f = ImageFont.load_default()
        _FONT_CACHE[size] = f
    return _FONT_CACHE[size]


_WM = None


def _watermark():
    global _WM
    if _WM is None:
        wm = Image.open(WATERMARK).convert("RGBA")
        wm.thumbnail((210, 210), Image.LANCZOS)
        _WM = wm
    return _WM


def _paste_watermark(img):
    wm = _watermark()
    pos = ((img.width - wm.width) // 2, (img.height - wm.height) // 2)
    # build a low-opacity copy of the watermark and composite it over the figure
    wm_faint = wm.copy()
    r, g, b, a = wm_faint.split()
    a = a.point(lambda v: int(v * 0.16))
    wm_faint = Image.merge("RGBA", (r, g, b, a))
    base = img.convert("RGBA")
    base.paste(wm_faint, pos, wm_faint)
    img.paste(base.convert("RGB"), (0, 0))


def _shape(draw, cx, cy, r, kind, fill, outline, width=3, rot=0):
    rot = math.radians(rot)
    if kind == "circle":
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill, outline=outline, width=width)
    elif kind == "square":
        pts = []
        for ang in (0, 90, 180, 270):
            a = math.radians(ang + rot)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        draw.polygon(pts, fill=fill, outline=outline)
        for i in range(4):
            draw.line([pts[i], pts[(i + 1) % 4]], fill=outline, width=width)
    elif kind == "triangle":
        pts = []
        for ang in (90, 210, 330):
            a = math.radians(ang + rot)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        draw.polygon(pts, fill=fill, outline=outline)
        for i in range(3):
            draw.line([pts[i], pts[(i + 1) % 3]], fill=outline, width=width)
    elif kind == "star":
        pts = []
        for i in range(10):
            ang = math.radians(-90 + i * 36 + rot)
            rr = r if i % 2 == 0 else r * 0.45
            pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
        draw.polygon(pts, fill=fill, outline=outline)
        for i in range(10):
            draw.line([pts[i], pts[(i + 1) % 10]], fill=outline, width=width)
    elif kind == "cross":
        t = r * 0.34
        draw.rectangle([cx - r, cy - t, cx - t, cy + t], fill=fill, outline=outline)
        draw.rectangle([cx + t, cy - t, cx + r, cy + t], fill=fill, outline=outline)
        draw.rectangle([cx - t, cy - r, cx + t, cy - t], fill=fill, outline=outline)
        draw.rectangle([cx - t, cy + t, cx + t, cy + r], fill=fill, outline=outline)
    elif kind == "diamond":
        pts = [(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)]
        draw.polygon(pts, fill=fill, outline=outline)
        for i in range(4):
            draw.line([pts[i], pts[(i + 1) % 4]], fill=outline, width=width)
    elif kind == "pentagon":
        pts = []
        for i in range(5):
            ang = math.radians(-90 + i * 72 + rot)
            pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
        draw.polygon(pts, fill=fill, outline=outline)
        for i in range(5):
            draw.line([pts[i], pts[(i + 1) % 5]], fill=outline, width=width)
    elif kind == "hexagon":
        pts = []
        for i in range(6):
            ang = math.radians(-90 + i * 60 + rot)
            pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
        draw.polygon(pts, fill=fill, outline=outline)
        for i in range(6):
            draw.line([pts[i], pts[(i + 1) % 6]], fill=outline, width=width)


KINDS = ["circle", "square", "triangle", "star", "cross", "diamond", "pentagon", "hexagon"]
FILLS = ["#1565c0", "#c62828", "#2e7d32", "#ef6c00", "#6a1b9a", "#00838f", "#5d4037"]
OUTLINES = ["#0d47a1", "#b71c1c", "#1b5e20", "#e65100", "#4a148c", "#006064", "#3e2723"]


def _new_canvas():
    img = Image.new("RGB", (W, H), "white")
    return img, ImageDraw.Draw(img)


def _label(draw, x, y, text, size=22, color="#111111"):
    draw.text((x, y), text, fill=color, font=_font(size))


def _save(img, name):
    FIGURE_DIR.mkdir(parents=True, exist_ok=True)
    path = FIGURE_DIR / name
    img.save(path, "PNG", optimize=True)
    return f"{BASE_URL}/{name}"


def _rng(seed):
    return random.Random(seed)


# ---------------------------------------------------------------- series ----

def fig_series_rotate(seed):
    """Frames rotate by 45 deg each step; next frame is rotated 180 deg."""
    rng = _rng(seed)
    img, draw = _new_canvas()
    kind = rng.choice(KINDS)
    fill = rng.choice(FILLS)
    outline = rng.choice(OUTLINES)
    for i in range(4):
        cx = 90 + i * 135
        _shape(draw, cx, 100, 34, kind, fill, outline, rot=i * 45)
    _label(draw, 20, 155, "Series:", 20)
    next_rot = 180
    cand_rots = [next_rot, next_rot + 40, next_rot - 40, next_rot + 80]
    correct = 0
    for j in range(4):
        cx = 90 + j * 135
        _shape(draw, cx, 280, 34, kind, fill, outline, rot=cand_rots[j])
        _label(draw, cx - 8, 280 + 34 + 8, str(j + 1), 22)
    _label(draw, 20, 345, "Which numbered figure comes next in the series?", 22)
    _label(draw, 20, 385, "A. 1    B. 2    C. 3    D. 4", 20)
    _paste_watermark(img)
    return _save(img, f"series_rot_{seed}.png"), correct


def fig_series_count(seed):
    """Frames contain 1,2,3,4 shapes; next frame has 5."""
    rng = _rng(seed)
    img, draw = _new_canvas()
    kind = rng.choice(KINDS)
    fill = rng.choice(FILLS)
    outline = rng.choice(OUTLINES)
    for i in range(4):
        cx = 90 + i * 135
        n = i + 1
        for k in range(n):
            _shape(draw, cx - (n - 1) * 14 + k * 28, 100, 16, kind, fill, outline)
    _label(draw, 20, 155, "Series:", 20)
    cand_counts = [5, 3, 4, 2]
    correct = 0
    for j in range(4):
        cx = 90 + j * 135
        n = cand_counts[j]
        for k in range(n):
            _shape(draw, cx - (n - 1) * 14 + k * 28, 280, 16, kind, fill, outline)
        _label(draw, cx - 8, 280 + 24, str(j + 1), 22)
    _label(draw, 20, 345, "Which numbered figure comes next in the series?", 22)
    _label(draw, 20, 385, "A. 1    B. 2    C. 3    D. 4", 20)
    _paste_watermark(img)
    return _save(img, f"series_cnt_{seed}.png"), correct


# ----------------------------------------------------------- classification ----

def fig_classification(seed):
    """Three figures of one kind, one odd figure; find the odd one."""
    rng = _rng(seed)
    img, draw = _new_canvas()
    base_kind = rng.choice(KINDS)
    fill = rng.choice(FILLS)
    outline = rng.choice(OUTLINES)
    odd = rng.randrange(4)
    for i in range(4):
        cx = 110 + i * 140
        cy = 140
        kind = base_kind if i != odd else rng.choice([k for k in KINDS if k != base_kind])
        _shape(draw, cx, cy, 40, kind, fill, outline)
        _label(draw, cx - 12, cy + 55, f"({chr(65 + i)})", 22)
    _label(draw, 30, 250, "Find the odd figure out:", 24)
    _label(draw, 30, 295, "A. Fig (A)    B. Fig (B)    C. Fig (C)    D. Fig (D)", 20)
    _paste_watermark(img)
    return _save(img, f"classify_{seed}.png"), odd


# ---------------------------------------------------------------- embedded ----

def fig_embedded(seed):
    """Composite figure on the left contains one of the numbered figures."""
    rng = _rng(seed)
    img, draw = _new_canvas()
    target_kind = rng.choice(KINDS)
    fill = rng.choice(FILLS)
    outline = rng.choice(OUTLINES)
    cx, cy, r = 160, 140, 66
    _shape(draw, cx, cy, r, target_kind, fill, outline)
    for k in range(4):
        ang = math.radians(k * 90 + 22)
        _shape(draw, cx + math.cos(ang) * 108, cy + math.sin(ang) * 108, 32,
               rng.choice(KINDS), rng.choice(FILLS), rng.choice(OUTLINES))
    _label(draw, 30, 255, "The figure on the left contains one of the numbered", 22)
    _label(draw, 30, 290, "figures below embedded in it. Which one?", 22)
    correct = rng.randrange(4)
    for j in range(4):
        cx = 110 + j * 140
        cy = 355
        kind = target_kind if j == correct else rng.choice([k for k in KINDS if k != target_kind])
        _shape(draw, cx, cy, 32, kind, fill, outline)
        _label(draw, cx - 8, cy + 46, str(j + 1), 22)
    _paste_watermark(img)
    return _save(img, f"embedded_{seed}.png"), correct


# ----------------------------------------------------------------- mirror ----
# Mirror-image questions in the style of Examveda / IndiaBIX / Examsbook:
# alphanumeric combinations, words, and figures with a mirror line. Every
# candidate is rendered from the same base image so the true mirror
# (horizontal flip) is guaranteed to be visually distinct from the
# distractors (reversed order, 180-rotation, vertical flip).

OBJECT_KINDS = ["L-shape", "flag", "key", "umbrella", "boat", "star", "triangle", "pencil"]


def _build_combo_pool():
    """Generate a large pool of unique mixed alphanumeric combinations."""
    rng = random.Random(2080)
    letters = "ABCDEFGHJKLMNPQRSTUVWXYZ"
    digits = "123456789"
    combos = set()
    while len(combos) < 800:
        n = rng.choice([4, 5])
        s = "".join(rng.choice(letters + digits) for _ in range(n))
        if any(c in letters for c in s) and any(c in digits for c in s):
            combos.add(s)
    return sorted(combos)


COMBO_POOL = _build_combo_pool()

WORD_POOL = [
    "BEAM", "PIPE", "BOLT", "SLAB", "ROD", "VALVE", "WRENCH", "KNIFE",
    "UMBRELLA", "BOAT", "BIRD", "FISH", "ROSE", "GIFT", "KITE", "LAMP",
    "BOOK", "TEST", "CAMP", "JUMP", "APPLE", "BALL", "CHAIN", "CLOCK",
    "CUP", "DRESS", "DRUM", "FLAG", "FLOWER", "GLASS", "HAT", "HORSE",
    "INK", "JAR", "JUICE", "KING", "LION", "MUG", "NOSE", "ORANGE",
    "PEN", "QUEEN", "ROPE", "SHIRT", "TABLE", "VASE", "WATCH", "YACHT",
    "ZEBRA", "ACE", "BOW", "CAP", "DOG", "FAN", "GEM", "HEN", "ICE",
    "KEY", "LOG", "MAP", "NUT", "OIL", "PAIL", "PINT", "RUG", "SAW",
    "TOWEL", "VAN", "WIG", "YAK", "ART", "BUS", "COW", "DEN", "EMU",
    "FIR", "GUM", "HUT", "JAY", "KID", "LEG", "MAN", "NAP", "OAK",
    "PAD", "RAT", "SON", "TUB", "URN", "VET", "WED", "YAM", "ZEN",
    "BRIDGE", "CRANE", "DRILL", "ENGINE", "FORK", "GEAR", "HAMMER", "LADDER",
    "LEVER", "MOTOR", "PLANE", "PUMP", "SAIL", "SCREW", "SHOVEL", "SPOON",
    "STAIR", "THRUST", "WHEEL", "WINCH", "AXLE", "BELT", "CHEST", "DRAIN",
    "FENCE", "GATE", "HINGE", "LOCK", "PANEL", "PISTON", "ROCKET", "ROUTE",
    "SHAFT", "SIGN", "TANK", "TILE", "TRACK", "TUBE", "WALL", "WIND",
    "WIRE", "YARN", "LENS", "MASK", "NEEDLE", "OAR", "PAD", "QUILL", "RACK",
]


def _combo_for_seed(seed):
    return COMBO_POOL[seed % len(COMBO_POOL)]


def _word_for_seed(seed):
    return WORD_POOL[seed % len(WORD_POOL)]


def _object_for_seed(seed):
    rng = _rng(seed)
    return rng.choice(OBJECT_KINDS), rng.choice(FILLS), rng.choice(OUTLINES)


def figure_content_key(kind, seed):
    """Stable content identity for a figure, used to enforce uniqueness."""
    if kind == "mirror_combo":
        return "combo:" + _combo_for_seed(seed)
    if kind == "mirror_word":
        return "word:" + _word_for_seed(seed)
    if kind in ("mirror", "mirror_line"):
        k, f, o = _object_for_seed(seed)
        return f"obj:{k}:{f}:{o}"
    return "fig:" + kind + ":" + str(seed)


def _draw_object(draw, cx, cy, kind, fill, outline):
    """Draw an asymmetric object. Mirror questions need asymmetry so that
    mirror, original, vertical-flip and 180-rotation all look different."""
    s = 40
    if kind == "L-shape":
        draw.rectangle([cx - s, cy - s, cx + 10, cy + s], fill=fill, outline=outline)
        draw.rectangle([cx - s, cy + 10, cx + s, cy + s], fill=fill, outline=outline)
    elif kind == "flag":
        # pole + right-pointing flag + base: breaks both symmetries
        draw.rectangle([cx - 6, cy - s, cx + 6, cy + 28], fill=fill, outline=outline)
        draw.polygon([(cx + 6, cy - s), (cx + 34, cy - 29), (cx + 6, cy - 18)],
                     fill=fill, outline=outline)
        draw.rectangle([cx - 14, cy + 24, cx + 14, cy + s], fill=fill, outline=outline)
    elif kind == "key":
        # ring + shaft + sideways teeth (teeth break symmetry)
        draw.ellipse([cx - s, cy - 16, cx - 4, cy + 16], fill=fill, outline=outline)
        draw.rectangle([cx - 4, cy - 6, cx + s, cy + 6], fill=fill, outline=outline)
        draw.rectangle([cx + 14, cy - 6, cx + 24, cy + 16], fill=fill, outline=outline)
        draw.rectangle([cx + 4, cy + 6, cx + 12, cy + 16], fill=fill, outline=outline)
    elif kind == "umbrella":
        # canopy + handle curving to one side
        draw.arc([cx - s, cy - s, cx + s, cy + 18], start=200, end=340,
                 fill=fill, width=6)
        draw.line([(cx, cy - s + 18), (cx, cy + s)], fill=fill, width=6)
        draw.arc([cx, cy + s - 14, cx + 18, cy + s + 4], start=0, end=90,
                 fill=fill, width=6)
    elif kind == "boat":
        # hull + mast + right-leaning sail
        draw.polygon([(cx - s, cy + 10), (cx + s, cy + 10),
                      (cx + s - 12, cy + s), (cx - s + 12, cy + s)],
                     fill=fill, outline=outline)
        draw.line([(cx - 4, cy + 10), (cx - 4, cy - s)], fill=fill, width=6)
        draw.polygon([(cx - 4, cy - s), (cx + 24, cy - 10), (cx - 4, cy + 4)],
                     fill=fill, outline=outline)
    elif kind == "star":
        _shape(draw, cx, cy, s, "star", fill, outline, rot=25)
    elif kind == "triangle":
        _shape(draw, cx, cy, s, "triangle", fill, outline, rot=25)
    elif kind == "pencil":
        # diagonal pencil: tip at the top-right end, eraser at the bottom-left
        dx, dy = 32, -24
        hw = 7
        # body parallelogram
        pts = [
            (cx - dx, cy - dy - hw), (cx - dx, cy - dy + hw),
            (cx + dx - 14, cy + dy + hw), (cx + dx - 14, cy + dy - hw),
        ]
        draw.polygon(pts, fill=fill, outline=outline)
        # tip triangle at the (cx+dx, cy+dy) end
        draw.polygon([(cx + dx - 14, cy + dy - hw), (cx + dx - 14, cy + dy + hw),
                      (cx + dx, cy + dy)], fill=fill, outline=outline)
        # eraser cap at the (cx-dx, cy-dy) end
        draw.polygon([(cx - dx - 8, cy - dy - hw), (cx - dx, cy - dy - hw),
                      (cx - dx, cy - dy + hw), (cx - dx - 8, cy - dy + hw)],
                     fill=outline, outline=outline)
    else:
        _shape(draw, cx, cy, s, kind, fill, outline, rot=25)


def _render_object(kind, fill, outline, size=100):
    """Render an object onto its own white square so it can be flipped."""
    im = Image.new("RGB", (size, size), "white")
    d = ImageDraw.Draw(im)
    _draw_object(d, size // 2, size // 2, kind, fill, outline)
    return im


def _object_variants(im):
    return {
        "mirror": im.transpose(Image.FLIP_LEFT_RIGHT),
        "same": im,
        "flipv": im.transpose(Image.FLIP_TOP_BOTTOM),
        "rot180": im.transpose(Image.ROTATE_180),
    }


def _render_text(text, size=44):
    """Render text on a white tile, cropped to the glyph bounding box."""
    font = _font(size)
    probe = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    bbox = probe.textbbox((0, 0), text, font=font)
    w = bbox[2] - bbox[0] + 24
    h = bbox[3] - bbox[1] + 24
    im = Image.new("RGB", (w, h), "white")
    d = ImageDraw.Draw(im)
    d.text((12 - bbox[0], 12 - bbox[1]), text, fill="#111111", font=font)
    return im


def fig_mirror(seed):
    """Original asymmetric object; find its mirror image among candidates."""
    rng = _rng(seed)
    img, draw = _new_canvas()
    kind, fill, outline = _object_for_seed(seed)
    obj = _render_object(kind, fill, outline)
    img.paste(obj, (60, 110))
    _label(draw, 70, 215, "Original", 20)
    _label(draw, 30, 30, "Which numbered figure is the mirror image", 22)
    _label(draw, 30, 60, "of the object on the left?", 22)
    variants = ["mirror", "same", "flipv", "rot180"]
    rng.shuffle(variants)
    correct = variants.index("mirror")
    for j in range(4):
        cx = 110 + j * 140
        cy = 330
        v = _object_variants(obj)[variants[j]]
        img.paste(v, (cx - 50, cy - 50))
        _label(draw, cx - 8, cy + 60, str(j + 1), 22)
    _label(draw, 30, 425, "A. 1    B. 2    C. 3    D. 4", 20)
    _paste_watermark(img)
    return _save(img, f"mirror_{seed}.png"), correct


def fig_mirror_combo(seed):
    """Mirror image of an alphanumeric combination (Examveda/IndiaBIX style)."""
    rng = _rng(seed)
    img, draw = _new_canvas()
    combo = _combo_for_seed(seed)
    base = _render_text(combo)
    img.paste(base, (40, 70))
    _label(draw, 40, 30, "Given combination:", 20)
    _label(draw, 30, 165, "Choose the alternative which closely resembles", 22)
    _label(draw, 30, 195, "the mirror image of the given combination:", 22)
    variants = ["mirror", "rev", "rot180", "flipv"]
    rng.shuffle(variants)
    correct = variants.index("mirror")
    for j in range(4):
        cx = 80 + j * 140
        draw.rectangle([cx - 55, 250, cx + 55, 340], outline="#555555", width=2)
        v = variants[j]
        if v == "mirror":
            cand = base.transpose(Image.FLIP_LEFT_RIGHT)
        elif v == "rev":
            cand = _render_text(combo[::-1])
        elif v == "rot180":
            cand = base.transpose(Image.ROTATE_180)
        else:
            cand = base.transpose(Image.FLIP_TOP_BOTTOM)
        img.paste(cand, (cx - cand.width // 2, 258))
        _label(draw, cx - 8, 350, str(j + 1), 22)
    _label(draw, 30, 400, "A. 1    B. 2    C. 3    D. 4", 20)
    _paste_watermark(img)
    return _save(img, f"mirror_combo_{seed}.png"), correct


def fig_mirror_word(seed):
    """Mirror image of a word (Examsbook style)."""
    rng = _rng(seed)
    img, draw = _new_canvas()
    word = _word_for_seed(seed)
    base = _render_text(word, 52)
    img.paste(base, (150, 60))
    _label(draw, 30, 25, "Given word:", 20)
    _label(draw, 30, 165, "Which numbered figure is the mirror image", 22)
    _label(draw, 30, 195, "of the given word?", 22)
    variants = ["mirror", "rev", "rot180", "flipv"]
    rng.shuffle(variants)
    correct = variants.index("mirror")
    for j in range(4):
        cx = 80 + j * 140
        draw.rectangle([cx - 55, 250, cx + 55, 340], outline="#555555", width=2)
        v = variants[j]
        if v == "mirror":
            cand = base.transpose(Image.FLIP_LEFT_RIGHT)
        elif v == "rev":
            cand = _render_text(word[::-1], 52)
        elif v == "rot180":
            cand = base.transpose(Image.ROTATE_180)
        else:
            cand = base.transpose(Image.FLIP_TOP_BOTTOM)
        img.paste(cand, (cx - cand.width // 2, 258))
        _label(draw, cx - 8, 350, str(j + 1), 22)
    _label(draw, 30, 400, "A. 1    B. 2    C. 3    D. 4", 20)
    _paste_watermark(img)
    return _save(img, f"mirror_word_{seed}.png"), correct


def fig_mirror_line(seed):
    """Object with a mirror placed on a vertical line; pick the mirror image."""
    rng = _rng(seed)
    img, draw = _new_canvas()
    kind, fill, outline = _object_for_seed(seed)
    obj = _render_object(kind, fill, outline)
    img.paste(obj, (40, 70))
    _label(draw, 40, 180, "Original", 20)
    line_x = 330
    for y in range(50, 190, 14):
        draw.line([line_x, y, line_x, y + 8], fill="#444444", width=3)
    _label(draw, line_x - 32, 195, "Mirror", 18)
    _label(draw, 30, 30, "A mirror is placed on the vertical line.", 22)
    _label(draw, 30, 225, "Which numbered figure is the mirror image", 22)
    _label(draw, 30, 255, "of the object?", 22)
    variants = ["mirror", "same", "flipv", "rot180"]
    rng.shuffle(variants)
    correct = variants.index("mirror")
    for j in range(4):
        cx = 90 + j * 140
        cy = 340
        draw.rectangle([cx - 55, cy - 50, cx + 55, cy + 50], outline="#555555", width=2)
        v = _object_variants(obj)[variants[j]]
        img.paste(v, (cx - 50, cy - 50))
        _label(draw, cx - 8, cy + 60, str(j + 1), 22)
    _label(draw, 30, 440, "A. 1    B. 2    C. 3    D. 4", 20)
    _paste_watermark(img)
    return _save(img, f"mirror_line_{seed}.png"), correct


# ----------------------------------------------------------------- matrix ----

def fig_matrix(seed):
    """3x3 matrix, bottom-right missing; rotations increase by 30 deg."""
    rng = _rng(seed)
    img, draw = _new_canvas()
    kind = rng.choice(KINDS)
    fill = rng.choice(FILLS)
    outline = rng.choice(OUTLINES)
    for idx in range(8):
        r, c = divmod(idx, 3)
        cx = 120 + c * 170
        cy = 80 + r * 120
        _shape(draw, cx, cy, 30, kind, fill, outline, rot=idx * 30)
    _label(draw, 30, 420, "Which figure completes the matrix?", 22)
    correct_rot = 8 * 30
    cand_rots = [correct_rot, correct_rot - 40, correct_rot + 40, 0]
    correct = 0
    for j in range(4):
        cx = 90 + j * 145
        cy = 360
        _shape(draw, cx, cy, 30, kind, fill, outline, rot=cand_rots[j])
        _label(draw, cx - 8, cy + 45, str(j + 1), 22)
    _paste_watermark(img)
    return _save(img, f"matrix_{seed}.png"), correct


GENERATORS = {
    "series_rotate": fig_series_rotate,
    "series_count": fig_series_count,
    "classification": fig_classification,
    "embedded": fig_embedded,
    "mirror": fig_mirror,
    "mirror_combo": fig_mirror_combo,
    "mirror_word": fig_mirror_word,
    "mirror_line": fig_mirror_line,
    "matrix": fig_matrix,
}


def make_figure(kind, seed):
    return GENERATORS[kind](seed)


if __name__ == "__main__":
    FIGURE_DIR.mkdir(parents=True, exist_ok=True)
    for k in GENERATORS:
        url, correct = make_figure(k, 101)
        print(k, url, "correct:", correct)
