(function () {
  "use strict";

  const SUPPORTED_LANGS = ["kk", "ru", "en"];
  const STORAGE_KEY = "site_lang";
  const MOBILE_QUERY = "(max-width: 768px)"; // keep in sync with the CSS breakpoint
  const EMAIL_PATTERN = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

  // [input id, error id, dictionary key, validity test]
  const FIELDS = [
    ["sender-name", "error-name", "name", (v) => v.length >= 2],
    ["sender-email", "error-email", "email", (v) => EMAIL_PATTERN.test(v)],
    ["sender-message", "error-message", "message", (v) => v.length >= 10],
  ];

  // Used only if js/translations.js fails to load, so the form never throws.
  const FALLBACK_TEXT = {
    "contact.errors.name": "Please enter your name (at least 2 characters).",
    "contact.errors.email": "Please enter a valid email address.",
    "contact.errors.message": "Message must be at least 10 characters long.",
    "contact.errors.summary": "Please fix the highlighted fields before submitting.",
    "contact.success": "Validation passed! Opening your email client with a pre-filled draft (no data is stored on this static site).",
  };

  let currentLang = "en";

  // Run fn; return its result, or undefined if it throws (file://, private mode, sandboxed iframes).
  function safe(fn) {
    try {
      return fn();
    } catch (_) {
      return undefined;
    }
  }

  function getNestedValue(obj, path) {
    return path.split(".").reduce((acc, part) => {
      return acc && Object.prototype.hasOwnProperty.call(acc, part) ? acc[part] : undefined;
    }, obj);
  }

  function t(path) {
    const all = window.SITE_TRANSLATIONS || {};
    const value = getNestedValue(all[currentLang] || all.en, path);
    return typeof value === "string" ? value : FALLBACK_TEXT[path] || "";
  }

  function resolveInitialLang() {
    const fromUrl = safe(() => new URLSearchParams(window.location.search).get("lang"));
    if (SUPPORTED_LANGS.includes(fromUrl)) return fromUrl;
    const saved = safe(() => window.localStorage.getItem(STORAGE_KEY));
    return SUPPORTED_LANGS.includes(saved) ? saved : "en";
  }

  // Only called after an explicit user choice, never on first load.
  function persistLanguage(lang) {
    safe(() => window.localStorage.setItem(STORAGE_KEY, lang));
    safe(() => {
      const url = new URL(window.location.href);
      url.searchParams.set("lang", lang);
      window.history.replaceState(null, "", url.href);
    });
  }

  function applyLanguage(lang) {
    const dict = window.SITE_TRANSLATIONS && window.SITE_TRANSLATIONS[lang];
    if (!dict) return;

    currentLang = lang;
    document.documentElement.lang = lang;

    if (dict.meta && dict.meta.title) document.title = dict.meta.title;
    const metaDesc = document.querySelector('meta[name="description"]');
    if (metaDesc && dict.meta && dict.meta.description) {
      metaDesc.setAttribute("content", dict.meta.description);
    }

    // textContent only: translations are never parsed as HTML.
    document.querySelectorAll("[data-i18n]").forEach((el) => {
      const val = getNestedValue(dict, el.getAttribute("data-i18n"));
      if (typeof val === "string") el.textContent = val;
    });

    [
      ["data-i18n-placeholder", "placeholder"],
      ["data-i18n-alt", "alt"],
      ["data-i18n-aria", "aria-label"],
    ].forEach(([source, target]) => {
      document.querySelectorAll("[" + source + "]").forEach((el) => {
        const val = getNestedValue(dict, el.getAttribute(source));
        if (typeof val === "string") el.setAttribute(target, val);
      });
    });

    document.querySelectorAll(".lang-btn").forEach((btn) => {
      btn.setAttribute("aria-pressed", String(btn.getAttribute("data-lang") === lang));
    });

    clearFormMessages();
  }

  function setupLanguageSwitcher() {
    const switcher = document.querySelector(".lang-switcher");
    if (!switcher) return;
    switcher.addEventListener("click", (event) => {
      const btn = event.target.closest(".lang-btn");
      const lang = btn && btn.getAttribute("data-lang");
      if (SUPPORTED_LANGS.includes(lang)) {
        applyLanguage(lang);
        persistLanguage(lang);
      }
    });
  }

  function setupMobileNav() {
    const toggle = document.getElementById("nav-toggle");
    const nav = document.getElementById("primary-nav");
    if (!toggle || !nav) return;

    const isOpen = () => nav.classList.contains("is-open");
    const setOpen = (open) => {
      nav.classList.toggle("is-open", open);
      toggle.setAttribute("aria-expanded", String(open));
    };

    toggle.addEventListener("click", () => setOpen(!isOpen()));

    // One delegated listener instead of one per link. Focus is deliberately not
    // forced back to the toggle here: the browser moves the focus starting point
    // to the in-page target, so the next Tab continues from the section just opened.
    nav.addEventListener("click", (event) => {
      if (event.target.closest("a")) setOpen(false);
    });

    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape" && isOpen()) {
        setOpen(false);
        toggle.focus();
      }
    });

    // Don't leave stale aria-expanded/is-open state behind when the layout leaves mobile.
    const mq = window.matchMedia && window.matchMedia(MOBILE_QUERY);
    if (mq && mq.addEventListener) {
      mq.addEventListener("change", (event) => {
        if (!event.matches) setOpen(false);
      });
    }
  }

  function clearFormMessages() {
    FIELDS.forEach(([inputId, errorId]) => {
      const error = document.getElementById(errorId);
      if (error) error.textContent = "";
      const input = document.getElementById(inputId);
      if (input) input.removeAttribute("aria-invalid");
    });
    const status = document.getElementById("form-status");
    if (status) {
      status.textContent = "";
      status.className = "form-status";
    }
  }

  const oneLine = (s) => s.replace(/\s+/g, " ");

  function setupContactForm() {
    const form = document.getElementById("contact-form");
    const status = document.getElementById("form-status");
    if (!form || !status) return;

    FIELDS.forEach(([inputId, errorId]) => {
      const input = document.getElementById(inputId);
      if (input) input.setAttribute("aria-describedby", errorId);
    });

    form.addEventListener("submit", (event) => {
      event.preventDefault();
      clearFormMessages();

      const values = {};
      let firstInvalid = null;
      FIELDS.forEach(([inputId, errorId, key, isValid]) => {
        const input = document.getElementById(inputId);
        values[key] = input.value.trim();
        if (!isValid(values[key])) {
          document.getElementById(errorId).textContent = t("contact.errors." + key);
          input.setAttribute("aria-invalid", "true");
          firstInvalid = firstInvalid || input;
        }
      });

      if (firstInvalid) {
        status.textContent = t("contact.errors.summary");
        status.className = "form-status is-error";
        firstInvalid.focus();
        return;
      }

      // Single source of truth for the address: the visible contact link.
      const link = document.querySelector('.contact-methods a[href^="mailto:"]');
      const base = link ? link.getAttribute("href").split("?")[0] : "";
      if (!base || base.indexOf("[YOUR_") !== -1) {
        console.warn("Contact form: set a real email address in the Contact section.");
        return;
      }

      // Every user-supplied value goes through encodeURIComponent; nothing touches innerHTML.
      const subject = encodeURIComponent("Website Contact from " + oneLine(values.name));
      const body = encodeURIComponent(
        "From: " + oneLine(values.name) + " (" + values.email + ")\r\n\r\n" +
          values.message.replace(/\r?\n/g, "\r\n")
      );

      status.textContent = t("contact.success");
      status.className = "form-status is-success";
      safe(() => {
        window.location.href = base + "?subject=" + subject + "&body=" + body;
      });
    });
  }

  function init() {
    setupLanguageSwitcher();
    setupMobileNav();
    setupContactForm();
    applyLanguage(resolveInitialLang());
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
