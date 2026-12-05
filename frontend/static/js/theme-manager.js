/* Theme switching + persistence (localStorage + cookie + user account). */
(function () {
  const link = document.getElementById('theme-css');
  const themes = window.VBB_THEMES || {};

  function apply(key) {
    const t = themes[key];
    if (!t || !link) return;
    link.href = window.VBB_STATIC + 'css/themes/' + t.css;
    document.documentElement.dataset.theme = key;
    try { localStorage.setItem('vbb_theme', key); } catch (e) {}
    document.querySelectorAll('[data-theme-key]').forEach(function (el) {
      el.classList.toggle('active', el.dataset.themeKey === key);
    });
  }

  function save(key) {
    return fetch('/api/theme', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ theme: key })
    }).catch(function () {});
  }

  document.addEventListener('click', function (e) {
    const chip = e.target.closest('[data-theme-key]');
    if (chip) {
      apply(chip.dataset.themeKey);
      save(chip.dataset.themeKey);
      const sw = document.getElementById('theme-switcher');
      if (sw) sw.classList.remove('open');
      return;
    }
    const toggle = e.target.closest('#theme-toggle');
    const sw = document.getElementById('theme-switcher');
    if (toggle && sw) { sw.classList.toggle('open'); return; }
    if (sw && !e.target.closest('#theme-switcher')) sw.classList.remove('open');
  });

  // First visit with a saved local choice but no cookie yet
  try {
    const saved = localStorage.getItem('vbb_theme');
    if (saved && themes[saved] && saved !== window.VBB_CURRENT_THEME && !document.cookie.includes('vbb_theme=')) {
      apply(saved); save(saved);
    }
  } catch (e) {}

  window.VBBTheme = { apply: apply };
})();
