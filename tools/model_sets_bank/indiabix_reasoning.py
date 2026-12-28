"""Real IQ / reasoning questions sourced from indiabix.com.

Each entry: (question_text, [4 options], correct_index)

Sources:
  - indiabix.com logical reasoning — Verbal Reasoning Type 1 (Q1–Q9)
  - indiabix.com verbal reasoning — Blood Relation Test (Q1–Q7)

These replace the previously generated (easy/trivial) reasoning questions.
"""

REASONING = [
    # --- Verbal Reasoning Type 1 (indiabix.com/logical-reasoning/verbal-reasoning/) ---
    (
        "Vincent puts in a short work day on Monday because his paper route requires "
        "less time. On Tuesday, Vincent put in a full day at work and then returned to "
        "his paper route. By Tuesday night, Vincent had put in more hours than on Monday. "
        "Which of the following must be true according to the given information?\n",
        ["Vincent works fewer hours on Monday than he does on Tuesday.",
         "Vincent's paper route requires more time than his regular job.",
         "Vincent's regular job is on Monday.",
         "Vincent's paper route is on Tuesday."],
        0,
    ),
    (
        "A Pacific yew is an evergreen tree that grows in the Pacific Northwest. The "
        "Pacific yew has long, flat, rather soft needles. The needles remain on the tree "
        "for two years. Which of the following must be true according to the given "
        "information?\n",
        ["The Pacific yew loses its needles every autumn.",
         "The Pacific yew has needles that are short and pointed.",
         "The Pacific yew has needles that stay on the tree for at least two years.",
         "The Pacific yew grows in the desert."],
        2,
    ),
    (
        "Erin is twelve years old. Three years ago, Erin was three times as old as her "
        "brother Conner. How old is Conner now?\n",
        ["Six", "Nine", "Three", "Twelve"],
        1,
    ),
    (
        "When the car service is running, Tim leaves home at 8:00 a.m. to go to work. "
        "When the car service is not running, Tim must drive himself to work. On Monday, "
        "the car service was running. Tim left home at 8:00 a.m. and arrived at work at "
        "8:30 a.m. Which of the following must be true according to the given "
        "information?\n",
        ["Tim drives to work when the car service is running.",
         "Tim's commute takes 30 minutes when he uses the car service.",
         "The car service does not run on Mondays.",
         "Tim arrives at work at 8:30 a.m. every day."],
        1,
    ),
    (
        "Maya and Julian were both born in the same year. Maya is older than Julian. "
        "Julian is older than their cousin Rosa. Which of the following must be "
        "true according to the given information?\n",
        ["Maya is older than Rosa.", "Rosa is older than Maya.",
         "Julian is older than Maya.", "Maya and Rosa are the same age."],
        0,
    ),
    (
        "Ten new television shows appeared during the month of September. Five of the "
        "shows were sitcoms, three were hour-long dramas, and two were news-magazine "
        "shows. By January, only seven of these new shows were still on the air. Five "
        "of the shows that remained were sitcoms. Which of the following must be true "
        "according to the given information?\n",
        ["Only one of the news-magazine shows remained on the air.",
         "Only one of the hour-long dramas remained on the air.",
         "At least one of the shows that was cancelled was an hour-long drama.",
         "Television viewers prefer sitcoms over hour-long dramas."],
        2,
    ),
    (
        "On weekends, Mr. Sanchez spends many hours working in his vegetable and flower "
        "gardens. Mrs. Sanchez spends her free time reading and listening to classical "
        "music. Both Mr. Sanchez and Mrs. Sanchez like to cook. Which of the following "
        "must be true according to the given information?\n",
        ["Mr. Sanchez enjoys planting and growing vegetables.",
         "Mr. Sanchez does not like classical music.",
         "Mrs. Sanchez cooks the vegetables that Mr. Sanchez grows.",
         "Mrs. Sanchez enjoys reading nineteenth century novels."],
        0,
    ),
    (
        "Georgia is older than her cousin Marsha. Marsha's brother Bart is older than "
        "Georgia. When Marsha and Bart are visiting with Georgia, all three like to play "
        "a game of Monopoly. Marsha wins more often than Georgia does. Which of the "
        "following must be true according to the given information?\n",
        ["When he plays Monopoly with Marsha and Georgia, Bart often loses.",
         "Of the three, Georgia is the oldest.",
         "Georgia hates to lose at Monopoly.",
         "Of the three, Marsha is the youngest."],
        3,
    ),
    (
        "Sara lives in a large city on the East Coast. Her younger cousin Marlee lives "
        "in the Mid-west in a small town with fewer than 1,000 residents. Marlee has "
        "visited Sara several times during the past five years. In the same period of "
        "time, Sara has visited Marlee only once. Which of the following must be true "
        "according to the given information?\n",
        ["Marlee likes Sara better than Sara likes Marlee.",
         "Sara thinks small towns are boring.",
         "Sara is older than Marlee.",
         "Marlee wants to move to the East Coast."],
        2,
    ),

    # --- Blood Relation Test (indiabix.com/verbal-reasoning/blood-relation-test/) ---
    (
        "Pointing to a photograph of a boy Suresh said, \"He is the son of the only son "
        "of my mother.\" How is Suresh related to that boy?\n",
        ["Brother", "Uncle", "Cousin", "Father"],
        3,
    ),
    (
        "If A + B means A is the mother of B; A - B means A is the brother of B; A % B "
        "means A is the father of B and A x B means A is the sister of B, which of the "
        "following shows that P is the maternal uncle of Q?\n",
        ["Q - N + M x P", "P + S x N - Q", "P - M + N x Q", "Q - S % P"],
        2,
    ),
    (
        "If A is the brother of B; B is the sister of C; and C is the father of D, how "
        "is D related to A?\n",
        ["Brother", "Sister", "Nephew", "Cannot be determined"],
        3,
    ),
    (
        "If A + B means A is the brother of B; A - B means A is the sister of B and A x "
        "B means A is the father of B. Which of the following means that C is the son "
        "of M?\n",
        ["M - N x C + F", "F - C + N x M", "N + M - F x C", "M x N - C + F"],
        3,
    ),
    (
        "Introducing a boy, a girl said, \"He is the son of the daughter of the father of "
        "my uncle.\" How is the boy related to the girl?\n",
        ["Brother", "Nephew", "Uncle", "Son-in-law"],
        1,
    ),
    (
        "A + B means A is the mother of B. A - B means A is the sister of B. A * B "
        "means A is the father of B. A β B means A is the brother of B. Which of the "
        "following means that N is the maternal uncle of M?\n",
        ["N β P - L + E - M", "N - Y + A β M", "M - Y * P - N", "N β C + F * M"],
        0,
    ),
    (
        "A + B means A is the mother of B. A - B means A is the sister of B. A * B "
        "means A is the father of B. A β B means A is the brother of B. Which of the "
        "following means Q is the grandfather of P?\n",
        ["P + N * M * Q", "Q * N * M + P", "Q β M β N * P", "None of these"],
        3,
    ),
]
