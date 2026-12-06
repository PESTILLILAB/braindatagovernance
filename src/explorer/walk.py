# Guided walkthrough of a worked example: the answers start hidden and are revealed one step at a time, with a
# spotlight on the step and a card beside it giving the step's question, the answer and the note. Each tool ends with
# its result, and the example with its determination. Leaving shows the whole example again. Used by gen.py.

TOOL_INTRO = {
    'Tool 1': 'Tool 1 decides whether the data are human neurodata in scope, and sets the risk tier: how easily the data '
              'could be traced back to a person, or reveal something about them.',
    'Tool 2': 'Tool 2 looks at the sharing: who gets the data, how and where, and whether approvals and safeguards are '
              'in place. Its result says whether the sharing can go ahead.',
    'Tool 3': 'Tool 3 looks at anything made from the data, such as features, embeddings or a trained model, and '
              'whether it carries the same risk as the data.',
    'Tool 4': 'Tool 4 picks the agreement modules the arrangement needs. Each Yes adds a module to the agreement.',
}

CSS = '''
.walkbtn{margin:4px 0 14px;background:var(--accent);color:#fff;border:0;border-radius:8px;padding:8px 14px;font:600 .92rem var(--font);cursor:pointer}
.walkbtn:hover{background:var(--accent2)}
.walkrow{display:flex;flex-wrap:wrap;align-items:center;gap:6px 16px;margin:4px 0 14px}
.walkrow .walkbtn{margin:0}
.ezgovlink{font-weight:600;font-size:.92rem}
.walking tr.wk-hidden td.anscol>*,.walking tr.wk-hidden td.m{visibility:hidden}
.walking .wk-hidden-res .stepq,.walking .wk-hidden-det{visibility:hidden}
.walking tr.wk-now{outline:2px solid var(--accent);outline-offset:-2px}
.wk-block{position:fixed;inset:0;z-index:300}
.wk-ring{position:fixed;z-index:301;border:2px solid var(--accent);border-radius:8px;pointer-events:none;box-shadow:0 0 0 9999px rgba(10,20,30,.45);transition:left .25s,top .25s,width .25s,height .25s}
.wk-ring.none{border:0;width:0;height:0;left:50%;top:50%}
.wk-card{position:fixed;z-index:302;width:min(420px,calc(100vw - 32px));background:var(--panel);color:var(--fg);border:1px solid var(--line);border-radius:10px;padding:14px 18px;box-shadow:0 18px 48px rgba(0,0,0,.3);transition:left .25s,top .25s}
.wk-card .wk-top{display:flex;justify-content:space-between;font-size:.8rem;color:var(--muted)}
.wk-card .wk-top button{background:none;border:0;color:var(--muted);text-decoration:underline;cursor:pointer;font:inherit;padding:0}
.wk-card h4{margin:6px 0 8px;font-size:1.02rem}
.wk-card p{margin:0 0 10px;font-size:.92rem;line-height:1.5}
.wk-card .wk-q{border-left:3px solid var(--accent);padding-left:10px;color:var(--muted)}
.wk-card .wk-k{font-size:.75rem;text-transform:uppercase;letter-spacing:.04em;color:var(--muted);margin:0 0 2px}
.wk-card .wk-act{display:flex;justify-content:flex-end;gap:8px}
.wk-card .wk-act button{border:1px solid var(--line);background:var(--panel);color:var(--fg);border-radius:6px;padding:6px 14px;font:500 .9rem var(--font);cursor:pointer}
.wk-card .wk-act button.go{background:var(--accent);border-color:var(--accent);color:#fff}
.wk-card .wk-act button:disabled{opacity:.4;cursor:default}
@media (prefers-reduced-motion:reduce){.wk-ring,.wk-card{transition:none}}
@media print{.walkbtn,.ezgovlink{display:none}}
'''

JS = r'''
(function(){
const TOOL_INTRO = __TOOL_INTRO__;
let W = null;   // {sec, cards, i}
const q = (s, r) => (r || document).querySelector(s), qa = (s, r) => [...(r || document).querySelectorAll(s)];
function el(t, c, x) { const e = document.createElement(t); if (c) e.className = c; if (x != null) e.textContent = x; return e; }

function cardsFor(sec) {          // the walkthrough's cards, in order; each says how much of the example is shown
  const cards = [], rows = qa('tr[data-step]', sec), tools = qa('.toolcard', sec);
  const at = (target, title, body, state) => cards.push({target, title, body, ...state});
  let shown = 0, results = 0;
  at(q('.lead', sec), q('h3', sec).textContent, ['This walkthrough goes through the example one step at a time. The answers are hidden until each step is reached. Press Next, or use the arrow keys; Esc leaves.'], {shown, results});
  at(q('.facts', sec), 'Who shares what, and where', ['The data provider, the recipient, the data, and the countries involved. The determination at the bottom stays hidden until the end.'], {shown, results});
  tools.forEach(tc => {
    const name = tc.dataset.tool;
    at(q('.tchead', tc), tc.querySelector('.tchead .stepno').textContent, [TOOL_INTRO[name.split(' (')[0]] || ''], {shown, results});
    qa('tr[data-step]', tc).forEach(tr => {
      shown++;
      const step = tr.dataset.step, ans = q('td.anscol', tr).textContent.trim(), note = q('td.m', tr).textContent.trim();
      const title = /^check/i.test(step) ? 'Applicability checkpoint' : /^final/i.test(step) ? 'Final decision' : 'Step ' + step;
      const body = [];
      if (tr.dataset.q) body.push({k: 'The question', q: tr.dataset.q});
      body.push({k: 'The answer', t: ans});
      if (note) body.push({k: 'Why', t: note});
      at(tr, title, body, {shown, results, now: tr});
    });
    results++;
    at(q('.tchead', tc), 'Result of ' + name.split(' (')[0], [q('.tchead .stepq', tc).textContent.trim()], {shown, results});
  });
  const det = q('.facts .verdict', sec);
  at(det, 'The determination', [det.textContent.trim()], {shown, results, det: true});
  const two = q('.two', sec);
  if (two) at(two, 'What decides the case', ['The legal points the outcome rests on, and the questions to put to counsel before going ahead.'], {shown, results, det: true});
  const ag = q('details.agree', sec);
  if (ag) at(ag, 'The agreement', ['How the MDTAA Schedules would be completed for this example. The details are invented, to show a finished agreement. Open it after the walkthrough.'], {shown, results, det: true});
  cards.push({target: null, title: 'That’s the whole example', body: ['The full example is shown again when you leave. Pick another example above, or open the Toolkit tab to read every step of each tool.'], shown, results, det: true, last: true});
  return cards;
}

function apply(c) {               // reveal the steps and results reached so far
  const rows = qa('tr[data-step]', W.sec), tools = qa('.toolcard', W.sec);
  rows.forEach((r, i) => { r.classList.toggle('wk-hidden', i >= c.shown); r.classList.toggle('wk-now', r === c.now); });
  tools.forEach((t, i) => t.classList.toggle('wk-hidden-res', i >= c.results));
  q('.facts', W.sec).lastElementChild.classList.toggle('wk-hidden-det', !c.det);
}

function place(t, ring, box) {
  const vw = innerWidth, vh = innerHeight, CW = box.offsetWidth, CH = box.offsetHeight, G = 14;
  if (!t) { box.style.left = (vw - CW) / 2 + 'px'; box.style.top = (vh - CH) / 2 + 'px'; return; }
  const r = t.getBoundingClientRect(), x = Math.max(4, r.left - 6), y = Math.max(4, r.top - 6);
  const w = Math.min(r.width + 12, vw - x - 4), h = Math.min(r.height + 12, vh - y - 4);
  Object.assign(ring.style, {left: x + 'px', top: y + 'px', width: w + 'px', height: h + 'px'});
  let left = x, top;
  if (y + h + G + CH < vh) top = y + h + G;
  else if (y - G - CH > 0) top = y - G - CH;
  else if (x + w + G + CW < vw) { left = x + w + G; top = Math.max(16, Math.min(y, vh - CH - 16)); }
  else top = vh - CH - 16;
  box.style.left = Math.max(16, Math.min(left, vw - CW - 16)) + 'px'; box.style.top = top + 'px';
}

function show() {
  const c = W.cards[W.i];
  qa('.wk-block,.wk-ring,.wk-card').forEach(x => x.remove());
  apply(c);
  if (c.target) c.target.scrollIntoView({block: 'center'});
  const block = el('div', 'wk-block'), ring = el('div', 'wk-ring' + (c.target ? '' : ' none')), box = el('div', 'wk-card');
  box.setAttribute('role', 'dialog'); box.setAttribute('aria-label', 'Walkthrough');
  const top = el('div', 'wk-top'), leave = el('button', null, 'Leave walkthrough');
  leave.onclick = end; top.append(el('span', null, `${W.i + 1} of ${W.cards.length}`), leave);
  box.append(top, el('h4', null, c.title));
  c.body.forEach(b => {
    if (typeof b === 'string') { if (b) box.appendChild(el('p', null, b)); return; }
    box.appendChild(el('p', 'wk-k', b.k));
    box.appendChild(el('p', b.q ? 'wk-q' : null, b.q || b.t));
  });
  const act = el('div', 'wk-act'), back = el('button', null, 'Back'), next = el('button', 'go', c.last ? 'Finish' : W.i ? 'Next' : 'Start');
  back.disabled = W.i === 0; back.onclick = () => go(-1); next.onclick = () => go(1);
  act.append(back, next); box.appendChild(act);
  document.body.append(block, ring, box);
  requestAnimationFrame(() => place(c.target, ring, box));
  next.focus();
}

function go(d) { if (!W) return; if (d > 0 && W.cards[W.i].last) return end(); W.i = Math.max(0, Math.min(W.cards.length - 1, W.i + d)); show(); }
function end() {
  if (!W) return;
  qa('.wk-block,.wk-ring,.wk-card').forEach(x => x.remove());
  W.sec.classList.remove('walking');
  qa('.wk-hidden,.wk-now', W.sec).forEach(r => r.classList.remove('wk-hidden', 'wk-now'));
  qa('.wk-hidden-res,.wk-hidden-det', W.sec).forEach(r => r.classList.remove('wk-hidden-res', 'wk-hidden-det'));
  W = null;
}
function start(sec) { end(); W = {sec, cards: cardsFor(sec), i: 0}; sec.classList.add('walking'); show(); }

qa('.walkbtn').forEach(b => b.addEventListener('click', () => start(b.closest('.subpanel'))));
addEventListener('keydown', e => { if (!W) return; if (e.key === 'Escape') end(); else if (e.key === 'ArrowRight') go(1); else if (e.key === 'ArrowLeft') go(-1); });
addEventListener('resize', () => { if (W) show(); });
addEventListener('hashchange', end);
})();
'''


def js():
    import json
    return JS.replace('__TOOL_INTRO__', json.dumps(TOOL_INTRO))
