"""Build printable practice tests that copy the class's unit-test format.

    python3 tools/build_tests.py 8

reads tools/chapters/ch8_tests.py and writes, for each version (A, B, C, ...):
    practice/ch8-test-A.pdf       the test
    practice/ch8-test-A-key.pdf   the answer key
The PDFs are printed by headless Google Chrome from generated HTML.

Format (from the class's Chapter 5 and 6 tests): "Multiple Choice / Identify the
choice that best completes the statement or answers the question.", 29 questions
with choices a-d and an answer blank, #29 a textbook map question; then "Short
Answer" questions 30-36 (a version may have fewer, such as 3 at easy, moderate,
and difficult levels). Every page has "Name:" and "ID: <version>". The key lists
ANS / PTS / DIF / REF / OBJ / BLM for each question, and for short answers
"Answer would ideally include:" with bullet points.
"""
import html, importlib, os, random, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'chapters'))
from quizcheck import check_quiz

CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
LETTERS = 'abcd'
esc = lambda s: html.escape(s, quote=False)

def assign(version, items):
    """Give each multiple-choice item a choice order. Right answers are spread
    evenly over a-d, never three in a row, and the same every build."""
    rng = random.Random('apworld-' + version)
    fixed = {i: it['ordered'].index(it['answer']) for i, it in enumerate(items) if it['ordered']}
    n = len(items); target = [n // 4 + (1 if k < n % 4 else 0) for k in range(4)]
    for k in fixed.values(): target[k] -= 1
    free = [k for k in range(4) for _ in range(max(target[k], 0))]
    while True:
        rng.shuffle(free)
        seq, it_free = [], iter(free)
        for i in range(n): seq.append(fixed[i] if i in fixed else next(it_free))
        if all(not (seq[i] == seq[i + 1] == seq[i + 2]) for i in range(n - 2)): break
    out = []
    for it, k in zip(items, seq):
        if it['ordered']:
            choices = list(it['ordered'])
        else:
            wrong = list(it['wrong']); rng.shuffle(wrong)
            choices = wrong[:k] + [it['answer']] + wrong[k:]
        out.append(dict(it, choices=choices, key=LETTERS[choices.index(it['answer'])]))
    return out

STYLE = '''
@page { size: letter; margin: 0.95in 0.85in 0.75in;
  @top-left { content: %(name)s; font: 11pt "Times New Roman", serif; vertical-align: middle; }
  @top-right { content: "ID: %(ver)s"; font: bold 11pt "Times New Roman", serif; vertical-align: middle; }
  @bottom-center { content: counter(page); font: 10pt "Times New Roman", serif; } }
* { box-sizing: border-box; }
body { margin: 0; color: #000; font: 12pt/1.32 "Times New Roman", Times, serif; }
.title { font-weight: bold; font-size: 11pt; margin: 0 0 14pt; }
.sec { font-weight: bold; font-size: 12.5pt; margin: 0; }
.instr { font-style: italic; margin: 0 0 14pt; }
.q { display: grid; grid-template-columns: 0.55in 0.38in 1fr; column-gap: 0; margin: 0 0 13pt; break-inside: avoid; }
.blank { border-bottom: 1px solid #000; height: 1.15em; margin-right: 8pt; }
.num { text-align: right; padding-right: 7pt; }
.choices { list-style: none; margin: 2pt 0 0; padding: 0; }
.choices li { display: grid; grid-template-columns: 0.3in 1fr; }
.sa { display: grid; grid-template-columns: 0.38in 1fr; margin: 0 0 12pt; break-inside: avoid; }
.sa-head { margin-top: 18pt; }
.note { font-size: 10.5pt; font-style: italic; margin: 18pt 0 0; }
/* key */
.k { margin: 0 0 9pt; break-inside: avoid; }
.k .row { display: grid; grid-template-columns: 0.4in 1fr; }
.k .meta span { display: inline-block; min-width: 1.05in; }
.k .ans-text { font-style: italic; }
.k .ind { padding-left: 0.4in; }
.k ul { margin: 3pt 0 4pt; padding-left: 0.75in; }
.k li { margin: 1pt 0; }
.k .ideal { font-style: italic; padding-left: 0.4in; margin-top: 2pt; }
.k-sec { font-weight: bold; font-size: 12.5pt; margin: 6pt 0 10pt; }
'''

def page(ver, body, name=True):
    css = STYLE % {'ver': ver, 'name': '"Name: ______________________________"' if name else 'none'}
    return f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{body}</body></html>'

def test_html(num, ver, mcs, sas):
    out = [f'<p class="title">AP World History: Chapter {num} Practice Test, Version {ver}</p>',
           '<p class="sec">Multiple Choice</p>',
           '<p class="instr">Identify the choice that best completes the statement or answers the question.</p>']
    for i, it in enumerate(mcs, 1):
        lis = ''.join(f'<li><span>{L}.</span><span>{esc(c)}</span></li>' for L, c in zip(LETTERS, it['choices']))
        out.append(f'<div class="q"><span class="blank"></span><span class="num">{i}.</span><div>{esc(it["stem"])}<ol class="choices">{lis}</ol></div></div>')
    head = '<p class="sec sa-head">Short Answer</p><p class="instr">Answer each question in complete sentences, using specific evidence from the chapter.</p>'
    for j, s in enumerate(sas, len(mcs) + 1):
        q = f'<div class="sa"><span>{j}.</span><span>{esc(s["q"])}</span></div>'
        # the heading stays on the same page as the first question
        out.append(f'<div style="break-inside: avoid">{head}{q}</div>' if j == len(mcs) + 1 else q)
    return page(ver, ''.join(out))

def key_html(num, ver, mcs, sas, mod):
    ref = lambda sec: f'{mod.CHAPTER_REF} | {mod.SECTIONS[sec][0]}'
    out = [f'<p class="title">AP World History: Chapter {num} Practice Test, Version {ver}: Answer Key</p>',
           '<p class="k-sec">MULTIPLE CHOICE</p>']
    for i, it in enumerate(mcs, 1):
        out.append(f'''<div class="k"><div class="row"><span>{i}.</span><div class="meta"><span>ANS: {it["key"].upper()}</span><span>PTS: 1</span><span>DIF: {it["dif"]}</span></div></div>
<div class="ind ans-text">{esc(it["answer"])}</div>
<div class="ind">REF: {esc(ref(it["sec"]))}</div>
<div class="ind">OBJ: {esc(mod.SECTIONS[it["sec"]][1])} &nbsp; BLM: Bloom’s Level: {it["blm"]}</div></div>''')
    for j, s in enumerate(sas, len(mcs) + 1):
        pts = ''.join(f'<li>{esc(p)}</li>' for p in s['points'])
        # the section heading sits inside the first answer so it never ends up alone at the bottom of a page
        head = '<p class="k-sec" style="margin-top:16pt">SHORT ANSWER</p>' if j == len(mcs) + 1 else ''
        out.append(f'''<div class="k">{head}<div class="row"><span>{j}.</span><span>ANS:</span></div>
<div class="ideal">Answer would ideally include:</div><ul>{pts}</ul>
<div class="ind meta"><span>PTS: 1</span><span>DIF: {s.get("dif", "Moderate")}</span></div>
<div class="ind">REF: {esc(ref(s["sec"]))}</div>
<div class="ind">OBJ: {esc(mod.SECTIONS[s["sec"]][1])} &nbsp; BLM: Bloom’s Level: {s.get("blm", "Understanding")}</div></div>''')
    return page(ver, ''.join(out), name=False)

def to_pdf(html_text, out_path):
    with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False) as f:
        f.write(html_text); src = f.name
    try:
        subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                        f'--print-to-pdf={out_path}', 'file://' + src], check=True, capture_output=True, timeout=120)
    finally:
        os.unlink(src)

def build(num):
    mod = importlib.import_module(f'ch{num}_tests')
    outdir = os.path.join(ROOT, 'practice'); os.makedirs(outdir, exist_ok=True)
    stems = {}
    for ver, v in mod.VERSIONS.items():
        mcs, sas = v['mc'], v['sa']
        assert len(mcs) == 29 and 1 <= len(sas) <= 7, (ver, len(mcs), len(sas))
        for it in mcs:
            assert it['sec'] in mod.SECTIONS, it['sec']
            assert it['ordered'] or len(it['wrong']) == 3, it['stem']
            assert stems.setdefault(it['stem'], ver) == ver, f'Question repeated in versions {stems[it["stem"]]} and {ver}: {it["stem"]}'
        assert 'Map 8.' in mcs[-1]['stem'] or 'Map ' in mcs[-1]['stem'], 'Question 29 should be a map question'
        ok, report = check_quiz([dict(type='mc', q=it['stem'], answer=it['answer'], wrong=it['wrong']) for it in mcs if not it['ordered']])
        print(f'Version {ver}: {report}')
        if not ok and '--force' not in sys.argv:
            sys.exit(f'Version {ver} failed the answer-length check.')
        placed = assign(ver, mcs)
        counts = {L: sum(1 for it in placed if it['key'] == L) for L in LETTERS}
        print(f'  answer letters: {counts}')
        to_pdf(test_html(num, ver, placed, sas), os.path.join(outdir, f'ch{num}-test-{ver}.pdf'))
        to_pdf(key_html(num, ver, placed, sas, mod), os.path.join(outdir, f'ch{num}-test-{ver}-key.pdf'))
    print('Wrote', ', '.join(sorted(f for f in os.listdir(outdir) if f.startswith(f'ch{num}-'))))

if __name__ == '__main__':
    build(int(sys.argv[1]))
