# Personal Website — Software Engineering TSIS #01

A responsive, accessible, trilingual (**Kazakh / Russian / English**) personal engineering website built following a traceable software engineering and vibe-coding workflow for **KBTU Software Engineering TSIS #01**.

## Live Deployment
- **Public HTTPS URL**: `https://dinmuhamed-kbtu.freedev.app/`
- **Hosting Provider**: InfinityFree (Free Hosting & Free Subdomain)
- **Final Release Tag / Commit**: `v1.0.0` (`[FINAL_COMMIT_HASH]`)

## Features
- **Trilingual Experience (`kk` / `ru` / `en`)**: Instant language switching from the sticky header without losing scroll context; updates `<html lang>`, `<title>`, `<meta name="description">`, UI labels, and form validation errors.
- **Privacy by Design**: Omits phone numbers, home address, national IDs, grades, and private documents; zero tracking cookies.
- **Accessible & Responsive**: Semantic landmarks, skip link, keyboard-friendly navigation drawer (`Escape` closes menu), `prefers-reduced-motion` support, and WCAG-friendly color contrast.
- **Clean Architecture**: Static HTML/CSS/JS with separated translation dictionary (`js/translations.js`), deployable directly into InfinityFree `htdocs/` with zero build overhead.

## Local Development & Verification
1. Start a local static server:
   ```bash
   python3 -m http.server 8080
   ```
   Open `http://localhost:8080` in your browser.
2. Run automated checks:
   ```bash
   python3 tests/verify_site.py
   ```

## Diagrams
Editable Mermaid sources are located in `docs/diagrams/`:
- `sequence-language-contact.mmd` (Sequence Diagram)
- `component-architecture.mmd` (Component Architecture Diagram)

## License & Attribution
- Original website code and `assets/avatar-placeholder.svg`: Licensed under the [MIT License](LICENSE).
- No external CSS/JS CDN dependencies are required by default. (If you add a framework such as Bootstrap or Tailwind CSS, record its license here and in `01_Report.pdf`.)
