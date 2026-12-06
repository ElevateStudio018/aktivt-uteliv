// Delsajterna: daterat innehåll, film i toppen
(() => {
  // Rader med slutdatum göms dagen efter, rader med startdatum visas från den dagen
  const today = new Date();
  const iso = today.getFullYear() + '-' + String(today.getMonth() + 1).padStart(2, '0') + '-' + String(today.getDate()).padStart(2, '0');
  document.querySelectorAll('[data-until]').forEach((el) => { if (el.dataset.until < iso) el.hidden = true; });
  document.querySelectorAll('[data-from]').forEach((el) => { el.hidden = el.dataset.from > iso; });
  document.querySelectorAll('.event-list').forEach((list) => {
    if (list.querySelector('.event:not([hidden])')) return;
    list.classList.add('is-empty');
    const empty = list.parentElement.querySelector('.event-empty');
    if (empty) empty.hidden = false;
  });

  // Filmen i toppen: laddas inte vid datasparläge eller minskad rörelse, och går att pausa
  const ICON_PAUSE = '<svg viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path d="M3 2h3.5v12H3zM9.5 2H13v12H9.5z"/></svg>';
  const ICON_PLAY = '<svg viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path d="M4 2l10 6-10 6z"/></svg>';
  const conn = navigator.connection || {};
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches || conn.saveData === true;
  document.querySelectorAll('.hero--video video[data-src]').forEach((video) => {
    if (still) return;
    const small = matchMedia('(max-width: 767px)').matches && video.dataset.srcMobil;
    video.muted = true;
    video.src = small ? video.dataset.srcMobil : video.dataset.src;
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'hero__pause';
    const sync = () => {
      btn.innerHTML = video.paused ? ICON_PLAY : ICON_PAUSE;
      btn.setAttribute('aria-label', video.paused ? 'Spela filmen' : 'Pausa filmen');
    };
    btn.addEventListener('click', () => { if (video.paused) video.play().catch(() => {}); else video.pause(); });
    video.addEventListener('play', sync);
    video.addEventListener('pause', sync);
    video.addEventListener('error', () => { video.hidden = true; btn.remove(); }, { once: true });
    video.closest('.hero').appendChild(btn);
    sync();
    video.play().catch(() => {});
  });
})();
