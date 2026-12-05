(() => {
  const btn = document.querySelector('[data-menu]');
  const nav = btn && document.getElementById(btn.getAttribute('aria-controls'));
  if (!btn || !nav) return;
  const set = (open) => { nav.hidden = !open; btn.setAttribute('aria-expanded', String(open)); btn.textContent = open ? 'Stäng' : 'Meny'; };
  btn.addEventListener('click', () => set(nav.hidden));
  nav.addEventListener('click', (e) => { if (e.target.closest('a')) set(false); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !nav.hidden) { set(false); btn.focus(); } });
})();
(() => {
  const hd = document.querySelector('.hd');
  if (!hd || !document.querySelector('.hero')) return;
  const on = () => hd.classList.toggle('is-solid', scrollY > 80);
  on(); addEventListener('scroll', on, { passive: true });
})();
