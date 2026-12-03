const $ = id => document.getElementById(id);
const store = {
  get(k, d) { try { return JSON.parse(localStorage.getItem('mk.' + k)) ?? d; } catch { return d; } },
  set(k, v) { try { localStorage.setItem('mk.' + k, JSON.stringify(v)); } catch { say('Your settings were not saved: this browser is blocking storage (for example in Private mode).'); } }
};
const el = (tag, props = {}, ...kids) => { const e = Object.assign(document.createElement(tag), props); e.append(...kids); return e; };
const NAMES = {}, TOPIC = {}, chapterOrder = [], subOrder = [];
const rankIn = (list, x) => { if (!list.includes(x)) list.push(x); return list.indexOf(x); };
QINDEX.units.forEach(u => {
  let chapter = '';
  u.subs.forEach(s => {
    NAMES[s.code] = `${u.id}H · ${s.name}`;
    if (s.main) chapter = s.name;
    const sub = s.main ? '' : s.name;
    TOPIC[s.code] = { chapter, sub, c: rankIn(chapterOrder, chapter), s: sub ? rankIn(subOrder, `${chapter}|${sub}`) + 1 : 0 };
  });
});
const LEVEL = { E: 'Easy', M: 'Medium', H: 'Hard' };
const MINUTES_PER_MARK = 1.2; // 100 marks in 2 hours

let fixes = store.get('fixes', {});
const bank = () => QINDEX.questions.map(q => ({ ...q, ...fixes[q.id], fixed: !!fixes[q.id] }));
let paper = [];
const open = new Set(); // questions whose preview is showing

/* ---------- choices ---------- */
const saved = store.get('choice', {});
const unit = () => document.querySelector('[name=unit]:checked').value;
const inUnit = code => unit() === 'B' || code.startsWith(unit() + ':');
const checked = box => [...box.querySelectorAll('input[data-v]:checked')].map(i => i.dataset.v);
const chosenSubs = () => checked($('chapters')).filter(inUnit);

function buildChoices() {
  const subs = new Set(saved.subs || []);
  for (const u of QINDEX.units) {
    const table = el('div', {}, el('h3', { textContent: u.name }));
    table.dataset.unit = u.id;
    let set, all;
    for (const s of u.subs) {
      const i = el('input', { type: 'checkbox', checked: subs.has(s.code) });
      i.dataset.v = s.code;
      if (s.main) {
        // main chapter: its own box selects the chapter and everything under it
        set = el('fieldset');
        const group = el('input', { type: 'checkbox', className: 'group' }), here = set;
        group.onchange = () => { here.querySelectorAll('input[data-v]').forEach(x => x.checked = group.checked); refresh(); };
        i.hidden = true;
        set.append(el('label', { className: 'check sub main' }, group, i, el('b', { textContent: s.name }), el('span', { className: 'count' })));
        table.append(set);
      } else set.append(el('label', { className: 'check sub' }, i, s.name, el('span', { className: 'count' })));
    }
    $('chapters').append(table);
  }
  const sessions = [...new Set(QINDEX.questions.map(q => q.s))];
  for (const s of sessions) {
    const i = el('input', { type: 'checkbox', checked: !(saved.off || []).includes(s) });
    i.dataset.v = s;
    $('sessions').append(el('label', { className: 'check' }, i, s));
  }
  if (saved.unit) document.querySelector(`[name=unit][value="${saved.unit}"]`).checked = true;
  for (const id of ['total', 'pE', 'pM', 'pH']) if (saved[id] !== undefined) $(id).value = saved[id];
  $('bankInfo').textContent = `${QINDEX.questions.length} questions · ${sessions.join(', ')}`;
}

function inSessions() {
  const ses = new Set(checked($('sessions')));
  return bank().filter(q => ses.has(q.s));
}
function pool() {
  const subs = new Set(chosenSubs());
  return inSessions().filter(q => q.t.some(c => subs.has(c)));
}

function refresh() {
  const base = inSessions();
  document.querySelectorAll('[data-unit]').forEach(t => t.hidden = !inUnit(t.dataset.unit + ':'));
  document.querySelectorAll('#chapters .sub').forEach(row => {
    const code = row.querySelector('input[data-v]').dataset.v;
    const n = base.filter(q => q.t.includes(code)).length;
    row.querySelector('.count').textContent = n;
    if (!row.classList.contains('main')) row.classList.toggle('off', !n);
  });
  document.querySelectorAll('#chapters fieldset').forEach(set => {
    const boxes = [...set.querySelectorAll('input[data-v]')], g = set.querySelector('.group');
    // a chapter with subchapters: the heading itself counts only through its group box
    const subs = boxes.length > 1 ? boxes.slice(1) : boxes;
    const all = subs.every(b => b.checked);
    if (boxes.length > 1) boxes[0].checked = all;
    g.checked = all;
    const codes = boxes.map(b => b.dataset.v);
    set.querySelector('.main .count').textContent = base.filter(q => q.t.some(c => codes.includes(c))).length;
    g.indeterminate = !all && subs.some(b => b.checked);
  });
  const p = pool(), sum = d => marks(p.filter(q => !d || q.d === d));
  $('avail').textContent = `Available: ${sum()} marks (Easy ${sum('E')}, Medium ${sum('M')}, Hard ${sum('H')})`;
  store.set('choice', {
    subs: checked($('chapters')), unit: unit(),
    off: [...$('sessions').querySelectorAll('input:not(:checked)')].map(i => i.dataset.v),
    total: $('total').value, pE: $('pE').value, pM: $('pM').value, pH: $('pH').value
  });
}

/* ---------- selection ---------- */
const marks = l => l.reduce((a, q) => a + q.marks, 0);
const key = q => q.id;

// Try many random papers; keep the closest total, then the closest difficulty mix
function select(candidates, total, mix) {
  const score = l => Math.abs(marks(l) - total) * 1000 +
    ['E', 'M', 'H'].reduce((a, d) => a + Math.abs(marks(l.filter(q => q.d === d)) - total * mix[d]), 0);
  let best = [], bestScore = Infinity;
  const started = Date.now();
  for (let n = 0; n < 600 && Date.now() - started < 1500; n++) {
    const order = candidates.map(q => [Math.random(), q]).sort((a, b) => a[0] - b[0]).map(x => x[1]);
    const chosen = [], used = new Set(), have = { E: 0, M: 0, H: 0 };
    let sum = 0;
    const add = q => { chosen.push(q); used.add(key(q)); have[q.d] += q.marks; sum += q.marks; };
    // q.x is the other part of a question whose answer is printed on one of the two
    const taken = q => used.has(key(q)) || used.has(q.x);
    for (const q of order)
      if (!taken(q) && have[q.d] + q.marks <= total * mix[q.d] + 2 && sum + q.marks <= total) add(q);
    for (const q of order) if (!taken(q) && Math.abs(sum + q.marks - total) < Math.abs(sum - total)) add(q);
    // improve by exchanging one question at a time
    let current = score(chosen);
    for (let i = 0; i < chosen.length && current > 0; i++)
      for (const q of order) {
        if (used.has(key(q)) || (used.has(q.x) && q.x !== key(chosen[i]))) continue;
        const trial = chosen.slice(); trial[i] = q;
        const s = score(trial);
        if (s < current) { used.delete(key(chosen[i])); used.add(key(q)); chosen[i] = q; current = s; }
      }
    if (current < bestScore) { bestScore = current; best = chosen.slice(); }
    if (bestScore < 1) break;
  }
  const rank = { E: 0, M: 1, H: 2 };
  return best.sort((a, b) => rank[a.d] - rank[b.d] || a.marks - b.marks);
}

function make() {
  const p = pool(), total = Math.round(+$('total').value);
  const pc = { E: +$('pE').value, M: +$('pM').value, H: +$('pH').value };
  const sum = pc.E + pc.M + pc.H;
  if (!chosenSubs().length) return say('No paper made: no subchapter is ticked. Tick at least one under Subchapters.');
  if (!checked($('sessions')).length) return say('No paper made: no session is ticked. Tick at least one under Sessions.');
  if (!p.length) return say('No paper made: the ticked subchapters have no questions in the ticked sessions. Tick more of either.');
  if (!(total > 0)) return say('No paper made: type the total marks you want.');
  if (Object.values(pc).some(v => v < 0) || sum !== 100) return say(`No paper made: Easy, Medium and Hard must add up to 100% (now ${sum}%).`);
  paper = select(p, total, { E: pc.E / 100, M: pc.M / 100, H: pc.H / 100 });
  if (!paper.length) return say(`No paper made: the smallest matching question is worth ${Math.min(...p.map(q => q.marks))} marks, more than your total of ${total}.`);
  open.clear();
  const notes = [], got = marks(paper);
  if (marks(p) < total) notes.push(`Only ${marks(p)} marks are available from what you ticked, so the paper has ${got} instead of ${total}.`);
  else if (got !== total) notes.push(`Closest total found: ${got} marks instead of ${total}, because only whole questions are used.`);
  for (const d of ['E', 'M', 'H']) {
    const have = marks(p.filter(q => q.d === d)), want = Math.round(total * pc[d] / 100);
    if (have < want - 2) notes.push(`${LEVEL[d]}: you asked for about ${want} marks but only ${have} exist.`);
  }
  say(notes.join(' '));
  show();
  $('result').scrollIntoView({ behavior: 'smooth' });
}
// messages sit in a bar fixed to the bottom of the screen, above everything else
let toastTimer;
function say(text, info) {
  clearTimeout(toastTimer);
  $('msg').textContent = text;
  $('toast').hidden = !text;
  $('toast').classList.toggle('info', !!info);
  document.body.classList.toggle('toasting', !!text);
  if (text && info) toastTimer = setTimeout(() => say(''), 3500);
}

/* ---------- question data ---------- */
const loading = {};
function load(file) {
  return loading[file] ||= new Promise((ok, fail) => {
    if (window.QDATA?.[file]) return ok(QDATA[file]);
    const s = el('script', { src: `data/qdata_${file}.js` });
    s.onload = () => ok(QDATA[file]);
    s.onerror = () => { delete loading[file]; s.remove(); fail(new Error(`Could not load data/qdata_${file}.js`)); };
    document.head.append(s);
  });
}

/* ---------- topics ---------- */
// the subchapters of a question that the teacher asked for
function codesOf(q) {
  const inside = q.t.filter(inUnit), picked = inside.filter(c => chosenSubs().includes(c));
  return picked.length ? picked : inside.length ? inside : q.t;
}
const topicOf = q => TOPIC[codesOf(q)[0]];
function groupOf(q) {
  const t = topicOf(q);
  if (settings.sep === 'sub' && t.sub) return { key: `${t.chapter}|${t.sub}`, title: t.sub, over: t.chapter };
  return { key: t.chapter, title: t.chapter, over: '' };
}
const groupRank = q => { const t = topicOf(q); return t.c * 1000 + (settings.sep === 'sub' ? t.s : 0); };
// chapters in the paper, in table order, for the front page
function topicsIn(list) {
  const found = new Map();
  for (const q of list) for (const t of codesOf(q).map(c => TOPIC[c])) {
    if (!found.has(t.chapter)) found.set(t.chapter, { c: t.c, subs: new Map() });
    if (t.sub) found.get(t.chapter).subs.set(t.sub, t.s);
  }
  return [...found].sort((a, b) => a[1].c - b[1].c)
    .map(([name, v]) => ({ name, subs: [...v.subs].sort((a, b) => a[1] - b[1]).map(x => x[0]) }));
}

/* ---------- review ---------- */
const time = m => { const t = Math.round(m * MINUTES_PER_MARK), h = Math.floor(t / 60); return (h ? `${h} h ` : '') + `${t % 60} min`; };

function show() {
  // with separator pages, questions of one topic stay together
  if (settings.sep) paper.sort((a, b) => groupRank(a) - groupRank(b));
  $('result').hidden = !paper.length;
  $('ready').replaceChildren();
  const total = marks(paper);
  const mix = ['E', 'M', 'H'].map(d => { const m = marks(paper.filter(q => q.d === d)); return `${LEVEL[d]} ${m} (${total ? Math.round(m / total * 100) : 0}%)`; });
  $('summary').textContent = `${paper.length} questions · ${total} marks · suggested time ${time(total)} · ${mix.join(', ')}`;
  $('list').replaceChildren(...paper.flatMap((q, i) => {
    const item = card(q, i);
    if (!settings.sep || (i && groupOf(paper[i - 1]).key === groupOf(q).key)) return [item];
    const g = groupOf(q);
    return [el('li', { className: 'divider', textContent: g.over ? `${g.over}: ${g.title}` : g.title }), item];
  }));
}

const source = q => `${q.s} ${q.paper} Q${q.n}${q.parts ? ' (' + [...q.parts].join(', ') + ')' : ''}`;
const topicName = q => {
  const names = q.t.map(c => NAMES[c]);
  return unit() === 'B' ? names.join(' / ') : names.filter((_, i) => inUnit(q.t[i])).join(' / ') || names.join(' / ');
};

async function preview(q, i, box) {
  try {
    const d = (await load(q.f)).q[q.k];
    box.replaceChildren(...d.p.map(p => el('img', { src: 'data:image/png;base64,' + p.d, width: p.w, height: p.h, alt: 'Question' })), editor(q, i));
  } catch (e) { say(e.message); }
}

function card(q, i) {
  const li = el('li');
  li.append(el('strong', { textContent: `${i + 1}. ${topicName(q)}` }),
    el('small', { textContent: `${q.marks} mark${q.marks > 1 ? 's' : ''} · ${LEVEL[q.d]} · ${source(q)}` }));
  const box = el('div');
  const btn = (text, fn, disabled) => el('button', { type: 'button', className: 'small', textContent: text, onclick: fn, disabled: !!disabled });
  const move = by => { [paper[i], paper[i + by]] = [paper[i + by], paper[i]]; show(); };
  const stuck = j => !paper[j] || (!!settings.sep && groupOf(paper[j]).key !== groupOf(q).key);
  const view = btn(open.has(q.id) ? 'Hide' : 'View', () => {
    if (open.delete(q.id)) { box.replaceChildren(); view.textContent = 'View'; }
    else { open.add(q.id); view.textContent = 'Hide'; preview(q, i, box); }
  });
  li.append(el('div', { className: 'row' }, view,
    btn('Swap', () => swap(i)),
    btn('↑', () => move(-1), stuck(i - 1)),
    btn('↓', () => move(1), stuck(i + 1)),
    btn('Remove', () => { paper.splice(i, 1); show(); })), box);
  if (open.has(q.id)) preview(q, i, box);
  return li;
}

async function swap(i) {
  const old = paper[i], used = new Set(paper.map(key)), matching = pool();
  const free = matching.filter(q => !used.has(key(q)) && (!used.has(q.x) || q.x === old.id));
  if (!free.length) {
    const why = !chosenSubs().length ? 'no subchapter is ticked now'
      : !checked($('sessions')).length ? 'no session is ticked now'
      : !matching.length ? 'the ticked subchapters have no questions in the ticked sessions'
      : matching.every(q => used.has(key(q))) ? `all ${matching.length} matching question${matching.length > 1 ? 's are' : ' is'} already in this paper`
      : 'the questions left are other parts of ones already in this paper, which would give away an answer';
    return say(`Question ${i + 1} was not swapped. There is no other question to swap in: ${why}. Tick more subchapters or sessions.`);
  }
  // prefer same topic when pages are grouped, then same difficulty, closest marks
  const cost = q => (q.d !== old.d) * 100 + Math.abs(q.marks - old.marks) * 10 +
    !q.t.some(c => old.t.includes(c)) * (settings.sep ? 500 : 1) + Math.random() * 12;
  const next = free.map(q => [cost(q), q]).sort((a, b) => a[0] - b[0])[0][1];
  // keep the preview open on the new question, without the page jumping
  if (open.has(old.id)) {
    try { await load(next.f); } catch (e) { return say(`Question ${i + 1} was not swapped. ${e.message}`); }
    open.delete(old.id); open.add(next.id);
  }
  const at = paper.indexOf(old);
  if (at < 0) return;
  const row = n => $('list').querySelectorAll('li:not(.divider)')[n];
  const before = row(at).getBoundingClientRect().top;
  paper[at] = next;
  show();
  const changes = [];
  if (next.d !== old.d) changes.push(`no other ${LEVEL[old.d]} question was free, so one rated ${LEVEL[next.d]} was used`);
  if (next.marks !== old.marks) changes.push(`the question is now ${next.marks} marks instead of ${old.marks}`);
  say(changes.length ? `Swapped: ${changes.join('; ')}.` : '', true);
  requestAnimationFrame(() => { const now = row(paper.indexOf(next)); if (now) scrollBy(0, now.getBoundingClientRect().top - before); });
}

function editor(q, i) {
  const ch = el('select'), d = el('select');
  for (const [code, name] of Object.entries(NAMES)) ch.add(new Option(name, code));
  if (q.t.length > 1) ch.add(new Option(q.t.map(c => NAMES[c]).join(' / '), q.t.join(',')), 0);
  ch.value = q.t.join(',');
  for (const [v, name] of Object.entries(LEVEL)) d.add(new Option(name, v));
  d.value = q.d;
  ch.onchange = d.onchange = () => {
    fixes[q.id] = { t: ch.value.split(','), d: d.value };
    store.set('fixes', fixes);
    paper[i] = bank().find(x => x.id === q.id);
    showFixes(); refresh(); show();
  };
  return el('div', { className: 'edit' }, el('label', { className: 'field' }, 'Subchapter', ch), el('label', { className: 'field' }, 'Difficulty', d));
}
const showFixes = () => {
  const list = Object.entries(fixes);
  $('fixes').value = list.map(([id, v]) => `${id}: ${v.t.join(',')} ${v.d}`).join('\n');
  $('fixCount').textContent = list.length ? ` (${list.length})` : '';
  $('copyFix').disabled = $('clearFix').disabled = !list.length;
};

/* ---------- settings ---------- */
const COLOURS = { colour: '#14224a', edge: '#14224a', line: '#6e0b1e' }; // taken from the logo
const settings = {
  cover: true, title: 'Mathematics Practice Paper', school: '',
  instructions: 'Answer all questions.\nWrite your answers in the spaces provided.\nShow all stages in your working.\nYou may use a calculator.',
  nameLines: true, showTime: true, headR: 'International GCSE Mathematics', foot: '',
  pageNo: true, numbering: '1', size: '9', gap: '8', source: false,
  coverTopics: '', sep: '', watermark: false, wmText: BRAND.name, wmStrength: '0.1', ...COLOURS, ...store.get('settings', {})
};
let logoImage = null;
const brandReady = new Promise(done => {
  const img = new Image();
  img.onload = () => {
    const c = el('canvas', { width: img.width, height: img.height });
    c.getContext('2d').drawImage(img, 0, 0);
    logoImage = c; done();
  };
  img.src = BRAND.logo;
});
function paint() {
  document.documentElement.style.setProperty('--c', settings.colour);
  document.documentElement.style.setProperty('--l', settings.line);
  document.documentElement.style.setProperty('--e', settings.edge);
}
function saveSettings() {
  store.set('settings', settings);
  paint();
  $('ready').replaceChildren();
}
function buildSettings() {
  document.querySelectorAll('[data-s]').forEach(i => {
    const k = i.dataset.s, check = i.type === 'checkbox';
    i[check ? 'checked' : 'value'] = settings[k];
    i.addEventListener('input', () => {
      settings[k] = check ? i.checked : i.value;
      if (k === 'wmText' && i.value.trim()) settings.watermark = document.querySelector('[data-s=watermark]').checked = true;
      saveSettings();
      if (k === 'sep') show();
    });
  });
  $('logoColours').onclick = () => {
    Object.assign(settings, COLOURS);
    for (const k in COLOURS) document.querySelector(`[data-s=${k}]`).value = COLOURS[k];
    saveSettings();
  };
  $('brandLogo').src = BRAND.logo;
  paint();
}

/* ---------- export ---------- */
async function exportPdf(kind, button) {
  if (!paper.length) return say('No PDF made: there are no questions in the paper. Tap "Make paper" first.');
  button.disabled = true; say('Preparing PDF...', true);
  try {
    const chosen = paper.slice(), items = [], heads = {};
    for (const q of chosen) {
      const data = await load(q.f);
      items.push({ q, data: data.q[q.k], source: source(q), group: groupOf(q) }); heads[q.f] = data.head;
    }
    await brandReady;
    const total = marks(chosen);
    const info = { marks: total, time: time(total), topics: topicsIn(chosen), subtitle: { 1: 'Higher Tier \u2013 1H', 2: 'Higher Tier \u2013 2H', B: 'Higher Tier \u2013 1H and 2H' }[unit()] };
    const s = { ...settings, logoImage, teacher: BRAND.name };
    const blob = kind === 'qp' ? PDF.questionPaper(items, s, info) : PDF.markScheme(items, heads, s, info);
    const name = `${(settings.title || 'Paper').replace(/[\\/:*?"<>|]+/g, '-')} - ${kind === 'qp' ? 'Questions' : 'Mark Scheme'}.pdf`;
    offer(kind, blob, name); say('PDF ready: use the buttons under "Your paper".', true);
  } catch (e) { say('The PDF was not made. ' + e.message); }
  button.disabled = false;
}
// iPhone only opens the share sheet from a fresh tap, so show buttons once the file is ready
const urls = {};
function offer(kind, blob, name) {
  $('ready').querySelectorAll(`[data-k=${kind}]`).forEach(e => e.remove());
  if (urls[kind]) URL.revokeObjectURL(urls[kind]);
  urls[kind] = URL.createObjectURL(blob);
  const a = el('a', { href: urls[kind], download: name, textContent: `Download: ${name}` });
  a.dataset.k = kind; $('ready').append(a);
  const file = new File([blob], name, { type: 'application/pdf' });
  if (navigator.canShare?.({ files: [file] })) {
    const b = el('button', { type: 'button', className: 'primary', textContent: `Share or save: ${name}`,
      onclick: () => navigator.share({ files: [file] }).catch(e => { if (e.name !== 'AbortError') say('Sharing did not work in this browser. Use the Download button instead.'); }) });
    b.dataset.k = kind; $('ready').append(b);
  }
}

buildChoices(); buildSettings(); showFixes(); refresh();
for (const id of ['unit', 'chapters', 'sessions', 'total', 'pE', 'pM', 'pH'])
  $(id).addEventListener('change', e => { if (!e.target.classList.contains('group')) refresh(); });
$('all').onclick = () => { $('chapters').querySelectorAll('input').forEach(i => i.checked = true); refresh(); };
$('none').onclick = () => { $('chapters').querySelectorAll('input').forEach(i => i.checked = false); refresh(); };
$('make').onclick = make;
$('toastClose').onclick = () => say('');
document.querySelectorAll('[data-pdf]').forEach(b => b.onclick = () => exportPdf(b.dataset.pdf, b));
$('copyFix').onclick = () => navigator.clipboard?.writeText($('fixes').value).then(() => say('Copied.', true), () => { $('fixes').select(); say('Copying was blocked. The text is selected: copy it by hand.'); });
$('clearFix').onclick = () => { if (!confirm('Reset all your corrections?')) return; fixes = {}; store.set('fixes', fixes); paper = []; showFixes(); refresh(); show(); };
