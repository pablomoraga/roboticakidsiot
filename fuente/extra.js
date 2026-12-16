// ---- Robótica con kidsIOT: carrusel de montaje y autoevaluación
(function () {
  document.querySelectorAll('.carr').forEach(function (c) {
    var t = c.querySelector('.carr-t'), ns = c.nextElementSibling ? c.nextElementSibling.querySelectorAll('.carr-n') : [];
    var idx = function () { return Math.round(t.scrollLeft / t.clientWidth); };
    var go = function (i) { t.scrollTo({left: i * t.clientWidth, behavior: 'smooth'}); };
    c.querySelector('.prev').onclick = function () { go(Math.max(0, idx() - 1)); };
    c.querySelector('.next').onclick = function () { go(idx() + 1); };
    [].forEach.call(ns, function (a, i) { a.onclick = function (e) { e.preventDefault(); go(i); }; });
    var mark = function () { var i = idx(); [].forEach.call(ns, function (a, j) { a.classList.toggle('on', i === j); }); };
    t.addEventListener('scroll', function () { clearTimeout(t._k); t._k = setTimeout(mark, 80); }); mark();
    c.tabIndex = 0; c.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight') go(idx() + 1); if (e.key === 'ArrowLeft') go(Math.max(0, idx() - 1)); });
  });
  document.addEventListener('click', function (e) {
    var b = e.target.closest('.q-op'); if (!b) return;
    b.parentNode.querySelectorAll('.q-op').forEach(function (x) { x.classList.remove('bien', 'mal'); });
    b.classList.add(b.dataset.ok === '1' ? 'bien' : 'mal');
  });
})();
