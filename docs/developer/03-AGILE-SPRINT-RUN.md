# Agile Sprint Run Document — Jinnytty Portfolio

> **Project:** Jinnytty YouTube Portfolio (`https://youtube.com/@jinnytty_`)  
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
| **EP-05** | Local Build Pipeline, GitHub Pages Publish & COCOMO II.2000 Report | Sprint 5 |
| **EP-06** | Profile Picture Validity, Live Channel Handle Fix & Chromium Pixel TDD | Sprint 6 |

---

## 2. Sprint Backlog & TDD Specifications

### Sprint 0 — Repository Initialization & Developer Documentation
- **Goal:** Establish private repository `cyberia-org/jinnytty` under `Dr. Abyss <dr.abyss@outlook.com>` and publish `SDLC`, `SDD`, and `Agile Sprint Run` Markdown docs before writing frontend code.
- **User Stories:**
  - `US-0.1`: Initialize git repo with `Dr. Abyss <dr.abyss@outlook.com>`, `.gitignore`, and project `README.md`.
  - `US-0.2`: Author `docs/developer/01-SDLC.md`, `02-SDD.md`, `03-AGILE-SPRINT-RUN.md`, and `docs/developer/README.md`.
  - `US-0.3`: Create private `cyberia-org/jinnytty` via `gh` and push Sprint 0 commit.
- **Status:** Done (`5375d57`)

### Sprint 1 — Direct Vendor Packages (Tailwind CSS + HTMX) & CSS3 Design Layer
- **Goal:** Obtain official direct packages for `htmx.org` and `tailwindcss` (no active CDN loads), record cold-standby backup CDN URLs, author Tailwind config and CSS3 design layer, and build `assets/css/tailwind.css`.
- **TDD Suite:** `tests/test_sprint1_packages_css.py`
  - **RED:** Assert `vendor/htmx/htmx.min.js`, `vendor/packages.json` (with valid SHA-256), `vendor/cdn-backups.json`, `tailwind.config.js`, `src/css/input.css`, `assets/css/tailwind.css`, and `assets/css/custom.css` (with `:root` tokens, `@keyframes`, `prefers-reduced-motion`, and `.htmx-indicator` rules) exist and pass integrity checks.
  - **GREEN:** Download official `htmx.org` direct package and standalone `tailwindcss` CLI (`linux-arm64`), write `tailwind.config.js`, `src/css/input.css`, `assets/css/custom.css`, `vendor/packages.json`, `vendor/cdn-backups.json`, compile `assets/css/tailwind.css`, and pass all Sprint 1 tests.
- **User Stories:**
  - `US-1.1`: Vendor direct `htmx.org` package locally with checksum manifest.
  - `US-1.2`: Configure Tailwind CSS and compile local `assets/css/tailwind.css` via standalone Tailwind CLI.
  - `US-1.3`: Author pure CSS3 design layer (`assets/css/custom.css`) and `vendor/cdn-backups.json`.
- **Status:** Done (`81d35c8`)

### Sprint 2 — Core Portfolio Shell, Hero & HTMX Primary Navigation
- **Goal:** Deliver the semantic `index.html` shell featuring `@jinnytty_` YouTube hero, primary HTMX navigation, and core partials (`overview.html`, `about.html`, `milestones.html`) styled with Tailwind + CSS3 and zero active CDN links.
- **TDD Suite:** `tests/test_sprint2_shell_partials.py`
  - **RED:** Assert `index.html` links only local `./assets/css/tailwind.css`, `./assets/css/custom.css`, and `./vendor/htmx/htmx.min.js` (0 active remote CDN tags), preserves passive `data-cdn-backup` metadata, includes `#portfolio-stage` with `aria-live="polite"`, links `https://youtube.com/@jinnytty_`, and resolves `partials/overview.html`, `partials/about.html`, and `partials/milestones.html`.
  - **GREEN:** Build `index.html` and the three core partials, rebuild `assets/css/tailwind.css`, and pass all Sprint 1 + Sprint 2 tests.
- **User Stories:**
  - `US-2.1`: Semantic portfolio shell & hero banner for `https://youtube.com/@jinnytty_`.
  - `US-2.2`: HTMX navigation bar targeting `#portfolio-stage` with CSS3 swap transitions and loading indicator.
  - `US-2.3`: Author `partials/overview.html`, `partials/about.html`, and `partials/milestones.html`.
- **Status:** Done (`e5f9e8a`)

### Sprint 3 — Interactive Content Hub (Videos Filter, Travel Routes, Community & Press Kit)
- **Goal:** Deliver HTMX-powered filterable video hub (`videos-hub.html`, `videos-all.html`, `videos-irl.html`, `videos-waddlethon.html`, `videos-music.html`), global travel showcase (`travel-map.html`), community links (`community.html`), and press kit (`press-kit.html`).
- **TDD Suite:** `tests/test_sprint3_content_hub.py`
  - **RED:** Assert every navigation and category filter `hx-get` route resolves to a valid partial file, `#video-grid-stage` filter contracts match SDD Section 5, zero active CDN URLs appear in any partial, and all required creator series (Waddlethon 1,076 km, Wobblethon Europe, Korea, Japan) are present.
  - **GREEN:** Build all Sprint 3 HTMX partials, rebuild `assets/css/tailwind.css`, and pass Sprints 1–3 tests.
- **User Stories:**
  - `US-3.1`: Filterable YouTube showcase using nested HTMX swaps (`#video-grid-stage`).
  - `US-3.2`: Global IRL expedition & endurance travel cards (`partials/travel-map.html`).
  - `US-3.3`: Community ecosystem & brand Press Kit (`partials/community.html`, `partials/press-kit.html`).
- **Status:** Done (`03af133`)

### Sprint 4 — Accessibility, Headless Chromium E2E Verification & Release Closure
- **Goal:** Verify WCAG 2.1 AA structural accessibility, external link security (`rel="noopener noreferrer"`), local HTTP 200 delivery of all assets/partials, and real **Headless Chromium** (`chromium --headless=new`) execution of HTMX swaps, Tailwind + CSS3 computed styles, zero console errors, and zero external CDN requests.
- **TDD Suite:** `tests/test_sprint4_a11y_chromium.py`
  - **RED:** Assert skip-link, semantic landmarks, `rel="noopener noreferrer"` on every `target="_blank"`, live local HTTP server 200 responses, and Headless Chromium runtime verification (DOM rendering, computed Tailwind + CSS3 styles, live HTMX clicks swapping `#portfolio-stage` and `#video-grid-stage`, zero runtime errors, zero external CDN requests).
  - **GREEN:** Resolve any browser, style, or accessibility issues, rebuild `assets/css/tailwind.css`, pass the full TDD + Headless Chromium suite, and close this Sprint Run ledger.
- **Status:** Done (`7719602`)

### Sprint 6 — Profile Picture Validity, Live Handle Fix & Headless Chromium Pixel TDD
- **Goal:** Replace the `JT` monogram placeholder with the locally vendored official `@jinnytty_` YouTube profile portrait (`assets/img/jinnytty-profile.jpg`, `900×900` JPEG), isolate `.aurora-avatar::before` so `hue-rotate` does not tint the portrait, fix dead `youtube.com/@jinnytty` (HTTP 404) links to live `@jinnytty_` / `@JinnyttyVods`, and verify pixel decode, circular layout, desktop/mobile viewports, and zero external requests in Headless Chromium.
- **TDD Suite:** `tests/test_sprint6_profile_picture.py`
  - **RED:** Assert valid JPEG SOI/EOI markers, `900×900` dimensions, SHA-256 sync across `vendor/packages.json` & `vendor/cdn-backups.json`, `<img id="creator-profile-picture">` markup, `.aurora-avatar::before` isolation, zero 404 `@jinnytty` links, and Headless Chromium CDP HTTP 200, `naturalWidth === 900`, `<canvas>` pixel variance, desktop/mobile responsive geometry, and HTMX swap persistence.
  - **GREEN:** Vendor `assets/img/jinnytty-profile.jpg`, update `index.html`, `custom.css`, partials, docs, and tests, recompile `assets/css/tailwind.css`, and pass 100% of Sprints 1–6 TDD + Headless Chromium tests.
- **Status:** Done (Sprint 6)

---

## 3. Sprint Execution Log

| Sprint | TDD Phase Verified | Tests Passing | Logical Commit(s) | Status |
|---|---|---:|---|---|
| **Sprint 0** | Governance & Docs | — | `5375d57`, `fe49322` | Done |
| **Sprint 1** | Red → Green → Refactor | 4 / 4 | `81d35c8` | Done |
| **Sprint 2** | Red → Green → Refactor | 8 / 8 | `e5f9e8a` | Done |
| **Sprint 3** | Red → Green → Refactor | 12 / 12 | `03af133` | Done |
| **Sprint 4** | Red → Green → Refactor + Headless Chromium 158 CDP | 14 / 14 | `7719602` | Done |
| **Sprint 5** | Local Build, Theme & COCOMO II.2000 Report | 18 / 18 | `fd0e253`, `790b2f9`, `5be5eac` | Done |
| **Sprint 6** | Red → Green + Headless Chromium Pixel/Viewport TDD | 21 / 21 | Pending commit | Done |
