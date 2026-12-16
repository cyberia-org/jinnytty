# Software Development Life Cycle (SDLC) — Jinnytty Portfolio

> **Project:** Jinnytty YouTube Creator Portfolio (`https://youtube.com/@jinnytty_`)  
> **Repository:** `cyberia-org/jinnytty` (Private)  
> **Maintainer:** Dr. Abyss (`dr.abyss@outlook.com`)  
> **Frontend Stack:** Tailwind CSS + HTMX + CSS3 (Zero JS frameworks; direct vendored packages)  
> **Methodology:** Iterative Agile + Strict Red-Green-Refactor TDD

---

## 1. Purpose & Lifecycle Model

This Software Development Life Cycle (SDLC) defines the controlled, repeatable engineering phases governing the design, test-driven construction, verification, and release of the Jinnytty frontend portfolio. The lifecycle combines **Iterative Agile Sprints** with **Test-Driven Development (TDD)** so every committed increment is architected against [02-SDD.md](./02-SDD.md) and proven by automated tests before committing.

```
[Phase 1: Requirements & Architecture]
        |  (SDLC + SDD + Agile Sprint Run)
        v
[Phase 2: Sprint Planning & Test Specification (RED)]
        |  (Write failing unittest assertions first)
        v
[Phase 3: Iterative Implementation (GREEN)]
        |  (Direct packages, Tailwind build, CSS3, HTML/HTMX partials)
        v
[Phase 4: Refactor & Quality Gate Verification (REFACTOR)]
        |  (Rebuild Tailwind CSS, re-run full test suite, zero-CDN check)
        v
[Phase 5: Logical Commit & Remote Push]
        |  (Conventional commit authored by Dr. Abyss -> push to origin/main)
        v
[Phase 6: Sprint Review & Documentation Closure]
```

---

## 2. Mandatory TDD Workflow (Per Iterative Commit)

Every feature sprint and code commit follows the **Red–Green–Refactor** discipline:

1. **RED (Test First):** Author automated tests under `tests/` (`python3 -m unittest`) encoding the acceptance criteria from [03-AGILE-SPRINT-RUN.md](./03-AGILE-SPRINT-RUN.md) and architecture invariants from [02-SDD.md](./02-SDD.md). Execute `python3 -m unittest discover -s tests -v` and confirm the new tests fail for the expected missing functionality.
2. **GREEN (Implement):** Implement the targeted frontend code (vendored package setup, Tailwind configuration/build, CSS3 custom layer, HTML shell, or HTMX partials) until 100% of unit and integration tests pass.
3. **REFACTOR & REBUILD:** Clean up semantic markup, CSS3 tokens, and accessibility attributes; recompile `assets/css/tailwind.css` via the local Tailwind CLI; re-verify the entire test suite passes with zero regressions.
4. **COMMIT:** Create a single logical, atomic commit using Conventional Commits (`docs(...)`, `build(...)`, `test(...)`, `feat(...)`, `style(...)`) under author `Dr. Abyss <dr.abyss@outlook.com>`.

---

## 3. Direct Package & Backup CDN Policy

To guarantee offline reproducibility, deterministic builds, and zero unintended third-party runtime dependencies:

- **Direct Local Packages Only at Runtime:**
  - `htmx.org` is installed directly as a vendored package under `vendor/htmx/` (with package metadata and SHA-256 checksum recorded in `vendor/packages.json`).
  - `tailwindcss` is compiled locally via the official standalone Tailwind CSS CLI binary (fetched directly from `tailwindlabs/tailwindcss` releases; binary excluded from git via `.gitignore`, while `src/css/input.css`, `tailwind.config.js`, and the compiled local `assets/css/tailwind.css` are tracked).
  - Active HTML documents (`index.html` and `partials/*.html`) **must never** execute live `<script src="https://...">` or `<link href="https://...">` CDN requests.
- **Backup CDN Links (Cold Standby Only):**
  - Verified CDN URLs and SRI integrity metadata for `htmx.org` and Tailwind Play/CSS are maintained in `vendor/cdn-backups.json` and referenced in `index.html` strictly as passive comments / `data-cdn-backup` metadata attributes.
  - Automated TDD checks enforce that zero active external CDN `<script>` or `<link rel="stylesheet">` tags exist in any HTML file while confirming the backup manifest remains valid and complete.

---

## 4. Quality Gates & Definition of Done (DoD)

A sprint increment is complete only when all of the following gates pass:

| Gate | Verification Mechanism | Pass Criterion |
|---|---|---|
| **TDD Suite** | `python3 -m unittest discover -s tests -v` | 100% tests pass (0 errors, 0 failures) |
| **Zero Active CDN Policy** | Automated regex/DOM parser test across `index.html` and `partials/*.html` | 0 active remote `http(s)://` `<script>` or stylesheet `<link>` tags |
| **Backup CDN Manifest** | `vendor/cdn-backups.json` schema & URL check | Valid backup entries present for HTMX and Tailwind CSS |
| **Direct Package Integrity** | File presence, non-empty size, and SHA-256 check | Local `vendor/htmx/htmx.min.js` and compiled `assets/css/tailwind.css` verified |
| **HTMX Hypermedia Contract** | Automated HTML parser check | Every `hx-get` target resolves to an existing `partials/*.html` file; every `hx-target` ID exists in `index.html` |
| **CSS3 Layer Verification** | Static CSS inspection test | Custom properties (`:root`), `@keyframes`, `@media (prefers-reduced-motion)`, and responsive rules verified in `assets/css/custom.css` |
| **HTTP Integration Smoke** | Local `http.server` test in `tests/` | `GET /`, `GET /vendor/htmx/htmx.min.js`, `GET /assets/css/tailwind.css`, `GET /assets/css/custom.css`, and all `GET /partials/*.html` return HTTP 200 |
| **Headless Chromium E2E** | Headless Chromium (`--headless=new` + CDP) in `tests/` | Real browser loads local Tailwind/CSS3/HTMX, executes live `hx-get` tab & filter clicks, verifies computed styles, 0 JS exceptions, and 0 external CDN network requests |
| **Documentation Sync** | Review of `docs/developer/03-AGILE-SPRINT-RUN.md` | Completed stories, commit SHAs, and test counts recorded |

---

## 5. Configuration Management & Git Governance

- **Repository Visibility:** Private (`cyberia-org/jinnytty`).
- **Default Branch:** `main`.
- **Author Identity:** `Dr. Abyss <dr.abyss@outlook.com>` configured locally in `.git/config`.
- **Commit Granularity:** One logical milestone per commit (documentation foundation first, then iterative Red-Green-Refactor sprint deliverables).
- **File Extensions:** All documentation files use `.md`; frontend markup uses `.html`; stylesheets use `.css`; vendored HTMX runtime uses `.js`; package manifests use `.json`; automated tests use `.py`.

---

## 6. Maintenance & Evolution

Future backend integration (e.g., live YouTube Data API v3 proxy or server-rendered HTMX endpoints) will drop cleanly into the existing `hx-get` partial routes without rewriting the frontend shell, because every interactive surface already communicates via HTML-over-the-wire hypermedia contracts defined in [02-SDD.md](./02-SDD.md).
