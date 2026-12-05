# AGENTS.md — Repository Engineering Guidelines

## 1. Project Scope
- **Assignment**: KBTU Software Engineering — TSIS #01 (Vibe-Coded Personal Website).
- **Goal**: Build, verify, and deploy a truthful, trilingual (`kk`, `ru`, `en`), responsive, and accessible personal portfolio website on InfinityFree HTTPS hosting.
- **Out of Scope / Exclusions**:
  - No fake/cosmetic authentication pages.
  - No private identifiers (IIN, phone number, home address, grades/transcripts, ID scans).
  - No backend database or paid hosting/domains.

## 2. Repository Structure
- `index.html`: Semantic HTML5 entry point and page sections.
- `css/styles.css`: Responsive styling with CSS custom properties and `prefers-reduced-motion` support.
- `js/translations.js`: Content and UI dictionaries separated from DOM logic (`en`, `ru`, `kk`).
- `js/app.js`: Language switcher, accessible mobile menu, and safe contact form validation.
- `assets/`: Local visual assets with tracked ownership and licensing.
- `docs/`: Architecture diagrams (`.mmd`), report template, AI evidence log, and demo metadata.
- `tests/`: Automated Python verification script (`verify_site.py`).

## 3. Useful Commands
- **Run local preview server**:
  ```bash
  python3 -m http.server 8080
  ```
- **Run automated checks** (UTF-8, i18n parity across `kk`/`ru`/`en`, `alt` attributes, placeholder check):
  ```bash
  python3 tests/verify_site.py
  ```

## 4. Coding Conventions
- Keep content (`js/translations.js`) separate from structure (`index.html`), styling (`css/styles.css`), and behavior (`js/app.js`).
- Never pass user-supplied input to `innerHTML`; always use `textContent`.
- Preserve UTF-8 encoding and verify Kazakh (`ә, і, ң, ғ, ү, ұ, қ, ө, һ`) and Russian Cyrillic rendering.
- Keep zero unused packages, zero placeholder text, and zero exposed secrets before release.

## 5. Acceptance Criteria Checklist
- [ ] All `[YOUR_...]` placeholders replaced with truthful student information.
- [ ] Complete `kk`, `ru`, and `en` translations verified by the author.
- [ ] `python3 tests/verify_site.py` returns `STATUS: PASS` with zero warnings.
- [ ] Works on desktop (1280px+) and mobile (375px) without horizontal overflow.
- [ ] Deployed via HTTPS on InfinityFree (`htdocs/`) and tested live.
