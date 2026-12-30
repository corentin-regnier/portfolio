// Motion and shortcuts. The site reads the same without this file: nothing is hidden while waiting for it.
const $ = (s, el = document) => el.querySelector(s), $$ = (s, el = document) => [...el.querySelectorAll(s)];
const root = document.documentElement, BASE = new URL('..', import.meta.url);
const calm = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const EASE = 'cubic-bezier(.2,.8,.2,1)';
const plain = (s) => s.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase();
const make = (tag, props = {}, ...children) => { const e = Object.assign(document.createElement(tag), props); e.append(...children); return e; };

/* ---------- entrance, once on screen ---------- */
const jobs = new WeakMap();
const watcher = new IntersectionObserver((entries) => entries.forEach((e) => {
  if (!e.isIntersecting) return;
  watcher.unobserve(e.target); jobs.get(e.target)?.();
}), { rootMargin: '0px 0px -6% 0px' });
const onSeen = (el, run) => { jobs.set(el, run); watcher.observe(el); };
const rise = (el, delay = 0, y = 22) => el.animate([{ opacity: 0, transform: `translateY(${y}px)` }, { opacity: 1, transform: 'none' }], { duration: 480, delay, easing: EASE, fill: 'backwards' });

function count(el) {
  const to = Number(el.dataset.count), t0 = performance.now();
  const step = (t) => { const k = Math.min(1, Math.max(0, (t - t0) / 1100)); el.textContent = Math.round(to * (1 - (1 - k) ** 3)); if (k < 1) requestAnimationFrame(step); };
  requestAnimationFrame(step);
  setTimeout(() => { el.textContent = to; }, 1300); // background tab: no animation frame
}
if (!calm()) {
  for (const group of $$('.grid, .steps, .figures')) [...group.children].forEach((el, i) => onSeen(el, () => rise(el, (i % 3) * 70)));
  for (const el of $$('.prose > h2, .prose > p, .prose > ul:not(.contact), blockquote, .neighbours > a')) onSeen(el, () => rise(el, 0, 14));
  for (const el of $$('[data-count]')) onSeen(el, () => count(el));
  for (const el of $$('.tetris')) { el.classList.add('wait'); onSeen(el, () => el.classList.remove('wait')); }
  const line = $('.hero .typed');
  if (line) {
    const text = line.textContent;
    line.textContent = '';
    [...text].forEach((c, i) => setTimeout(() => { line.textContent += c; }, 350 + i * 38));
  }
}

/* ---------- light under the pointer, depth of the arrows ---------- */
let frame = 0;
const LIT = '.panel, .card, .figure, .hero, .neighbours > a';
document.addEventListener('pointermove', (e) => {
  if (frame || e.pointerType === 'touch') return;
  frame = requestAnimationFrame(() => {
    frame = 0;
    const box = e.target.closest?.(LIT);
    if (!box) return;
    const r = box.getBoundingClientRect(), x = e.clientX - r.left;
    box.style.setProperty('--mx', `${x}px`); box.style.setProperty('--my', `${e.clientY - r.top}px`);
    if (!calm()) box.style.setProperty('--px', (x / r.width - .5).toFixed(3));
  });
}, { passive: true });

/* ---------- feedback ---------- */
function sparks(x, y, n = 10) {
  if (calm()) return;
  for (let i = 0; i < n; i++) {
    const s = make('i', { className: 'spark' }), turn = `rotate(${(i / n) * 2 * Math.PI + Math.random() * .5}rad)`;
    s.style.left = `${x}px`; s.style.top = `${y}px`; document.body.append(s);
    s.animate([{ transform: `${turn} translateX(12px)`, opacity: 1 }, { transform: `${turn} translateX(${40 + Math.random() * 30}px) scaleX(.3)`, opacity: 0 }], { duration: 520, easing: 'cubic-bezier(.1,.7,.3,1)' }).finished.finally(() => s.remove());
  }
}
const live = make('div', { className: 'toast' }); live.setAttribute('role', 'status'); document.body.append(live);
let toastTimer;
function toast(text) { live.textContent = text; live.classList.add('on'); clearTimeout(toastTimer); toastTimer = setTimeout(() => live.classList.remove('on'), 3000); }
async function copy(text, from) {
  try { await navigator.clipboard.writeText(text); toast(`Copié : ${text}`); } catch { toast(`Copie impossible. L'adresse : ${text}`); return; }
  if (from) { const r = from.getBoundingClientRect(); sparks(r.left + r.width / 2, r.top + r.height / 2); }
}
for (const b of $$('[data-copy]')) b.onclick = () => copy(b.dataset.copy, b);

/* ---------- theme: the new colours open in a circle from the button ---------- */
const isDark = () => (root.dataset.theme ?? (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light')) === 'dark';
function swapTheme() {
  const button = $('#theme'), apply = () => { const t = isDark() ? 'light' : 'dark'; root.dataset.theme = t; try { localStorage.setItem('theme', t); } catch { /* not remembered */ } };
  if (calm() || !document.startViewTransition) { apply(); return; }
  const r = button.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2, far = Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y));
  root.classList.add('theme-swap');
  const t = document.startViewTransition(apply);
  t.ready.then(() => root.animate({ clipPath: [`circle(0 at ${x}px ${y}px)`, `circle(${far}px at ${x}px ${y}px)`] }, { duration: 520, easing: 'ease-in-out', pseudoElement: '::view-transition-new(root)' })).catch(() => {});
  t.finished.finally(() => root.classList.remove('theme-swap'));
}
$('#theme').onclick = swapTheme;

/* ---------- project filter ---------- */
const filters = $('.filters'), liste = $('#liste'), cards = $$('#liste > .card');
if (filters) {
  const more = $('#more'), top = Number(liste.dataset.top);
  const show = (theme) => {
    $$('button', filters).forEach((x) => x.setAttribute('aria-pressed', String(x.dataset.theme === theme)));
    cards.forEach((c, i) => { c.hidden = theme === 'top' ? i >= top : Boolean(theme) && c.dataset.theme !== theme; });
    liste.classList.toggle('filtered', Boolean(theme) && theme !== 'top');
    liste.classList.toggle('top3', theme === 'top');
    more.hidden = theme !== 'top';
    try { sessionStorage.setItem('projects', theme); } catch { /* not remembered */ }
  };
  const change = (theme) => {
    if (calm() || !document.startViewTransition) { show(theme); return; }
    cards.forEach((c, i) => { c.style.viewTransitionName = `card-${i}`; });
    root.classList.add('sorting');
    document.startViewTransition(() => show(theme)).finished.finally(() => { root.classList.remove('sorting'); cards.forEach((c) => { c.style.viewTransitionName = ''; }); });
  };
  filters.onclick = (e) => { const b = e.target.closest('button'); if (b && b.getAttribute('aria-pressed') !== 'true') change(b.dataset.theme); };
  // The button disappears: the keyboard goes on with the first project it revealed.
  more.onclick = () => { change(''); setTimeout(() => $('a', cards[top]).focus({ preventScroll: true }), 60); };
  // Back from a project page: same choice as before.
  let last = 'top';
  try { last = sessionStorage.getItem('projects') ?? 'top'; } catch { /* storage blocked */ }
  show($$('button', filters).some((x) => x.dataset.theme === last) ? last : 'top');
}

/* ---------- page change: the picture of the card becomes the diagram, and back ---------- */
const cardOf = (url) => $$('.card, .neighbours > a').find((c) => (c.href ?? $('a', c)?.href) === String(url).split('#')[0]);
const pictureOf = (url) => { const c = url && cardOf(url); return c && $('.shot', c); };
function lend(el, transition) {
  if (!el || !transition) return;
  const own = $('figure .stage'); // one name per page
  if (own) own.style.viewTransitionName = 'none';
  el.style.viewTransitionName = 'picture';
  transition.finished.finally(() => { el.style.viewTransitionName = ''; if (own) own.style.viewTransitionName = ''; });
}
addEventListener('pageswap', (e) => lend(pictureOf(e.activation?.entry?.url), e.viewTransition));
addEventListener('pagereveal', (e) => { if (!$('figure .stage')) lend(pictureOf(globalThis.navigation?.activation?.from?.url), e.viewTransition); });

/* ---------- diagram: full screen, animation on or off ---------- */
const stage = $('figure .stage');
if (stage) {
  const still = $('#still');
  still.onclick = () => { const off = stage.classList.toggle('off'); still.textContent = off ? 'Relancer l\'animation' : 'Arrêter l\'animation'; };
  stage.onclick = (e) => {
    if (e.ctrlKey || e.metaKey || e.shiftKey) return;
    e.preventDefault();
    const close = make('button', { type: 'button', className: 'button', textContent: '← Retour au projet' });
    const inner = stage.cloneNode(true); inner.removeAttribute('href');
    const d = make('dialog', { className: 'zoom' }, make('div', { className: 'pan' }, inner), close);
    d.setAttribute('aria-label', 'Schéma en grand');
    d.onclick = () => d.close(); // a click anywhere goes back
    // The Back button of the browser, or the gesture of the phone, closes the picture instead of leaving the page.
    const back = () => d.close();
    history.pushState({ zoom: true }, ''); addEventListener('popstate', back);
    d.onclose = () => { removeEventListener('popstate', back); d.remove(); if (history.state?.zoom) history.back(); stage.focus({ preventScroll: true }); };
    document.body.append(d); d.showModal();
  };
}

/* ---------- table of contents: where the reader is ---------- */
const toc = $$('.toc a');
if (toc.length) {
  const heads = toc.map((a) => document.getElementById(decodeURIComponent(a.hash.slice(1))));
  // Near the end of the page a section cannot reach the top: the one picked stays current until the reader moves.
  const fromHash = () => heads.findIndex((h) => h.id === decodeURIComponent(location.hash.slice(1)));
  // After a reload or a return to the page, the browser restores the scroll position: the hash says nothing about it.
  let picked = performance.getEntriesByType('navigation')[0]?.type === 'navigate' ? fromHash() : -1;
  const mark = () => {
    let at = heads.findLastIndex((h) => h.getBoundingClientRect().top < innerHeight * .35);
    if (scrollY + innerHeight >= root.scrollHeight - 4) at = heads.length - 1;
    if (picked >= 0) at = picked;
    toc.forEach((a, i) => { if (i === at) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
  };
  toc.forEach((a, i) => a.addEventListener('click', (e) => {
    if (!(e.ctrlKey || e.metaKey || e.shiftKey || e.altKey)) { picked = i; mark(); }
  }));
  addEventListener('hashchange', () => { picked = fromHash(); mark(); });
  const release = () => { picked = -1; };
  for (const type of ['wheel', 'touchstart', 'pointerdown', 'keydown']) addEventListener(type, release, { passive: true });
  addEventListener('scroll', mark, { passive: true }); mark();
}

/* ---------- quick search (Ctrl+K) ---------- */
let index;
async function openSearch() {
  if ($('dialog.palette')) return;
  const input = make('input', { type: 'text', placeholder: 'Un projet, un outil, une page…', autocomplete: 'off', spellcheck: false });
  for (const [k, v] of Object.entries({ role: 'combobox', 'aria-expanded': 'true', 'aria-controls': 'pal-list', 'aria-autocomplete': 'list', 'aria-label': 'Rechercher' })) input.setAttribute(k, v);
  const list = make('div', { id: 'pal-list' }); list.setAttribute('role', 'listbox'); list.setAttribute('aria-label', 'Résultats');
  const prompt = make('span', { className: 'pal-prompt', textContent: '$' }); prompt.setAttribute('aria-hidden', 'true');
  const shut = make('button', { type: 'button', className: 'pal-close', textContent: 'Fermer' });
  const d = make('dialog', { className: 'palette' }, make('div', { className: 'pal-field' }, prompt, input, shut), list);
  d.setAttribute('aria-label', 'Recherche rapide');
  shut.onclick = () => d.close(); d.onclose = () => d.remove(); d.onclick = (e) => { if (e.target === d) d.close(); };
  document.body.append(d); d.showModal(); input.focus();
  let items = [], shown = [], at = 0;
  const select = (i) => {
    at = i;
    $$('[role=option]', list).forEach((o, n) => { o.setAttribute('aria-selected', String(n === at)); if (n === at) { input.setAttribute('aria-activedescendant', o.id); o.scrollIntoView({ block: 'nearest' }); } });
  };
  const run = (item) => { if (!item) return; d.close(); if (item.run) item.run(); else location.href = new URL(item.url, BASE); };
  const draw = () => {
    const words = plain(input.value).split(/\s+/).filter(Boolean);
    const rank = (x) => words.reduce((n, w) => n + (plain(x.label).includes(w) ? 0 : 1), 0);
    shown = items.filter((x) => words.every((w) => plain(`${x.label} ${x.hint} ${x.text ?? ''}`).includes(w))).sort((a, b) => rank(a) - rank(b));
    list.replaceChildren(...shown.map((x, i) => {
      const o = make('div', { id: `pal-${i}` }, make('span', { textContent: x.label }), make('small', { textContent: x.hint }));
      o.setAttribute('role', 'option'); o.onclick = () => run(x); o.onpointermove = () => { if (at !== i) select(i); };
      return o;
    }));
    if (shown.length) select(0);
    else { input.removeAttribute('aria-activedescendant'); list.append(make('p', { textContent: items.length ? 'Aucun résultat.' : 'Recherche indisponible.' })); }
  };
  input.oninput = draw;
  input.onkeydown = (e) => {
    const n = shown.length;
    if (e.key === 'ArrowDown' && n) { e.preventDefault(); select((at + 1) % n); }
    else if (e.key === 'ArrowUp' && n) { e.preventDefault(); select((at - 1 + n) % n); }
    else if (e.key === 'Enter' && !e.isComposing) { e.preventDefault(); run(shown[at]); }
  };
  index ??= await fetch(new URL('assets/recherche.json', BASE)).then((r) => (r.ok ? r.json() : null)).catch(() => null);
  if (index) items = [...index.items, { label: 'Copier mon e-mail', hint: 'Action', text: 'contact adresse mail', run: () => copy(index.email) }, { label: isDark() ? 'Passer en thème clair' : 'Passer en thème sombre', hint: 'Action', text: 'couleur apparence', run: swapTheme }];
  draw();
}
$('#search').onclick = openSearch;
addEventListener('keydown', (e) => { if ((e.ctrlKey || e.metaKey) && !e.altKey && !e.shiftKey && e.key.toLowerCase() === 'k') { e.preventDefault(); openSearch(); } });
