# Agile Sprint Run Document — Jinnytty Portfolio

> **Project:** Jinnytty YouTube Portfolio (`https://youtube.com/@jinnytty`)  
> **Repository:** `cyberia-org/jinnytty` (Private)  
> **Scrum Lead / Engineer:** Dr. Abyss (`dr.abyss@outlook.com`)  
> **Execution Discipline:** Iterative Sprints governed by [01-SDLC.md](./01-SDLC.md), architected by [02-SDD.md](./02-SDD.md), verified via Red-Green-Refactor TDD on every commit.

---

## 1. Product Epics

| Epic ID | Epic Title | Target Sprint |
|---|---|---|
| **EP-00** | Repository Governance, SDLC, SDD & Agile Sprint Planning | Sprint 0 |
| **EP-01** | Direct Local Packaging (Tailwind CSS + HTMX) & CSS3 Design System | Sprint 1 |
| **EP-02** | Core Portfolio Shell, Hero & HTMX Primary Navigation | Sprint 2 |
| **EP-03** | Interactive Content Hub (Videos Filter, Travel Expeditions, Community & Press Kit) | Sprint 3 |
| **EP-04** | Accessibility Audit, Live HTTP Integration Tests & Sprint Closure | Sprint 4 |

---

## 2. Sprint Backlog & TDD Specifications

### Sprint 0 — Repository Initialization & Developer Documentation
- **Goal:** Establish private repository `cyberia-org/jinnytty` under `Dr. Abyss <dr.abyss@outlook.com>` and publish `SDLC`, `SDD`, and `Agile Sprint Run` Markdown docs before writing frontend code.
- **User Stories:**
  - `US-0.1`: Initialize git repo with `Dr. Abyss <dr.abyss@outlook.com>`, `.gitignore`, and project `README.md`.
  - `US-0.2`: Author `docs/developer/01-SDLC.md`, `02-SDD.md`, `03-AGILE-SPRINT-RUN.md`, and `docs/developer/README.md`.
  - `US-0.3`: Create private `cyberia-org/jinnytty` via `gh` and push Sprint 0 commit.
- **Status:** In Progress

### Sprint 1 — Direct Vendor Packages (Tailwind CSS + HTMX) & CSS3 Design Layer
- **Goal:** Obtain official direct packages for `htmx.org` and `tailwindcss` (no active CDN loads), record cold-standby backup CDN URLs, author Tailwind config and CSS3 design layer, and build `assets/css/tailwind.css`.
- **TDD Suite:** `tests/test_sprint1_packages_css.py`
  - **RED:** Assert `vendor/htmx/htmx.min.js`, `vendor/packages.json` (with valid SHA-256), `vendor/cdn-backups.json`, `tailwind.config.js`, `src/css/input.css`, `assets/css/tailwind.css`, and `assets/css/custom.css` (with `:root` tokens, `@keyframes`, `prefers-reduced-motion`, and `.htmx-indicator` rules) exist and pass integrity checks.
  - **GREEN:** Download official `htmx.org` direct package and standalone `tailwindcss` CLI (`linux-arm64`), write `tailwind.config.js`, `src/css/input.css`, `assets/css/custom.css`, `vendor/packages.json`, `vendor/cdn-backups.json`, compile `assets/css/tailwind.css`, and pass all Sprint 1 tests.
- **User Stories:**
  - `US-1.1`: Vendor direct `htmx.org` package locally with checksum manifest.
  - `US-1.2`: Configure Tailwind CSS and compile local `assets/css/tailwind.css` via standalone Tailwind CLI.
  - `US-1.3`: Author pure CSS3 design layer (`assets/css/custom.css`) and `vendor/cdn-backups.json`.
- **Status:** Pending

### Sprint 2 — Core Portfolio Shell, Hero & HTMX Primary Navigation
- **Goal:** Deliver the semantic `index.html` shell featuring `@jinnytty` YouTube hero, primary HTMX navigation, and core partials (`overview.html`, `about.html`, `milestones.html`) styled with Tailwind + CSS3 and zero active CDN links.
- **TDD Suite:** `tests/test_sprint2_shell_partials.py`
  - **RED:** Assert `index.html` links only local `./assets/css/tailwind.css`, `./assets/css/custom.css`, and `./vendor/htmx/htmx.min.js` (0 active remote CDN tags), preserves passive `data-cdn-backup` metadata, includes `#portfolio-stage` with `aria-live="polite"`, links `https://youtube.com/@jinnytty`, and resolves `partials/overview.html`, `partials/about.html`, and `partials/milestones.html`.
  - **GREEN:** Build `index.html` and the three core partials, rebuild `assets/css/tailwind.css`, and pass all Sprint 1 + Sprint 2 tests.
- **User Stories:**
  - `US-2.1`: Semantic portfolio shell & hero banner for `https://youtube.com/@jinnytty`.
  - `US-2.2`: HTMX navigation bar targeting `#portfolio-stage` with CSS3 swap transitions and loading indicator.
  - `US-2.3`: Author `partials/overview.html`, `partials/about.html`, and `partials/milestones.html`.
- **Status:** Pending

### Sprint 3 — Interactive Content Hub (Videos Filter, Travel Routes, Community & Press Kit)
- **Goal:** Deliver HTMX-powered filterable video hub (`videos-hub.html`, `videos-all.html`, `videos-irl.html`, `videos-waddlethon.html`, `videos-music.html`), global travel showcase (`travel-map.html`), community links (`community.html`), and press kit (`press-kit.html`).
- **TDD Suite:** `tests/test_sprint3_content_hub.py`
  - **RED:** Assert every navigation and category filter `hx-get` route resolves to a valid partial file, `#video-grid-stage` filter contracts match SDD Section 5, zero active CDN URLs appear in any partial, and all required creator series (Waddlethon 1,076 km, Wobblethon Europe, Korea, Japan) are present.
  - **GREEN:** Build all Sprint 3 HTMX partials, rebuild `assets/css/tailwind.css`, and pass Sprints 1–3 tests.
- **User Stories:**
  - `US-3.1`: Filterable YouTube showcase using nested HTMX swaps (`#video-grid-stage`).
  - `US-3.2`: Global IRL expedition & endurance travel cards (`partials/travel-map.html`).
  - `US-3.3`: Community ecosystem & brand Press Kit (`partials/community.html`, `partials/press-kit.html`).
- **Status:** Pending

### Sprint 4 — Accessibility, Live HTTP Integration Verification & Release Closure
- **Goal:** Verify WCAG 2.1 AA structural accessibility, external link security (`rel="noopener noreferrer"`), and serve the site over a live local HTTP test server to confirm HTTP 200 delivery of all assets and HTMX partials.
- **TDD Suite:** `tests/test_sprint4_a11y_http.py`
  - **RED:** Assert skip-link, semantic landmarks, `rel="noopener noreferrer"` on every `target="_blank"`, compiled Tailwind CSS contains all utility classes used in HTML, and live local HTTP server serves `/`, CSS, vendored HTMX, and every `partials/*.html` with HTTP 200 and proper MIME types.
  - **GREEN:** Fix any accessibility/utility/header gaps, rebuild `assets/css/tailwind.css`, pass full TDD suite, and update this Sprint Run ledger.
- **Status:** Pending

---

## 3. Sprint Execution Log

| Sprint | TDD Phase Verified | Tests Passing | Logical Commit(s) | Status |
|---|---|---:|---|---|
| **Sprint 0** | Governance & Docs | — | *(pending commit)* | In Progress |
| **Sprint 1** | Red → Green → Refactor | TBD | TBD | Pending |
| **Sprint 2** | Red → Green → Refactor | TBD | TBD | Pending |
| **Sprint 3** | Red → Green → Refactor | TBD | TBD | Pending |
| **Sprint 4** | Red → Green → Refactor | TBD | TBD | Pending |
