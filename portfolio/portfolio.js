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

/* ---------- Frase palabra a palabra, marquesinas, contadores, índice y cortina ---------- */
(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var statements = [].slice.call(document.querySelectorAll('.statement'));
  var marquees = [].slice.call(document.querySelectorAll('.marquee .track'));
  function onScroll() {
    var vh = window.innerHeight;
    statements.forEach(function (s) {
      var r = s.getBoundingClientRect();
      var p = Math.min(1, Math.max(0, (vh * 0.85 - r.top) / (r.height * 0.9)));
      s.querySelectorAll('.words').forEach(function (block) {
        var ws = block.querySelectorAll('.w'), n = ws.length;
        for (var i = 0; i < n; i++) ws[i].style.opacity = reduce ? 1 : (i / n < p ? 1 : 0.14);
      });
    });
    marquees.forEach(function (t, k) {
      var r = t.parentNode.getBoundingClientRect();
      if (r.bottom < 0 || r.top > vh) return;
      var p = (vh - r.top) / (vh + r.height);
      var dir = k % 2 ? 1 : -1;
      t.style.transform = 'translateX(' + (dir * p * 35 - (dir > 0 ? 35 : 0)) + '%)';
    });
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);
  onScroll();

  // Contadores
  window.countUp = function (el) {
    if (el.dataset.done) return; el.dataset.done = 1;
    var to = +el.dataset.count, t0 = performance.now(), d = reduce ? 1 : 1400;
    (function tick(t) {
      var k = Math.min(1, (t - t0) / d); k = 1 - Math.pow(1 - k, 3);
      el.textContent = Math.round(to * k);
      if (k < 1) requestAnimationFrame(tick);
    })(t0);
  };

  // Tarjetas del índice: vista previa al pasar el ratón
  document.querySelectorAll('.card[data-preview]').forEach(function (c) {
    var v = null;
    c.addEventListener('mouseenter', function () {
      if (reduce) return;
      if (!v) { v = document.createElement('video'); v.muted = true; v.loop = true; v.playsInline = true; v.setAttribute('aria-hidden', 'true'); v.src = c.dataset.preview; c.insertBefore(v, c.firstChild.nextSibling); }
      var p = v.play(); if (p && p.catch) p.catch(function () {});
      c.classList.add('playing');
    });
    c.addEventListener('mouseleave', function () { c.classList.remove('playing'); if (v) v.pause(); });
  });

  // Cortina al entrar en un proyecto
  var wipe = document.querySelector('.wipe');
  document.querySelectorAll('.card').forEach(function (c) {
    c.addEventListener('click', function (ev) {
      var id = c.getAttribute('href').slice(1), target = document.getElementById(id);
      if (!target || !wipe || reduce) return;
      ev.preventDefault();
      wipe.className = 'wipe in';
      setTimeout(function () {
        target.scrollIntoView({ behavior: 'instant', block: 'start' });
        history.replaceState(null, '', '#' + id);
        wipe.className = 'wipe out';
        setTimeout(function () { wipe.className = 'wipe'; }, 600);
      }, 560);
    });
  });
})();
