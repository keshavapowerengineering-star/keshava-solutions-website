/* Header menu: the Services menu opens on hover or focus on a computer, and on tap on a phone.
   All links also work without JavaScript. */
(function () {
  var nav = document.querySelector('.nav');
  if (!nav) return;
  var burger = nav.querySelector('.burger');
  var item = nav.querySelector('.has-menu');
  var link = item && item.querySelector('a');
  var narrow = function () { return matchMedia('(max-width: 760px)').matches; };

  function setBurger(open) {
    nav.classList.toggle('open', open);
    burger.setAttribute('aria-expanded', open);
    burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    if (!open && item) { item.classList.remove('open'); link.setAttribute('aria-expanded', 'false'); }
  }
  burger.addEventListener('click', function () { setBurger(!nav.classList.contains('open')); });

  if (item) {
    link.addEventListener('click', function (e) {
      // Tap toggles the menu instead of jumping to the page section.
      if (narrow() || matchMedia('(hover: none)').matches) {
        e.preventDefault();
        var open = !item.classList.contains('open');
        item.classList.toggle('open', open);
        link.setAttribute('aria-expanded', open);
      }
    });
    item.addEventListener('mouseenter', function () { link.setAttribute('aria-expanded', 'true'); });
    item.addEventListener('mouseleave', function () { if (!item.classList.contains('open')) link.setAttribute('aria-expanded', 'false'); });
  }

  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') { setBurger(false); if (item) { item.classList.remove('open'); link.setAttribute('aria-expanded', 'false'); } if (document.activeElement) document.activeElement.blur(); }
  });
  document.addEventListener('click', function (e) {
    if (!nav.contains(e.target)) setBurger(false);
    else if (e.target.closest('.mega a, nav li:not(.has-menu) > a')) setBurger(false);
  });
})();
