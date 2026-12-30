// Loaded in <head> before the first paint: remembered theme, and a flag for what needs a script.
(() => {
  const root = document.documentElement;
  root.dataset.js = '';
  try { const t = localStorage.getItem('theme'); if (t === 'light' || t === 'dark') root.dataset.theme = t; } catch { /* storage blocked: system theme */ }
})();
