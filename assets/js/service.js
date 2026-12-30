/* Service pages: types out the example terminal. The lines are plain HTML in the page,
   so the content is readable without JavaScript. */
(function () {
  var el = document.getElementById('svterm');
  if (!el || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var lines = [].map.call(el.children, function (c) { return [c.textContent, c.className]; });
  if (!lines.length) return;
  var li = 0;
  el.textContent = '';
  (function next() {
    if (li === 0) el.textContent = '';
    var l = lines[li], i = 0, d = document.createElement('div'), caret = document.createElement('span');
    d.className = l[1]; caret.className = 'caret'; el.appendChild(d);
    (function type() {
      d.textContent = l[0].slice(0, i); d.appendChild(caret);
      if (i++ < l[0].length) { setTimeout(type, l[1] === 'dim' ? 36 : 20); }
      else { caret.remove(); li = (li + 1) % lines.length; setTimeout(next, li === 0 ? 3200 : 850); }
    })();
  })();
})();
