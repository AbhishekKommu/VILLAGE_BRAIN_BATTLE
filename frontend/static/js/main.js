// Shared site-wide behaviour. Highlight the active nav link and fade flash messages.
(function () {
  document.querySelectorAll('.nav-links a').forEach(function (a) {
    if (a.getAttribute('href') === window.location.pathname) a.classList.add('active');
  });
  setTimeout(function () {
    document.querySelectorAll('.flash').forEach(function (f) {
      f.style.transition = 'opacity .6s'; f.style.opacity = '0';
      setTimeout(function () { f.remove(); }, 700);
    });
  }, 4500);
})();
