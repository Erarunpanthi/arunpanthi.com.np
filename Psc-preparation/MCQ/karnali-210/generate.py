"""Build the static 210-question page from the pipe-separated question bank."""
from html import escape
from pathlib import Path

here = Path(__file__).resolve().parent
rows = [line.split('|') for line in (here / 'questions.txt').read_text(encoding='utf-8').splitlines() if line.strip()]
assert len(rows) == 210 and all(len(row) == 6 and row[-1] in 'ABCD' for row in rows)
sets = ['Constitutional fundamentals', 'State structure and powers', 'Federalism and schedules', 'Fundamental rights', 'Federal executive', 'Federal legislature', 'Parliament and judiciary', 'Provincial government', 'Local government', 'Constitutional bodies', 'Laws and institutions', 'Local-service structure', 'Organization and posts', 'Vacancy and selection', 'Conduct and discipline', 'Public-service basics', 'Service delivery', 'Governance and management', 'Public finance and oversight', 'Records, ethics and inclusion', 'Rapid revision']

e = escape
page = '''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Karnali Lok Sewa: 210 Practice MCQs | CivPrepMaster</title>
<meta name="description" content="Practice 210 Lok Sewa MCQs on Nepal's Constitution, Karnali civil service and public services, with an interactive answer key.">
<link rel="canonical" href="https://arunpanthi.com.np/Psc-preparation/MCQ/karnali-210/">
<link rel="icon" href="/favicon.ico"><link rel="stylesheet" href="/css/styles.css?v=20260924"><link rel="stylesheet" href="/Psc-preparation/MCQ/karnali-7th/style.css">
<script src="/js/layout.js?v=20260924" defer></script><script src="/Psc-preparation/MCQ/karnali-7th/practice.js" defer></script>
</head><body><a class="skip" href="#main-content">Skip to questions</a><div id="navbar"></div>
<header class="practice-hero"><div class="wrap"><nav class="breadcrumbs" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><a href="/Psc-preparation/MCQ/">PSC MCQs</a><span>/</span><span>210 practice questions</span></nav>
<p class="eyebrow">LOK SEWA PREPARATION <span> / </span> KARNALI PROVINCE</p><h1>Revise the essentials.<br><span>Practice all 210.</span></h1><p class="hero-copy">A quick-revision companion on Nepal’s Constitution, government, Karnali civil service and public services.</p>
<div class="hero-facts"><span><b>210</b> practice questions</span><span><b>21</b> revision sets</span><span><b>1.9–1.11</b> syllabus topics</span></div><a class="primary" href="#questions">Start practicing <span aria-hidden="true">↓</span></a></div></header>
<main id="main-content" class="wrap"><aside class="notice"><strong>Before you begin</strong><p>These are practice questions, not official past questions or predictions. The Karnali local-service Act has been amended. Some questions describe the original Act; check the <a href="https://moial.karnali.gov.np/np/page/pradesh-rajpatra">latest provincial gazette</a> and your official exam notice for current provisions. Legal texts have not been verified section by section for this set.</p><p><strong>Corrections:</strong> Question 51 now follows Constitution Article 83: Federal Parliament consists of the two Houses. Question 64’s answer is six years, correcting the earlier answer key. Question 22 now names the Schedule 8 list without implying that every road function is exclusive.</p></aside>
<section class="intro" id="questions"><div><p class="section-kicker">210 QUESTION REVISION SET</p><h2>A little practice goes a long way.</h2><p>Select an answer to check it, or reveal the answer. Use the topic filter or search to focus your revision. For detailed explanations, visit the <a href="/Psc-preparation/MCQ/karnali-7th/">130-question Karnali set</a>.</p></div><div class="progress-box"><span>YOUR PROGRESS</span><strong id="progress">0 <small>/ 210 answered</small></strong><p id="score">0 correct on first attempt</p><button id="reset" type="button">Reset practice ↻</button></div></section>
<div class="filters" role="search"><div><label for="search">Search questions</label><input id="search" type="search" placeholder="Try “Article 244” or “vacancy”"></div><div><label for="topic">Filter by set</label><select id="topic"><option value="all">All 21 sets</option>'''
page += ''.join(f'<option value="{i}">{i+1}. {e(s)}</option>' for i, s in enumerate(sets))
page += '</select></div></div><p class="result-count" id="result-count" aria-live="polite">Showing all 210 questions</p><div class="question-list">'
for i, (question, a, b, c, d, correct) in enumerate(rows, 1):
    opts = [a, b, c, d]
    option_html = ''.join(f'<label class="option"><input type="radio" name="q{i}" value="{letter}"><span class="option-letter">{letter}</span><span>{e(text)}</span></label>' for letter, text in zip('ABCD', opts))
    label = sets[(i-1)//10]
    answer = opts['ABCD'.index(correct)]
    page += f'''<article class="question-card" data-topic="{(i-1)//10}" data-answer="{correct}"><div class="card-meta"><span>QUESTION {i:03d}</span><span>SET {(i-1)//10+1} · {e(label)}</span></div><fieldset><legend>{e(question)}</legend><div class="options">{option_html}</div></fieldset><p class="feedback" aria-live="polite"></p><details><summary>Show answer</summary><div class="explanation"><p><strong>Correct answer: {correct}. {e(answer)}</strong></p></div></details></article>'''
page += '''</div><p id="empty" hidden>No questions match your search. Try a different term or set.</p>
<section class="sources" id="revision"><p class="section-kicker">LAST-MINUTE REVISION</p><h2>Key facts to remember</h2><ul>
<li><b>Constitution:</b> 35 parts, 308 articles and 9 schedules.</li><li><b>Government:</b> Federal, provincial and local.</li><li><b>Schedules:</b> 5 federal; 6 provincial; 7 federal–provincial concurrent; 8 local; 9 three-level concurrent.</li><li><b>Federal Parliament:</b> House of Representatives 275; National Assembly 59.</li><li><b>Key articles:</b> 56 state structure; 58 residual powers; 76 Prime Minister; 168 Chief Minister; 217 local Judicial Committee; 242–244 public service commissions; 285 government services.</li><li><b>Original Karnali local services:</b> Engineering, law, agriculture, administration, miscellaneous, education and health. Check amended legislation for current law.</li></ul></section>
<section class="sources" id="sources"><p class="section-kicker">KEEP LEARNING</p><h2>Sources &amp; verification</h2><p>Secondary articles and historical notices provide orientation only; check the current Nepali gazette and official advertisement for applicable legal wording.</p><ul>
<li><a href="https://flc.org.np/storage/01JCK9Y3Q5FAQ3CN9790A2Y2ZR.pdf">Constitution of Nepal, amended English edition</a></li>
<li><a href="https://moial.karnali.gov.np/np/page/pradesh-rajpatra">Karnali provincial gazette: Acts, rules and amendments</a></li>
<li><a href="https://ppsc.karnali.gov.np/content/9047/karnali-civil-service-rules--2080/">Karnali Provincial Public Service Commission: Civil Service Regulations, 2080</a></li>
<li><a href="https://ujelinews.com/33659/">Summary of original Karnali Local Service Act (secondary; potentially superseded)</a></li>
<li><a href="https://www.ratopati.com/story/502243/local-services-bill-certified-in-karnali-province">Report on the 2082 local-service amendment (secondary)</a></li>
<li><a href="https://edusanjal.com/vacancy/vacancies-for-seventh-level-technical-and-non-technical-positions-karnali-province-lok-sewa-aayog/">Karnali seventh-level vacancy notice (historical)</a></li></ul><a class="download" href="/Psc-preparation/MCQ/karnali-7th/">Explore the detailed 130-question practice set →</a></section></main><div id="footer"></div></body></html>'''
(here / 'index.html').write_text(page, encoding='utf-8')
print(f'Built {len(rows)} questions in {len(sets)} sets')
