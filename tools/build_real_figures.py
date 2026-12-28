"""Build a real-figure question bank for ALL non-verbal reasoning figure kinds.

Sources and answer keys:
  - careerride.com classification (Q1-Q25): images clN.png, 5 options (A-E).
    Only questions with answer in options 1-4 are used (4-option mapping).
  - learnfrenzy.com embedded figures (Q1-Q10): images embedded-figures-qN.png,
    4 options (A-D). All questions used.
  - Mirror images (64 questions): already in mirror_real.py, re-exported here.

Each image shows the figure(s) and numbered candidate answers. The correct
answer comes from each site's published answer key.

Output: tools/model_sets_bank/real_figures.py — a dict mapping figure_kind
to a list of (question_text, [4 options], correct_index, figure_url) tuples.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IMG_SRC = ROOT / "image-search"
FIG_DIR = ROOT / "Psc-preparation" / "model-exam-sets" / "Set" / "figures"
BANK_DIR = ROOT / "tools" / "model_sets_bank"
BASE_URL = "https://arunpanthi.com.np/Psc-preparation/model-exam-sets/Set/figures"

# --- careerride.com classification answer keys (1-indexed option → 0-indexed) ---
# Only questions with answer in options 1-4 are kept (4-option mapping).
# Q3→5, Q8→5, Q15→5, Q20→5 are skipped (5th option).
CLASSIFICATION_ANSWERS = {
    1: 1, 2: 3, 4: 3, 5: 0, 6: 2, 7: 1, 9: 0, 10: 0,
    11: 2, 12: 3, 13: 3, 14: 1, 16: 3, 17: 0, 18: 2, 19: 2,
    21: 1, 22: 2, 23: 0, 24: 3, 25: 0,
}

# --- learnfrenzy.com embedded figures answer keys (0-indexed) ---
# A=0, B=1, C=2, D=3
EMBEDDED_ANSWERS = {
    1: 1, 2: 3, 3: 3, 4: 0, 5: 0,
    6: 0, 7: 1, 8: 0, 9: 1, 10: 0,
}

STEMS = {
    "series_rotate": "Observe the figure and answer the question that follows:\n",
    "series_count": "Observe the figure and answer the question that follows:\n",
    "classification": "Observe the figure and answer the question that follows:\n",
    "embedded": "Observe the figure and answer the question that follows:\n",
    "matrix": "Observe the figure and answer the question that follows:\n",
    "mirror": "Observe the figure and answer the question that follows:\n",
    "mirror_combo": "Choose the alternative which most closely resembles the mirror image of the given combination:\n",
    "mirror_word": "Choose the alternative which most closely resembles the mirror image of the given word:\n",
    "mirror_line": "Observe the figure and answer the question that follows:\n",
}

# --- examveda.com answer keys ---
# Series: Q → 0-indexed correct option (A=0, B=1, C=2, D=3, E=4)
# Q7 (E=4) skipped — only 4 options in our model
EXAMVEDA_SERIES_ANSWERS = {
    1: 2, 2: 0, 3: 2, 4: 2, 5: 3,
    6: 2, 8: 3, 9: 2, 10: 3,
}

# Figure Matrix: Q → 0-indexed correct option
EXAMVEDA_MATRIX_ANSWERS = {
    1: 1, 2: 1, 3: 3, 4: 2, 5: 0,
    6: 0, 7: 2, 8: 1, 9: 0, 10: 1,
}

# --- Direct mapping: (filename, figure_kind, question_number, correct_answer) ---
# Classification images (decoded from thumbnail URLs)
CLASSIFICATION_IMAGES = [
    ("careerride-classification-non-verbal-rea-5.png", "classification", 7, CLASSIFICATION_ANSWERS[7]),
    ("non-verbal-reasoning-classification-figu-1.png", "classification", 9, CLASSIFICATION_ANSWERS[9]),
    ("careerride-classification-non-verbal-rea-3.png", "classification", 13, CLASSIFICATION_ANSWERS[13]),
    ("careerride-classification-non-verbal-rea-1.png", "classification", 22, CLASSIFICATION_ANSWERS[22]),
]

# Embedded images (decoded from thumbnail URLs)
EMBEDDED_IMAGES = [
    ("learnfrenzy-embedded-figures-q1-q3-q4-q5-4.png", "embedded", 1, EMBEDDED_ANSWERS[1]),
    ("non-verbal-reasoning-embedded-figure-mcq-2.png", "embedded", 2, EMBEDDED_ANSWERS[2]),
    ("learnfrenzy-embedded-figures-q1-q3-q4-q5-1.png", "embedded", 9, EMBEDDED_ANSWERS[9]),
    ("learnfrenzy-embedded-figures-q1-q3-q4-q5-5.png", "embedded", 10, EMBEDDED_ANSWERS[10]),
]

# Series images (examveda.com, decoded from thumbnail URLs)
SERIES_IMAGES = [
    ("examveda-series-in-non-verbal-reasoning--1.png", "series_rotate", 2, EXAMVEDA_SERIES_ANSWERS[2]),
    ("examveda-series-in-non-verbal-reasoning--2.png", "series_rotate", 4, EXAMVEDA_SERIES_ANSWERS[4]),
    ("examveda-series-in-non-verbal-reasoning--3.png", "series_rotate", 3, EXAMVEDA_SERIES_ANSWERS[3]),
    ("examveda-series-in-non-verbal-reasoning--4.png", "series_rotate", 5, EXAMVEDA_SERIES_ANSWERS[5]),
    ("examveda-series-in-non-verbal-reasoning--5.png", "series_rotate", 10, EXAMVEDA_SERIES_ANSWERS[10]),
    ("careerride-series-non-verbal-reasoning-q-2.png", "series_rotate", 6, EXAMVEDA_SERIES_ANSWERS[6]),
]

# Series counting figures (careericons.com, decoded from thumbnail URLs)
# Q1: counting-figures-analytical-reasoning-1-13.png → answer (c) = 2
# Q2: counting-figures-analytical-reasoning-m-23.png → answer (c) = 2
SERIES_COUNT_IMAGES = [
    ("careericons-com-counting-figures-analyti-3.png", "series_count", 1, 2),
    ("careericons-com-counting-figures-analyti-5.png", "series_count", 2, 2),
]

# Matrix images (examveda.com, decoded from thumbnail URLs)
MATRIX_IMAGES = [
    ("non-verbal-reasoning-matrix-figure-mcq-q-4.jpg", "matrix", 5, EXAMVEDA_MATRIX_ANSWERS[5]),
    ("examveda-figure-matrix-practice-mcq-ques-1.jpg", "matrix", 1, EXAMVEDA_MATRIX_ANSWERS[1]),
    ("examveda-figure-matrix-practice-mcq-ques-2.jpg", "matrix", 6, EXAMVEDA_MATRIX_ANSWERS[6]),
    ("examveda-figure-matrix-practice-mcq-ques-3.jpg", "matrix", 2, EXAMVEDA_MATRIX_ANSWERS[2]),
    ("examveda-figure-matrix-practice-mcq-ques-4.jpg", "matrix", 3, EXAMVEDA_MATRIX_ANSWERS[3]),
    ("examveda-figure-matrix-practice-mcq-ques-5.jpg", "matrix", 9, EXAMVEDA_MATRIX_ANSWERS[9]),
]


def build_real_figures():
    """Build a dict of figure_kind → list of question tuples."""
    from PIL import Image

    FIG_DIR.mkdir(parents=True, exist_ok=True)
    bank = {}

    # Process classification images
    for fname, kind, qkey, ans in CLASSIFICATION_IMAGES:
        src = IMG_SRC / fname
        if not src.exists():
            print(f"  SKIP (missing): {fname}")
            continue
        dest_name = f"real_{kind}_{qkey}.png"
        dest = FIG_DIR / dest_name
        im = Image.open(src)
        if im.mode != "RGB":
            im = im.convert("RGB")
        im.save(dest, "PNG", optimize=True)
        url = f"{BASE_URL}/{dest_name}"
        q_text = STEMS[kind] + url
        bank.setdefault(kind, []).append(
            (q_text, ["1", "2", "3", "4"], ans, url)
        )

    # Process embedded images
    for fname, kind, qkey, ans in EMBEDDED_IMAGES + SERIES_IMAGES + SERIES_COUNT_IMAGES + MATRIX_IMAGES:
        src = IMG_SRC / fname
        if not src.exists():
            print(f"  SKIP (missing): {fname}")
            continue
        dest_name = f"real_{kind}_{qkey}.png"
        dest = FIG_DIR / dest_name
        im = Image.open(src)
        if im.mode != "RGB":
            im = im.convert("RGB")
        im.save(dest, "PNG", optimize=True)
        url = f"{BASE_URL}/{dest_name}"
        q_text = STEMS[kind] + url
        bank.setdefault(kind, []).append(
            (q_text, ["1", "2", "3", "4"], ans, url)
        )

    # Mirror images: import from mirror_real.py
    from model_sets_bank.mirror_real import Q as MIRROR_Q
    mirror_entries = list(MIRROR_Q)
    # Distribute mirror questions across the 4 mirror kinds
    mirror_kinds = ["mirror", "mirror_combo", "mirror_word", "mirror_line"]
    for i, entry in enumerate(mirror_entries):
        kind = mirror_kinds[i % len(mirror_kinds)]
        bank.setdefault(kind, []).append(entry)

    # Print summary
    total = 0
    for kind, entries in sorted(bank.items()):
        print(f"  {kind}: {len(entries)} questions")
        total += len(entries)
    print(f"  TOTAL: {total} real figure questions")

    # Write the bank file
    lines = [
        '"""Real sourced figures for all non-verbal reasoning figure kinds.',
        "",
        "Each entry: (question_text, [4 options], correct_index, figure_url).",
        "Figures are real sourced images (careerride.com, learnfrenzy.com,",
        "careericons.com, examveda.com, slideshare.net) showing the figure,",
        "mirror line, and four numbered candidate answers. Correct answers",
        "come from each site's published answer key.",
        '"""',
        "",
        "FIGURES = {",
    ]
    for kind in sorted(bank.keys()):
        lines.append(f'    "{kind}": [')
        for q_text, opts, correct, figure in bank[kind]:
            lines.append(
                f'        ({json.dumps(q_text)}, '
                f'{json.dumps(opts)}, {correct}, '
                f'{json.dumps(figure)}),'
            )
        lines.append("    ],")
    lines.append("}")
    lines.append("")

    bank_path = BANK_DIR / "real_figures.py"
    bank_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"\nWrote {bank_path.relative_to(ROOT)}")
    return bank


if __name__ == "__main__":
    build_real_figures()
