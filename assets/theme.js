/* Tema claro blueprint (por defecto) / oscuro. Se carga en <head> para evitar el parpadeo.
   El botón de la cabecera lo cambia y se recuerda. */
(function () {
  var KEY = 'tema-v3';
  function guardado() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function actual() { return guardado() || 'light'; }
  function aplicar(t) {
    document.documentElement.setAttribute('data-theme', t);
    var b = document.querySelector('.theme-btn');
    if (b) {
      var en = document.documentElement.classList.contains('lang-en');
      var dark = t === 'dark';
      b.innerHTML = '<i>' + (dark ? '\u2600' : '\u263E') + '</i>' + (dark ? (en ? 'Light' : 'Claro') : (en ? 'Dark' : 'Oscuro'));
      b.setAttribute('aria-label', dark ? (en ? 'Switch to light mode' : 'Cambiar a modo claro') : (en ? 'Switch to dark mode' : 'Cambiar a modo oscuro'));
      b.title = b.getAttribute('aria-label');
    }
    window.dispatchEvent(new Event('themechange'));
  }
  document.documentElement.setAttribute('data-theme', actual());
  document.addEventListener('DOMContentLoaded', function () {
    var nav = document.querySelector('header.site nav');
    if (!nav) return;
    var b = document.createElement('button');
    b.type = 'button'; b.className = 'theme-btn';
    b.addEventListener('click', function () {
      var t = actual() === 'dark' ? 'light' : 'dark';
      try { localStorage.setItem(KEY, t); } catch (e) {}
      aplicar(t);
    });
    nav.appendChild(b);
    aplicar(actual());
    new MutationObserver(function () { aplicar(actual()); }).observe(document.documentElement, { attributes: true, attributeFilter: ['class'] });
  });
})();
