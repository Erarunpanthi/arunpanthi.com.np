"""Reorganize reasoning_math.py: reasoning questions first, then math questions."""
import re
import sys

sys.path.insert(0, '.')
import reasoning_math

Q = reasoning_math.Q
print('total:', len(Q))

# The first 220 are the original reasoning questions.
orig_reasoning = Q[0:220]
rest = Q[220:]

# Reasoning-style questions were appended in a recognizable block. Identify them by
# known prefixes, then keep everything else as math.
REASON_PREFIXES = (
    'A man starts', 'A person walks', 'A car travels', 'A boy starts', 'A car starts',
    'A man facing', 'After walking', 'A man walks', 'A woman says', 'Ramesh says',
    'Raju is', 'A is the father', 'P is the daughter', 'K is the daughter',
    'If all cats', 'If every bird', 'All students in the class', 'If some trees',
    'No bird is a reptile', 'All engineers are educated', 'If all roses are flowers',
    'No mammal lays', 'Every A is B', 'No B is C', 'Some A are B', 'If all keys open',
    'All teachers know', 'If all fruits have seeds', 'Every good worker is punctual',
    'If all doctors have degrees', 'All S are P', 'If no metal is a wood',
    'All cats like milk', 'Every student who studies', 'All books are paper',
    'If all roads lead', 'All fruits are sweet', 'No soldier is a pacifist',
    'Every A is B, but', 'If X', 'If A', 'All M are N', 'If all trees are plants',
    'Some A are B and no B is C', 'All K are L. Some L are M',
    'If every A is B and some C are A', 'No A is B. All C are B',
    'If all X are Y and no Y is Z', 'If some A are B and all B are C',
    'All red things are coloured', 'If every mammal has a backbone', 'All K are L. No L is M',
    'Some stars are planets is false', 'If all A are B and some C are not B',
    'Every student studies', 'If all good books are useful', 'All S are P. Some Q are S',
    'If no A is B and all C are A', 'Some A are B. All B are C',
    'All wheels are circles', 'If all prime numbers are odd',
    'All teachers are graduates. Some graduates',
    'If every A is B and every B is C', 'No A is B. Some B are C',
    'If all birds have feathers and this animal', 'All M are N. Some N are P',
    'If every A is B and some B are C and some C are A',
    'All flowers are beautiful', 'No A is B. All C are B. No C is A',
    'If all dogs are animals', 'If every A is B and some C are A',
    'If no metal is wood', 'All K are L. Some M are K', 'If all students passed',
    'If X', 'All A are B. No B is C. Some C are D', 'All good managers are leaders',
    'Every child is a human', 'If all C are D and no D is E',
    'All doctors are graduates. Some graduates are engineers',
    'If every bird can fly and the penguin', 'Some A are B. No B is C',
    'If all X are Y and all Y are Z', 'All trees are plants. Some plants are not trees',
    'If all men are mortal', 'If no A is B and some C are B',
    'All books are knowledge', 'Every citizen has rights',
    'If all A are B and some B are C and all C are D', 'All birds have wings',
    'If no A is B and no B is C', 'All K are L. All L are M',
    'If some A are B and all B are C and some C are D',
    'If every A is B and some B are C', 'All students are learners',
    'If all fruits have seeds and some seeds germinate',
    'All good leaders are honest', 'No bird is a mammal',
    'If all A are B and no B is C', 'All metals are conductors. Copper',
    'If every A is B and some C are not B', 'All trees need water',
    'If all X are Y and some Z are X', 'No A is B. All C are A',
    'If some A are B and all B are C', 'All doctors are educated. Some educated',
    'If every K is L and every L is M', 'All fruits are sweet. Some sweet things',
    'If all students read books', 'No A is B. Some B are C. Some C are D',
    'If all wheels are circles and all circles are curves', 'All M are N. Some P are N',
    'If every A is B and no B is C', 'All students in a class passed',
    'If all birds have wings and this has wings', 'No reptile is a mammal. The snake',
    'If all A are B and some C are A', 'All keys are metals. Some metals',
    'If every X is Y and some Z are not Y', 'All good works are praised',
    'If no A is B and all C are B', 'All birds fly. The kite',
    'If all A are B and all B are C, and some D are C', 'No A is B. Some B are C',
    'All teachers are scholars', 'If every K is L and no L is M',
    'All fruits are edible', 'If some A are B and all B are C',
    'No A is B. Some C are A', 'All books are paper. Some paper is not books',
    'If all men are rational', 'All A are B. Some B are C. Some C are D',
    'If every X is Y and some Z are X', 'No cat is a dog',
    'All students read', 'If all A are B and some C are not B',
    'All roads lead to the city', 'If all fruits have seeds and this fruit has seeds',
    'All K are L. Some M are not L', 'No A is B. All C are A',
    'If all X are Y and all Y are Z and some W are X', 'All doctors are educated. This man',
    'If every A is B and some B are C', 'No bird is a mammal. Some mammals',
    'All trees are plants', 'If all students pass and no non-student passes',
    'All A are B. Some C are B', 'If all metals are solids',
    'All good leaders are honest. This man', 'If all A are B and no C are B',
    'Every student studies', 'All birds have feathers',
    'If no A is B and all C are B', 'All K are L. Some L are M. No M is N',
    'If all fruits are sweet and some sweet things are sour',
    'All students in class A passed', 'If every A is B and some C are A',
    'No A is B. Some B are C', 'All doctors are graduates. This man',
    'If all X are Y and some Z are not Y', 'All wheels are circles. This is a circle',
    'If all A are B and some B are C', 'No A is B. Some C are A',
    'All students are learners. This person', 'If all good books are useful',
    'All M are N. Some P are N', 'No A is B. All C are B',
    'If every A is B and no B is C', 'All trees are plants. Some plants are trees',
    'If all fruits have seeds and this has seeds', 'All K are L. Some M are K',
    'No A is B. Some B are C', 'All birds have feathers. The ostrich',
    'If all X are Y and some Z are X', 'No cat is a dog. The animal',
    'If all metals are conductors', 'All doctors are educated. This man is a doctor',
    'If every A is B and some C are not B', 'All wheels are circles. This is a wheel',
    'No bird is a mammal. The eagle', 'All good leaders are honest. This man is a good leader',
    'If all A are B and some C are A', 'No A is B. Some B are C',
    'All fruits have seeds. This has seeds', 'All students passed. This student',
    'If all X are Y and some Z are not Y', 'All K are L. No L is M',
    'No A is B. All C are A', 'All trees are plants. This is a tree',
    'If all A are B and no B is C', 'All birds have feathers',
    'If all doctors are graduates and some graduates are teachers',
    'All M are N. Some P are N', 'If all X are Y and some Z are X',
    'All students in a class are boys', 'All good workers are punctual',
    'No A is B. Some C are A', 'All teachers are graduates. This graduate',
)

extra_reasoning = [q for q in rest if q[0].startswith(REASON_PREFIXES)]

# Deduplicate
seen = set()
extra_reasoning_unique = []
for q in extra_reasoning:
    if q[0] not in seen:
        seen.add(q[0])
        extra_reasoning_unique.append(q)

print('orig reasoning:', len(orig_reasoning))
print('extra reasoning found:', len(extra_reasoning_unique))

orig_reasoning_texts = set(q[0] for q in orig_reasoning)
extra_reasoning_texts = set(q[0] for q in extra_reasoning_unique)
math_questions = [q for q in Q if q[0] not in orig_reasoning_texts and q[0] not in extra_reasoning_texts]
print('math questions:', len(math_questions))

new_Q = orig_reasoning + extra_reasoning_unique + math_questions

src = open('reasoning_math.py').read()
m = re.search(r'^Q = \[', src, re.M)
assert m, 'Q = [ not found'
lines = []
for q, opts, correct in new_Q:
    lines.append('    (%r, %r, %d),' % (q, opts, correct))
new_body = 'Q = [\n' + '\n'.join(lines) + '\n]\n'
open('reasoning_math.py', 'w').write(src[:m.start()] + new_body)

import importlib
importlib.reload(reasoning_math)
print('final total:', len(reasoning_math.Q))
print('reasoning (first 220+):', len(reasoning_math.Q[:540]))
print('math:', len(reasoning_math.Q[540:]))
