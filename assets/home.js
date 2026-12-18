/* Portada: aparición al bajar, frase palabra a palabra, portfolio en horizontal, línea de tiempo, cifras y vídeos solo a la vista. */
(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var io = 'IntersectionObserver' in window;
  function q(s, r) { return [].slice.call((r || document).querySelectorAll(s)); }

  if (io) {
    var rev = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); rev.unobserve(e.target); } }); }, { threshold: 0.12 });
    q('.reveal').forEach(function (el) { rev.observe(el); });
  } else q('.reveal').forEach(function (el) { el.classList.add('in'); });

  // Vídeos: se cargan cerca de la pantalla y solo se reproducen a la vista
  function load(v) { if (!v.src && v.dataset.src) { v.src = v.dataset.src; } }
  function play(v) { if (reduce) return; load(v); var p = v.play(); if (p && p.catch) p.catch(function () {}); }
  if (io) {
    var pl = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) play(e.target); else e.target.pause(); }); }, { rootMargin: '200px' });
    q('video.clip').forEach(function (v) { pl.observe(v); });
    var hero = document.querySelector('.hero-bg');
    if (hero) new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting && !reduce) hero.play().catch(function(){}); else hero.pause(); }); }).observe(hero);
  }
  if (reduce) { var h = document.querySelector('.hero-bg'); if (h) h.pause(); }
  document.addEventListener('contextmenu', function (e) { if (e.target.tagName === 'VIDEO') e.preventDefault(); });

  // Cifras
  function count(el) {
    if (el.dataset.done) return; el.dataset.done = 1;
    var to = +el.dataset.count, t0 = performance.now(), d = reduce ? 1 : 1400;
    (function tick(t) { var k = Math.min(1, (t - t0) / d); k = 1 - Math.pow(1 - k, 3); el.textContent = Math.round(to * k); if (k < 1) requestAnimationFrame(tick); })(t0);
  }
  if (io) {
    var co = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) count(e.target); }); }, { threshold: 0.6 });
    q('[data-count]').forEach(function (el) { co.observe(el); });
  }

  var statement = document.querySelector('.statement');
  var hs = document.querySelector('.hscroll'), track = hs && hs.querySelector('.track'), bar = hs && hs.querySelector('.bar i');
  var tl = document.querySelector('.tl');
  function onScroll() {
    var vh = window.innerHeight;
    if (statement) {
      var r = statement.getBoundingClientRect(), p = Math.min(1, Math.max(0, (vh * 0.85 - r.top) / (r.height * 0.9)));
      q('.words', statement).forEach(function (b) { var ws = b.querySelectorAll('.w'), n = ws.length; for (var i = 0; i < n; i++) ws[i].style.opacity = reduce || i / n < p ? 1 : 0.14; });
    }
    if (hs && window.innerWidth > 900) {
      var hr = hs.getBoundingClientRect(), total = hs.offsetHeight - vh, hp = Math.min(1, Math.max(0, (-hr.top / total - 0.08) / 0.84));
      var max = track.scrollWidth - track.clientWidth + 56;
      track.style.transform = 'translateX(' + (-hp * max) + 'px)';
      if (bar) bar.style.width = (hp * 100) + '%';
    }
    if (tl) {
      var tr = tl.getBoundingClientRect(), tp = Math.min(1, Math.max(0, (vh * 0.6 - tr.top) / tr.height));
      tl.style.setProperty('--tl', (tp * 100) + '%');
    }
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);
  onScroll();
})();
