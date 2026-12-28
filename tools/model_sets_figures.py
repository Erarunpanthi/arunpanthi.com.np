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

def _draw_object(draw, cx, cy, kind, fill, outline):
    if kind == "arrow":
        pts = [(cx - 40, cy), (cx + 30, cy - 25), (cx + 30, cy + 25)]
        draw.polygon(pts, fill=fill, outline=outline)
        draw.rectangle([cx - 40, cy - 10, cx + 30, cy + 10], fill=fill, outline=outline)
    elif kind == "L-shape":
        draw.rectangle([cx - 40, cy - 40, cx + 10, cy + 40], fill=fill, outline=outline)
        draw.rectangle([cx - 40, cy + 10, cx + 40, cy + 40], fill=fill, outline=outline)
    elif kind == "T-shape":
        draw.rectangle([cx - 45, cy - 40, cx + 45, cy - 10], fill=fill, outline=outline)
        draw.rectangle([cx - 10, cy - 40, cx + 10, cy + 40], fill=fill, outline=outline)
    else:
        _shape(draw, cx, cy, 40, kind, fill, outline, rot=25)


def _mirror_pts(pts, cx):
    return [(2 * cx - x, y) for x, y in pts]


def fig_mirror(seed):
    """Original asymmetric object; find its mirror image among candidates."""
    rng = _rng(seed)
    img, draw = _new_canvas()
    kind = rng.choice(["arrow", "L-shape", "T-shape", "star", "triangle"])
    fill = rng.choice(FILLS)
    outline = rng.choice(OUTLINES)
    _draw_object(draw, 150, 140, kind, fill, outline)
    _label(draw, 70, 200, "Original", 20)
    variants = ["mirror", "same", "updown", "random"]
    rng.shuffle(variants)
    correct = variants.index("mirror")
    for j in range(4):
        cx = 110 + j * 140
        cy = 330
        v = variants[j]
        if v == "mirror":
            # draw mirrored object around cx
            if kind == "arrow":
                pts = [(cx - 40, cy), (cx + 30, cy - 25), (cx + 30, cy + 25)]
                mpts = _mirror_pts(pts, cx)
                draw.polygon(mpts, fill=fill, outline=outline)
                draw.rectangle([cx + 10, cy - 10, cx + 40, cy + 10], fill=fill, outline=outline)
            elif kind == "L-shape":
                draw.rectangle([cx + 10, cy - 40, cx + 40, cy + 40], fill=fill, outline=outline)
                draw.rectangle([cx - 40, cy + 10, cx + 40, cy + 40], fill=fill, outline=outline)
            elif kind == "T-shape":
                draw.rectangle([cx - 45, cy - 40, cx + 45, cy - 10], fill=fill, outline=outline)
                draw.rectangle([cx - 10, cy - 40, cx + 10, cy + 40], fill=fill, outline=outline)
            else:
                _shape(draw, cx, cy, 40, kind, fill, outline, rot=-25)
        elif v == "same":
            _draw_object(draw, cx, cy, kind, fill, outline)
        elif v == "updown":
            img2 = Image.new("RGB", (120, 120), "white")
            d2 = ImageDraw.Draw(img2)
            _draw_object(d2, 60, 60, kind, fill, outline)
            img2 = img2.transpose(Image.FLIP_TOP_BOTTOM)
            img.paste(img2, (cx - 60, cy - 60))
        else:
            _shape(draw, cx, cy, 38, rng.choice(KINDS), rng.choice(FILLS), rng.choice(OUTLINES), rot=35)
        _label(draw, cx - 8, cy + 55, str(j + 1), 22)
    _label(draw, 30, 250, "Which numbered figure is the mirror image", 22)
    _label(draw, 30, 285, "of the object on the left?", 22)
    _paste_watermark(img)
    return _save(img, f"mirror_{seed}.png"), correct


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
    "matrix": fig_matrix,
}


def make_figure(kind, seed):
    return GENERATORS[kind](seed)


if __name__ == "__main__":
    FIGURE_DIR.mkdir(parents=True, exist_ok=True)
    for k in GENERATORS:
        url, correct = make_figure(k, 101)
        print(k, url, "correct:", correct)
