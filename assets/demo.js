// Highlight ad positions by #id or ?type=class (same URL contract as vads.vn demo pages)
(function () {
  var wrappers = [];
  function clear() {
    wrappers.forEach(function (w) { var el = w.firstElementChild; if (el) w.replaceWith(el); });
    wrappers = [];
  }
  function scrollTo(el, instant) {
    var y = el.getBoundingClientRect().top + window.pageYOffset - 200;
    window.scrollTo({ top: Math.max(0, y), behavior: instant ? 'auto' : 'smooth' });
  }
  function wrap(el) {
    var w = document.createElement('div');
    w.className = 'hl-wrap';
    w.style.width = el.classList.contains('ad') ? 'fit-content' : '';
    if (el.classList.contains('sticky-ad')) w.classList.add('sticky-ad');
    var cs = getComputedStyle(el);
    w.style.margin = cs.margin;
    if (cs.order && cs.order !== '0') w.style.order = cs.order;
    el.parentNode.insertBefore(w, el); w.appendChild(el);
    var o = document.createElement('div');
    o.className = 'hl-overlay';
    o.textContent = el.getAttribute('name') || '';
    w.appendChild(o);
    wrappers.push(w);
    return w;
  }
  function popupEl() { return document.getElementById('popup'); }
  window.openPopup = function (hl) {
    var p = popupEl(); p.hidden = false; p.classList.toggle('hl', !!hl);
  };
  window.closePopup = function () { var p = popupEl(); p.hidden = true; p.classList.remove('hl'); };
  function byId(id, instant) {
    if (id === 'popup') { clear(); openPopup(true); markMenu(); return; }
    var el = document.getElementById(id); if (!el) return;
    closePopup(); clear(); scrollTo(wrap(el), instant); markMenu();
  }
  function byType(t) {
    var els = [].filter.call(document.querySelectorAll('.' + CSS.escape(t)), function (e) { return e.offsetParent !== null && e.id !== 'popup-box'; });
    if (!els.length) return;
    closePopup(); clear(); var ws = [].map.call(els, wrap); scrollTo(ws[0], true); markMenu();
  }
  function run(instant) {
    var h = location.hash.slice(1), t = new URLSearchParams(location.search).get('type');
    if (h) byId(h, instant); else if (t) byType(t); else { clear(); markMenu(); }
  }
  function markMenu() {
    var h = location.hash, t = new URLSearchParams(location.search).get('type'), act = null;
    document.querySelectorAll('#leftMenu a').forEach(function (a) {
      var href = a.getAttribute('href'), on = (h && href === h) || (!h && t && href === '?type=' + t);
      a.classList.toggle('active', !!on); if (on) act = a;
    });
    if (act) act.scrollIntoView({ block: 'center' });
  }
  window.toggleMenu = function (force) {
    var m = document.getElementById('leftMenu'), s = document.querySelector('.scrim');
    var on = typeof force === 'boolean' ? force : !m.classList.contains('open');
    m.classList.toggle('open', on); s.classList.toggle('on', on);
  };
  document.getElementById('leftMenu').addEventListener('click', function (e) {
    var a = e.target.closest('a'); if (!a) return;
    var href = a.getAttribute('href');
    if (href.charAt(0) === '#') { e.preventDefault(); history.pushState(null, '', href); run(false); toggleMenu(false); }
    else if (href.charAt(0) === '?') { e.preventDefault(); history.pushState(null, '', href); run(false); toggleMenu(false); }
  });
  window.addEventListener('load', function () {
    run(true);
    if (!location.hash && !location.search) setTimeout(function () { if (popupEl().hidden && !sessionStorage.getItem('pp')) { openPopup(); sessionStorage.setItem('pp', 1); } }, 3000);
  });
  popupEl().addEventListener('click', function (e) { if (e.target === popupEl()) closePopup(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closePopup(); });
  window.addEventListener('popstate', function () { run(false); });
})();

// Skin banners (fixed left/right) stop above the footer instead of overlapping it
(function () {
  var skins = document.querySelectorAll('.right-image, .ad.side-left, .side-skin');
  var footer = document.querySelector('footer');
  if (!skins.length || !footer) return;
  var mainEl = document.querySelector('main');
  function place() {
    var top = footer.getBoundingClientRect().top;
    // start in the blank space just below the menu, then stick 64px from the viewport top when scrolling
    // start in the blank space just below the menu; once scrolled, stick below the (sticky) menu, never over it
    var startTop = Math.max(108, mainEl ? Math.round(mainEl.getBoundingClientRect().top) + 16 : 108);
    skins.forEach(function (s) {
      s.style.top = startTop + 'px';
      s.style.transform = '';
      var b = s.getBoundingClientRect().bottom;
      var over = b - (top - 16);
      if (over > 0) s.style.transform = 'translateY(' + (-over) + 'px)';
    });
  }
  addEventListener('scroll', place, { passive: true });
  addEventListener('resize', place);
  addEventListener('load', place);
})();

// grayscale wireframe mode (like vads.vn demo pages); default = full colour
window.toggleGray = function () {
  var on = document.documentElement.classList.toggle('gray');
  try { localStorage.setItem('gray', on ? '1' : ''); } catch (e) {}
  var b = document.getElementById('grayBtn'); if (b) b.textContent = on ? 'Chế độ màu' : 'Chế độ xám';
};
(function () { try { if (localStorage.getItem('gray')) { document.documentElement.classList.add('gray'); var b = document.getElementById('grayBtn'); if (b) b.textContent = 'Chế độ màu'; } } catch (e) {} })();

// mobile nav drawer: tapping a link closes it
document.addEventListener('click',function(e){if(e.target.closest('.mainnav a'))document.documentElement.classList.remove('navopen');});

// PR slots (class "tp") use an opaque yellow highlight with a big serif label, like the agency demo
(function () {
  var orig = document.createElement;
  var mo = new MutationObserver(function (list) {
    list.forEach(function (m) {
      m.addedNodes.forEach(function (n) {
        if (n.classList && n.classList.contains('hl-wrap')) {
          var c = n.firstElementChild;
          if (c && c.classList && c.classList.contains('tp')) n.classList.add('pr-hl');
        }
      });
    });
  });
  mo.observe(document.body, { childList: true, subtree: true });
})();
