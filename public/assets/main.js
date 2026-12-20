// Scroll reveal + hand-drawn stroke animation. The page is fully usable without this file.
(function () {
  var root = document.documentElement;
  root.classList.add('js');

  var year = document.querySelector('[data-year]');
  if (year) year.textContent = new Date().getFullYear();

  // The hero is on screen at load: draw its strokes straight away.
  var hero = document.querySelector('.hero');
  requestAnimationFrame(function () {
    requestAnimationFrame(function () { if (hero) hero.classList.add('is-drawn'); });
  });

  var items = document.querySelectorAll('.reveal');
  if (!('IntersectionObserver' in window)) {
    items.forEach(function (el) { el.classList.add('is-visible'); });
    return;
  }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (entry.isIntersecting) {
        entry.target.classList.add('is-visible');
        io.unobserve(entry.target);
      }
    });
  }, { rootMargin: '0px 0px -10% 0px', threshold: 0.05 });
  items.forEach(function (el) { io.observe(el); });
})();
