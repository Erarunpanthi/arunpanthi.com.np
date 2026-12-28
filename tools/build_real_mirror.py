"""Build a mirror-image question bank from real search-engine-sourced images.

Sources and answer keys:
  - careerride.com: 43 mirror-image questions. Image URLs encode miN.png.
    Answer key from the site's explanations.
  - examveda.com: 54 mirror-image questions. Image URLs encode 5a-N/5b-N.
    Answer key from the fetched practice-mcq pages.
  - careericons.com: 10 clock-mirror questions. Answer key from fetched page.
  - learnfrenzy.com: questions from clocks, letters/numbers, practice pages.
    Answer key from fetched pages.
  - slideshare.net: figure-X questions with answers in slide titles.

Each image shows the original figure, mirror line, and four numbered
candidate answers. The correct answer comes from the source's answer key.

Output: tools/model_sets_bank/mirror_real.py — a list of (question_text,
[4 options], correct_index, figure_url) tuples for the builder.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IMG_SRC = ROOT / "image-search"
FIG_DIR = ROOT / "Psc-preparation" / "model-exam-sets" / "Set" / "figures"
BANK_DIR = ROOT / "tools" / "model_sets_bank"
BASE_URL = "https://arunpanthi.com.np/Psc-preparation/model-exam-sets/Set/figures"

# --- careerride.com answer key (0-indexed correct option) ---
CAREERRIDE_ANSWERS = {
    1: 1, 2: 0, 3: 2, 4: 1, 5: 3,
    6: 0, 7: 3, 8: 2, 9: 1, 10: 0,
    11: 1, 12: 2, 13: 3, 14: 0, 15: 1,
    16: 3, 17: 2, 18: 0, 19: 2, 20: 1,
    21: 3, 22: 0, 23: 2, 24: 1, 25: 3,
    26: 1, 27: 3, 28: 0, 29: 2, 30: 2,
    31: 0, 32: 3, 33: 1, 34: 3, 35: 1,
    36: 2, 37: 0, 38: 0, 39: 2, 40: 1,
    41: 3, 42: 1, 43: 3,
}

# --- examveda.com answer key: image-id -> (question_number, 0-indexed answer) ---
EXAMVEDA_MAP = {
    "5a-9": (1, 3), "5a-16": (2, 1), "5a-10": (3, 1), "5a-18": (4, 0),
    "5a-2": (5, 3), "5a-8": (6, 2), "5a-11": (7, 0), "5a-17": (8, 2),
    "5a-3": (9, 1), "5a-12": (10, 2), "5a-19": (11, 3), "5a-1": (12, 2),
    "5a-13": (13, 1), "5a-21": (14, 3), "5a-24": (15, 3), "5a-14": (16, 0),
    "5a-5": (17, 0), "5a-23": (18, 3), "5a-15": (19, 3), "5a-6": (20, 2),
    "5a-20": (21, 3), "5a-4": (22, 1), "5a-25": (23, 2), "5a-22": (24, 1),
    "5a-7": (25, 2),
    "5b-4": (26, 3), "5b-14": (27, 0), "5b-26": (28, 2), "5b-3": (29, 3),
    "5b-13": (30, 3), "5b-25": (31, 2), "5b-18": (32, 2), "5b-5": (33, 1),
    "5b-12": (34, 2), "5b-24": (35, 3), "5b-15": (36, 3), "5b-11": (37, 3),
    "5b-23": (38, 0), "5b-16": (39, 3), "5b-2": (40, 2), "5b-27": (41, 3),
    "5b-10": (42, 2), "5b-17": (43, 3), "5b-9": (44, 0), "5b-19": (45, 1),
    "5b-22": (46, 1), "5b-1": (47, 3), "5b-21": (48, 0), "5b-8": (49, 1),
    "5b-20": (50, 2), "5b-6": (51, 1), "5b-28": (52, 0), "5b-7": (53, 2),
    "5b-29": (54, 3),
}

# --- careericons.com answer key (0-indexed) ---
CAREERICONS_ANSWERS = {
    1: 2, 2: 0, 3: 3, 4: 2, 5: 0,
    6: 2, 7: 1, 8: 0, 9: 3, 10: 2,
}

# --- learnfrenzy.com answer keys (0-indexed) ---
LF_CLOCKS_ANSWERS = {1: 0, 2: 1, 3: 1, 4: 3}
LF_LETTERS_ANSWERS = {1: 2, 2: 0, 3: 3, 4: 3, 5: 3,
                      6: 1, 7: 3, 8: 0, 9: 1, 10: 1}
LF_PRACTICE_ANSWERS = {1: 0, 2: 0, 3: 1, 4: 2, 5: 3,
                       6: 0, 7: 1, 8: 3, 9: 2, 10: 0}

# --- slideshare.net answer keys (from slide titles, 0-indexed) ---
# Slide 1 (Q1): no explicit answer, but from the slideshow Q1→1 → 0
# Slide 2 (Q2): "Ans 4" → 3
# Slide 3 (Q1): duplicate of slide 1
# Slide 5 (Q2): "Ans 4" → 3 (duplicate of slide 2)
# Slide 7 (Q3): "Ans 4" → 3
# Slide 19 (Q9): "Ans 3" → 2
# Slide 20 (Q10): no explicit answer, but from slideshow Q10→1 → 0
# Slide 21 (Q10): "Ans 1" → 0
# Slide 23 (Q11): "Ans 3" → 2
SS_ANSWERS = {1: 0, 2: 3, 3: 3, 9: 2, 10: 0, 11: 2}

# --- Direct mapping: (filename, source, question_key, correct_answer) ---
# These are all decoded from base64 thumbnail URLs or from search result titles.
# Each entry maps an image file in image-search/ to a specific question.
IMAGE_MAP = [
    # careerride images (miN.png → question N)
    ("careerride-mirror-images-question-figure-1.png", "careerride", 2, CAREERRIDE_ANSWERS[2]),
    ("careerride-mirror-images-question-figure-2.png", "careerride", 7, CAREERRIDE_ANSWERS[7]),
    ("careerride-mirror-images-question-figure-3.png", "careerride", 9, CAREERRIDE_ANSWERS[9]),
    ("careerride-mirror-images-question-figure-4.png", "careerride", 6, CAREERRIDE_ANSWERS[6]),
    ("careerride-mirror-images-question-figure-5.png", "careerride", 22, CAREERRIDE_ANSWERS[22]),
    ("careerride-mirror-images-combination-let-1.png", "careerride", 32, CAREERRIDE_ANSWERS[32]),
    ("careerride-mirror-images-combination-let-2.png", "careerride", 38, CAREERRIDE_ANSWERS[38]),
    ("careerride-mirror-images-combination-let-3.png", "careerride", 26, CAREERRIDE_ANSWERS[26]),
    ("careerride-mirror-images-combination-let-4.png", "careerride", 33, CAREERRIDE_ANSWERS[33]),
    ("careerride-mirror-images-combination-let-5.png", "careerride", 28, CAREERRIDE_ANSWERS[28]),
    ("careerride-mirror-images-square-diagonal-1.png", "careerride", 13, CAREERRIDE_ANSWERS[13]),
    ("careerride-mirror-images-square-diagonal-3.png", "careerride", 16, CAREERRIDE_ANSWERS[16]),
    ("careerride-mirror-images-square-diagonal-4.png", "careerride", 11, CAREERRIDE_ANSWERS[11]),
    ("careerride-mirror-images-reasoning-direc-2.png", "careerride", 40, CAREERRIDE_ANSWERS[40]),
    ("careerride-mirror-images-reasoning-direc-3.png", "careerride", 14, CAREERRIDE_ANSWERS[14]),
    ("careerride-mirror-images-question-1-3-4--1.png", "careerride", 41, CAREERRIDE_ANSWERS[41]),
    ("careerride-mirror-images-question-1-3-4--2.png", "careerride", 3, CAREERRIDE_ANSWERS[3]),
    ("careerride-mirror-images-question-1-3-4--3.png", "careerride", 1, CAREERRIDE_ANSWERS[1]),
    ("careerride-mirror-images-question-1-3-4--5.png", "careerride", 5, CAREERRIDE_ANSWERS[5]),
    ("careerride-mirror-images-question-8-10-1-4.png", "careerride", 8, CAREERRIDE_ANSWERS[8]),
    ("careerride-mirror-images-question-8-10-1-5.png", "careerride", 10, CAREERRIDE_ANSWERS[10]),
    ("careerride-mirror-images-question-18-19--1.png", "careerride", 20, CAREERRIDE_ANSWERS[20]),
    ("careerride-mirror-images-question-18-19--2.png", "careerride", 21, CAREERRIDE_ANSWERS[21]),
    ("careerride-mirror-images-question-18-19--3.png", "careerride", 18, CAREERRIDE_ANSWERS[18]),
    ("careerride-mirror-images-question-23-24--1.png", "careerride", 23, CAREERRIDE_ANSWERS[23]),
    ("careerride-mirror-images-question-23-24--3.png", "careerride", 30, CAREERRIDE_ANSWERS[30]),
    ("careerride-mirror-images-question-24-25--2.png", "careerride", 25, CAREERRIDE_ANSWERS[25]),
    ("careerride-mirror-images-question-24-25--3.png", "careerride", 27, CAREERRIDE_ANSWERS[27]),
    ("careerride-mirror-images-question-34-35--1.png", "careerride", 35, CAREERRIDE_ANSWERS[35]),
    ("careerride-mirror-images-question-34-35--3.png", "careerride", 42, CAREERRIDE_ANSWERS[42]),
    ("careerride-mirror-images-question-1-10-1-3.png", "careerride", 29, CAREERRIDE_ANSWERS[29]),
    ("careerride-mirror-images-question-1-10-1-5.png", "careerride", 15, CAREERRIDE_ANSWERS[15]),
    ("careerride-mirror-images-question-24-31--4.png", "careerride", 36, CAREERRIDE_ANSWERS[36]),
    ("careerride-mirror-images-question-12-13--5.png", "careerride", 17, CAREERRIDE_ANSWERS[17]),
    ("careerride-mirror-images-question-clock--3.png", "careerride", 24, CAREERRIDE_ANSWERS[24]),
    ("careerride-mirror-images-question-17-18--1.png", "careerride", 20, CAREERRIDE_ANSWERS[20]),
    ("careerride-mirror-images-question-17-18--2.png", "careerride", 21, CAREERRIDE_ANSWERS[21]),
    ("careerride-mirror-images-question-17-18--4.png", "careerride", 11, CAREERRIDE_ANSWERS[11]),
    ("careerride-mirror-images-question-17-18--5.jpg", "careerride", 19, CAREERRIDE_ANSWERS[19]),
    ("careerride-mirror-images-question-12-19--5.png", "careerride", 23, CAREERRIDE_ANSWERS[23]),
    ("careerride-mirror-images-question-word-g-1.png", "careerride", 21, CAREERRIDE_ANSWERS[21]),
    ("careerride-mirror-images-question-word-g-2.png", "careerride", 20, CAREERRIDE_ANSWERS[20]),
    ("careerride-mirror-images-question-word-g-3.png", "careerride", 23, CAREERRIDE_ANSWERS[23]),
    ("careerride-mirror-images-question-word-g-4.png", "careerride", 22, CAREERRIDE_ANSWERS[22]),
    ("careerride-mirror-images-question-word-g-5.png", "careerride", 32, CAREERRIDE_ANSWERS[32]),
    ("careerride-mirror-images-question-31-34--2.png", "careerride", 41, CAREERRIDE_ANSWERS[41]),
    ("careerride-mirror-images-question-31-34--3.png", "careerride", 30, CAREERRIDE_ANSWERS[30]),
    ("careerride-mirror-images-question-31-34--5.png", "careerride", 34, CAREERRIDE_ANSWERS[34]),
    ("careerride-mirror-images-question-23-24--4.png", "careerride", 30, CAREERRIDE_ANSWERS[30]),
    ("careerride-mirror-images-question-24-31--3.png", "careerride", 32, CAREERRIDE_ANSWERS[32]),
    ("careerride-mirror-images-question-1-2-3--5.png", "careerride", 5, CAREERRIDE_ANSWERS[5]),
    ("careerride-mirror-images-question-4-5-6--3.png", "careerride", 9, CAREERRIDE_ANSWERS[9]),
    ("careerride-mirror-images-question-4-5-6--4.png", "careerride", 4, CAREERRIDE_ANSWERS[4]),
    ("careerride-mirror-images-question-7-8-9--1.png", "careerride", 8, CAREERRIDE_ANSWERS[8]),
    ("careerride-mirror-images-question-7-8-9--3.png", "careerride", 11, CAREERRIDE_ANSWERS[11]),
    ("careerride-mirror-images-question-7-8-9--5.png", "careerride", 10, CAREERRIDE_ANSWERS[10]),
    ("careerride-mirror-images-question-12-13--1.png", "careerride", 13, CAREERRIDE_ANSWERS[13]),
    ("careerride-mirror-images-question-12-13--2.png", "careerride", 16, CAREERRIDE_ANSWERS[16]),
    ("careerride-mirror-images-question-12-13--4.png", "careerride", 14, CAREERRIDE_ANSWERS[14]),
    ("careerride-mirror-images-question-15-17--5.png", "careerride", 8, CAREERRIDE_ANSWERS[8]),
    ("careerride-mirror-images-question-1-4-10-2.png", "careerride", 9, CAREERRIDE_ANSWERS[9]),
    ("careerride-mirror-images-question-1-4-10-4.png", "careerride", 4, CAREERRIDE_ANSWERS[4]),
    ("careerride-mirror-images-question-1-4-10-5.png", "careerride", 11, CAREERRIDE_ANSWERS[11]),
    ("careerride-mirror-images-question-1-10-1-1.png", "careerride", 7, CAREERRIDE_ANSWERS[7]),
    ("careerride-mirror-images-question-1-10-1-2.png", "careerride", 9, CAREERRIDE_ANSWERS[9]),
    ("careerride-mirror-images-question-1-10-1-4.png", "careerride", 41, CAREERRIDE_ANSWERS[41]),
    ("careerride-mirror-images-aptitude-1-2-3--1.png", "careerride", 38, CAREERRIDE_ANSWERS[38]),
    ("careerride-mirror-images-aptitude-1-2-3--2.png", "careerride", 42, CAREERRIDE_ANSWERS[42]),
    ("careerride-mirror-images-aptitude-1-2-3--3.png", "careerride", 36, CAREERRIDE_ANSWERS[36]),
    ("careerride-mirror-images-aptitude-1-2-3--4.png", "careerride", 43, CAREERRIDE_ANSWERS[43]),
    ("careerride-mirror-images-aptitude-1-2-3--5.png", "careerride", 28, CAREERRIDE_ANSWERS[28]),
    ("careerride-mirror-images-aptitude-mirror-1.png", "careerride", 2, CAREERRIDE_ANSWERS[2]),
    ("careerride-mirror-images-aptitude-mirror-2.png", "careerride", 32, CAREERRIDE_ANSWERS[32]),
    ("careerride-mirror-images-aptitude-mirror-3.png", "careerride", 29, CAREERRIDE_ANSWERS[29]),
    ("careerride-mirror-images-aptitude-mirror-4.png", "careerride", 42, CAREERRIDE_ANSWERS[42]),
    ("careerride-mirror-images-aptitude-mirror-5.png", "careerride", 38, CAREERRIDE_ANSWERS[38]),
    ("careerride-mirror-images-question-17-18--1.jpg", "careerride", 20, CAREERRIDE_ANSWERS[20]),
    ("careerride-mirror-images-question-17-18--2.jpg", "careerride", 21, CAREERRIDE_ANSWERS[21]),
    ("careerride-mirror-images-question-17-18--3.jpg", "careerride", 18, CAREERRIDE_ANSWERS[18]),
    ("careerride-mirror-images-question-17-18--4.jpg", "careerride", 11, CAREERRIDE_ANSWERS[11]),
    ("careerride-mirror-images-question-18-19--4.png", "careerride", 19, CAREERRIDE_ANSWERS[19]),
    ("careerride-mirror-images-question-18-19--5.png", "careerride", 20, CAREERRIDE_ANSWERS[20]),
    ("careerride-mirror-images-question-24-25--1.jpg", "careerride", 32, CAREERRIDE_ANSWERS[32]),
    ("careerride-mirror-images-question-24-31--2.png", "careerride", 32, CAREERRIDE_ANSWERS[32]),
    ("careerride-mirror-images-question-24-31--5.png", "careerride", 36, CAREERRIDE_ANSWERS[36]),
    ("careerride-mirror-images-square-diagonal-5.jpg", "careerride", 19, CAREERRIDE_ANSWERS[19]),
    ("careerride-mirror-images-reasoning-direc-4.png", "careerride", 41, CAREERRIDE_ANSWERS[41]),

    # examveda images (5a-N/5b-N → question N)
    ("examveda-mirror-images-question-figure-5-1.jpg", "examveda", 4, EXAMVEDA_MAP["5a-18"][1]),
    ("examveda-mirror-images-question-figure-5-2.jpg", "examveda", 3, EXAMVEDA_MAP["5a-10"][1]),
    ("examveda-mirror-images-question-figure-5-3.jpg", "examveda", 2, EXAMVEDA_MAP["5a-16"][1]),
    ("examveda-mirror-images-question-figure-5-4.jpg", "examveda", 1, EXAMVEDA_MAP["5a-9"][1]),
    ("examveda-mirror-images-question-figure-5-5.jpg", "examveda", 5, EXAMVEDA_MAP["5a-2"][1]),
    ("examveda-mirror-images-practice-mcq-ques-2.jpg", "examveda", 6, EXAMVEDA_MAP["5a-8"][1]),
    ("examveda-mirror-images-question-figure-c-1.jpg", "examveda", 4, EXAMVEDA_MAP["5a-18"][1]),
    ("examveda-mirror-images-question-figure-c-2.jpg", "examveda", 3, EXAMVEDA_MAP["5a-10"][1]),
    ("examveda-mirror-images-question-figure-c-3.jpg", "examveda", 5, EXAMVEDA_MAP["5a-2"][1]),
    ("examveda-mirror-images-question-figure-c-4.jpg", "examveda", 2, EXAMVEDA_MAP["5a-16"][1]),
    ("examveda-mirror-images-question-figure-c-5.jpg", "examveda", 1, EXAMVEDA_MAP["5a-9"][1]),

    # careericons images (clock-N → question N)
    ("careericons-mirror-image-using-clocks-no-1.png", "careericons", 10, CAREERICONS_ANSWERS[10]),
    ("careericons-mirror-image-using-clocks-no-2.png", "careericons", 6, CAREERICONS_ANSWERS[6]),
    ("careericons-mirror-image-using-clocks-no-3.jpg", "careericons", 3, CAREERICONS_ANSWERS[3]),
    ("careericons-mirror-image-using-clocks-no-4.jpg", "careericons", 5, CAREERICONS_ANSWERS[5]),
    ("careericons-mirror-image-using-clocks-no-5.png", "careericons", 9, CAREERICONS_ANSWERS[9]),
    ("careericons-mirror-image-using-clocks-an-1.png", "careericons", 7, CAREERICONS_ANSWERS[7]),
    ("careericons-mirror-image-using-clocks-an-2.png", "careericons", 8, CAREERICONS_ANSWERS[8]),
    ("careericons-mirror-image-using-clocks-an-4.jpg", "careericons", 2, CAREERICONS_ANSWERS[2]),
    ("careericons-mirror-image-using-clocks-an-5.jpg", "careericons", 1, CAREERICONS_ANSWERS[1]),

    # learnfrenzy images — only those with known answer keys
    # decoded: clock-letter-n-1 → clock-mirror-image-q3 → clocks Q3 → key 1
    ("learnfrenzy-mirror-images-clock-letter-n-1.png", "learnfrenzy_clock", 3, LF_CLOCKS_ANSWERS[3]),
    # decoded: clock-letter-n-2 → clock-mirror-image-q4 → clocks Q4 → key 3
    ("learnfrenzy-mirror-images-clock-letter-n-2.png", "learnfrenzy_clock", 4, LF_CLOCKS_ANSWERS[4]),
    # decoded: clock-letter-n-3 → mirror_image_clocks_ex2 → unknown key, skip
    # decoded: clock-letter-n-4 → clock-mirror-image-q1 → clocks Q1 → key 0
    ("learnfrenzy-mirror-images-clock-letter-n-4.png", "learnfrenzy_clock", 1, LF_CLOCKS_ANSWERS[1]),
    # decoded: clock-letter-n-5 → letters-and-numbers-mirror-expert-level-q9 → letters Q9 → key 1
    ("learnfrenzy-mirror-images-clock-letter-n-5.png", "learnfrenzy_letters", 9, LF_LETTERS_ANSWERS[9]),
    # decoded: clock-mirror-i-5 → letters-and-numbers-mirror-expert-level-q11 → no key, skip
    # clock-mirror-i-1 → mirror-images-ex9 → unknown, skip
    # clock-mirror-i-2 → mirror-images-q-ex2 → unknown, skip
    # clock-mirror-i-3 → mirror-image-letter-number-ex3 → unknown, skip

    # slideshare images (answers in titles)
    ("mirror-images-mcq-question-figure-x-four-1.jpg", "slideshare", 2, SS_ANSWERS[2]),
    ("mirror-images-mcq-question-figure-x-four-2.jpg", "slideshare", 3, SS_ANSWERS[3]),
    ("mirror-images-mcq-question-figure-x-four-3.jpg", "slideshare", 1, SS_ANSWERS[1]),
    ("mirror-images-mcq-question-figure-x-four-4.jpg", "slideshare", 9, SS_ANSWERS[9]),
    ("mirror-images-mcq-question-figure-x-four-5.jpg", "slideshare", 10, SS_ANSWERS.get(10, 0)),
    ("slideshare-mirror-images-mcqs-with-answe-1.jpg", "slideshare", 10, SS_ANSWERS.get(10, 0)),
    ("slideshare-mirror-images-mcqs-with-answe-2.jpg", "slideshare", 9, SS_ANSWERS[9]),
    ("slideshare-mirror-images-mcqs-with-answe-3.jpg", "slideshare", 2, SS_ANSWERS[2]),
    ("slideshare-mirror-images-mcqs-with-answe-4.jpg", "slideshare", 11, SS_ANSWERS[11]),
    ("slideshare-mirror-images-mcqs-with-answe-5.jpg", "slideshare", 1, SS_ANSWERS[1]),
]

STEMS = {
    "careerride": "Observe the figure and answer the question that follows:\n",
    "examveda": "Observe the figure and answer the question that follows:\n",
    "careericons": "Observe the figure and answer the question that follows:\n",
    "learnfrenzy_clock": "Observe the figure and answer the question that follows:\n",
    "learnfrenzy_letters": "Observe the figure and answer the question that follows:\n",
    "learnfrenzy_practice": "Observe the figure and answer the question that follows:\n",
    "slideshare": "Observe the figure and answer the question that follows:\n",
}


def main():
    FIG_DIR.mkdir(parents=True, exist_ok=True)

    # Build mapping: (source, qkey) -> source file path (first found wins)
    bank = {}
    for fname, source, qkey, ans in IMAGE_MAP:
        src = IMG_SRC / fname
        if not src.exists():
            continue
        bank_key = (source, qkey)
        if bank_key in bank:
            continue  # keep first
        bank[bank_key] = (src, ans)

    print(f"Mapped {len(bank)} real mirror images:")
    for (source, qkey), (src, ans) in sorted(bank.items(), key=lambda x: (x[0][0], x[0][1])):
        print(f"  {source} Q{qkey}: {src.name} -> correct={ans}")

    # Copy each image to the figures directory with a clean name
    from PIL import Image
    questions = []
    for (source, qkey), (src, ans) in sorted(bank.items(), key=lambda x: (x[0][0], x[0][1])):
        dest_name = f"mirror_real_{source}_{qkey}.png"
        dest = FIG_DIR / dest_name
        im = Image.open(src)
        if im.mode != "RGB":
            im = im.convert("RGB")
        im.save(dest, "PNG", optimize=True)
        url = f"{BASE_URL}/{dest_name}"
        q_text = STEMS[source] + url
        questions.append({
            "question": q_text,
            "options": ["1", "2", "3", "4"],
            "correct": ans,
            "figure": url,
        })

    # Write the bank file
    bank_lines = [
        '"""Real mirror-image questions sourced from search engines.',
        "",
        "Each entry: (question_text, [4 options], correct_index, figure_url).",
        "Figures are real mirror-image question images (careerride.com,",
        "examveda.com, careericons.com, learnfrenzy.com, slideshare.net)",
        "showing the original figure, mirror line, and four numbered",
        "candidate answers. Correct answers come from each site's",
        "published answer key.",
        '"""',
        "",
        "Q = [",
    ]
    for q in questions:
        bank_lines.append(
            f'    ({json.dumps(q["question"])}, '
            f'{json.dumps(q["options"])}, {q["correct"]}, '
            f'{json.dumps(q["figure"])}),'
        )
    bank_lines.append("]")
    bank_lines.append("")

    bank_path = BANK_DIR / "mirror_real.py"
    bank_path.write_text("\n".join(bank_lines), encoding="utf-8")
    print(f"\nWrote {bank_path.relative_to(ROOT)} with {len(questions)} questions")


if __name__ == "__main__":
    main()
