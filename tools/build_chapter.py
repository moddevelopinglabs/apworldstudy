"""Build a chapter page from its content files.

    python3 tools/build_chapter.py 8

reads tools/chapters/ch8_sections.py, ch8_tools.py and ch8_quiz.py, then writes
ch8.html and assets/ch8-data.js, adds the chapter to the switcher on every
chapter page and to the hub (index.html), and refuses to build if the
multiple-choice answers give themselves away by length (see quizcheck.py).
"""
import html, importlib, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'chapters'))
from quizcheck import check_quiz

esc = lambda s: html.escape(s, quote=False)
attr = lambda s: html.escape(s, quote=True)
def md(s):
    s = esc(s)
    s = re.sub(r'\*\*\*(.+?)\*\*\*', r'<strong><em>\1</em></strong>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'\*(.+?)\*', r'<em>\1</em>', s)
    return s

def chapter_nums(extra=None):
    nums = {int(m.group(1)) for f in os.listdir(ROOT) for m in [re.fullmatch(r'ch(\d+)\.html', f)] if m}
    if extra: nums.add(extra)
    return sorted(nums)

def switcher(current, nums):
    links = ''.join(f'<a href="ch{n}.html"' + (' aria-current="page"' if n == current else '') + f'>Ch {n}</a>' for n in nums)
    return f'<div class="ch-switch" aria-label="Chapters">{links}</div>'

def build(num):
    sec = importlib.import_module(f'ch{num}_sections')
    tools = importlib.import_module(f'ch{num}_tools')
    quiz = importlib.import_module(f'ch{num}_quiz')
    GROUPS, SECTIONS = sec.GROUPS, sec.SECTIONS
    M = tools.META
    ch = f'ch{num}'

    ids = [i for _, _, g in GROUPS for i in g]
    assert set(ids) == set(SECTIONS), set(ids) ^ set(SECTIONS)
    keys = {t[0] for t in quiz.TOPICS}
    assert all(q['section'] in keys for q in quiz.QUIZ), [q['q'] for q in quiz.QUIZ if q['section'] not in keys]
    assert all(t[2] in SECTIONS for t in quiz.TOPICS)
    assert all(a in SECTIONS for *_, a in tools.TIMELINE)
    assert all(r[0] in SECTIONS for r in tools.ROUTES)

    ok, report = check_quiz(quiz.QUIZ)
    print(report)
    if not ok and '--force' not in sys.argv:
        sys.exit('Quiz failed the answer-length check. Rewrite the flagged choices, or pass --force.')

    # printable practice tests made by tools/build_tests.py, if any
    versions = sorted(m.group(1) for f in os.listdir(os.path.join(ROOT, 'practice')) if os.path.isdir(os.path.join(ROOT, 'practice'))
                      for m in [re.fullmatch(rf'ch{num}-test-([A-Z])\.pdf', f)] if m) if os.path.isdir(os.path.join(ROOT, 'practice')) else []
    tests_html = ''
    if versions:
        # question counts per version, from the tests file when there is one (a version may have fewer short answers)
        try: tv = importlib.import_module(f'ch{num}_tests').VERSIONS
        except ImportError: tv = {}
        counts = lambda v: (len(tv[v]['mc']), len(tv[v]['sa'])) if v in tv else (29, 7)
        cards = ''.join(f'''<div class="test-card"><p class="test-ver">Version {v}</p><p class="note">{counts(v)[0]} multiple choice, {counts(v)[1]} short answer</p>
      <div class="row"><a class="btn small" href="practice/ch{num}-test-{v}.pdf" target="_blank" rel="noopener">Test (PDF)</a><a class="btn ghost small" href="practice/ch{num}-test-{v}-key.pdf" target="_blank" rel="noopener">Answer key</a></div></div>''' for v in versions)
        tests_html = f'''<section class="block" id="tests">
  <h2>Practice tests</h2>
  <p>Printable tests in the same format as the class unit tests: 29 multiple-choice questions (the last one about a textbook map) and short-answer questions. Each version has different questions, so you can retake the test without remembering the answers. Take it timed, then grade it with the answer key, which gives the section of the reading each question comes from.</p>
  <div class="tests">{cards}</div>
</section>

'''
    tools_nav = [("timeline", "Timeline"), ("compare", "Comparison charts"), ("sources", "Primary sources"), ("saq", "Short answer practice"), ("bigpicture", "Big picture questions")]
    if versions: tools_nav.append(("tests", "Practice tests"))
    tools_nav += [("terms", "Key terms and flashcards"), ("quiz", "Quiz")]

    toc = ['<div class="toc-group" style="--c: var(--ink)"><p class="toc-group-name">Start here</p><ul><li><a href="#overview" data-id="overview">The big picture</a></li></ul></div>']
    for name, tok, g in GROUPS:
        lis = ''.join(f'<li><a href="#{i}" data-id="{i}">{esc(SECTIONS[i]["nav"])}</a></li>' for i in g)
        toc.append(f'<div class="toc-group" style="--c: var(--{tok})"><p class="toc-group-name">{esc(name)}</p><ul>{lis}</ul></div>')
    lis = ''.join(f'<li><a href="#{i}" data-id="{i}">{esc(n)}</a></li>' for i, n in tools_nav)
    toc.append(f'<div class="toc-group" style="--c: var(--muted)"><p class="toc-group-name">Study tools</p><ul>{lis}</ul></div>')

    routes = []
    for href, tok, name, stops in tools.ROUTES:
        st = ''.join(f'<span class="stop"><span class="stop-label">{esc(s)}</span></span>' for s in stops)
        routes.append(f'<a class="route" href="#{href}" style="--c: var(--{tok})"><span class="route-name">{esc(name)}</span><span class="stops" style="--n:{len(stops)}">{st}</span></a>')

    def section(i, tok):
        s = SECTIONS[i]
        paras = ''.join(f'<p>{md(p)}</p>' for p in s['paras'])
        kp = ''.join(f'<li>{md(k)}</li>' for k in s['keys'])
        mqs = ''.join(f'<details class="mq"><summary><span class="skill">{esc(sk)}</span><span class="mq-q">{esc(q)}</span></summary><p>{md(a)}</p></details>' for sk, q, a in s['mqs'])
        return f'''<section class="entry" id="{i}" style="--c: var(--{tok})">
  <div class="entry-head">
    <h2><span class="marker" aria-hidden="true"></span>{esc(s["title"])}</h2>
    <button type="button" class="review" data-review="{i}" aria-pressed="false">Mark as reviewed</button>
  </div>
  <div class="prose">{paras}</div>
  <div class="keypoints"><h3>Key points</h3><ul>{kp}</ul></div>
  <div class="margin-qs"><h3>Margin questions</h3>
    <p class="note">Answer each one in your head or out loud, then open it to check.</p>{mqs}</div>
</section>'''

    timeline = ''.join(f'<li style="--c: var(--{tok})"><span class="yr">{esc(y)}</span><span class="ev"><a href="#{a}">{esc(t)}</a></span></li>' for y, tok, t, a in tools.TIMELINE)
    legend = ''.join(f'<span style="--c: var(--{tok})">{esc(n)}</span>' for n, tok, _ in GROUPS if tok != 'debate')

    tables = []
    for title, note, heads, rows in tools.TABLES:
        th = ''.join(f'<th scope="col">{esc(h)}</th>' for h in heads)
        trs = ''.join('<tr><th scope="row">' + esc(r[0]) + '</th>' + ''.join(f'<td>{esc(c)}</td>' for c in r[1:]) + '</tr>' for r in rows)
        tables.append(f'<h3>{esc(title)}</h3><p class="note">{esc(note)}</p><div class="table-wrap" tabindex="0" role="region" aria-label="{attr(title)}"><table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>')

    sources = []
    for label, title, meta, summary, qs in tools.SOURCES:
        mq = ''.join(f'<details class="mq"><summary><span class="mq-q">{esc(q)}</span></summary><p>{esc(a)}</p></details>' for q, a in qs)
        sources.append(f'<div class="source"><p class="src-meta">{esc(label)} &middot; {esc(meta)}</p><h3>{esc(title)}</h3><p>{esc(summary)}</p>{mq}</div>')

    saqs = []
    for title, parts in tools.SAQS:
        lis = ''.join(f'<li><span class="part">{"abc"[k]}.</span><div><p>{esc(p)}</p><details class="sample"><summary>Show a sample answer</summary><p>{esc(a)}</p></details></div></li>' for k, (p, a) in enumerate(parts))
        saqs.append(f'<div class="saq"><h3>{esc(title)}</h3><ol class="parts">{lis}</ol></div>')
    wps = []
    for n, (skill, prompt, pts, model, score) in enumerate(tools.WRITE):
        wps.append(f'''<div class="wp">
  <p class="wp-prompt"><span class="skill">{esc(skill)}</span> {esc(prompt)} <span class="pts">{pts} points</span></p>
  <label class="sr-only" for="wp{n}">Your answer</label>
  <textarea id="wp{n}" data-write="{n}" rows="4" placeholder="Write your answer here. It stays saved in this browser."></textarea>
  <details class="sample"><summary>Show a model answer</summary><p>{esc(model)}</p></details>
  <details class="sample"><summary>Show how it's scored</summary><p>{esc(score)}</p></details>
</div>''')
    bigp = ''.join(f'<details class="mq"><summary><span class="mq-q">{esc(q)}</span></summary><p>{esc(a)}</p></details>' for q, a in tools.BIGPICTURE)
    overview = ''.join(f'<p>{md(p)}</p>' for p in tools.OVERVIEW)
    themes = ''.join(f'<li>{md(t)}</li>' for t in tools.THEMES)
    body = '\n'.join(section(i, tok) for _, tok, g in GROUPS for i in g)
    nums = chapter_nums(num)

    page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{attr(M["description"])}">
<title>Chapter {num}: {esc(M["short"])} | AP World History study site</title>
<link rel="stylesheet" href="assets/site.css">
<script>try{{var t=JSON.parse(localStorage.getItem('apw.theme'));if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
</head>
<body data-chapter="{ch}">
<div class="layout">
<aside class="sidebar">
  <button type="button" class="menu-btn" aria-expanded="false" aria-controls="toc">Chapter {num} contents <span aria-hidden="true">&#9662;</span></button>
  <nav class="toc-inner" id="toc" aria-label="Chapter sections">
    <div class="site-nav">
      <a class="home-link" href="index.html">&larr; All chapters</a>
      {switcher(num, nums)}
      <button type="button" class="theme-btn">Dark mode</button>
    </div>
    <p class="toc-title">Chapter {num}</p>
    <p class="toc-progress" id="progress"></p>
    {''.join(toc)}
  </nav>
</aside>
<main>
<div class="column">
<header class="hero">
  <h1>{esc(M["title"])}</h1>
  <p class="lede">{esc(M["lede"])}</p>
  <figure class="routes">
    {''.join(routes)}
    <figcaption>The strands of this chapter. Select one to jump to its section.</figcaption>
  </figure>
  <p class="howto">Work through it in order: read a section's summary, try its margin questions before opening the answers, and mark it as reviewed. Then use the timeline, comparison charts, primary sources, and short answer practice, drill the key terms as flashcards, and finish with the quiz.</p>
</header>

<section class="block" id="overview">
  <h2>The big picture</h2>
  <div class="prose">{overview}</div>
  <h3>Themes to remember</h3>
  <ul class="themes">{themes}</ul>
</section>

{body}

<section class="block" id="timeline">
  <h2>Timeline</h2>
  <p>The chapter's landmarks in order. Each event links to the section that explains it.</p>
  <p class="legend">{legend}</p>
  <ol class="timeline">{timeline}</ol>
</section>

<section class="block" id="compare">
  <h2>Comparison charts</h2>
  <p>Short answer and essay questions love comparisons. Each row gives you a specific piece of evidence to use.</p>
  {''.join(tables)}
</section>

<section class="block" id="sources">
  <h2>Primary sources</h2>
  <p>The chapter's Working with Evidence sources and Historians' Voices, summarized. Source each one with HIPP (historical situation, intended audience, point of view, purpose) before opening the answers.</p>
  {''.join(sources)}
</section>

<section class="block" id="saq">
  <h2>Short answer practice</h2>
  <p>On the exam, each SAQ part is worth one point, and you have about 13 minutes per question. Part a usually asks you to <strong>identify</strong> (one accurate sentence); parts b and c ask you to <strong>explain</strong>. For an explain question, use ACE:</p>
  <ol class="formula">
    <li><strong>Answer</strong> the question directly in your first sentence.</li>
    <li><strong>Cite</strong> specific evidence from the chapter: a name, place, group, date, or policy.</li>
    <li><strong>Explain</strong> how the evidence proves your answer, using words like "because" or "which led to."</li>
  </ol>
  <p>Write your own answer before opening each sample.</p>
  {''.join(saqs)}
  <h3>More written practice</h3>
  <p class="note">Longer prompts with scoring guides. Your answers save in this browser so you can come back to them.</p>
  {''.join(wps)}
</section>

<section class="block" id="bigpicture">
  <h2>Big picture questions</h2>
  <p>These pull the whole chapter together. Outline an answer, then compare it with the suggested points.</p>
  {bigp}
</section>

{tests_html}<section class="block" id="terms">
  <h2>Key terms</h2>
  <p class="note">Switch to Flashcards to drill them. Cards you mark "got it" are remembered in this browser.</p>
  <label class="sr-only" for="term-search">Search key terms</label>
  <input class="search" id="term-search" type="search" placeholder="{attr(M["search"])}">
  <p class="term-count" id="term-count" aria-live="polite"></p>
  <dl class="terms" id="term-list"></dl>
</section>

{QUIZ_HTML}
</div>
</main>
</div>
<script src="assets/{ch}-data.js"></script>
<script src="assets/app.js"></script>
</body>
</html>
'''
    with open(os.path.join(ROOT, f'{ch}.html'), 'w') as f: f.write(page)

    meta = {"num": num, "title": M["title"], "href": f"{ch}.html", "sections": ids}
    data = [f'/* Chapter {num} data: quiz questions, key terms, and quiz topics. Generated by tools/build_chapter.py. */',
            'window.CHAPTER_DATA = window.CHAPTER_DATA || {};', f'window.CHAPTER_DATA.{ch} = {{',
            '  meta: ' + json.dumps(meta, ensure_ascii=False) + ',',
            '  quiz: ' + json.dumps(quiz.QUIZ, ensure_ascii=False) + ',',
            '  terms: ' + json.dumps(quiz.TERMS, ensure_ascii=False) + ',',
            '  topics: ' + json.dumps(quiz.TOPICS, ensure_ascii=False) + ',']
    match = getattr(quiz, 'MATCH', None)
    if match:
        for s in match:
            if s.get('terms'): continue
            left = [p[0] for p in s['pairs']]; right = [p[1] for p in s['pairs']]
            assert len(set(left)) == len(left) and len(set(right)) == len(right), f'Matching set "{s["id"]}" has a repeated item'
        data.append('  match: ' + json.dumps(match, ensure_ascii=False) + ',')
    data.append('};')
    with open(os.path.join(ROOT, 'assets', f'{ch}-data.js'), 'w') as f: f.write('\n'.join(data) + '\n')

    sync_site(num, M)
    print(f'Built {ch}.html: {len(ids)} sections, {len(quiz.QUIZ)} questions, {len(quiz.TERMS)} terms, {len(tools.WRITE)} written prompts.')

def sync_site(num, M):
    """Put every chapter in each page's switcher, and give the hub a card and data script for this chapter."""
    nums = chapter_nums(num)
    for n in nums:
        p = os.path.join(ROOT, f'ch{n}.html')
        s = open(p).read()
        s2 = re.sub(r'<div class="ch-switch" aria-label="Chapters">.*?</div>', switcher(n, nums), s, count=1, flags=re.S)
        if s2 != s: open(p, 'w').write(s2)
    p = os.path.join(ROOT, 'index.html')
    s = open(p).read()
    ch = f'ch{num}'
    if f'data-card="{ch}"' not in s:
        strands = ''.join(f'<span>{esc(x)}</span>' for x in M['card_strands'])
        card = f'''  <a class="ch-card" href="{ch}.html" data-card="{ch}" style="--c: var(--{M["card_color"]})">
    <span class="num">Chapter {num}</span>
    <h2>{esc(M["title"])}</h2>
    <p>{esc(M["card_blurb"])}</p>
    <div class="strands">{strands}</div>
    <div class="meter" aria-hidden="true"><span></span></div>
    <div class="stats"></div>
  </a>
'''
        i = s.index('<div class="cards">')
        j = s.index('\n</div>', i)
        s = s[:j + 1] + card + s[j + 1:]
    tag = f'<script src="assets/{ch}-data.js"></script>'
    if tag not in s:
        s = s.replace('<script src="assets/app.js"></script>', tag + '\n<script src="assets/app.js"></script>', 1)
    open(p, 'w').write(s)

QUIZ_HTML = '''<section class="block" id="quiz">
  <h2>Quiz</h2>
  <p>Multiple choice and typed questions on every section of the chapter. Pick topics, then go. Questions you miss are saved so you can practice them again later.</p>
  <div class="quiz">
    <div id="q-setup">
      <fieldset>
        <legend>Topics</legend>
        <div class="chips" id="q-topics"></div>
        <div class="row" style="margin-top:.6rem">
          <button type="button" class="btn ghost small" id="q-all">Select all</button>
          <button type="button" class="btn ghost small" id="q-none">Clear all</button>
        </div>
      </fieldset>
      <div class="row" style="margin-bottom:1.25rem">
        <label>Questions <select id="q-count"><option value="10">10</option><option value="20" selected>20</option><option value="40">40</option><option value="all">All</option></select></label>
        <label><input type="checkbox" id="q-typed" checked> Include typed answers</label>
      </div>
      <div class="row">
        <button type="button" class="btn" id="q-start">Start quiz</button>
        <span class="note" id="q-available" style="margin:0"></span>
      </div>
      <p class="note" id="q-best" style="margin-top:.75rem"></p>
    </div>

    <div id="q-play" hidden>
      <div class="q-meta"><span id="q-pos"></span><span id="q-score"></span></div>
      <div class="q-bar"><span id="q-bar"></span></div>
      <a class="q-topic" id="q-topic" href="#"></a>
      <p class="q-text" id="q-text"></p>
      <div id="q-answer"></div>
      <div class="row">
        <button type="button" class="btn ghost small" id="q-hint-btn">Show hint</button>
        <button type="button" class="btn ghost small" id="q-quit">End quiz</button>
      </div>
      <p class="hint" id="q-hint" hidden></p>
      <div class="feedback" id="q-feedback" aria-live="polite"></div>
      <button type="button" class="btn" id="q-next" hidden>Next question</button>
    </div>

    <div id="q-done" hidden>
      <p class="score-big" id="q-final"></p>
      <p id="q-final-detail" style="margin:0"></p>
      <p class="note" id="q-best-done"></p>
      <h3 id="q-missed-head"></h3>
      <ul class="missed" id="q-missed"></ul>
      <div class="row">
        <button type="button" class="btn" id="q-retry">Retry missed questions</button>
        <button type="button" class="btn ghost" id="q-new">Start a new quiz</button>
      </div>
    </div>
  </div>
</section>'''

if __name__ == '__main__':
    build(int(sys.argv[1]))
