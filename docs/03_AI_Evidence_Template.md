# AI Workflow & Agentic Review Evidence (`03_AI_Evidence.pdf`)
**Student:** `[YOUR_FULL_NAME]`  
**Course:** Software Engineering — TSIS #01 (KBTU)  
**Vibe Coding Platform & Tools Used:** `Gemini Hydrogen, Claude Sonnet 5.5, Bolt.new`

---

## Summary AI-Use Record Table (Slide 47 Format)
| # | Lifecycle Phase | Tool & Model | Date | Prompt Summary | Output Used | Problems Found & Changes Made | Verification Source |
|---|---|---|---|---|---|---|---|
| **1** | Planning | `[Tool / Model]` | `2026-12-[DD]` | Context-engineered review of FR/NFR, user stories, privacy exclusions | Refined FR/NFR table & privacy risks | Removed speculative features (blog/auth) outside scope | Manual audit against TSIS #01 slides |
| **2** | Implementation (Initial) | `[Vibe Platform / Model]` | `2026-12-[DD]` | First-version HTML/CSS/JS generation from specs & wireframe | Initial site scaffold | Replaced placeholder bio & fixed mobile nav spacing | Visual check at 1280px & 375px |
| **3** | Multilingual & A11y | `[Tool / Model]` | `2026-12-[DD]` | Generate/review `kk`, `ru`, `en` translations + ARIA labels | `js/translations.js` draft | Fixed awkward Kazakh phrasing & added `<html lang>` switching | Self-reviewed Kazakh/Russian text + UTF-8 check |
| **4** | Testing | `[Tool / Model]` | `2026-12-[DD]` | Write automated Python verification script & test plan | `tests/verify_site.py` | Adjusted parser to inspect `data-i18n-alt` & placeholder regex | Executed `python3 tests/verify_site.py` |
| **5** | Debugging & Refactoring | `[Tool / Model]` | `2026-12-[DD]` | Debug form validation / `file://` storage crash & refactor `app.js` | Cleaned `js/app.js` | Added `try/catch` around `localStorage` & removed unused CSS | Chrome DevTools Console + Safari test |
| **6** | Agentic Code Review | `[Tool / Model]` | `2026-12-[DD]` | Audit repo vs FR/NFR, security, a11y, maintainability | Review checklist (S-01..S-05) | Accepted 3 fixes, corrected 1 (`fetch`→JS dict), rejected 1 (fake auth) | Re-ran `verify_site.py` + peer test |

---

## Detailed Meaningful Exchanges (Paste Exact Prompts & Complete Actual Responses)

> **Important:** Run each prompt yourself, then paste the **EXACT prompt** you sent and the **COMPLETE unedited AI response** you received, followed by your **Evaluation**!

### Exchange 1 — Planning & Requirements Engineering
- **Tool & Model:** `[e.g., ChatGPT / GPT-4o]`
- **Date:** `2026-12-[DD]`
- **Exact Prompt:**
  `[Paste Prompt #1 from instructions]`
- **Complete Response:**
  `[Paste full response from your AI tool here]`
- **Student Evaluation (Problems Found, Changes Made, Verification):**
  `[Explain what was accurate vs. what you modified to satisfy KBTU TSIS #01 requirements]`

---

### Exchange 2 — First Version Implementation (Initial Vibe-Coding Prompt)
- **Tool & Model:** `[e.g., Bolt.new / Claude Sonnet]`
- **Date:** `2026-12-[DD]`
- **Exact Initial Prompt:**
  `[Paste Prompt #2]`
- **First Usable Output (Code / Screenshot / File Summary):**
  `[Paste complete generated output or file listing]`
- **Student Evaluation:**
  `[Document unused code removed, placeholders replaced with truthful KBTU data, and layout adjustments]`

---

### Exchange 3 — Multilingual (`kk` / `ru` / `en`) & Accessibility Enhancement
- **Tool & Model:** `[e.g., Gemini / Claude]`
- **Date:** `2026-12-[DD]`
- **Exact Prompt:**
  `[Paste Prompt #3]`
- **Complete Response:**
  `[Paste complete response]`
- **Student Evaluation:**
  `[Document specific Kazakh/Russian wording corrections you made manually]`

---

### Exchange 4 — Testing & Automated Quality Verification
- **Tool & Model:** `[Tool & Model]`
- **Date:** `2026-12-[DD]`
- **Exact Prompt:**
  `[Paste Prompt #4]`
- **Complete Response:**
  `[Paste complete response]`
- **Student Evaluation:**
  `[Paste terminal output of running python3 tests/verify_site.py]`

---

### Exchange 5 — Debugging & Refactoring
- **Tool & Model:** `[Tool & Model]`
- **Date:** `2026-12-[DD]`
- **Exact Prompt:**
  `[Paste Prompt #5]`
- **Complete Response:**
  `[Paste complete response]`
- **Student Evaluation:**
  `[Document specific bug fixed or refactored code verified in DevTools]`

---

### Exchange 6 — Agentic Code Review
- **Tool & Model:** `[Tool & Model]`
- **Date:** `2026-12-[DD]`
- **Exact Prompt:**
  `[Paste Prompt #6]`
- **Complete Response:**
  `[Paste complete review response]`
- **Student Evaluation (3 Accepted, 1 Corrected, 1 Rejected):**
  `[Cross-reference S-01..S-05 with exact evidence from code and test runs]`
