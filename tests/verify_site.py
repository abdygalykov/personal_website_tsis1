#!/usr/bin/env python3
"""Static verification for the trilingual (kk / ru / en) portfolio site.

Checks index.html + js/translations.js + js/app.js. Zero dependencies
(Python 3.8+ standard library only).

Usage:
    python3 tests/verify_site.py                      # strict (pre-deploy)
    python3 tests/verify_site.py --allow-placeholders # placeholders = warning
    python3 tests/verify_site.py --root path/to/site -v

Exit code: 0 = no failures (warnings allowed), 1 = at least one failure.
Last line is "STATUS: PASS" only when there are zero failures AND zero warnings.
"""
import argparse
import json
import re
import sys
import unicodedata
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

LANGS = ("en", "ru", "kk")
I18N_ATTRS = ("data-i18n", "data-i18n-placeholder", "data-i18n-alt", "data-i18n-aria")
KK_CORE = "әіңғүұқө"          # must appear in the kk dictionary
KK_OPTIONAL = "һ"             # reported, but not required
PLACEHOLDER_RE = re.compile(r"\[(?:YOUR|PROJECT)_[A-Z0-9_]+")
# Keys used only from app.js (not referenced via data-i18n in the HTML)
APP_RUNTIME_KEYS = (
    "meta.title", "meta.description",
    "contact.errors.name", "contact.errors.email",
    "contact.errors.message", "contact.errors.summary",
    "contact.success",
)
CYR = re.compile(r"[\u0400-\u04FF]")
LAT = re.compile(r"[A-Za-z]")


# --------------------------------------------------------------------------- #
# Reporting
# --------------------------------------------------------------------------- #
class Report:
    TAGS = {"PASS": "[ OK ]", "FAIL": "[FAIL]", "WARN": "[WARN]", "INFO": "[INFO]"}

    def __init__(self):
        self.counts = Counter()

    def add(self, status, name, detail=""):
        self.counts[status] += 1
        line = "%s %s" % (self.TAGS[status], name)
        if detail:
            line += "\n         " + detail.replace("\n", "\n         ")
        print(line)

    def check(self, ok, name, detail="", level="FAIL"):
        self.add("PASS" if ok else level, name, "" if ok else detail)
        return ok


def short(items, limit=12):
    items = list(items)
    s = ", ".join(str(i) for i in items[:limit])
    return s + (" ... (+%d more)" % (len(items) - limit) if len(items) > limit else "")


# --------------------------------------------------------------------------- #
# HTML parsing
# --------------------------------------------------------------------------- #
VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
ATTR_TARGET = {"data-i18n-placeholder": "placeholder", "data-i18n-alt": "alt", "data-i18n-aria": "aria-label"}


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.charset = None
        self.html_lang = None
        self.title = ""
        self.has_viewport = False
        self.imgs = []          # (alt or None, src, line)
        self.i18n = []          # (attr, key, tag, line)
        self.refs = []          # (tag, url, line)  local file references
        self.lang_buttons = []  # data-lang values
        self._in_title = False
        self.texts = []         # (key, fallback text, line) for data-i18n elements
        self.attr_values = []   # (attr, key, current attribute value, line)
        self._frames = []       # open data-i18n elements: [tag, key, depth, chunks, line]

    def handle_starttag(self, tag, attrs):
        a = {k: (v if v is not None else "") for k, v in attrs}
        line = self.getpos()[0]
        for fr in self._frames:
            if fr[0] == tag:
                fr[2] += 1
        if "data-i18n" in a and tag not in VOID_TAGS:
            self._frames.append([tag, a["data-i18n"].strip(), 1, [], line])
        if tag == "html":
            self.html_lang = a.get("lang")
        elif tag == "meta":
            if "charset" in a:
                self.charset = a["charset"]
            if a.get("name", "").lower() == "viewport":
                self.has_viewport = True
        elif tag == "title":
            self._in_title = True
        elif tag == "img":
            self.imgs.append((a.get("alt"), a.get("src", ""), line))
        if tag == "link" and a.get("href"):
            self.refs.append((tag, a["href"], line))
        if tag in ("script", "img") and a.get("src"):
            self.refs.append((tag, a["src"], line))
        for attr in I18N_ATTRS:
            if attr in a:
                self.i18n.append((attr, a[attr].strip(), tag, line))
                if attr in ATTR_TARGET:
                    self.attr_values.append((attr, a[attr].strip(), a.get(ATTR_TARGET[attr], ""), line))
        if tag == "button" and "lang-btn" in a.get("class", "").split():
            self.lang_buttons.append(a.get("data-lang", ""))

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        for fr in list(self._frames):
            if fr[0] == tag:
                fr[2] -= 1
                if fr[2] == 0:
                    self.texts.append((fr[1], " ".join("".join(fr[3]).split()), fr[4]))
                    self._frames.remove(fr)

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        for fr in self._frames:
            fr[3].append(data)


# --------------------------------------------------------------------------- #
# Translations loading
# --------------------------------------------------------------------------- #
def load_translations(path):
    text = path.read_text(encoding="utf-8")
    m = re.search(r"SITE_TRANSLATIONS\s*=\s*(\{.*\})\s*;?\s*$", text, re.S)
    if not m:
        raise ValueError("could not find 'window.SITE_TRANSLATIONS = {...};'")
    try:
        return json.loads(m.group(1)), text
    except json.JSONDecodeError as exc:
        raise ValueError(
            "dictionary is not strict JSON (quote all keys, no trailing commas): %s" % exc
        )


def flatten(obj, prefix=""):
    out = {}
    for k, v in obj.items():
        key = prefix + "." + k if prefix else k
        if isinstance(v, dict):
            out.update(flatten(v, key))
        else:
            out[key] = v
    return out


def is_local(url):
    u = url.strip().lower()
    return not (u.startswith(("http://", "https://", "//", "mailto:", "tel:", "data:", "#", "javascript:")) or not u)


# --------------------------------------------------------------------------- #
# Main
# --------------------------------------------------------------------------- #
def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", help="site root (default: parent directory of tests/)")
    ap.add_argument("--allow-placeholders", action="store_true",
                    help="report unpersonalized placeholders as warnings instead of failures")
    ap.add_argument("-v", "--verbose", action="store_true", help="list every placeholder location")
    args = ap.parse_args(argv)

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    root = Path(args.root) if args.root else Path(__file__).resolve().parent.parent
    html_path = root / "index.html"
    tr_path = root / "js" / "translations.js"
    app_path = root / "js" / "app.js"
    R = Report()
    print("Site root: %s\n" % root)

    # ---- 0. Files exist --------------------------------------------------- #
    missing = [p.relative_to(root).as_posix() for p in (html_path, tr_path, app_path) if not p.is_file()]
    if not R.check(not missing, "Required files exist (index.html, js/translations.js, js/app.js)",
                   "missing: " + ", ".join(missing)):
        return finish(R)

    html_src = html_path.read_text(encoding="utf-8")
    app_src = app_path.read_text(encoding="utf-8")
    page = PageParser()
    page.feed(html_src)

    # ---- 1. HTML basics --------------------------------------------------- #
    print("\n-- HTML basics --")
    R.check((page.charset or "").lower() == "utf-8", '<meta charset="UTF-8"> present',
            "found: %r" % page.charset)
    R.check((page.html_lang or "").strip() in LANGS, "<html lang> is set to a supported language",
            "found: %r, expected one of %s" % (page.html_lang, LANGS))
    R.check(bool(page.title.strip()), "<title> is non-empty")
    R.check(page.has_viewport, '<meta name="viewport"> present (responsive layout)', level="WARN")
    R.check(bool(page.imgs), "At least one <img> found", level="WARN")
    bad_alt = ["line %d (%s)" % (ln, src) for alt, src, ln in page.imgs if alt is None or not alt.strip()]
    R.check(not bad_alt, "All <img> tags have a non-empty alt", "; ".join(bad_alt))
    broken = []
    for tag, url, ln in page.refs:
        if is_local(url):
            target = (root / url.split("#")[0].split("?")[0]).resolve()
            if not target.exists():
                broken.append("line %d <%s> -> %s" % (ln, tag, url))
    R.check(not broken, "Local CSS/JS/image references exist on disk", "\n".join(broken))

    # ---- 2. Translations: structure & parity ------------------------------ #
    print("\n-- Translations --")
    try:
        data, tr_src = load_translations(tr_path)
    except ValueError as exc:
        R.add("FAIL", "js/translations.js parses", str(exc))
        return finish(R)
    R.add("PASS", "js/translations.js parses")

    langs_present = tuple(data.keys())
    if not R.check(set(langs_present) == set(LANGS), "Dictionary has exactly en, ru, kk",
                   "found: %s" % (langs_present,)):
        return finish(R)

    flat = {l: flatten(data[l]) for l in LANGS}
    base = set(flat["en"])
    parity_ok = True
    for l in ("ru", "kk"):
        miss = sorted(base - set(flat[l]))
        extra = sorted(set(flat[l]) - base)
        parity_ok &= R.check(not miss and not extra,
                             "Key parity en <-> %s (%d keys)" % (l, len(flat[l])),
                             "missing in %s: %s\nextra in %s: %s" % (l, short(miss) or "-", l, short(extra) or "-"))
    non_str = ["%s:%s" % (l, k) for l in LANGS for k, v in flat[l].items() if not isinstance(v, str)]
    R.check(not non_str, "All dictionary leaves are strings", short(non_str))
    empty = ["%s:%s" % (l, k) for l in LANGS for k, v in flat[l].items() if isinstance(v, str) and not v.strip()]
    R.check(not empty, "No empty translations", short(empty))
    not_nfc = ["%s:%s" % (l, k) for l in LANGS for k, v in flat[l].items()
               if isinstance(v, str) and unicodedata.normalize("NFC", v) != v]
    R.check(not not_nfc, "All strings are Unicode NFC (no decomposed characters)", short(not_nfc))

    # ---- 3. HTML <-> dictionary mapping ----------------------------------- #
    print("\n-- data-i18n* mapping --")
    used = sorted({(attr, key) for attr, key, _, _ in page.i18n})
    R.check(bool(used), "index.html uses data-i18n* attributes (%d unique pairs)" % len(used))
    for attr in I18N_ATTRS:
        keys = sorted({k for a, k, _, _ in page.i18n if a == attr})
        problems = []
        for key in keys:
            for l in LANGS:
                v = flat[l].get(key)
                if not isinstance(v, str) or not v.strip():
                    problems.append("%s:%s" % (l, key))
        R.check(not problems, "%s -> non-empty in en/ru/kk (%d keys)" % (attr, len(keys)),
                short(problems, 20))
    runtime_missing = ["%s:%s" % (l, k) for l in LANGS for k in APP_RUNTIME_KEYS
                       if not str(flat[l].get(k, "")).strip()]
    R.check(not runtime_missing, "Keys used only by app.js exist (meta.*, contact.errors.*, contact.success)",
            short(runtime_missing))
    norm = lambda x: " ".join(str(x).split())
    drift = ["line %d %s" % (ln, key) for key, text, ln in page.texts
             if key in flat["en"] and text != norm(flat["en"][key])]
    drift += ["line %d %s (%s)" % (ln, key, attr) for attr, key, val, ln in page.attr_values
              if key in flat["en"] and val != norm(flat["en"][key])]
    R.check(not drift, "HTML fallback text/attributes == en dictionary (single source of truth)", short(drift, 20))
    unused = sorted(base - {k for _, k in used} - set(APP_RUNTIME_KEYS))
    R.check(not unused, "No orphan dictionary keys", short(unused), level="WARN")
    en_title = flat["en"].get("meta.title", "").strip()
    R.check(page.title.strip() == en_title, "HTML <title> matches en meta.title",
            "html=%r dict=%r" % (page.title.strip(), en_title), level="WARN")
    R.check(sorted(page.lang_buttons) == sorted(LANGS), ".lang-btn data-lang values == dictionary languages",
            "buttons: %s" % page.lang_buttons)

    # ---- 3b. Repository hygiene (AGENTS.md section 2) --------------------- #
    print("\n-- Repository structure --")
    missing_dirs = [d for d in ("css", "js", "assets", "docs", "tests") if not (root / d).is_dir()]
    R.check(not missing_dirs, "Folders from AGENTS.md exist (css, js, assets, docs, tests)",
            "missing: " + ", ".join(missing_dirs), level="WARN")
    if "MIT" in str(flat["en"].get("footer.copy", "")):
        R.check(any((root / n).is_file() for n in ("LICENSE", "LICENSE.md", "LICENSE.txt")),
                "LICENSE file exists (footer claims MIT License)", level="WARN")

    # ---- 4. Script / alphabet checks -------------------------------------- #
    print("\n-- Kazakh / Russian text quality --")
    kk_text = " ".join(v for v in flat["kk"].values() if isinstance(v, str))
    found = {c for c in kk_text.lower() if c in KK_CORE + KK_OPTIONAL}
    R.check(set(KK_CORE) <= found, "kk dictionary contains Kazakh letters %s" % " ".join(KK_CORE),
            "missing: %s" % " ".join(sorted(set(KK_CORE) - found)))
    R.check(KK_OPTIONAL in found, "kk dictionary contains optional letter %s" % KK_OPTIONAL,
            "not present in current text (fine unless a word needs it)", level="INFO")
    ru_text = " ".join(v for v in flat["ru"].values() if isinstance(v, str))
    stray_kk = sorted({c for c in ru_text.lower() if c in KK_CORE + KK_OPTIONAL})
    R.check(not stray_kk, "ru dictionary has no Kazakh-only letters", " ".join(stray_kk), level="WARN")
    en_cyr = [k for k, v in flat["en"].items() if isinstance(v, str) and CYR.search(v)]
    R.check(not en_cyr, "en dictionary has no Cyrillic", short(en_cyr), level="WARN")
    mixed = []
    for l in ("ru", "kk"):
        for k, v in flat[l].items():
            if isinstance(v, str):
                for w in re.findall(r"\w+", v):
                    if CYR.search(w) and LAT.search(w):
                        mixed.append("%s:%s '%s'" % (l, k, w))
    R.check(not mixed, "No Latin/Cyrillic homoglyph mixing inside a single word", short(mixed))

    # ---- 5. app.js wiring -------------------------------------------------- #
    print("\n-- app.js wiring (static) --")
    R.check("documentElement.lang" in app_src, "app.js updates <html lang> on language change")
    R.check("aria-pressed" in app_src, "app.js maintains aria-pressed on language buttons")
    R.check(all(a in app_src for a in I18N_ATTRS), "app.js handles all four data-i18n* attributes",
            "not found: " + ", ".join(a for a in I18N_ATTRS if a not in app_src))
    R.check("document.title" in app_src, "app.js updates document.title")
    R.check("Escape" in app_src, "app.js closes the mobile menu on Escape", level="WARN")

    # ---- 6. Placeholders --------------------------------------------------- #
    print("\n-- Unpersonalized placeholders --")
    level = "WARN" if args.allow_placeholders else "FAIL"
    hits, tokens = [], Counter()
    for label, src in (("index.html", html_src), ("js/translations.js", tr_src), ("js/app.js", app_src)):
        for n, line in enumerate(src.splitlines(), 1):
            for m in PLACEHOLDER_RE.finditer(line):
                tokens[m.group(0) + "]"] += 1
                hits.append("%s:%d %s" % (label, n, m.group(0) + "]"))
    R.check(not hits, "No [YOUR_...] / [PROJECT_...] tokens remain",
            "%d occurrence(s), %d distinct:\n%s%s" % (
                len(hits), len(tokens),
                "\n".join("  %-28s x%d" % (t, c) for t, c in sorted(tokens.items())),
                ("\n" + "\n".join(hits)) if args.verbose else "\n(run with -v for file:line locations)"),
            level=level)
    instr = ["%s:%s" % (l, k) for l in LANGS for k, v in flat[l].items()
             if isinstance(v, str) and v.strip().startswith("[") and v.strip().endswith("]")
             and not PLACEHOLDER_RE.search(v)]
    R.check(not instr, "No bracketed instruction text left in translations (e.g. '[Replace with ...]')",
            short(instr, 20), level=level)

    return finish(R)


def finish(R):
    c = R.counts
    print("\n==== %d passed, %d failed, %d warnings ====" % (c["PASS"], c["FAIL"], c["WARN"]))
    # AGENTS.md acceptance: "STATUS: PASS with zero warnings"
    print("STATUS: %s" % ("FAIL" if c["FAIL"] else "WARN" if c["WARN"] else "PASS"))
    return 1 if c["FAIL"] else 0


if __name__ == "__main__":
    sys.exit(main())
