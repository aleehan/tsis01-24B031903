/*
 * Behaviour for the personal site: language switching and the mobile menu.
 * Content lives in content.js (window.CONTENT). Text is written with
 * textContent only, so content can never inject markup.
 */
(function () {
  'use strict';

  var SUPPORTED = ['kk', 'ru', 'en'];
  var FALLBACK = 'en';
  var STORAGE_KEY = 'lang';
  // Must match the menu breakpoint in css/style.css (@media (max-width: 1120px)).
  var DESKTOP_QUERY = '(min-width: 1121px)';

  var root = document.documentElement;
  root.classList.add('js');

  var content = window.CONTENT;
  var header = document.querySelector('.top');
  var langButtons = document.querySelectorAll('[data-lang]');
  var current = FALLBACK;

  /* ---------- storage that never throws (private mode, blocked storage) ---------- */

  function readSaved() {
    try { return window.localStorage.getItem(STORAGE_KEY); } catch (e) { return null; }
  }

  function save(lang) {
    try { window.localStorage.setItem(STORAGE_KEY, lang); } catch (e) { /* ignore */ }
  }

  function isSupported(lang) {
    return SUPPORTED.indexOf(lang) !== -1;
  }

  /* ---------- choose the language: URL, then saved, then browser, then English ---------- */

  function pickLanguage() {
    var fromUrl = new URLSearchParams(window.location.search).get('lang');
    if (fromUrl && isSupported(fromUrl.toLowerCase())) return fromUrl.toLowerCase();

    var saved = readSaved();
    if (saved && isSupported(saved)) return saved;

    var prefs = navigator.languages || [navigator.language || ''];
    for (var i = 0; i < prefs.length; i++) {
      var base = String(prefs[i]).toLowerCase().split('-')[0];
      if (isSupported(base)) return base;
    }
    return FALLBACK;
  }

  /* ---------- apply a language to the page ---------- */

  function applyLanguage(lang, options) {
    var dict = content && content[lang];
    if (!dict) return;
    current = lang;

    document.querySelectorAll('[data-i18n]').forEach(function (el) {
      var value = dict[el.getAttribute('data-i18n')];
      if (typeof value === 'string') el.textContent = value;
    });
    document.querySelectorAll('[data-i18n-alt]').forEach(function (el) {
      var value = dict[el.getAttribute('data-i18n-alt')];
      if (value) el.setAttribute('alt', value);
    });
    document.querySelectorAll('[data-i18n-aria]').forEach(function (el) {
      var value = dict[el.getAttribute('data-i18n-aria')];
      if (value) el.setAttribute('aria-label', value);
    });

    root.lang = lang;
    document.title = dict['meta.title'];
    var description = document.querySelector('meta[name="description"]');
    if (description) description.setAttribute('content', dict['meta.description']);
    // og: tags are read by link-preview crawlers, which do not run JavaScript,
    // so they stay as written in index.html.

    langButtons.forEach(function (button) {
      button.setAttribute('aria-pressed', String(button.getAttribute('data-lang') === lang));
    });
    document.querySelectorAll('[data-lang-code]').forEach(function (el) { el.textContent = lang; });

    if (options && options.remember) {
      save(lang);
      var url = new URL(window.location.href);
      url.searchParams.set('lang', lang);
      window.history.replaceState(null, '', url.pathname + url.search + url.hash);
    }
  }

  /* ---------- development check: every language has every key ----------
     tools/check.mjs (S-08) is the real gate; this only helps while editing locally. */

  function checkCompleteness() {
    var reference = Object.keys(content[FALLBACK]);
    SUPPORTED.forEach(function (lang) {
      var dict = content[lang] || {};
      var missing = reference.filter(function (k) { return typeof dict[k] !== 'string' || !dict[k]; });
      if (missing.length) console.warn('[i18n] ' + lang + ' is missing: ' + missing.join(', '));
    });
  }

  /* ---------- mobile menu ---------- */

  var menuBtn = document.querySelector('[data-testid="menu"]');
  var nav = document.getElementById('site-nav');

  function isMenuOpen() {
    return Boolean(menuBtn) && menuBtn.getAttribute('aria-expanded') === 'true';
  }

  function setMenu(open, options) {
    if (!menuBtn || !nav) return;
    menuBtn.setAttribute('aria-expanded', String(open));
    nav.classList.toggle('is-open', open);
    // The button comes after the nav in the DOM, so move focus into the
    // links that just appeared; otherwise Tab would skip them.
    if (open && options && options.focusFirst) {
      var first = nav.querySelector('a');
      if (first) first.focus();
    }
  }

  if (menuBtn && nav && header) {
    menuBtn.addEventListener('click', function (event) {
      // detail === 0 means the button was activated from the keyboard.
      setMenu(!isMenuOpen(), { focusFirst: event.detail === 0 });
    });
    nav.addEventListener('click', function (event) {
      if (event.target.closest('a')) setMenu(false);
    });
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && isMenuOpen()) {
        setMenu(false);
        menuBtn.focus();
      }
    });
    document.addEventListener('click', function (event) {
      if (isMenuOpen() && !header.contains(event.target)) setMenu(false);
    });
    // Keyboard users who Tab out of the header leave the menu behind closed.
    header.addEventListener('focusout', function (event) {
      if (isMenuOpen() && event.relatedTarget && !header.contains(event.relatedTarget)) setMenu(false);
    });
    window.addEventListener('hashchange', function () { setMenu(false); });
    window.matchMedia(DESKTOP_QUERY).addEventListener('change', function (mq) {
      if (mq.matches) setMenu(false);
    });
  }

  /* ---------- start ---------- */

  if (!content || !content[FALLBACK]) {
    // content.js failed to load: the English markup stays, the other buttons are disabled.
    langButtons.forEach(function (button) {
      if (button.getAttribute('data-lang') !== FALLBACK) button.disabled = true;
    });
    return;
  }

  if (location.protocol === 'file:' || location.hostname === 'localhost' || location.hostname === '127.0.0.1') {
    checkCompleteness();
  }

  // Texts change length between languages, which moves everything below the
  // header. Keep the section the visitor is reading at the same screen position.
  function readingAnchor() {
    if (!header) return null;
    var headerBottom = header.getBoundingClientRect().bottom;
    var blocks = document.querySelectorAll('[data-section]');
    for (var i = 0; i < blocks.length; i++) {
      var rect = blocks[i].getBoundingClientRect();
      if (rect.bottom > headerBottom) return { el: blocks[i], top: rect.top };
    }
    return null;
  }

  langButtons.forEach(function (button) {
    button.addEventListener('click', function () {
      var anchor = window.scrollY > 0 ? readingAnchor() : null;
      applyLanguage(button.getAttribute('data-lang'), { remember: true });
      if (anchor) {
        var shift = anchor.el.getBoundingClientRect().top - anchor.top;
        if (shift) window.scrollBy({ top: shift, behavior: 'instant' });
      }
    });
  });

  applyLanguage(pickLanguage());
})();
