(function () {
  var g = document.querySelector('.gallery');
  if (!g) return;
  var main = document.getElementById('gallery-main');
  var btns = Array.prototype.slice.call(g.querySelectorAll('.gallery-thumbs button'));
  var cur = 0;
  function show(i) {
    cur = (i + btns.length) % btns.length;
    var b = btns[cur];
    main.src = b.dataset.src;
    main.alt = b.dataset.alt;
    btns.forEach(function (x) { x.classList.toggle('on', x === b); });
    b.scrollIntoView({ block: 'nearest', inline: 'nearest' });
  }
  btns.forEach(function (b, i) { b.addEventListener('click', function () { show(i); }); });
  g.querySelector('.gallery-prev').addEventListener('click', function () { show(cur - 1); });
  g.querySelector('.gallery-next').addEventListener('click', function () { show(cur + 1); });
  g.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowLeft') show(cur - 1);
    else if (e.key === 'ArrowRight') show(cur + 1);
  });
  var x0 = null;
  var stage = g.querySelector('.thumb-lg');
  stage.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
  stage.addEventListener('touchend', function (e) {
    if (x0 === null) return;
    var dx = e.changedTouches[0].clientX - x0;
    x0 = null;
    if (Math.abs(dx) > 40) show(cur + (dx < 0 ? 1 : -1));
  });
})();
