(() => {
  document.documentElement.classList.add('js');

  // Mobilmeny
  const drawer = document.getElementById('drawer');
  const openBtn = document.querySelector('[data-open-menu]');
  if (drawer && openBtn) {
    const closeEls = drawer.querySelectorAll('[data-close-menu]');
    const panel = drawer.querySelector('.drawer__panel');
    const open = () => {
      drawer.classList.add('is-open');
      drawer.removeAttribute('aria-hidden');
      openBtn.setAttribute('aria-expanded', 'true');
      document.body.style.overflow = 'hidden';
      panel.querySelector('a, button').focus();
    };
    const close = () => {
      drawer.classList.remove('is-open');
      drawer.setAttribute('aria-hidden', 'true');
      openBtn.setAttribute('aria-expanded', 'false');
      document.body.style.overflow = '';
      openBtn.focus();
    };
    openBtn.addEventListener('click', open);
    closeEls.forEach((el) => el.addEventListener('click', close));
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && drawer.classList.contains('is-open')) close(); });
  }

  // Säsongsväljare: vinter och sommar
  const root = document.documentElement;
  const seasonBtns = document.querySelectorAll('[data-season]');
  const syncSeason = () => {
    const cur = root.getAttribute('data-sasong') || 'vinter';
    seasonBtns.forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.season === cur)));
  };
  seasonBtns.forEach((b) => b.addEventListener('click', () => {
    root.setAttribute('data-sasong', b.dataset.season);
    try { localStorage.setItem('au-sasong', b.dataset.season); } catch (e) { /* privat läge */ }
    syncSeason();
  }));
  syncSeason();

  // Produktrad med pilar
  document.querySelectorAll('.rail-wrap').forEach((wrap) => {
    const rail = wrap.querySelector('.rail');
    const prev = wrap.querySelector('.rail-btn--prev');
    const next = wrap.querySelector('.rail-btn--next');
    if (!rail || !prev || !next) return;
    const step = () => rail.clientWidth * 0.8;
    const update = () => {
      prev.disabled = rail.scrollLeft < 8;
      next.disabled = rail.scrollLeft + rail.clientWidth >= rail.scrollWidth - 8;
    };
    prev.addEventListener('click', () => rail.scrollBy({ left: -step(), behavior: 'smooth' }));
    next.addEventListener('click', () => rail.scrollBy({ left: step(), behavior: 'smooth' }));
    rail.addEventListener('scroll', update, { passive: true });
    window.addEventListener('resize', update);
    update();
  });

  // Lekpanel för typsnitt och palett (bara för test: ?lek i adressen)
  let lekOn = false;
  try { lekOn = sessionStorage.getItem('au-lek') === '1'; } catch (e) { /* privat läge */ }
  if (lekOn && window.AU_LEK) {
    const opts = (obj, cur) => Object.entries(obj).map(([k, v]) => `<option value="${k}"${k === cur ? ' selected' : ''}>${v}</option>`).join('');
    const box = document.createElement('div');
    box.className = 'lek';
    box.innerHTML = `<b>Testläge</b>
      <label>Typsnitt<select data-lek="font"><option value="archivo"${root.getAttribute('data-font') ? '' : ' selected'}>Archivo</option>${opts(AU_LEK.fonts, root.getAttribute('data-font') || '')}</select></label>
      <label>Palett<select data-lek="palett">${opts(AU_LEK.palettes, root.getAttribute('data-palett') || '')}</select></label>
      <button type="button" data-lek="close" aria-label="Stäng testläge">×</button>`;
    document.body.appendChild(box);
    const store = (k, v) => { try { v ? sessionStorage.setItem('au-' + k, v) : sessionStorage.removeItem('au-' + k); } catch (e) { /* */ } };
    box.querySelector('[data-lek="font"]').addEventListener('change', (e) => { const v = e.target.value; AU_font(v === 'archivo' ? '' : v); store('font', v === 'bricolage' ? '' : v); });
    box.querySelector('[data-lek="palett"]').addEventListener('change', (e) => { AU_palett(e.target.value); store('palett', e.target.value); });
    box.querySelector('[data-lek="close"]').addEventListener('click', () => {
      ['lek', 'font', 'palett'].forEach((k) => store(k, ''));
      AU_font('bricolage'); AU_palett(''); box.remove();
    });
  }

  // Ett inträdesmönster, en gång per element
  const items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px' });
    items.forEach((el) => io.observe(el));
  } else {
    items.forEach((el) => el.classList.add('is-in'));
  }
})();
