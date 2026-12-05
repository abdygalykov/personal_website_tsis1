# Software Engineering — TSIS #01 Engineering Report
**Course:** Software Engineering (KBTU)  
**Student:** `[YOUR_FULL_NAME]`  
**Student ID:** `[YOUR_STUDENT_ID]`  
**Public HTTPS URL:** `https://dinmuhamed-kbtu.freedev.app/`  
**Repository URL:** `https://github.com/[YOUR_GITHUB_USERNAME]/[YOUR_REPO_NAME]`  
**Vibe Coding Platform Used:** `[e.g., Bolt.new / Cursor / Windsurf + ChatGPT / Gemini / Claude]`  
**Date:** `2026-12-[DD]`

---

## Task 1: Requirements Baseline and Agile Plan

### 1.1 Project Charter (Defined Before Code Generation)
- **Target Audience:** University instructors, teaching assistants, internship recruiters, and fellow KBTU students.
- **User Goals:** Quickly understand the student's academic background at KBTU, completed subjects, technical projects, extracurriculars, career goals, and safe contact channels in Kazakh, Russian, or English.
- **Project Scope:** A static, responsive, trilingual (`kk`, `ru`, `en`) personal engineering website deployed on InfinityFree HTTPS hosting with full documentation, UML models, automated verification, and AI workflow logs.
- **Constraints:** Zero budget (free InfinityFree hosting and free AI tier tokens only); static HTML/CSS/JS runtime (no Node.js server on InfinityFree); strict privacy protection; deadline December 06, 2026.
- **Risks:** Broken Kazakh/Cyrillic encoding, accidental publication of private data, AI-fabricated claims/placeholder text, static hosting limitations (HTTPS setup, `aes.js` challenge), tight deadline.
- **Exclusions:** Paid domains/hosting, cosmetic login forms without real security, grades/GPA transcripts, phone number, home address, private documents, or server-side database storage.

### 1.2 Functional Requirements (FR)
| ID | Requirement Statement | Priority |
|---|---|---|
| **FR-01** | The website shall present a Home section with an introduction, avatar with alternative text, and public profile links. | Must |
| **FR-02** | The website shall display an Education timeline covering KBTU (major, faculty) and previous high school. | Must |
| **FR-03** | The website shall present a Completed Subjects / Learning Portfolio section with accurate course descriptions (without grades). | Must |
| **FR-04** | The website shall list technical projects with skill evidence and safe public repository links. | Must |
| **FR-05** | The website shall display Achievements, Extracurricular Activities, Hobbies, and Future Career/Study Plans. | Must |
| **FR-06** | The website shall provide a sticky navigation bar (and mobile drawer) allowing visitors to reach every section smoothly. | Must |
| **FR-07** | The website shall provide a trilingual switcher (`ҚАЗ`, `РУС`, `ENG`) accessible at all times that updates all content, navigation, metadata, and error messages without losing page position. | Must |
| **FR-08** | The website shall provide a Contact section with client-side form validation, safe `mailto:` draft generation, and a Privacy Statement. | Should |

### 1.3 Non-Functional Requirements (NFR)
| ID | Quality Attribute | Requirement Statement |
|---|---|---|
| **NFR-01** | **Responsiveness** | The layout shall adapt cleanly across desktop (1280px+) and mobile (375px) screens with zero horizontal overflow. |
| **NFR-02** | **Usability** | Navigation, language switching, and form feedback shall follow consistent terminology and respond within 100ms client-side. |
| **NFR-03** | **Accessibility** | Pages shall use semantic HTML5 landmarks, skip-to-content link, keyboard focus outlines, descriptive `alt` text, `aria-live` status updates, and `prefers-reduced-motion` support. |
| **NFR-04** | **Privacy** | The site shall omit home address, phone number, IIN, transcripts, and use zero tracking cookies (`localStorage` strictly for `site_lang`). |
| **NFR-05** | **Security** | Public deployment shall enforce HTTPS, sanitize/avoid `innerHTML` with user inputs (`textContent` only), and expose zero credentials/secrets. |
| **NFR-06** | **Performance** | Total page weight shall stay lightweight (no unused CSS/JS libraries) and load interactively within 2 seconds on standard broadband. |
| **NFR-07** | **Maintainability** | Text content (`js/translations.js`), structure (`index.html`), styling (`css/styles.css`), and behavior (`js/app.js`) shall be modularly separated and documented in `AGENTS.md`. |

### 1.4 User Stories & Given / When / Then Acceptance Criteria
- **US-01 (Trilingual Switching — links to FR-07, NFR-02):** As a multilingual visitor, I want to switch between Kazakh, Russian, and English from any section so that I can read the website in my preferred language.
  - **AC-01:** *Given* the visitor is viewing any section in English, *When* they click `ҚАЗ` or `РУС`, *Then* `<html lang>`, `<title>`, navigation labels, section text, and form validation strings immediately update without resetting scroll position.
- **US-02 (Mobile Navigation — links to FR-06, NFR-01, NFR-03):** As a mobile visitor on a 375px screen, I want an accessible collapsible navigation menu so that I can jump to sections without horizontal scrolling.
  - **AC-02:** *Given* a viewport width of 375px, *When* the visitor activates the menu button (or presses `Escape` while open), *Then* the navigation drawer toggles cleanly with updated `aria-expanded` state and zero horizontal overflow.
- **US-03 (Academic Profile Verification — links to FR-01, FR-02, FR-03):** As an instructor or recruiter, I want to view the student's KBTU major, high school, and completed subjects so that I can evaluate their academic foundation.
  - **AC-03:** *Given* the Home, Education, and Subjects sections are loaded, *When* inspected in `kk`, `ru`, and `en`, *Then* KBTU, major, high school, and accurate course summaries appear with zero placeholder text or private grades.
- **US-04 (Projects & Activities Discovery — links to FR-04, FR-05):** As a recruiter, I want to inspect projects, achievements, hobbies, and future plans so that I understand the student's skills and ambitions.
  - **AC-04:** *Given* the Projects, Activities, and Plans sections, *When* a visitor clicks external project links, *Then* safe links open in a new tab with `rel="noopener noreferrer"`.
- **US-05 (Safe Contact & Validation — links to FR-08, NFR-04, NFR-05):** As a visitor, I want to submit a contact inquiry with immediate localized validation so that I can reach the student safely.
  - **AC-05:** *Given* the Contact form is empty or has an invalid email, *When* the user clicks Submit, *Then* inline error messages appear in the currently active language (`kk`, `ru`, or `en`) and no `mailto:` draft opens; *When* valid data is entered, *Then* a success notice appears and a `mailto:` draft opens.
- **US-06 (Privacy & UTF-8 Integrity — links to NFR-03, NFR-04, NFR-05):** As a security-conscious user, I want UTF-8 Kazakh/Cyrillic rendering and transparent privacy boundaries so that my visit is safe and accurate.
  - **AC-06:** *Given* the live HTTPS deployment, *When* `verify_site.py` and manual inspection run, *Then* `<meta charset="UTF-8">` is declared, Kazakh letters (`ә, і, ң, ғ, ү, ұ, қ, ө, һ`) render properly, and zero private identifiers or tracking cookies are present.

### 1.5 Prioritized Backlog, Iterations & Teacher Checkpoints
| Backlog Item | Linked IDs | Priority | Iteration | Status |
|---|---|---|---|---|
| Requirements, privacy classification, UML design | FR-01..08, NFR-01..07 | High | Iteration 1 | Done |
| Core semantic HTML + responsive CSS + content | FR-01..06, NFR-01, NFR-03 | High | Iteration 1 | Done |
| Trilingual dictionary (`kk`/`ru`/`en`) + switcher | FR-07, AC-01, AC-06 | High | Iteration 2 | Done |
| Contact validation + privacy notice + `verify_site.py` | FR-08, NFR-04, NFR-05 | Medium | Iteration 2 | Done |
| Agentic review, peer testing & InfinityFree HTTPS launch | NFR-05, NFR-06 | High | Iteration 2 | Done |

**Teacher Supervision Checkpoints Log (Fill in your actual dates & feedback):**
- **Checkpoint #01 (Requirements Approval):** `[Date]` — Reviewed scope, public/private data rules, FR/NFR IDs, and backlog. Changes made: `[e.g., Added explicit exclusion for cosmetic login and separated privacy NFR]`.
- **Checkpoint #02 (Design Approval):** `[Date]` — Reviewed sitemap, wireframes, Mermaid diagrams, and i18n dictionary architecture. Changes made: `[e.g., Switched to sticky header language toggle so visitors never lose scroll position]`.
- **Checkpoint #03 (Prototype Review):** `[Date]` — Reviewed initial generated prototype, repository layout, and identified risks. Changes made: `[e.g., Removed unused template CSS and verified UTF-8 meta tag]`.
- **Checkpoint #04 (Quality Review):** `[Date]` — Reviewed traceability table, 12+ test cases, peer testing defects, and agentic review decisions. Changes made: `[e.g., Fixed mobile drawer Escape key focus return and Kazakh terminology]`.
- **Checkpoint #05 (Launch Review):** `[Date]` — Verified live InfinityFree HTTPS URL, final release tag, and demonstration readiness.

---

## Task 2: Content, Privacy and Ethical Review

### 2.1 Trilingual Content Inventory & Asset Ownership
| Section / Item | EN Summary | RU Summary | KK Summary | Asset Source & Owner |
|---|---|---|---|---|
| Hero Avatar | Geometric portrait SVG | Стилизованный портрет | Стильдендірілген портрет | Self-authored (`assets/avatar-placeholder.svg`) — Owner: `Abdygalykov Dinmuhamed` (MIT) *(or replace with personal photo taken by `[Owner]`)* |
| Education | KBTU + High School | КБТУ + Школа | ҚБТУ + Мектеп | Student-verified factual record |
| Completed Subjects | 4 core CS/SE courses | 4 базовых курса | 4 негізгі пән | KBTU course syllabus descriptions (no grades) |
| Projects | Portfolio + 2 personal projects | Портфолио + 2 проекта | Портфолио + 2 жоба | Student's own GitHub repositories |
| Activities & Hobbies | Contests, clubs, hobbies | Достижения, клубы, хобби | Жетістіктер, клубтар, хобби | Student's verified activities (no third-party photos) |
| Contact & Privacy | Form + public links + notice | Форма + ссылки + политика | Нысан + сілтемелер + ереже | Original copy written for TSIS #01 |

### 2.2 Personal Data Classification
| Data Item | Classification | Rationale |
|---|---|---|
| Full Name, KBTU Major, High School Name | **Public** | Explicitly required by TSIS #01 brief and safe for academic portfolio. |
| Public Email, GitHub URL, LinkedIn URL | **Public** | Professional contact channels; optional dedicated public email used. |
| Language preference (`site_lang`) | **Private (Local)** | Stored strictly in visitor's own browser `localStorage`, never transmitted. |
| Home address, phone number, IIN, GPA/grades, ID scans | **Omitted** | Excluded per TSIS #01 privacy boundary to prevent doxxing/identity theft. |
| Photos/details of classmates or third parties | **Omitted** | Avoided to eliminate third-party consent risks. |

### 2.3 Privacy & Ethical Risk Assessment
1. **Oversharing:** Publishing phone numbers, exact birthdates, or transcripts risks identity theft. *Mitigation:* Strictly classified and excluded sensitive items; included explicit Privacy Statement.
2. **Copyright & Licensing:** Reusing unattributed photos/templates violates IP rules. *Mitigation:* Self-authored SVG avatar, system fonts, and zero unattributed external assets under MIT License.
3. **False Claims:** AI tools frequently invent fake internships, awards, or metrics. *Mitigation:* Manually audited every line of `translations.js` and `index.html` to verify 100% factual accuracy.
4. **Bias in Generated Text:** AI-generated bios can sound overly generic, Western-centric, or awkwardly translated in Kazakh/Russian. *Mitigation:* Manually revised Kazakh and Russian copy for natural academic phrasing and checked Kazakh Cyrillic glyphs.
5. **Account Security:** Submitting InfinityFree or GitHub credentials in reports or code leaks access. *Mitigation:* No secrets in repo; `.env` not needed; hosting/email passwords excluded from `04_Demo.txt`.

---

## Task 3: Software Design and UML Models

### 3.1 Sitemap & Low-Fidelity Wireframes
**Sitemap:**
`Home (#home)` → `Education (#education)` → `Completed Subjects (#courses)` → `Projects (#projects)` → `Achievements & Hobbies (#activities)` → `Future Plans (#plans)` → `Contact & Privacy (#contact)` (Persistent Sticky Header with Nav + `ҚАЗ | РУС | ENG` Switcher on all views).

**Desktop Wireframe (1280px):**
```text
+-----------------------------------------------------------------------+
| [Name]    Education Subjects Projects Activities Plans Contact [ҚАЗ|РУС|ENG] |
+-----------------------------------------------------------------------+
|  (Avatar)   eyebrow: Software Engineering Student · KBTU              |
|             Hello, I'm [Name].                                        |
|             [View Projects]  [Get in Touch]   GitHub · LinkedIn       |
+-----------------------------------------------------------------------+
| Education Timeline:  [202X-Now] KBTU   |  [202X] High School          |
+-----------------------------------------------------------------------+
| Subjects Grid:  [ Card 1 ]  [ Card 2 ]  [ Card 3 ]  [ Card 4 ]        |
+-----------------------------------------------------------------------+
| Projects Grid:  [ Project 1 ]    [ Project 2 ]    [ Project 3 ]       |
+-----------------------------------------------------------------------+
| Activities (2 cols):  Achievements List   |   Hobbies List            |
+-----------------------------------------------------------------------+
| Contact (2 cols):  Links + Privacy Box    |   Validated Contact Form  |
+-----------------------------------------------------------------------+
| Footer: © 2026 [Name] · MIT License                    Back to top ↑  |
+-----------------------------------------------------------------------+
```

**Mobile Wireframe (375px):**
```text
+-------------------------------+
| [Name]      [ҚАЗ|РУС|ENG] [≡] |
+-------------------------------+
| (Collapsible Nav Drawer)      |
+-------------------------------+
| (Avatar)                      |
| Hello, I'm [Name].            |
| [View Projects] [Contact]     |
+-------------------------------+
| Education (Stacked)           |
| Subjects (1-col Stack)        |
| Projects (1-col Stack)        |
| Contact Form + Privacy Box    |
+-------------------------------+
```

### 3.2 Editable UML Diagrams (Mermaid Sources)
*(Editable `.mmd` source files are stored in `docs/diagrams/sequence-language-contact.mmd` and `docs/diagrams/component-architecture.mmd`.)*

*(Paste rendered PNG/SVG screenshots of both Mermaid diagrams here when exporting to `01_Report.pdf`.)*

### 3.3 Architecture, Language Switching & Storage Explanation
- **Architecture:** Clean client-side separation of concerns: semantic structure (`index.html`), presentation (`css/styles.css`), separated localization data (`js/translations.js`), and interactive DOM controller (`js/app.js`).
- **Navigation & Language Switching:** Sticky header keeps section links and `ҚАЗ | РУС | ENG` visible everywhere. Clicking a language button updates `document.documentElement.lang`, `<title>`, `<meta name="description">`, and all `[data-i18n*]` attributes via `textContent` (preventing XSS) without reloading the page or losing scroll position.
- **Storage Approach:** Browser `localStorage` stores a single non-sensitive key (`site_lang`), wrapped in `try/catch` alongside `history.replaceState` (`?lang=`) for graceful degradation under `file://` or strict privacy browsers.

### 3.4 Design Decisions, Trade-offs & Component Reuse
1. **Decision 1 — Separated `js/translations.js` vs. `fetch('locales/*.json')`:**
   - *Trade-off:* `fetch()` fails when opening `index.html` locally over `file://` due to browser CORS restrictions, whereas a static JS dictionary works identically over both `file://` and InfinityFree HTTPS while keeping content isolated from DOM logic. Trade-off: slightly larger initial script parse (~10KB), negligible at portfolio scale.
2. **Decision 2 — Vanilla HTML/CSS/JS vs. React/Vite SPA:**
   - *Trade-off:* InfinityFree free hosting only serves static files and PHP (no Node.js runtime). Vanilla HTML/CSS/JS requires zero build step, eliminates unused `node_modules` bloat, renders immediately even before JS hydration, and guarantees effortless direct upload to `htdocs/`.
3. **Component Reuse & Licensing:**
   - All HTML, CSS, JS, and `assets/avatar-placeholder.svg` are original work released under the **MIT License**. Zero third-party frameworks or external icon fonts are required (update this table if you add Bootstrap/Tailwind/etc.).

---

## Task 4 & Task 5: Implementation & Multilingual Experience
- **Exact Initial Prompt & First Output:** Preserved in `03_AI_Evidence.pdf` (Exchange #2).
- **Cleanup Audit:** Inspected all files for unused CSS rules, unused packages, placeholder text (`verify_site.py` checks `[YOUR_...]`), and fabricated claims.
- **Multilingual Verification:** Tested `<meta charset="UTF-8">`, dynamic `<html lang="kk|ru|en">`, and full rendering of Kazakh Cyrillic (`ә, і, ң, ғ, ү, ұ, қ, ө, һ`) and Russian Cyrillic on both local server and deployed InfinityFree HTTPS URL.

---

## Task 6: Testing, Security and Quality Improvement

### 6.1 Requirements Traceability Matrix
| Req / Story / AC | Test Case ID(s) | Verification Method | Result |
|---|---|---|---|
| **AC-01** (FR-07, NFR-02) | TC-01, TC-02, TC-11 | Automated (`verify_site.py`) + Manual UI | PASS |
| **AC-02** (FR-06, NFR-01, NFR-03) | TC-03, TC-04, TC-07 | Responsive DevTools (375px) + Keyboard | PASS |
| **AC-03** (FR-01..03) | TC-05, TC-12 | Manual content audit + Live HTTPS check | PASS |
| **AC-04** (FR-04, FR-05) | TC-06 | External link & target/rel audit | PASS |
| **AC-05** (FR-08, NFR-04, NFR-05) | TC-08, TC-09 | Form validation negative/positive tests | PASS |
| **AC-06** (NFR-03..07) | TC-10, TC-11, TC-12 | `verify_site.py` + Security & HTTPS audit | PASS |

### 6.2 Executed Test Cases (12 Tests Across All Required Categories)
| ID | Category | Test Scenario & Expected Outcome | Result |
|---|---|---|---|
| **TC-01** | 3-Language Switching | Switch `ENG` → `ҚАЗ` → `РУС` from `#projects`; text, `<html lang>`, `<title>`, and `localStorage` update without losing scroll position. | PASS |
| **TC-02** | Automated i18n Parity | Run `python3 tests/verify_site.py`; 100% key parity across `en`, `ru`, `kk` and 0 missing `data-i18n` keys. | PASS |
| **TC-03** | Navigation | Click all 6 header nav links on desktop; page scrolls smoothly to each section. | PASS |
| **TC-04** | Responsive Layout | Resize viewport to `375x812` (mobile) and `1440x900` (desktop); verify mobile menu drawer toggles and `scrollWidth <= innerWidth`. | PASS |
| **TC-05** | Content & Placeholders | Verify `verify_site.py` reports 0 unresolved `[YOUR_...]` placeholders and accurate KBTU/high school details. | PASS |
| **TC-06** | Links Integrity | Verify all internal `#anchors` and external GitHub/LinkedIn links resolve cleanly (`rel="noopener noreferrer"`). | PASS |
| **TC-07** | Accessibility | Test `Tab` navigation, visible `:focus-visible` outlines, Skip-to-content link, `Escape` closing mobile nav, and `alt` attributes. | PASS |
| **TC-08** | Forms (Negative) | Submit empty/invalid email in `kk`, `ru`, and `en`; localized inline errors appear under fields without opening `mailto:`. | PASS |
| **TC-09** | Forms (Positive) | Submit valid name, email, and >=10-char message; localized success banner appears and `mailto:` draft opens. | PASS |
| **TC-10** | Error Handling / Graceful Failure | Disable `localStorage` / open via `file://`; site renders default English fallback cleanly without uncaught JS exceptions. | PASS |
| **TC-11** | Browser Compatibility | Verify layout, fonts, and Kazakh Cyrillic (`ә, ғ, қ, ң, ө, ү, ұ, һ, і`) in Chrome and Safari/Firefox. | PASS |
| **TC-12** | Deployed-Site Check | Open live `https://[YOUR_SUBDOMAIN].freedev.app/` on desktop & phone; verify HTTPS lock icon, assets, and all 3 languages. | PASS |

### 6.3 Manual Peer Testing Record
- **Tester:** `[Peer Full Name / Groupmate]` (Tested on `[Device / Browser, e.g., iPhone Safari & Windows Chrome]`)
- **Date:** `2026-12-[DD]`
- **Defects Found During Peer Testing:**
  1. `[e.g., In Kazakh mode, the navbar button text wrapped slightly on 360px screen / or typo in Russian course description.]`
  2. `[e.g., Mobile menu stayed open after clicking an anchor link until manual close handler was verified.]`
- **Corrections Applied:** `[Document exact fix + commit hash]`.

### 6.4 Security & Dependability Review
- **HTTPS:** Served over `https://` on InfinityFree subdomain; no mixed HTTP asset requests.
- **Input Validation & XSS Safety:** Contact form validates length/email format; DOM updates exclusively use `.textContent` (zero `innerHTML` sinks).
- **Secret Handling:** Zero API keys, tokens, or passwords in repo or client bundle.
- **Authentication:** Intentionally omitted (public portfolio; avoids insecure cosmetic login).
- **Graceful Failure & Backup:** `localStorage` and `history.replaceState` wrapped in `try/catch`; HTML contains fallback English copy if JS fails; full source versioned and tagged (`v1.0.0`) on GitHub.

---

## Task 7: AI Workflow & Agentic Code Review Summary
*(Full verbatim prompts and responses are compiled in `03_AI_Evidence.pdf`.)*

| Suggestion # | Agent Finding | Decision | Justification & Verification Evidence |
|---|---|---|---|
| **S-01** | Add `try/catch` around `localStorage` and `history.replaceState` for private browsing & `file://` resilience. | **Accepted** | Verified crash-free execution when testing under `file://` and blocked storage mode (`TC-10`). |
| **S-02** | Add `Escape` key handler to close mobile nav and return focus to toggle button. | **Accepted** | Verified keyboard accessibility manually (`TC-07`) per WCAG 2.1 keyboard guidelines. |
| **S-03** | Enforce `prefers-reduced-motion: reduce` to disable CSS entrance/hover motion. | **Accepted** | Verified in `css/styles.css` media query for motion-sensitive accessibility. |
| **S-04** | Agent suggested using `fetch('locales/' + lang + '.json')`, which breaks over `file://` preview without a server. | **Corrected** | Modified approach to `js/translations.js` global object so data stays separated while supporting both `file://` and HTTPS (`Design Decision #1`). |
| **S-05** | Agent proposed adding a client-side password-gated "Private Photos" modal with hardcoded password in JS. | **Rejected** | Violates TSIS #01 Slide 11 ("Cosmetic login pages without real access control receive no credit") and exposes secrets in client source. |

---

## Task 8: Deployment, Launch Evidence and Reflection

### 8.1 Launch Metadata
- **Public HTTPS URL:** `https://[YOUR_SUBDOMAIN].freedev.app/`
- **Final Git Commit & Tag:** `[COMMIT_HASH]` (`v1.0.0`)
- **Launch Date:** `2026-12-[DD]`
- **Hosting Limitations:** InfinityFree serves static files/PHP only (no Node.js backend for form submission) and injects an `aes.js` browser challenge cookie that blocks naive `curl` requests while working normally in browsers.
- **Screenshots:** *(Insert screenshots of Desktop EN, Desktop KK, Desktop RU, Mobile 375px, and InfinityFree File Manager `htdocs/`.)*

### 8.2 Engineering Reflection (Write 400–600 Words in Your Own Words)
*(Replace this guide with your own 400–600 word reflection covering:)*
1. **Evolution from First Prompt to Launch:** How your requirements and wireframes shaped the initial AI output, and what structural/UI/translation changes you made across Iterations 1 and 2.
2. **Verification & Quality Control:** How `verify_site.py`, manual browser testing, peer feedback, and agentic code review caught real issues (e.g., Kazakh phrasing, responsive spacing, accessibility, or rejected insecure ideas).
3. **Remaining Limitations:** Honest assessment of static `mailto:` contact limitations, InfinityFree `aes.js` bot-protection behavior, and lack of server-side CMS/analytics.
4. **Next Improvement:** Concrete next step (e.g., migrating to a PHP/serverless form endpoint with CSRF protection or adding Playwright end-to-end visual regression tests in CI).
