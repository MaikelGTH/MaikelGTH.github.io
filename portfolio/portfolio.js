/* Aparición al bajar y vídeos que se cargan cerca de la pantalla y solo se reproducen a la vista. */
(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!('IntersectionObserver' in window)) {
    document.querySelectorAll('.reveal').forEach(function (el) { el.classList.add('in'); });
    document.querySelectorAll('video[data-src]').forEach(function (v) { v.src = v.dataset.src; });
    return;
  }
  var rev = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); rev.unobserve(e.target); } });
  }, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
  document.querySelectorAll('.reveal').forEach(function (el) { rev.observe(el); });

  function load(v) { if (!v.src && v.dataset.src) { v.src = v.dataset.src; v.load(); } }
  function play(v) { if (reduce) return; load(v); var p = v.play(); if (p && p.catch) p.catch(function () {}); }
  var loader = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { load(e.target); loader.unobserve(e.target); } });
  }, { rootMargin: '400px 0px' });
  var player = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) play(e.target); else e.target.pause(); });
  }, { threshold: 0.2 });
  document.querySelectorAll('video.clip').forEach(function (v) {
    v.muted = true; v.removeAttribute('controls');
    loader.observe(v); player.observe(v);
  });
  var sec = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      var v = e.target.querySelector('video.bg');
      e.target.classList.toggle('in-view', e.isIntersecting);
      if (!v) return;
      if (e.isIntersecting) play(v); else v.pause();
    });
  }, { threshold: 0.08 });
  document.querySelectorAll('.proj').forEach(function (s) { sec.observe(s); });
  document.addEventListener('contextmenu', function (e) { if (e.target.tagName === 'VIDEO') e.preventDefault(); });
})();
