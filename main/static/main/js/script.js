(function () {
  'use strict';
  var root = document.documentElement;
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- Cinematic loader ---------- */
  var loader = $('#loader');
  var MIN_MS = 2600;   // lets the branding sequence play
  var MAX_MS = 6500;   // hard fallback: never trap the visitor
  var finished = false;

  function finishIntro() {
    if (finished) return; finished = true;
    try { sessionStorage.setItem('jm-intro', '1'); } catch (e) {}
    if (!loader) { root.classList.add('page-ready'); return; }
    loader.classList.add('leaving');
    setTimeout(function () { root.classList.add('page-ready'); }, 450);     // hero animates in as the loader lifts
    setTimeout(function () {
      root.classList.remove('intro-active');
      loader.setAttribute('hidden', '');
      loader.style.display = 'none';
    }, 1900);
  }

  if (loader && root.classList.contains('intro-active')) {
    var fill = $('#ld-fill'), pct = $('#ld-pct'), label = $('#ld-label');
    var start = performance.now(), real = 0, shown = 0;

    // Real readiness: every <img> + fonts + window load
    var imgs = $$('img'), total = imgs.length + 2, done = 0;
    var tick = function () { done++; real = Math.min(1, done / total); };
    imgs.forEach(function (im) {
      if (im.complete) tick(); else { im.addEventListener('load', tick); im.addEventListener('error', tick); }
    });
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(tick, tick); else tick();
    if (document.readyState === 'complete') tick(); else window.addEventListener('load', tick);

    var skip = $('#ld-skip');
    if (skip) skip.addEventListener('click', finishIntro);
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') finishIntro(); });

    (function frame(now) {
      if (finished) return;
      var elapsed = now - start;
      var timeP = Math.min(1, elapsed / MIN_MS);
      var target = Math.min(real, timeP);                   // never ahead of real progress or the animation
      if (elapsed > MAX_MS) { finishIntro(); return; }
      shown += (target - shown) * 0.12;
      if (target >= 1 && shown > 0.995) shown = 1;
      fill.style.transform = 'scaleX(' + shown.toFixed(3) + ')';
      pct.textContent = Math.round(shown * 100) + '%';
      label.textContent = shown < 0.55 ? 'INITIALIZING PORTFOLIO' : 'PREPARING DIGITAL EXPERIENCE';
      if (shown >= 1) { setTimeout(finishIntro, 350); return; }
      requestAnimationFrame(frame);
    })(start);
  } else {
    root.classList.add('page-ready');
  }

  /* ---------- Navbar ---------- */
  var nav = $('#nav'), burger = $('#burger'), menu = $('#menu');
  function onScroll() { nav.classList.toggle('scrolled', window.scrollY > 24); }
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();

  function setMenu(open) {
    menu.classList.toggle('open', open); nav.classList.toggle('menu-open', open);
    burger.setAttribute('aria-expanded', String(open));
  }
  burger.addEventListener('click', function () { setMenu(!menu.classList.contains('open')); });
  $$('a', menu).forEach(function (a) { a.addEventListener('click', function () { setMenu(false); }); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setMenu(false); });

  /* Active section indicator */
  var links = {}; $$('[data-spy]').forEach(function (a) { links[a.dataset.spy] = a; });
  var sections = $$('main section[id]');
  function spy() {
    var y = window.scrollY + window.innerHeight * 0.35, current = sections[0] && sections[0].id;
    sections.forEach(function (s) { if (s.offsetTop <= y) current = s.id; });
    if (window.innerHeight + window.scrollY >= document.body.scrollHeight - 4) current = sections[sections.length - 1].id;
    Object.keys(links).forEach(function (k) { links[k].classList.toggle('active', k === current); });
  }
  window.addEventListener('scroll', spy, { passive: true }); window.addEventListener('resize', spy); spy();

  /* ---------- Scroll reveal ---------- */
  var items = $$('.reveal');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
    items.forEach(function (el) { io.observe(el); });
  } else { items.forEach(function (el) { el.classList.add('in'); }); }

  /* ---------- Misc ---------- */
  var yr = $('#yr'); if (yr) yr.textContent = new Date().getFullYear();
  if (location.hash === '#contact') { var c = $('#contact'); if (c) setTimeout(function () { c.scrollIntoView(); }, 50); }
})();