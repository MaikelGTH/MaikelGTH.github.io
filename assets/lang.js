/* Idioma ES / EN. Se carga en <head>. Orden: ?lang= en la URL, lo guardado, y si no, español.
   Los textos van duplicados en la página con las clases .l-es y .l-en. */
(function () {
  var KEY = 'idioma';
  var q = (location.search.match(/[?&]lang=(es|en)/) || [])[1];
  var saved = null; try { saved = localStorage.getItem(KEY); } catch (e) {}
  var lang = q || saved || 'es';
  if (q) { try { localStorage.setItem(KEY, q); } catch (e) {} }
  function apply(l) {
    lang = l;
    var h = document.documentElement;
    h.classList.toggle('lang-en', l === 'en');
    h.setAttribute('lang', l);
    var b = document.querySelector('.lang-btn');
    if (b) { b.textContent = l === 'en' ? 'ES' : 'EN'; b.title = l === 'en' ? 'Ver en español' : 'View in English'; b.setAttribute('aria-label', b.title); }
  }
  apply(lang);
  document.addEventListener('DOMContentLoaded', function () {
    var nav = document.querySelector('header.site nav');
    if (!nav) return;
    var b = document.createElement('button');
    b.type = 'button'; b.className = 'lang-btn';
    b.addEventListener('click', function () {
      var l = lang === 'en' ? 'es' : 'en';
      try { localStorage.setItem(KEY, l); } catch (e) {}
      apply(l);
    });
    nav.appendChild(b);
    apply(lang);
  });
})();
