/* AP World History study site: shared behavior for chapter pages and the hub.
   A chapter page sets <body data-chapter="ch7"> and loads assets/ch7-data.js first.
   The hub sets <body data-page="hub"> and loads every chapter's data file. */
(function(){
'use strict';

const store = {
  get(k, d){ try { const v = localStorage.getItem(k); return v === null ? d : JSON.parse(v); } catch(e){ return d; } },
  set(k, v){ try { localStorage.setItem(k, JSON.stringify(v)); } catch(e){} }
};
const $ = (s, r=document) => r.querySelector(s);
const $$ = (s, r=document) => Array.from(r.querySelectorAll(s));
const el = (tag, attrs={}, text) => { const e = document.createElement(tag); for (const [k,v] of Object.entries(attrs)) { if (k === 'class') e.className = v; else e.setAttribute(k, v); } if (text !== undefined) e.textContent = text; return e; };
function shuffle(a){ a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
function norm(s){ return (s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[’']/g, '').replace(/[^a-z0-9]+/g, ' ').trim(); }
function hash(s){ let h = 5381; for (let i = 0; i < s.length; i++) h = ((h << 5) + h + s.charCodeAt(i)) | 0; return (h >>> 0).toString(36); }
const DATA = window.CHAPTER_DATA || {};
const qid = (ch, q) => ch + ':' + hash(q.q);

/* ---------- theme toggle ---------- */
function initTheme(){
  const btn = $('.theme-btn'); if (!btn) return;
  const root = document.documentElement;
  const sysDark = () => window.matchMedia && matchMedia('(prefers-color-scheme: dark)').matches;
  const current = () => root.dataset.theme || (sysDark() ? 'dark' : 'light');
  const paint = () => { const dark = current() === 'dark'; btn.textContent = dark ? 'Light mode' : 'Dark mode'; btn.setAttribute('aria-pressed', dark); };
  btn.addEventListener('click', () => { root.dataset.theme = current() === 'dark' ? 'light' : 'dark'; store.set('apw.theme', root.dataset.theme); paint(); });
  paint();
}

/* ---------- missed questions, shared across every chapter ---------- */
const missedStore = {
  all(){ return new Set(store.get('apw.missed', [])); },
  mark(id, wrong){ const s = this.all(); wrong ? s.add(id) : s.delete(id); store.set('apw.missed', [...s]); }
};

/* ---------- Blooket export ----------
   Turns the questions picked in the quiz setup into Blooket's spreadsheet
   import format: a title row, a header row, then one question per row with up
   to four answers, a time limit, and the number of the correct answer.
   Blooket only has multiple choice in this format, so typed questions get
   three wrong answers borrowed from other typed answers in the same section
   (then the same chapter). */
const BLOOKET_HEAD = ['Question #', 'Question Text', 'Answer 1', 'Answer 2', 'Answer 3 \n(Optional)', 'Answer 4 \n(Optional)', 'Time Limit (sec) \n(Max: 300 Seconds)', 'Correct Answer(s) \n(Only Include Answer #)'];
const JSZIP_URL = 'https://cdn.jsdelivr.net/npm/jszip@3.10.1/dist/jszip.min.js';
const JSZIP_SRI = 'sha384-+mbV2IY1Zk/X1p/nWllGySJSUN8uMs+gUAN10Or95UBH0fpj6GfKgPmgC5EXieXG';

function blooketRows(items, all, seconds){
  const typedPool = all.filter(q => q.type !== 'mc');
  return items.map((q, i) => {
    let wrong = q.wrong;
    if (q.type !== 'mc') {
      // Prefer answers to questions of the same kind ("Who..." answers are people),
      // then the same section, then anything else in the chapter.
      const taken = new Set([norm(q.answer)]), picks = [];
      const kind = x => norm(x.q).split(' ')[0];
      const rank = o => (kind(o) === kind(q) ? 0 : 2) + (o.section === q.section ? 0 : 1);
      const cands = shuffle(typedPool.filter(o => o._ch === q._ch && o !== q)).sort((a, b) => rank(a) - rank(b));
      for (const o of cands) {
        const k = norm(o.answer);
        if (taken.has(k)) continue;
        taken.add(k); picks.push(o.answer);
        if (picks.length === 3) break;
      }
      wrong = picks;
    }
    const answers = shuffle([q.answer, ...wrong]);
    while (answers.length < 4) answers.push('');
    return [i + 1, q.q, ...answers, seconds, answers.indexOf(q.answer) + 1];
  });
}
function csvCell(v){ const s = String(v); return /[",\n\r]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s; }
function blooketCSV(rows){
  const lines = [['Blooket\nImport Template', '', '', '', '', '', '', ''], BLOOKET_HEAD, ...rows];
  return lines.map(r => r.map(csvCell).join(',')).join('\r\n') + '\r\n';
}
function saveFile(name, blob){
  const url = URL.createObjectURL(blob);
  const a = el('a', {href: url, download: name});
  document.body.append(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 2000);
}
function loadJSZip(){
  if (window.JSZip) return Promise.resolve(window.JSZip);
  return new Promise((ok, fail) => {
    const s = el('script', {src: JSZIP_URL, integrity: JSZIP_SRI, crossorigin: 'anonymous'});
    s.onload = () => ok(window.JSZip); s.onerror = () => fail(new Error('Could not load the spreadsheet library.'));
    document.head.append(s);
  });
}
const xmlEsc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
/* Fill a copy of Blooket's own Excel template (kept in assets/) so the logo and formatting survive. */
async function blooketXLSX(rows){
  const JSZip = await loadJSZip();
  const res = await fetch('assets/blooket-template.xlsx');
  if (!res.ok) throw new Error('Could not load the Blooket template.');
  const zip = await JSZip.loadAsync(await res.arrayBuffer());
  const path = 'xl/worksheets/sheet1.xml';
  let xml = await zip.file(path).async('string');
  const STYLE = ['11', '12', '12', '12', '12', '12', '14', '14'];
  const cell = (ref, s, v) => v === '' ? `<c r="${ref}" s="${s}"/>`
    : typeof v === 'number' ? `<c r="${ref}" s="${s}"><v>${v}</v></c>`
    : `<c r="${ref}" s="${s}" t="inlineStr"><is><t xml:space="preserve">${xmlEsc(v)}</t></is></c>`;
  const rowXml = (r, vals) => `<row r="${r}" spans="1:12">` + vals.map((v, k) => cell('ABCDEFGH'[k] + r, STYLE[k], v)).join('')
    + `<c r="I${r}" s="4"/><c r="J${r}" s="4"/><c r="K${r}" s="4"/><c r="L${r}" s="5"/></row>`;
  const mine = new Map(rows.map((vals, i) => [i + 3, rowXml(i + 3, vals)]));
  let last = 0;
  xml = xml.replace(/<sheetData>([\s\S]*)<\/sheetData>/, (_, body) => {
    const kept = [];
    body.replace(/<row r="(\d+)"[^>]*?(?:\/>|>[\s\S]*?<\/row>)/g, (m, r) => {
      r = Number(r); last = Math.max(last, r);
      kept.push(mine.has(r) ? mine.get(r) : m); mine.delete(r); return '';
    });
    mine.forEach(x => kept.push(x));
    return '<sheetData>' + kept.join('') + '</sheetData>';
  });
  xml = xml.replace(/<dimension ref="[^"]*"\/>/, `<dimension ref="A1:L${Math.max(last, rows.length + 2)}"/>`);
  zip.file(path, xml);
  return zip.generateAsync({type: 'blob', compression: 'DEFLATE', mimeType: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'});
}
async function copyText(text){
  try { await navigator.clipboard.writeText(text); return true; }
  catch (e) {
    const t = el('textarea', {style: 'position:fixed;opacity:0'}); t.value = text; document.body.append(t); t.select();
    let ok = false; try { ok = document.execCommand('copy'); } catch (e2) {} t.remove(); return ok;
  }
}
function initBlooket(opts, pool){
  const setup = $('#q-setup'); if (!setup) return null;
  const box = el('details', {class: 'export'});
  const sum = el('summary', {}, 'Export to Blooket');
  const intro = el('p', {}, 'Turn the topics you picked above into a Blooket question set. Typed-answer questions are included only if "Include typed answers" is checked; they become multiple choice, using other answers from the chapter as the wrong choices.');
  const timeLab = el('label', {}, 'Time per question ');
  const time = el('select', {id: 'bk-time'});
  [10, 20, 30, 45, 60, 90].forEach(s => { const o = el('option', {value: s}, s + ' seconds'); if (s === 20) o.selected = true; time.append(o); });
  timeLab.append(time);
  const row = el('div', {class: 'row'});
  const bCSV = el('button', {type: 'button', class: 'btn small'}, 'Download CSV for Blooket');
  const bXLSX = el('button', {type: 'button', class: 'btn ghost small'}, 'Download Excel template');
  const bCopy = el('button', {type: 'button', class: 'btn ghost small'}, 'Copy rows');
  row.append(bCSV, bXLSX, bCopy);
  const status = el('p', {class: 'note', 'aria-live': 'polite'});
  const steps = el('ol', {class: 'formula note'});
  ['In Blooket, choose Create a set, then CSV Import (or Spreadsheet Import on a set you are editing).',
   'Upload the CSV you downloaded here. Check the questions, then save the set.',
   'Want to edit first? Open the Excel template, make changes, then save or download it as .csv and upload that. To use your own copy of the template instead, choose Copy rows and paste into cell A3.'
  ].forEach(t => steps.append(el('li', {}, t)));
  const timeRow = el('div', {class: 'row'}); timeRow.append(timeLab);
  box.append(sum, intro, timeRow, row, status, steps);
  setup.append(box);

  const base = opts.exportName || 'apworld';
  const rows = () => {
    const items = pool();
    return blooketRows(items, opts.questions, Number(time.value));
  };
  const say = t => { status.textContent = t; };
  const empty = () => { say('Pick at least one topic first.'); };
  bCSV.addEventListener('click', () => {
    const r = rows(); if (!r.length) return empty();
    saveFile(base + '-blooket.csv', new Blob([blooketCSV(r)], {type: 'text/csv;charset=utf-8'}));
    say('Downloaded ' + base + '-blooket.csv with ' + r.length + ' questions.');
  });
  bXLSX.addEventListener('click', async () => {
    const r = rows(); if (!r.length) return empty();
    bXLSX.disabled = true; say('Building the spreadsheet…');
    try { saveFile(base + '-blooket.xlsx', await blooketXLSX(r)); say('Downloaded ' + base + '-blooket.xlsx with ' + r.length + ' questions. Save it as .csv before uploading to Blooket.'); }
    catch (e) { say(e.message + ' Use the CSV download instead.'); }
    finally { bXLSX.disabled = false; }
  });
  bCopy.addEventListener('click', async () => {
    const r = rows(); if (!r.length) return empty();
    const ok = await copyText(r.map(x => x.join('\t')).join('\n'));
    say(ok ? 'Copied ' + r.length + ' rows. Paste them into cell A3 of the Blooket template.' : 'Your browser blocked copying. Use a download instead.');
  });
  return { update(n){ [bCSV, bXLSX, bCopy].forEach(b => b.disabled = n === 0); say(''); } };
}

/* ---------- quiz ---------- */
/* opts.questions: [{...q, _id, _ch}]
   opts.groups:    [{name, chips:[{value, label}]}]  (name may be empty)
   opts.chipOf(q): chip value a question belongs to
   opts.topicOf(q): {label, href} used for the "review" links
   opts.bestKey:   storage key for the best score
   opts.exportName: file name prefix for Blooket exports */
function initQuiz(opts){
  const vSetup = $('#q-setup'), vPlay = $('#q-play'), vDone = $('#q-done');
  if (!vSetup) return;
  const chipBox = $('#q-topics');
  const counts = {};
  opts.questions.forEach(q => { const k = opts.chipOf(q); counts[k] = (counts[k] || 0) + 1; });
  opts.groups.forEach(g => {
    const wrap = g.name ? el('div', {class: 'chip-group'}) : null;
    if (wrap) wrap.append(el('p', {class: 'chip-group-name'}, g.name));
    const box = el('div', {class: 'chips'});
    g.chips.forEach(c => {
      const lab = el('label', {class: 'chip'});
      const input = el('input', {type: 'checkbox', value: c.value}); input.checked = true;
      lab.append(input, el('span', {}, c.label + ' (' + (counts[c.value] || 0) + ')'));
      box.append(lab);
    });
    if (wrap) { wrap.append(box); chipBox.append(wrap); } else chipBox.append(...box.childNodes);
  });
  if (opts.groups.some(g => g.name)) chipBox.classList.remove('chips');
  const topicBoxes = $$('input[type=checkbox]', chipBox);

  // "practice what you missed" button lives next to Start
  const startBtn = $('#q-start');
  const missBtn = el('button', {type: 'button', class: 'btn ghost', id: 'q-missed-start'});
  startBtn.after(missBtn);

  $('#q-all').addEventListener('click', () => { topicBoxes.forEach(b => b.checked = true); updatePool(); });
  $('#q-none').addEventListener('click', () => { topicBoxes.forEach(b => b.checked = false); updatePool(); });
  topicBoxes.forEach(b => b.addEventListener('change', updatePool));
  $('#q-typed').addEventListener('change', updatePool);

  function poolFromSetup(){
    const keys = new Set(topicBoxes.filter(b => b.checked).map(b => b.value));
    const typed = $('#q-typed').checked;
    return opts.questions.filter(q => keys.has(opts.chipOf(q)) && (typed || q.type === 'mc'));
  }
  function missedPool(){ const m = missedStore.all(); return poolFromSetup().filter(q => m.has(q._id)); }
  function updatePool(){
    const n = poolFromSetup().length, m = missedPool().length;
    $('#q-available').textContent = n ? n + ' questions available' : 'Pick at least one topic to start.';
    startBtn.disabled = n === 0;
    missBtn.textContent = 'Practice missed (' + m + ')';
    missBtn.hidden = m === 0;
    if (exporter) exporter.update(n);
  }
  const exporter = initBlooket(opts, poolFromSetup);
  updatePool();
  function showBest(){ const b = store.get(opts.bestKey, null); $('#q-best').textContent = b === null ? '' : 'Your best score so far: ' + b + '%'; }
  showBest();

  let S = null;
  function startQuiz(items){
    S = { items, i: 0, score: 0, log: [] };
    vSetup.hidden = true; vDone.hidden = true; vPlay.hidden = false;
    renderQ();
    $('#quiz').scrollIntoView({block: 'start'});
  }
  startBtn.addEventListener('click', () => {
    const pool = shuffle(poolFromSetup()); const count = $('#q-count').value;
    startQuiz(count === 'all' ? pool : pool.slice(0, Number(count)));
  });
  missBtn.addEventListener('click', () => startQuiz(shuffle(missedPool())));

  function renderQ(){
    const q = S.items[S.i], t = opts.topicOf(q);
    $('#q-pos').textContent = 'Question ' + (S.i + 1) + ' of ' + S.items.length;
    $('#q-score').textContent = 'Score: ' + S.score;
    $('#q-bar').style.width = (S.i / S.items.length * 100) + '%';
    const topic = $('#q-topic'); topic.textContent = t.label; topic.href = t.href;
    $('#q-text').textContent = q.q;
    const area = $('#q-answer'); area.textContent = '';
    $('#q-hint').hidden = true; $('#q-hint').textContent = q.hint || '';
    $('#q-hint-btn').hidden = !q.hint; $('#q-hint-btn').disabled = false;
    const fb = $('#q-feedback'); fb.textContent = ''; fb.className = 'feedback';
    $('#q-next').hidden = true;
    S.answered = false; S.hintUsed = false;
    if (q.type === 'mc') {
      const box = el('div', {class: 'options', role: 'group', 'aria-label': 'Answer choices'});
      shuffle([q.answer, ...q.wrong]).forEach((text, k) => {
        const b = el('button', {type: 'button', class: 'opt'});
        b.append(el('span', {class: 'k'}, String(k + 1)), el('span', {}, text));
        b.dataset.value = text;
        b.addEventListener('click', () => gradeMC(b));
        box.append(b);
      });
      area.append(box, el('p', {class: 'note'}, 'Tip: press 1 to 4 to choose.'));
    } else {
      const wrap = el('div', {class: 'typed'});
      const inp = el('input', {type: 'text', id: 'q-input', autocomplete: 'off', autocapitalize: 'off', spellcheck: 'false', 'aria-label': 'Your answer', placeholder: 'Type your answer'});
      const go = el('button', {type: 'button', class: 'btn'}, 'Check answer');
      go.addEventListener('click', gradeTyped);
      inp.addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); gradeTyped(); } });
      wrap.append(inp, go); area.append(wrap);
      area.append(el('p', {class: 'note'}, q.type === 'exact' ? 'Type the exact term. Capital letters and accents don’t matter.' : 'Your answer needs to include the key words.'));
      inp.focus({preventScroll: true});
    }
  }
  function finishQ(correct, given){
    S.answered = true;
    if (correct) S.score++;
    const q = S.items[S.i];
    S.log.push({ q, correct, given, hint: S.hintUsed });
    missedStore.mark(q._id, !correct);
    $('#q-score').textContent = 'Score: ' + S.score;
    $('#q-hint-btn').disabled = true;
    const fb = $('#q-feedback'); fb.className = 'feedback ' + (correct ? 'right' : 'wrong');
    fb.append(el('p', {}, correct ? 'Correct.' : 'Not quite. The answer is: ' + q.answer));
    if (!correct && q.type !== 'mc' && q.accepted.length > 1) fb.append(el('p', {}, 'Also accepted: ' + q.accepted.slice(1).join(', ')));
    const next = $('#q-next'); next.hidden = false;
    next.textContent = S.i + 1 < S.items.length ? 'Next question' : 'See results';
    next.focus({preventScroll: true});
  }
  function gradeMC(btn){
    if (S.answered) return;
    const q = S.items[S.i]; const ok = btn.dataset.value === q.answer;
    $$('.opt').forEach(b => { b.disabled = true; if (b.dataset.value === q.answer) b.classList.add('right'); });
    if (!ok) btn.classList.add('wrong');
    finishQ(ok, btn.dataset.value);
  }
  function gradeTyped(){
    if (S.answered) return;
    const q = S.items[S.i], inp = $('#q-input'), val = norm(inp.value);
    if (!val) { const fb = $('#q-feedback'); fb.className = 'feedback'; fb.textContent = ''; inp.focus(); inp.placeholder = 'Type an answer first'; return; }
    const ok = q.accepted.some(a => { const n = norm(a); return q.type === 'exact' ? val === n : (' ' + val + ' ').includes(' ' + n + ' '); });
    inp.disabled = true; inp.classList.add(ok ? 'right' : 'wrong');
    inp.parentElement.querySelector('button').disabled = true;
    finishQ(ok, inp.value);
  }
  $('#q-hint-btn').addEventListener('click', () => { S.hintUsed = true; $('#q-hint').hidden = false; $('#q-hint-btn').disabled = true; });
  $('#q-next').addEventListener('click', () => { S.i++; S.i < S.items.length ? renderQ() : showDone(); });
  $('#q-quit').addEventListener('click', () => { S.log.length ? showDone() : backToSetup(); });
  document.addEventListener('keydown', e => {
    if (vPlay.hidden || !S || S.answered || e.metaKey || e.ctrlKey || e.altKey || /^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName)) return;
    const n = Number(e.key); const opts2 = $$('.opt');
    if (n >= 1 && n <= opts2.length) { e.preventDefault(); gradeMC(opts2[n - 1]); }
  });
  function showDone(){
    vPlay.hidden = true; vDone.hidden = false;
    const total = S.log.length, pct = total ? Math.round(S.score / total * 100) : 0;
    $('#q-final').textContent = pct + '%';
    $('#q-final-detail').textContent = S.score + ' of ' + total + ' correct' + (total < S.items.length ? ' (you stopped after ' + total + ' questions)' : '');
    const best = store.get(opts.bestKey, null);
    if (total >= 5 && (best === null || pct > best)) store.set(opts.bestKey, pct);
    showBest();
    $('#q-best-done').textContent = $('#q-best').textContent;
    const missed = S.log.filter(r => !r.correct);
    const list = $('#q-missed'); list.textContent = '';
    $('#q-missed-head').textContent = missed.length ? 'Review what you missed' : 'You got every question right.';
    missed.forEach(r => {
      const t = opts.topicOf(r.q);
      const li = el('li');
      li.append(el('p', {}, r.q.q));
      const a = el('p'); a.append(el('span', {class: 'a'}, r.q.answer));
      if (r.given) a.append(document.createTextNode('  (you answered: ' + r.given + ')'));
      li.append(a, el('a', {href: t.href}, 'Review: ' + t.label)); list.append(li);
    });
    $('#q-retry').hidden = !missed.length;
    S.missed = missed.map(r => r.q);
    $('#quiz').scrollIntoView({block: 'start'});
  }
  function backToSetup(){ vPlay.hidden = true; vDone.hidden = true; vSetup.hidden = false; updatePool(); }
  $('#q-retry').addEventListener('click', () => startQuiz(shuffle(S.missed)));
  $('#q-new').addEventListener('click', backToSetup);
}

/* ---------- key terms: searchable list + flashcards ---------- */
function initTerms(ch, TERMS){
  const termList = $('#term-list'), termCount = $('#term-count'), termSearch = $('#term-search');
  if (!termList) return;
  function renderTerms(){
    const q = norm(termSearch.value); termList.textContent = '';
    const hits = TERMS.filter(([t, d]) => !q || norm(t + ' ' + d).includes(q));
    hits.forEach(([t, d]) => { const w = el('div'); w.append(el('dt', {}, t), el('dd', {}, d)); termList.append(w); });
    termCount.textContent = hits.length ? (q ? hits.length + ' of ' + TERMS.length + ' terms match' : TERMS.length + ' terms') : 'No terms match "' + termSearch.value + '". Try a shorter word.';
  }
  termSearch.addEventListener('input', renderTerms); renderTerms();

  // view switch
  const listView = [termSearch, termCount, termList, $('label[for="term-search"]')].filter(Boolean);
  const seg = el('div', {class: 'seg', role: 'group', 'aria-label': 'Key terms view'});
  const bList = el('button', {type: 'button', 'aria-pressed': 'true'}, 'List');
  const bCards = el('button', {type: 'button', 'aria-pressed': 'false'}, 'Flashcards');
  seg.append(bList, bCards);
  const flash = el('div', {class: 'flash', hidden: ''});
  termSearch.parentElement.insertBefore(seg, $('label[for="term-search"]') || termSearch);
  termList.after(flash);

  const knownKey = ch + '.known';
  let known = new Set(store.get(knownKey, []));
  let onlyLearning = false, order = TERMS.map((_, i) => i), deck = [], pos = 0, flipped = false;

  const meta = el('div', {class: 'flash-meta'});
  const posTxt = el('span'), knownTxt = el('span');
  meta.append(posTxt, knownTxt);
  const card = el('button', {type: 'button', class: 'flash-card', 'aria-live': 'polite'});
  const empty = el('div', {class: 'flash-empty', hidden: ''});
  const row1 = el('div', {class: 'flash-row'});
  const prev = el('button', {type: 'button', class: 'btn ghost small'}, '← Back');
  const learning = el('button', {type: 'button', class: 'btn warn small'}, 'Still learning');
  const got = el('button', {type: 'button', class: 'btn good small'}, 'Got it');
  const next = el('button', {type: 'button', class: 'btn ghost small'}, 'Next →');
  row1.append(prev, learning, got, next);
  const row2 = el('div', {class: 'flash-row'});
  const shuf = el('button', {type: 'button', class: 'btn ghost small'}, 'Shuffle');
  const onlyLab = el('label', {class: 'note', style: 'margin:0'});
  const onlyBox = el('input', {type: 'checkbox'});
  onlyLab.append(onlyBox, document.createTextNode(' Only cards I’m still learning'));
  const reset = el('button', {type: 'button', class: 'btn ghost small'}, 'Reset progress');
  row2.append(shuf, onlyLab, reset);
  const tip = el('p', {class: 'note', style: 'text-align:center;margin-top:.75rem'}, 'Click the card or press Space to flip. Arrow keys move between cards.');
  flash.append(meta, card, empty, row1, row2, tip);

  function build(){ deck = order.filter(i => !onlyLearning || !known.has(TERMS[i][0])); if (pos >= deck.length) pos = 0; flipped = false; paint(); }
  function paint(){
    knownTxt.textContent = known.size + ' of ' + TERMS.length + ' marked "got it"';
    const none = deck.length === 0;
    card.hidden = none; empty.hidden = !none; row1.hidden = none;
    if (none) { empty.textContent = 'You’ve marked every card "got it". Uncheck the filter or reset to go again.'; posTxt.textContent = ''; return; }
    const [t, d] = TERMS[deck[pos]];
    posTxt.textContent = 'Card ' + (pos + 1) + ' of ' + deck.length;
    card.textContent = '';
    card.className = 'flash-card' + (flipped ? ' back' : '') + (known.has(t) ? ' known' : '');
    card.append(el('span', {class: 'side'}, flipped ? 'Definition' : 'Term'), el('span', {class: 'face'}, flipped ? d : t));
    if (flipped) card.append(el('span', {class: 'tap'}, t));
    else card.append(el('span', {class: 'tap'}, 'Tap to see the definition'));
    prev.disabled = pos === 0;
  }
  function go(step){ if (!deck.length) return; pos = (pos + step + deck.length) % deck.length; flipped = false; paint(); }
  function mark(isKnown){
    if (!deck.length) return;
    const t = TERMS[deck[pos]][0];
    isKnown ? known.add(t) : known.delete(t); store.set(knownKey, [...known]);
    if (onlyLearning && isKnown) { deck.splice(pos, 1); if (pos >= deck.length) pos = 0; flipped = false; paint(); }
    else go(1);
  }
  card.addEventListener('click', () => { flipped = !flipped; paint(); });
  prev.addEventListener('click', () => go(-1));
  next.addEventListener('click', () => go(1));
  got.addEventListener('click', () => mark(true));
  learning.addEventListener('click', () => mark(false));
  shuf.addEventListener('click', () => { order = shuffle(order); pos = 0; build(); });
  onlyBox.addEventListener('change', () => { onlyLearning = onlyBox.checked; pos = 0; build(); });
  reset.addEventListener('click', () => { known = new Set(); store.set(knownKey, []); build(); });
  document.addEventListener('keydown', e => {
    if (flash.hidden || e.metaKey || e.ctrlKey || e.altKey || /^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName)) return;
    const r = flash.getBoundingClientRect(); if (r.bottom < 0 || r.top > innerHeight) return;
    if (e.key === 'ArrowRight') { e.preventDefault(); go(1); }
    else if (e.key === 'ArrowLeft') { e.preventDefault(); go(-1); }
    else if (e.key === ' ' && e.target !== card && e.target.tagName !== 'BUTTON') { e.preventDefault(); flipped = !flipped; paint(); }
  });

  function setView(cards){
    bList.setAttribute('aria-pressed', !cards); bCards.setAttribute('aria-pressed', cards);
    listView.forEach(n => n.hidden = cards); flash.hidden = !cards;
    store.set(ch + '.termsView', cards ? 'cards' : 'list');
    if (cards) build();
  }
  bList.addEventListener('click', () => setView(false));
  bCards.addEventListener('click', () => setView(true));
  if (store.get(ch + '.termsView', 'list') === 'cards') setView(true);
}

/* ---------- read aloud (text to speech) ----------
   Two voices:
   - Device voice: the browser's built-in speech (Web Speech API). Starts instantly.
   - Natural AI voice (optional): the open-source Kokoro model, run in the browser
     by assets/tts-worker.js. Downloads once, then works offline: about 310 MB for
     the fast version on the graphics card (WebGPU), or about 90 MB for the smaller
     version on the processor, which can pause between sentences on slow devices.
   The first Listen asks which one to use in a popup on the page; the choice is
   remembered and can be changed from the player bar.
   Read-along follows word by word: paragraphs are split into word spans, and the
   word being spoken is highlighted. Device voices report each word as they say
   it; for the AI voice (which doesn't), word timing is estimated from the length
   of the sentence's audio and of each word. */
function initReader(ch){
  const sections = $$('#overview, .entry');
  if (!sections.length) return;
  const synth = window.speechSynthesis;
  const hasDevice = !!(synth && window.SpeechSynthesisUtterance);
  const canNatural = typeof Worker !== 'undefined' && !!(window.AudioContext || window.webkitAudioContext) && typeof WebAssembly === 'object';
  if (!hasDevice && !canNatural) return;

  /* ---- words and sentences ---- */
  const speakForm = t => t.replace(/(\d)[–—-](\d)/g, '$1 to $2').replace(/^(\(?)r\.$/, '$1reigned');
  const ENDS = /[.!?]["'”’)\]]*$/;
  const ABBR = /^\(?(?:[A-Z]\.)+$/; // U.S. and the like don't end a sentence
  function wrapWords(el){
    if (el._words) return el._words;
    const nodes = [], walk = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    while (walk.nextNode()) if (walk.currentNode.nodeValue.trim()) nodes.push(walk.currentNode);
    const words = [];
    nodes.forEach(n => {
      const frag = document.createDocumentFragment();
      n.nodeValue.split(/(\s+)/).forEach(tok => {
        if (!tok) return;
        if (/^\s+$/.test(tok)) { frag.append(tok); return; }
        const w = el.ownerDocument.createElement('span'); w.className = 'w'; w.textContent = tok;
        frag.append(w); words.push(w);
      });
      n.replaceWith(frag);
    });
    return (el._words = words);
  }
  // group word spans into sentences: spoken text, where each word starts in it, and timing weights
  // A (parenthetical aside) becomes its own piece, read the way a person would: a little lower, quicker, and softer.
  const OPENS = /^["'“‘]?\(/, CLOSES = /\)["'”’]?[.,;:!?]*$/;
  function sentencesOf(words, closeWithPeriod){
    const out = []; let cur = [];
    // aside: this piece is a parenthetical; final: the element ends here; next: what follows ('aside' or null)
    const flush = (aside, final, nextAside) => {
      if (!cur.length) return;
      let text = '', starts = [], weights = [];
      cur.forEach((w, i) => {
        let s = speakForm(w.textContent);
        if (aside) s = s.replace(/[()]/g, '');
        const last = i === cur.length - 1;
        if (last && closeWithPeriod && final && !ENDS.test(s)) s += '.';
        // a piece cut off mid-sentence by an aside ends in a comma, so the voice keeps a continuing tone
        else if (last && !final && (aside || nextAside) && !/[.,;:!?"'”’]$/.test(s)) s += ',';
        // punctuation split off a bold word ("<b>charcoal</b>,") joins it, so it isn't read as "charcoal ,"
        if (text && /^[,.;:!?)\]"'”’]+$/.test(s)) text = text.slice(0, -1);
        starts.push(text.length); if (s) text += s + ' ';
        weights.push(s.replace(/[^\w]/g, '').length + 2 + (/[,;:]$/.test(s) ? 4 : 0) + (ENDS.test(s) ? 6 : 0));
      });
      out.push({words: cur, text: text.trim(), starts, weights, aside: !!aside});
      cur = [];
    };
    let len = 0, inAside = false;
    words.forEach((w, n) => {
      const t = w.textContent, final = n === words.length - 1;
      if (!inAside && OPENS.test(t)) { flush(false, false, true); len = 0; inAside = true; }
      cur.push(w); len += t.length + 1;
      if (inAside) {
        if (CLOSES.test(t)) { flush(true, final); len = 0; inAside = false; }
        else if (len > 220 && ENDS.test(t) && !ABBR.test(t)) { flush(true, final); len = 0; } // a very long aside: still split it
        return;
      }
      // end at a sentence's end, or at a comma once a piece is long: shorter pieces let the AI voice start sooner
      if ((ENDS.test(t) && !ABBR.test(t) && !/^\(?r\.$/.test(t)) || (len > 110 && /[,;:]$/.test(t))) { flush(false, final); len = 0; }
    });
    flush(inAside, true);
    return out;
  }
  // what a section reads: its title, its paragraphs, then its key points
  function partsOf(sec){
    const parts = [];
    const h = $('h2', sec); if (h) parts.push({el: h, sents: sentencesOf(wrapWords(h), true)});
    $$('.prose p', sec).forEach(p => parts.push({el: p, sents: sentencesOf(wrapWords(p))}));
    const kp = $$('.keypoints li', sec);
    if (kp.length) {
      const sents = [{words: [], text: 'Key points.', starts: [], weights: []}];
      kp.forEach(li => sents.push(...sentencesOf(wrapWords(li), true)));
      parts.push({el: $('.keypoints', sec), sents});
    }
    return parts.filter(p => p.sents.length);
  }
  const titleOf = sec => ($('h2', sec) || {}).textContent || '';

  /* ---- device voice ---- */
  let deviceVoices = [];
  function loadDeviceVoices(){
    if (!hasDevice) return;
    deviceVoices = synth.getVoices().filter(v => /^en(-|_|$)/i.test(v.lang));
    if (!deviceVoices.length) deviceVoices = synth.getVoices();
    if (engineName() === 'device') fillVoices();
  }
  const device = {
    token: 0,
    speak(sent, from, cb){
      const token = ++this.token;
      const base = sent.starts[from] || 0;
      const u = new SpeechSynthesisUtterance(sent.text.slice(base));
      u.rate = (Number(rate.value) || 1) * (sent.aside ? 1.08 : 1);
      if (sent.aside) { u.pitch = 0.8; u.volume = 0.8; }
      const v = deviceVoices.find(x => x.name === store.get('apw.tts.voice', '')); if (v) { u.voice = v; u.lang = v.lang; } else u.lang = 'en-US';
      let gotBoundary = false, timer = null, t0 = 0;
      const at = ci => { let i = from; while (i + 1 < sent.starts.length && sent.starts[i + 1] <= ci) i++; return i; };
      u.onboundary = e => { if (token !== this.token || e.name === 'sentence') return; gotBoundary = true; clearInterval(timer); cb.word(at(base + e.charIndex)); };
      u.onstart = () => {
        if (token !== this.token) return;
        t0 = performance.now(); cb.word(from);
        // some voices (often online ones) never report words: estimate from speaking speed
        timer = setInterval(() => {
          if (gotBoundary || token !== this.token) return clearInterval(timer);
          const chars = (performance.now() - t0) / 1000 * 14.5 * u.rate;
          cb.word(at(base + chars));
        }, 90);
      };
      const done = () => { clearInterval(timer); if (token === this.token) cb.end(); };
      u.onend = done;
      u.onerror = e => { clearInterval(timer); if (e.error === 'interrupted' || e.error === 'canceled') return; if (token === this.token) cb.end(); };
      synth.speak(u);
    },
    pause(){ this.token++; synth.cancel(); },  // resumes from the current word (see play)
    stop(){ this.token++; synth.cancel(); },
    canResumeInPlace: false,
  };

  /* ---- natural AI voice ---- */
  const KOKORO_VOICES = [['af_heart','Heart','US'],['af_bella','Bella','US'],['af_nicole','Nicole','US'],['af_sarah','Sarah','US'],['af_sky','Sky','US'],['af_nova','Nova','US'],['af_river','River','US'],['af_jessica','Jessica','US'],['am_michael','Michael','US'],['am_adam','Adam','US'],['am_eric','Eric','US'],['am_liam','Liam','US'],['am_onyx','Onyx','US'],['am_puck','Puck','US'],['am_fenrir','Fenrir','US'],['bf_emma','Emma','UK'],['bf_isabella','Isabella','UK'],['bf_alice','Alice','UK'],['bf_lily','Lily','UK'],['bm_george','George','UK'],['bm_fable','Fable','UK'],['bm_lewis','Lewis','UK'],['bm_daniel','Daniel','UK']];
  // asides: generated 12% faster, then played 8% slower, which lowers the pitch about a semitone at near-normal pace
  const ASIDE_SPEED = 1.12, ASIDE_PLAYBACK = 0.92;
  const natural = {
    worker: null, ready: false, loading: null, ctx: null, src: null, seq: 0, cache: new Map(), pending: new Map(), raf: 0, error: null,
    progress: new Map(), onProgress: null,
    ensureCtx(){ // must first run during a click so browsers allow sound
      if (!this.ctx) { const AC = window.AudioContext || window.webkitAudioContext; this.ctx = new AC(); }
      if (this.ctx.state === 'suspended' && !this.paused) this.ctx.resume();
    },
    start(model){
      if (this.loading) return this.loading;
      model = model || store.get('apw.tts.kmodel', 'cpu');
      this.loading = this.boot(model).catch(e => {
        if (model !== 'gpu') throw e;
        // the graphics card version couldn't start: use the smaller processor version instead
        this.fellBack = true; store.set('apw.tts.kmodel', 'cpu'); this.progress.clear();
        return this.boot('cpu');
      }).catch(e => { this.loading = null; throw e; });
      return this.loading;
    },
    boot(model){
      if (this.worker) this.worker.terminate();
      this.worker = new Worker('assets/tts-worker.js', {type: 'module'});
      this.model = model;
      const started = new Promise((ok, fail) => {
        this.worker.onmessage = ({data}) => {
          if (data.type === 'progress') {
            if (data.file && data.total) this.progress.set(data.file, [data.loaded || 0, data.total]);
            if (data.file && data.status === 'done' && this.progress.has(data.file)) { const [, t] = this.progress.get(data.file); this.progress.set(data.file, [t, t]); }
            if (this.onProgress) this.onProgress();
          } else if (data.type === 'ready') { this.ready = true; ok(); }
          else if (data.type === 'audio') { const p = this.pending.get(data.id); if (p) { this.pending.delete(data.id); p.ok(data); } }
          else if (data.type === 'error') {
            if (data.id != null) { const p = this.pending.get(data.id); if (p) { this.pending.delete(data.id); p.fail(new Error(data.message)); } }
            else { this.error = data.message; fail(new Error(data.message)); }
          }
        };
        this.worker.onerror = e => { this.error = e.message || 'The voice model could not start.'; fail(new Error(this.error)); };
      });
      this.worker.postMessage({type: 'load', model});
      return started;
    },
    bytes(){ let l = 0, t = 0; this.progress.forEach(([a, b]) => { l += a; t += b; }); return [l, t]; },
    gen(sent){
      const text = sent.text, voice = store.get('apw.tts.kvoice', 'af_heart');
      const speed = (Number(rate.value) || 1) * (sent.aside ? ASIDE_SPEED : 1), key = voice + '|' + speed + '|' + text;
      if (!this.cache.has(key)) {
        const id = ++this.seq;
        const p = new Promise((ok, fail) => this.pending.set(id, {ok, fail}));
        this.worker.postMessage({type: 'gen', id, text, voice, speed});
        this.cache.set(key, p);
        if (this.cache.size > 12) this.cache.delete(this.cache.keys().next().value);
      }
      return this.cache.get(key);
    },
    prefetch(sent){ if (this.ready && sent && sent.text) this.gen(sent); },
    speak(sent, from, cb){
      const token = ++this.seq; this.cur = token; this.paused = false;
      cancelAnimationFrame(this.raf);
      status('Generating…');
      this.gen(sent).then(({pcm, sr}) => {
        if (this.cur !== token) return;
        status('');
        this.ensureCtx();
        const buf = this.ctx.createBuffer(1, pcm.length, sr); buf.copyToChannel(pcm, 0);
        const src = this.ctx.createBufferSource(); src.buffer = buf;
        const pr = sent.aside ? ASIDE_PLAYBACK : 1;
        src.playbackRate.value = pr;
        if (sent.aside) { const g = this.ctx.createGain(); g.gain.value = 0.8; src.connect(g); g.connect(this.ctx.destination); }
        else src.connect(this.ctx.destination);
        this.src = src;
        const total = sent.weights.reduce((a, b) => a + b, 0) || 1, cum = [];
        sent.weights.reduce((a, w, i) => (cum[i] = a + w, a + w), 0);
        const t0 = this.ctx.currentTime, dur = buf.duration / pr * 0.97; // a little silence trails the audio
        const tick = () => {
          if (this.cur !== token) return;
          const f = Math.min(1, (this.ctx.currentTime - t0) / dur) * total;
          let i = 0; while (i < cum.length - 1 && cum[i] < f) i++;
          if (sent.words.length) cb.word(i);
          this.raf = requestAnimationFrame(tick);
        };
        src.onended = () => { if (this.cur !== token) return; cancelAnimationFrame(this.raf); cb.end(); };
        src.start(); tick();
      }).catch(e => { if (this.cur !== token) return; status(''); cb.fail(e); });
    },
    pause(){ this.paused = true; if (this.ctx) this.ctx.suspend(); },
    resume(){ this.paused = false; if (this.ctx) this.ctx.resume(); },
    stop(){ this.cur = ++this.seq; this.paused = false; cancelAnimationFrame(this.raf); try { this.src && this.src.stop(); } catch (e) {} this.src = null; if (this.ctx && this.ctx.state === 'suspended') this.ctx.resume(); },
    canResumeInPlace: true,
  };

  // does this browser have a graphics card the AI voice can use (WebGPU)?
  let hasGPU = false;
  if (canNatural && navigator.gpu) navigator.gpu.requestAdapter().then(a => { hasGPU = !!a; }, () => {});

  const engineName = () => {
    const pick = store.get('apw.tts.engine', '');
    if (pick === 'natural' && canNatural) return natural.ready ? 'natural' : (hasDevice ? 'device' : 'natural');
    return hasDevice ? 'device' : 'natural';
  };
  const engine = () => engineName() === 'natural' ? natural : device;

  /* ---- player bar ---- */
  const bar = el('div', {class: 'tts-bar', role: 'region', 'aria-label': 'Read aloud', hidden: ''});
  const bPrev = el('button', {type: 'button', class: 'tts-btn', 'aria-label': 'Previous section', title: 'Previous section'}, '⏮');
  const bPlay = el('button', {type: 'button', class: 'tts-btn tts-main', 'aria-label': 'Pause', title: 'Pause'}, '⏸');
  const bNext = el('button', {type: 'button', class: 'tts-btn', 'aria-label': 'Next section', title: 'Next section'}, '⏭');
  const now = el('div', {class: 'tts-now'}); const nowLabel = el('span', {class: 'tts-label'}, 'Reading'); const nowTitle = el('span', {class: 'tts-title'});
  now.append(nowLabel, nowTitle);
  const rate = el('select', {class: 'tts-rate', 'aria-label': 'Reading speed'});
  [0.75, 1, 1.25, 1.5, 1.75, 2].forEach(r => rate.append(el('option', {value: r}, r + '×')));
  rate.value = String(store.get('apw.tts.rate', 1)); if (!rate.value) rate.value = '1';
  const engineSel = el('select', {class: 'tts-engine', 'aria-label': 'Voice type'});
  engineSel.append(el('option', {value: 'natural'}, 'AI voice'), el('option', {value: 'device'}, 'Device voice'));
  if (!canNatural) engineSel.hidden = true;
  const voiceSel = el('select', {class: 'tts-voice', 'aria-label': 'Voice'});
  const bStop = el('button', {type: 'button', class: 'tts-btn', 'aria-label': 'Stop reading', title: 'Stop'}, '✕');
  bar.append(bPrev, bPlay, bNext, now, rate, engineSel, voiceSel, bStop);
  document.body.append(bar);
  let statusText = '';
  function status(t){ statusText = t; paint(); }
  function barProgress(){
    if (S.sec < 0 || natural.ready) return;
    const [a, b] = natural.bytes();
    status(b && a < b ? 'Loading AI voice ' + Math.floor(a / b * 100) + '%' : 'Loading AI voice…');
  }

  function fillVoices(){
    voiceSel.textContent = '';
    if (engineName() === 'natural') {
      const saved = store.get('apw.tts.kvoice', 'af_heart');
      KOKORO_VOICES.forEach(([id, name, where]) => { const o = el('option', {value: id}, name + ' (' + where + ')'); if (id === saved) o.selected = true; voiceSel.append(o); });
      voiceSel.hidden = false;
    } else {
      const saved = store.get('apw.tts.voice', '');
      voiceSel.append(el('option', {value: ''}, 'Default voice'));
      deviceVoices.forEach(v => { const o = el('option', {value: v.name}, v.name.replace(/\s*\(.*\)$/, '') + (v.lang ? ' (' + v.lang + ')' : '')); if (v.name === saved) o.selected = true; voiceSel.append(o); });
      voiceSel.hidden = deviceVoices.length < 2;
    }
    engineSel.value = engineName();
  }
  if (hasDevice) { loadDeviceVoices(); if ('onvoiceschanged' in synth) synth.addEventListener('voiceschanged', loadDeviceVoices); }
  fillVoices();

  /* ---- reading state ---- */
  const S = { sec: -1, parts: [], part: 0, sent: 0, word: 0, playing: false, wordEl: null, followPausedUntil: 0, eng: null };
  const listenBtns = [];
  ['wheel', 'touchmove'].forEach(ev => window.addEventListener(ev, () => { if (S.playing) S.followPausedUntil = Date.now() + 5000; }, {passive: true}));
  function highlight(w){
    if (S.wordEl === w) return;
    if (S.wordEl) S.wordEl.classList.remove('tts-word');
    S.wordEl = w;
    if (!w) return;
    w.classList.add('tts-word');
    if (Date.now() < S.followPausedUntil) return;
    const r = w.getBoundingClientRect();
    if (r.top < 90 || r.bottom > innerHeight - 150) w.scrollIntoView({block: 'center', behavior: 'smooth'});
  }
  function paint(){
    bar.hidden = S.sec < 0;
    document.body.classList.toggle('tts-on', S.sec >= 0);
    bPlay.textContent = S.playing ? '⏸' : '▶';
    bPlay.setAttribute('aria-label', S.playing ? 'Pause' : 'Play'); bPlay.title = S.playing ? 'Pause' : 'Play';
    nowLabel.textContent = statusText || (S.playing ? 'Reading' : 'Paused');
    nowTitle.textContent = S.sec >= 0 ? titleOf(sections[S.sec]) : '';
    bPrev.disabled = S.sec <= 0; bNext.disabled = S.sec >= sections.length - 1;
    listenBtns.forEach((b, i) => {
      const on = i === S.sec && S.playing;
      b.setAttribute('aria-pressed', on); b.lastChild.textContent = on ? 'Pause' : (i === S.sec ? 'Resume' : 'Listen');
      b.firstChild.textContent = on ? '⏸' : '▶';
    });
  }
  function cursor(){
    while (S.part < S.parts.length && S.sent >= S.parts[S.part].sents.length) { S.part++; S.sent = 0; }
    return S.part < S.parts.length ? S.parts[S.part].sents[S.sent] : null;
  }
  function upcoming(n){ // the next few pieces after the current one, so the AI voice can generate ahead
    const out = []; let p = S.part, s = S.sent;
    while (out.length < n) {
      s++;
      while (p < S.parts.length && s >= S.parts[p].sents.length) { p++; s = 0; }
      if (p >= S.parts.length) break;
      out.push(S.parts[p].sents[s]);
    }
    return out;
  }
  function speakNow(){
    let sent = cursor();
    if (!sent) { // section finished: go on to the next one
      if (S.sec + 1 < sections.length) { load(S.sec + 1); sent = cursor(); }
      if (!sent) return stop();
    }
    const eng = engine(); S.eng = eng;
    if (!sent.words.length) highlight(null);
    eng.speak(sent, S.word, {
      word: i => { S.word = i; highlight(sent.words[i]); },
      end: () => { S.sent++; S.word = 0; if (S.playing) speakNow(); },
      fail: e => { // AI voice failed on this sentence: read it with the device voice instead
        if (hasDevice) { device.speak(sent, S.word, {word: i => { S.word = i; highlight(sent.words[i]); }, end: () => { S.sent++; S.word = 0; if (S.playing) speakNow(); }}); }
        else stop();
      },
    });
    if (eng === natural) upcoming(3).forEach(x => natural.prefetch(x));
  }
  function load(i){ S.sec = i; S.parts = partsOf(sections[i]); S.part = 0; S.sent = 0; S.word = 0; paint(); }
  function halt(){ if (S.eng) S.eng.stop(); device.stop(); natural.stop(); }
  function play(i){
    if (canNatural && store.get('apw.tts.engine', '') === 'natural') natural.ensureCtx();
    if (i !== undefined && i !== S.sec) { halt(); load(i); }
    else if (S.eng && S.eng.canResumeInPlace && natural.paused && S.eng === engine()) { S.playing = true; natural.resume(); paint(); return; }
    else halt();
    S.playing = true; paint(); speakNow();
  }
  function pause(){ S.playing = false; if (S.waiting) { paint(); return; } if (S.eng === natural) natural.pause(); else device.pause(); paint(); }
  function stop(){ S.playing = false; halt(); highlight(null); S.sec = -1; status(''); }

  bPlay.addEventListener('click', () => S.playing ? pause() : play());
  bPrev.addEventListener('click', () => { if (S.sec > 0) play(S.sec - 1); });
  bNext.addEventListener('click', () => { if (S.sec < sections.length - 1) play(S.sec + 1); });
  bStop.addEventListener('click', stop);
  const restartSentence = () => { if (S.playing) { halt(); speakNow(); } };
  rate.addEventListener('change', () => { store.set('apw.tts.rate', Number(rate.value)); restartSentence(); });
  voiceSel.addEventListener('change', () => { store.set(engineName() === 'natural' ? 'apw.tts.kvoice' : 'apw.tts.voice', voiceSel.value); restartSentence(); });
  engineSel.addEventListener('change', () => {
    if (engineSel.value === 'natural' && !natural.ready) { engineSel.value = engineName(); return chooser(true); }
    store.set('apw.tts.engine', engineSel.value); fillVoices(); restartSentence();
  });
  window.addEventListener('pagehide', halt);

  /* ---- first-time choice popup (on the page, not a browser dialog) ---- */
  const back = el('div', {class: 'tts-modal-back', hidden: ''});
  const modal = el('div', {class: 'tts-modal', role: 'dialog', 'aria-modal': 'true', 'aria-labelledby': 'tts-modal-h'});
  back.append(modal); document.body.append(back);
  let afterChoice = null;
  function chooser(fromSwitch, then){
    afterChoice = then || null;
    modal.textContent = '';
    modal.append(el('h2', {id: 'tts-modal-h'}, 'Choose a reading voice'));
    const grid = el('div', {class: 'tts-choices'});
    const ai = el('div', {class: 'tts-choice'});
    ai.append(el('p', {class: 'tts-choice-title'}, 'Natural AI voice'),
      el('p', {}, hasGPU
        ? 'Sounds like a real person. Runs on your graphics card, so it reads smoothly. Downloads once (about 310 MB), then works offline.'
        : 'Sounds like a real person. Downloads once (about 90 MB), then works offline. It runs on your processor, so it may pause briefly between sentences on slower devices.'));
    const bAi = el('button', {type: 'button', class: 'btn'}, hasGPU ? 'Download AI voice (310 MB)' : 'Download AI voice (90 MB)');
    ai.append(bAi);
    let bSmall = null;
    if (hasGPU) { // offer the smaller processor version too
      bSmall = el('button', {type: 'button', class: 'tts-link'}, 'Smaller download instead (90 MB, may pause between sentences)');
      ai.append(bSmall);
    }
    const dv = el('div', {class: 'tts-choice'});
    dv.append(el('p', {class: 'tts-choice-title'}, 'Device voice'), el('p', {}, 'Starts right away with your browser’s built-in voice. Nothing to download.'));
    const bDv = el('button', {type: 'button', class: 'btn ghost'}, 'Use device voice');
    dv.append(bDv);
    if (!hasDevice) dv.hidden = true;
    grid.append(ai, dv);
    const foot = el('p', {class: 'note'}, 'You can switch anytime from the player bar at the bottom of the page.');
    const bCancel = el('button', {type: 'button', class: 'tts-modal-x', 'aria-label': 'Close'}, '×');
    modal.append(bCancel, grid, foot);
    bAi.addEventListener('click', () => { natural.ensureCtx(); downloading(hasGPU ? 'gpu' : 'cpu'); });
    if (bSmall) bSmall.addEventListener('click', () => { natural.ensureCtx(); downloading('cpu'); });
    bDv.addEventListener('click', () => { store.set('apw.tts.engine', 'device'); fillVoices(); closeChooser(true); });
    bCancel.addEventListener('click', () => closeChooser(false));
    back.hidden = false; document.body.classList.add('tts-modal-open');
    if (natural.loading) downloading(); else bAi.focus();
  }
  function downloading(model){
    if (model) store.set('apw.tts.kmodel', model);
    modal.textContent = '';
    modal.append(el('h2', {id: 'tts-modal-h'}, 'Downloading the AI voice'));
    const msg = el('p', {}, 'Getting ready…');
    const meter = el('div', {class: 'meter tts-meter'}); const fill = el('span'); meter.append(fill);
    const note = el('p', {class: 'note'}, 'This happens once. Your browser keeps the voice for next time.');
    const row = el('div', {class: 'row'});
    const bMeanwhile = el('button', {type: 'button', class: 'btn ghost small'}, 'Read with device voice while it downloads');
    if (!hasDevice) bMeanwhile.hidden = true;
    row.append(bMeanwhile);
    modal.append(msg, meter, note, row);
    const mb = n => (n / 1048576).toFixed(0);
    natural.onProgress = () => {
      const [l, t] = natural.bytes();
      if (t) { fill.style.width = Math.min(100, l / t * 100) + '%'; msg.textContent = 'Downloading voice model: ' + mb(l) + ' of ' + mb(t) + ' MB'; }
      if (t && l >= t) msg.textContent = 'Starting the voice…';
      barProgress();
    };
    bMeanwhile.addEventListener('click', () => { closeChooser(true); });
    const wasLoading = !!natural.loading;
    natural.start(model).then(() => {
      store.set('apw.tts.engine', 'natural'); fillVoices();
      status('');
      if (!back.hidden) closeChooser(true);
      else if (S.playing && S.eng === device) { device.stop(); speakNow(); } // switch to the AI voice at the current sentence
    }, e => {
      msg.textContent = 'The AI voice couldn’t be downloaded (' + e.message + '). You can use the device voice instead.';
      fill.style.width = '0%'; status('');
      if (hasDevice) { store.set('apw.tts.engine', 'device'); fillVoices(); bMeanwhile.textContent = 'Use device voice'; }
    });
    if (!wasLoading) natural.onProgress();
  }
  function closeChooser(go){
    back.hidden = true; document.body.classList.remove('tts-modal-open');
    const then = afterChoice; afterChoice = null;
    if (go && then) then();
  }
  back.addEventListener('click', e => { if (e.target === back) closeChooser(false); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && !back.hidden) closeChooser(false); });

  // a Listen button on each section
  sections.forEach((sec, i) => {
    const b = el('button', {type: 'button', class: 'listen', 'aria-pressed': 'false', title: 'Read this section aloud'});
    b.append(el('span', {'aria-hidden': 'true'}, '▶'), el('span', {}, 'Listen'));
    b.addEventListener('click', () => {
      const go = () => { if (S.sec === i && S.playing) pause(); else if (S.sec === i) play(); else play(i); };
      const pick = store.get('apw.tts.engine', '');
      if (canNatural && !pick) return chooser(false, go); // first time: ask which voice
      if (pick === 'natural' && canNatural && !natural.ready) {
        // the AI voice was chosen before: wait for it to load (usually from the browser's saved copy)
        if (S.sec === i && S.playing) return pause();
        natural.ensureCtx();
        if (S.sec !== i) { halt(); load(i); }
        S.playing = true; S.waiting = true; natural.onProgress = barProgress; barProgress(); paint();
        natural.start().then(() => { S.waiting = false; fillVoices(); status(''); if (S.playing) speakNow(); },
          () => { S.waiting = false; store.set('apw.tts.engine', hasDevice ? 'device' : ''); fillVoices(); status(''); if (S.playing && hasDevice) speakNow(); });
        return;
      }
      go();
    });
    listenBtns.push(b);
    const head = $('.entry-head', sec);
    if (head) { const review = $('.review', head); const wrap = el('div', {class: 'head-btns'}); review.before(wrap); wrap.append(b, review); }
    else { const h = $('h2', sec); h.after(b); b.classList.add('listen-block'); }
  });
  paint();
}

/* ---------- tap a bold word for its definition ----------
   Bold words in the reading sections that match a key term become buttons.
   Tapping one opens a small box under the word with the term's definition. */
function initTermPops(TERMS){
  if (!TERMS || !TERMS.length) return;
  const stem = w => w.endsWith('ies') ? w.slice(0, -3) + 'y' : (w.endsWith('s') && !w.endsWith('ss') ? w.slice(0, -1) : w);
  const key = s => norm(s).replace(/^the /, '').split(' ').map(stem).join(' ');
  // a term may list other forms of the word as a third item: ["Zionism", "...", ["Zionist"]]
  const exact = new Map();
  TERMS.forEach(t => { exact.set(key(t[0]), t); (t[2] || []).forEach(a => exact.set(key(a), t)); });
  const byLen = TERMS.slice().sort((a, b) => b[0].length - a[0].length);
  const has = (hay, needle) => (' ' + hay + ' ').includes(' ' + needle + ' ');
  function find(text){
    const k = key(text);
    if (!k) return null;
    if (exact.has(k)) return exact.get(k);
    // the term sits inside a longer bold phrase: "Maximilien Robespierre" -> "Robespierre"
    for (const t of byLen) { const tk = key(t[0]); if (tk.length >= 5 && has(k, tk)) return t; }
    // the bold words plus a generic ending make the term: "Seneca Falls" -> "Seneca Falls Convention"
    const ENDINGS = ['movement', 'convention', 'revolt', 'rebellion', 'uprising', 'revolution', 'war', 'company', 'system', 'trade'];
    for (const t of byLen) { const tk = key(t[0]); if (k.length >= 5 && ENDINGS.some(e => tk === k + ' ' + e)) return t; }
    return null;
  }

  const pop = el('div', {class: 'term-pop', role: 'dialog', hidden: ''});
  const pTitle = el('p', {class: 'term-pop-title'}), pDef = el('p', {class: 'term-pop-def'});
  const pClose = el('button', {type: 'button', class: 'term-pop-close', 'aria-label': 'Close definition'}, '×');
  pop.append(pClose, pTitle, pDef);
  document.body.append(pop);
  let openBtn = null;

  function place(btn){
    const r = btn.getBoundingClientRect(), gap = 8, pad = 12;
    pop.style.left = '0px'; pop.style.top = '0px';
    const w = pop.offsetWidth, h = pop.offsetHeight;
    let left = r.left + window.scrollX + r.width / 2 - w / 2;
    left = Math.max(window.scrollX + pad, Math.min(left, window.scrollX + document.documentElement.clientWidth - w - pad));
    let top = r.bottom + window.scrollY + gap;
    if (r.bottom + gap + h > window.innerHeight && r.top - gap - h > 0) top = r.top + window.scrollY - gap - h; // flip above near the bottom
    pop.style.left = left + 'px'; pop.style.top = top + 'px';
  }
  function close(){ if (!openBtn) return; openBtn.setAttribute('aria-expanded', 'false'); openBtn = null; pop.hidden = true; }
  function open(btn){
    if (openBtn === btn) return close();
    close();
    const [t, d] = btn._term;
    pTitle.textContent = t; pDef.textContent = d; pop.setAttribute('aria-label', t);
    pop.hidden = false; place(btn);
    btn.setAttribute('aria-expanded', 'true'); openBtn = btn;
  }
  pClose.addEventListener('click', () => { const b = openBtn; close(); if (b) b.focus(); });
  document.addEventListener('click', e => { if (openBtn && !pop.contains(e.target) && !e.target.closest('.term-link')) close(); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && openBtn) { const b = openBtn; close(); b.focus(); } });
  window.addEventListener('resize', () => { if (openBtn) place(openBtn); });

  let n = 0;
  $$('.entry .prose strong, .block .prose strong').forEach(s => {
    if (s.closest('.term-link')) return;
    const t = find(s.textContent); if (!t) return;
    // an inline span (not a <button>) so long terms wrap with the sentence instead of jumping to their own line
    const b = el('span', {class: 'term-link', role: 'button', tabindex: '0', 'aria-expanded': 'false', 'aria-haspopup': 'dialog', title: 'Show definition'});
    b._term = t;
    s.replaceWith(b); b.append(s);
    b.addEventListener('click', () => open(b));
    b.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(b); } });
    n++;
  });
  document.body.dataset.termLinks = n;
}

/* ---------- matching game ----------
   Shown in the quiz section when the chapter's data has `match` sets. Each set
   lists one-to-one pairs (or uses the key terms). A game is a few rounds of up
   to six pairs: pick an item on the left, then its partner on the right. */
function initMatching(ch, data){
  const sets = data.match; const quizSec = $('#quiz'), quizBox = $('#quiz .quiz');
  if (!sets || !sets.length || !quizSec || !quizBox) return;
  const ROUND = 6, PENALTY = 5, TERMS_PER_GAME = 18;
  const pairsOf = s => s.terms ? data.terms.map(([t, d]) => [t, d]) : s.pairs;
  // the key-terms set draws a fresh random handful each game instead of every term
  const gameSize = s => s.terms ? Math.min(TERMS_PER_GAME, data.terms.length) : s.pairs.length;
  const bestKey = s => ch + '.match.' + s.id;
  const fmt = sec => Math.floor(sec / 60) + ':' + String(Math.floor(sec % 60)).padStart(2, '0');
  const setMeta = s => {
    const n = gameSize(s), rounds = Math.ceil(n / ROUND), best = store.get(bestKey(s), null);
    return (s.terms ? n + ' random terms' : n + ' pairs') + ' · ' + rounds + (rounds === 1 ? ' round' : ' rounds') + (best ? ' · best ' + fmt(best) : '');
  };

  // Quiz / Matching switch
  const seg = el('div', {class: 'seg', role: 'group', 'aria-label': 'Practice mode'});
  const bQuiz = el('button', {type: 'button', 'aria-pressed': 'true'}, 'Quiz');
  const bMatch = el('button', {type: 'button', 'aria-pressed': 'false'}, 'Matching game');
  seg.append(bQuiz, bMatch);
  quizBox.before(seg);
  const game = el('div', {class: 'quiz matchgame', hidden: ''});
  quizBox.after(game);
  const setView = m => {
    bQuiz.setAttribute('aria-pressed', !m); bMatch.setAttribute('aria-pressed', m);
    quizBox.hidden = m; game.hidden = !m; store.set(ch + '.practiceMode', m ? 'match' : 'quiz');
  };
  bQuiz.addEventListener('click', () => setView(false));
  bMatch.addEventListener('click', () => setView(true));

  // setup screen
  const setup = el('div');
  setup.append(el('p', {class: 'mg-intro'}, 'Pick a set. Select an item on the left, then its match on the right. Each mistake adds ' + PENALTY + ' seconds to your score.'));
  const pick = el('div', {class: 'mg-sets'});
  setup.append(pick);
  sets.forEach(s => {
    const b = el('button', {type: 'button', class: 'mg-set'});
    b.append(el('span', {class: 'mg-set-title'}, s.title), el('span', {class: 'mg-set-meta'}, setMeta(s)));
    b.addEventListener('click', () => start(s));
    pick.append(b);
  });

  // play screen
  const play = el('div', {hidden: ''});
  const meta = el('div', {class: 'q-meta'}); const mRound = el('span'), mStats = el('span'); meta.append(mRound, mStats);
  const heads = el('div', {class: 'mg-heads'}); const hL = el('span'), hR = el('span'); heads.append(hL, hR);
  const grid = el('div', {class: 'mg-grid'}); const colL = el('div', {class: 'mg-col'}), colR = el('div', {class: 'mg-col'}); grid.append(colL, colR);
  const say = el('p', {class: 'note mg-say', 'aria-live': 'polite'});
  const pRow = el('div', {class: 'row'});
  const bNext = el('button', {type: 'button', class: 'btn', hidden: ''}, 'Next round');
  const bQuit = el('button', {type: 'button', class: 'btn ghost small'}, 'End game');
  pRow.append(bNext, bQuit);
  play.append(meta, heads, grid, say, pRow);

  // results screen
  const done = el('div', {hidden: ''});
  const big = el('p', {class: 'score-big'}), detail = el('p', {style: 'margin:0'}), bestTxt = el('p', {class: 'note'});
  const reviewHead = el('h3'), review = el('ul', {class: 'missed'});
  const dRow = el('div', {class: 'row'});
  const bAgain = el('button', {type: 'button', class: 'btn'}, 'Play again');
  const bSets = el('button', {type: 'button', class: 'btn ghost'}, 'Choose another set');
  dRow.append(bAgain, bSets);
  done.append(big, detail, bestTxt, reviewHead, review, dRow);
  game.append(setup, play, done);

  let G = null, tick = null;
  function start(s){
    const pairs = shuffle(pairsOf(s)).slice(0, gameSize(s));
    G = { s, rounds: [], r: 0, mistakes: 0, missed: new Map(), started: null, elapsed: 0, matched: 0, total: pairs.length };
    // spread pairs evenly so the last round is never tiny
    const nR = Math.ceil(pairs.length / ROUND), per = Math.ceil(pairs.length / nR);
    for (let i = 0; i < pairs.length; i += per) G.rounds.push(pairs.slice(i, i + per));
    hL.textContent = s.left; hR.textContent = s.right;
    setup.hidden = true; done.hidden = true; play.hidden = false;
    renderRound();
    game.scrollIntoView({block: 'start'});
  }
  const now = () => G.elapsed + (G.started ? (Date.now() - G.started) / 1000 : 0);
  function paintStats(){ mStats.textContent = fmt(now()) + ' · ' + G.mistakes + (G.mistakes === 1 ? ' mistake' : ' mistakes'); }
  function startClock(){ if (G.started) return; G.started = Date.now(); tick = setInterval(paintStats, 500); }
  function stopClock(){ if (!G.started) return; G.elapsed += (Date.now() - G.started) / 1000; G.started = null; clearInterval(tick); paintStats(); }
  function renderRound(){
    const round = G.rounds[G.r];
    mRound.textContent = 'Round ' + (G.r + 1) + ' of ' + G.rounds.length;
    paintStats(); say.textContent = ''; bNext.hidden = true;
    colL.textContent = ''; colR.textContent = '';
    let selL = null, selR = null, left = round.length;
    const mk = (text, side, idx) => {
      const b = el('button', {type: 'button', class: 'mg-card', 'aria-pressed': 'false'}, text);
      b.dataset.idx = idx; b.dataset.side = side;
      b.addEventListener('click', () => choose(b));
      return b;
    };
    shuffle(round.map((p, i) => i)).forEach(i => colL.append(mk(round[i][0], 'L', i)));
    shuffle(round.map((p, i) => i)).forEach(i => colR.append(mk(round[i][1], 'R', i)));
    function choose(b){
      if (b.disabled) return;
      startClock();
      if (b.dataset.side === 'L') { if (selL) selL.setAttribute('aria-pressed', 'false'); selL = selL === b ? null : b; }
      else { if (selR) selR.setAttribute('aria-pressed', 'false'); selR = selR === b ? null : b; }
      if (selL === b || selR === b) b.setAttribute('aria-pressed', 'true');
      if (!selL || !selR) return;
      const a = selL, c = selR; selL = selR = null;
      a.setAttribute('aria-pressed', 'false'); c.setAttribute('aria-pressed', 'false');
      if (a.dataset.idx === c.dataset.idx) {
        [a, c].forEach(x => { x.classList.add('ok'); x.disabled = true; });
        G.matched++; left--;
        say.textContent = 'Match: ' + a.textContent + '.';
        if (!left) roundDone();
      } else {
        G.mistakes++;
        const p = round[Number(a.dataset.idx)]; G.missed.set(p[0], p);
        [a, c].forEach(x => { x.classList.remove('bad'); void x.offsetWidth; x.classList.add('bad'); });
        setTimeout(() => [a, c].forEach(x => x.classList.remove('bad')), 700);
        say.textContent = 'Not a match. Try again.';
      }
      paintStats();
    }
  }
  function roundDone(){
    if (G.r + 1 < G.rounds.length) {
      stopClock();
      say.textContent = 'Round complete. The clock is paused until you continue.';
      bNext.hidden = false; bNext.focus({preventScroll: true});
    } else finish();
  }
  bNext.addEventListener('click', () => { G.r++; renderRound(); });
  function finish(quit){
    stopClock();
    play.hidden = true; done.hidden = false;
    const score = Math.round(now() + G.mistakes * PENALTY);
    big.textContent = fmt(score);
    detail.textContent = (quit ? 'Stopped early: ' + G.matched + ' of ' + G.total + ' pairs matched' : 'All ' + G.total + ' pairs matched')
      + ' in ' + fmt(now()) + ' with ' + G.mistakes + (G.mistakes === 1 ? ' mistake' : ' mistakes') + ' (+' + PENALTY + 's each).';
    const key = bestKey(G.s), best = store.get(key, null);
    if (!quit && (best === null || score < best)) { store.set(key, score); bestTxt.textContent = best === null ? 'First finish recorded as your best.' : 'New best! Previous best was ' + fmt(best) + '.'; }
    else bestTxt.textContent = best === null ? '' : 'Your best: ' + fmt(best) + '.';
    review.textContent = '';
    reviewHead.textContent = G.missed.size ? 'Review the pairs you mixed up' : (quit ? '' : 'No mix-ups. Nice work.');
    G.missed.forEach(([l, r]) => { const li = el('li'); li.append(el('span', {class: 'a'}, l), document.createTextNode(' — ' + r)); review.append(li); });
    // refresh the best times on the set buttons
    $$('.mg-set', pick).forEach((b, i) => { b.lastChild.textContent = setMeta(sets[i]); });
  }
  bQuit.addEventListener('click', () => { if (G.matched) finish(true); else { stopClock(); play.hidden = true; setup.hidden = false; } });
  bAgain.addEventListener('click', () => start(G.s));
  bSets.addEventListener('click', () => { done.hidden = true; setup.hidden = false; });

  if (store.get(ch + '.practiceMode', 'quiz') === 'match') setView(true);
}

/* ---------- chapter page ---------- */
function initChapter(ch){
  const data = DATA[ch]; if (!data) return;

  // mobile menu
  const sidebar = $('.sidebar'), menuBtn = $('.menu-btn');
  if (menuBtn) {
    menuBtn.addEventListener('click', () => { const open = sidebar.classList.toggle('open'); menuBtn.setAttribute('aria-expanded', open); });
    $$('.toc-group a').forEach(a => a.addEventListener('click', () => { sidebar.classList.remove('open'); menuBtn.setAttribute('aria-expanded', 'false'); }));
  }

  // reviewed sections
  const reviewed = new Set(store.get(ch + '.reviewed', []));
  const reviewBtns = $$('[data-review]');
  function paintReviewed(){
    reviewBtns.forEach(b => { const on = reviewed.has(b.dataset.review); b.setAttribute('aria-pressed', on); b.textContent = on ? 'Reviewed' : 'Mark as reviewed'; });
    $$('.toc-group a').forEach(a => a.classList.toggle('done', reviewed.has(a.dataset.id)));
    const n = reviewBtns.filter(b => reviewed.has(b.dataset.review)).length;
    $('#progress').textContent = n + ' of ' + reviewBtns.length + ' sections reviewed';
  }
  reviewBtns.forEach(b => b.addEventListener('click', () => {
    const id = b.dataset.review; reviewed.has(id) ? reviewed.delete(id) : reviewed.add(id);
    store.set(ch + '.reviewed', [...reviewed]); paintReviewed();
  }));
  paintReviewed();

  // highlight the section in view
  const links = new Map($$('.toc-group a').map(a => [a.dataset.id, a]));
  if ('IntersectionObserver' in window) {
    const spy = new IntersectionObserver(entries => {
      entries.forEach(en => { if (en.isIntersecting) { links.forEach(a => a.classList.remove('current')); const a = links.get(en.target.id); if (a) a.classList.add('current'); } });
    }, { rootMargin: '-35% 0px -60% 0px' });
    links.forEach((a, id) => { const t = document.getElementById(id); if (t) spy.observe(t); });
  }

  // written practice saves
  $$('textarea[data-write]').forEach(t => {
    const key = ch + '.write.' + t.dataset.write;
    t.value = store.get(key, '');
    t.addEventListener('input', () => store.set(key, t.value));
  });

  initTerms(ch, data.terms);
  initTermPops(data.terms);
  initReader(ch);
  initMatching(ch, data);

  const topicByKey = new Map(data.topics.map(t => [t[0], t]));
  initQuiz({
    questions: data.quiz.map(q => Object.assign({}, q, {_id: qid(ch, q), _ch: ch})),
    groups: [{name: '', chips: data.topics.map(([key, label]) => ({value: key, label}))}],
    chipOf: q => q.section,
    topicOf: q => { const t = topicByKey.get(q.section); return {label: t[1], href: '#' + t[2]}; },
    bestKey: ch + '.best',
    exportName: 'apworld-' + ch
  });
}

/* ---------- hub ---------- */
function initHub(){
  const chapters = Object.entries(DATA).sort((a, b) => a[1].meta.num - b[1].meta.num);
  const missed = missedStore.all();
  // progress on each chapter card
  $$('[data-card]').forEach(card => {
    const ch = card.dataset.card, d = DATA[ch]; if (!d) return;
    const total = d.meta.sections.length;
    const done = store.get(ch + '.reviewed', []).filter(id => d.meta.sections.includes(id)).length;
    const best = store.get(ch + '.best', null);
    const known = store.get(ch + '.known', []).length;
    const miss = d.quiz.filter(q => missed.has(qid(ch, q))).length;
    $('.meter span', card).style.width = (total ? done / total * 100 : 0) + '%';
    const stats = $('.stats', card); stats.textContent = '';
    const stat = (strong, rest) => { const s = el('span'); s.append(el('strong', {}, strong), document.createTextNode(' ' + rest)); stats.append(s); };
    stat(done + '/' + total, 'sections reviewed');
    stat(best === null ? '—' : best + '%', 'best quiz');
    stat(known + '/' + d.terms.length, 'terms learned');
    if (miss) stat(String(miss), 'missed questions to retry');
  });

  const questions = [], groups = [], topicMap = new Map();
  chapters.forEach(([ch, d]) => {
    const chips = d.topics.map(([key, label, anchor]) => { const v = ch + '|' + key; topicMap.set(v, {label: 'Ch ' + d.meta.num + ': ' + label, href: d.meta.href + '#' + anchor}); return {value: v, label}; });
    groups.push({name: 'Chapter ' + d.meta.num + ': ' + d.meta.title, chips});
    d.quiz.forEach(q => questions.push(Object.assign({}, q, {_id: qid(ch, q), _ch: ch})));
  });
  initQuiz({
    questions, groups,
    chipOf: q => q._ch + '|' + q.section,
    topicOf: q => topicMap.get(q._ch + '|' + q.section),
    bestKey: 'hub.best',
    exportName: 'apworld-cumulative'
  });
}

initTheme();
const ch = document.body.dataset.chapter;
if (ch) initChapter(ch);
else if (document.body.dataset.page === 'hub') initHub();
})();
