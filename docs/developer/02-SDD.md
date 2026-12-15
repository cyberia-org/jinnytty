# Software Design Document (SDD) — Jinnytty Portfolio

> **Project:** Jinnytty YouTube Creator Portfolio (`https://youtube.com/@jinnytty_`)  
> **Repository:** `cyberia-org/jinnytty` (Private)  
> **Architect:** Dr. Abyss (`dr.abyss@outlook.com`)  
> **Stack:** Tailwind CSS + HTMX + CSS3 (Frontend Only, Direct Local Packages)

---

## 1. Architectural Overview

The Jinnytty portfolio adopts a **Hypermedia-Driven Application (HDA)** architecture powered by **HTMX** over static HTML partial fragments, styled with a two-layer **Tailwind CSS + CSS3** design system.

```
+-------------------------------------------------------------------+
|  index.html (Semantic Shell + Navigation + Hero + Swap Regions)   |
|    - Loads local ./assets/css/tailwind.css (compiled Tailwind)    |
|    - Loads local ./assets/css/custom.css   (CSS3 animations/vars) |
|    - Loads local ./vendor/htmx/htmx.min.js (direct package)       |
|    - Passive backup CDN refs via data-cdn-backup + manifest       |
+-------------------------------------------------------------------+
                |                                   |
     hx-get (Primary Tabs)               hx-get (Category Filters)
                v                                   v
+-------------------------------+   +-------------------------------+
| #portfolio-stage              |   | #video-grid-stage             |
|  - partials/overview.html     |   |  - partials/videos-all.html   |
|  - partials/about.html        |   |  - partials/videos-irl.html   |
|  - partials/milestones.html   |   |  - partials/videos-waddle.html|
|  - partials/travel-map.html   |   |  - partials/videos-music.html |
|  - partials/community.html    |   +-------------------------------+
|  - partials/press-kit.html    |
+-------------------------------+
```

### Design Principles
1. **Hypermedia First (Zero JS Frameworks):** All dynamic navigation, tab transitions, video category filters, and press-kit expansions operate declaratively using HTMX attributes (`hx-get`, `hx-target`, `hx-swap`, `hx-indicator`, `hx-trigger`).
2. **Offline & Local-First Packaging:** Zero runtime CDN requests. Direct packages reside locally under `vendor/` and compiled CSS resides under `assets/css/`. Backup CDN URLs are recorded in `vendor/cdn-backups.json` and passive HTML metadata.
3. **Progressive Enhancement:** Core identity, channel bio, direct YouTube links (`https://youtube.com/@jinnytty_`), and featured highlights render immediately in `index.html` before any HTMX swap occurs.
4. **Pure CSS3 Motion & Polish:** Smooth view transitions, animated gradient aura, glassmorphic cards, timeline markers, and `prefers-reduced-motion` accessibility are implemented solely in standard CSS3 (`assets/css/custom.css`).

---

## 2. Repository Directory Architecture

```text
jinnytty/
├── .gitignore
├── README.md
├── index.html                        # Application shell, hero, primary nav, default stage
├── tailwind.config.js                # Tailwind CSS content scanning & theme extension
├── docs/
│   └── developer/
│       ├── README.md                 # Documentation index
│       ├── 01-SDLC.md                # Software Development Life Cycle
│       ├── 02-SDD.md                 # This Software Design Document
│       └── 03-AGILE-SPRINT-RUN.md    # Agile Sprint Run & TDD tracker
├── src/
│   └── css/
│       └── input.css                 # Tailwind CSS entry (@tailwind base/components/utilities)
├── assets/
│   ├── css/
│   │   ├── tailwind.css              # Locally compiled Tailwind CSS production stylesheet
│   │   └── custom.css                # Dedicated CSS3 layer (tokens, keyframes, glass, a11y)
│   └── img/
│       └── jinnytty-profile.jpg      # Direct vendored official @jinnytty_ profile portrait (900x900 JPEG)
├── vendor/
│   ├── packages.json                 # Direct vendored package manifest & SHA-256 integrity
│   ├── cdn-backups.json              # Cold-standby backup CDN URLs & SRI hashes
│   └── htmx/
│       ├── htmx.min.js               # Direct vendored HTMX runtime
│       └── LICENSE                   # Upstream HTMX BSD-2-Clause license
├── partials/
│   ├── overview.html                 # Featured highlights & channel ecosystem overview
│   ├── about.html                    # Biography (Yoo Yoon-jin), languages, education, creator ethos
│   ├── milestones.html               # Chronological career timeline (2017–2026)
│   ├── travel-map.html               # Global IRL routes (Taiwan Waddlethon, Europe Wobblethon, Korea, Japan)
│   ├── videos-hub.html               # Video showcase container with HTMX category filter pills
│   ├── videos-all.html               # Curated all-category YouTube highlights
│   ├── videos-irl.html               # Global IRL travel & cultural exploration episodes
│   ├── videos-waddlethon.html        # Waddlethon (1,076 km Taiwan) & Wobblethon cycling highlights
│   ├── videos-music.html             # Piano, variety, and community specials
│   ├── community.html                # YouTube / VODs / Twitch / social hub & fan culture
│   └── press-kit.html                # Brand bio, audience profile, collaboration formats
└── tests/
    ├── test_sprint1_packages_css.py  # TDD Sprint 1: direct packages, zero CDN, Tailwind + CSS3
    ├── test_sprint2_shell_partials.py# TDD Sprint 2: index shell, hero, core HTMX navigation
    ├── test_sprint3_content_hub.py   # TDD Sprint 3: filterable video hub, travel routes, community/press
    ├── test_sprint4_a11y_chromium.py # TDD Sprint 4: accessibility, link integrity, Headless Chromium E2E
    ├── test_sprint5_local_build.py   # TDD Sprint 5: local build/publish & COCOMO II.2000 verification
    └── test_sprint6_profile_picture.py # TDD Sprint 6: profile picture binary, CSS3 isolation & Chromium pixel TDD
```

---

## 3. Subject Domain Model (`https://youtube.com/@jinnytty_`)

The portfolio showcases **Jinnytty (Yoo Yoon-jin / 유윤진 / 企鵝妹)** as a South Korean global IRL travel and variety creator:
- **Primary YouTube Channel:** `https://youtube.com/@jinnytty_` (edited travel narratives, challenges, cultural highlights)
- **VOD Archive Channel:** `https://youtube.com/@JinnyttyVods` (chronological full-broadcast travel archives and multi-day endurance playlists)
- **Signature Endurance Series:**
  - **Waddlethon (Taiwan, Apr–Jun 2023):** 1,076 km (669 mi) walked across Taiwan on foot (~6.5M hours watched, ~27k peak concurrent viewers)
  - **Wobblethon (Europe Cycling Tours):** Multi-country long-distance cycling routes (France–Italy, Poland–Romania)
  - **South Korea Road & Mini-Bike Trips:** Seoul exploration, coastal cycling, local culture, and street food
  - **Japan & Global IRL:** Hokkaido/Sapporo, Tokyo, North America, and international creator collaborations
- **Key Accolades & Background:** Yonsei University (Information & Interaction Design), trilingual creator (Korean, English, Mandarin Chinese), TSM creator signing (2022), **Best IRL Streamer** winner at The Streamer Awards (2024).

---

## 4. Visual & CSS3 Design System

### 4.1 Color Palette & Tokens (`assets/css/custom.css`)
- **Theme:** Crimson / Ruby Obsidian dark reddish aesthetic combining deep velvet crimson backgrounds with ruby, scarlet, rose, and warm ember accents.
- **CSS3 Custom Properties (`:root`):**
  - `--bg-void: #140609`
  - `--bg-surface: rgba(38, 10, 17, 0.8)`
  - `--accent-crimson: #ef4444`
  - `--accent-ruby: #f43f5e`
  - `--accent-rose: #fb7185`
  - `--accent-ember: #f97316`
  - `--text-primary: #fff1f2`
  - `--text-muted: #d8b4bc`
  - `--border-glass: rgba(244, 63, 94, 0.24)`

### 4.2 Tailwind CSS + CSS3 Division of Responsibilities
- **Tailwind CSS (`assets/css/tailwind.css`):** Responsive layout grids, flexbox alignment, spacing scale, typography sizing, border radii, focus rings, and state utilities compiled directly from `src/css/input.css` scanning `index.html` and `partials/**/*.html`.
- **CSS3 (`assets/css/custom.css`):**
  - `@keyframes` animations (`aurora-drift`, `fade-slide-up`, `pulse-ring`, `htmx-swap-in`)
  - Glassmorphism (`backdrop-filter: blur(14px)`), multi-stop conic/radial gradients
  - HTMX indicator transitions (`.htmx-indicator`, `.htmx-request`, `.htmx-settling`)
  - Pure CSS3 `<details>` / `<summary>` disclosure transitions and horizontal scroll snapping
  - `@media (prefers-reduced-motion: reduce)` full motion opt-out
  - `@media print` clean press-kit print layout

---

## 5. HTMX Partial Fragment Contracts

| Trigger Control | `hx-get` Endpoint | `hx-target` | `hx-swap` | Behavior |
|---|---|---|---|---|
| Nav: Overview | `./partials/overview.html` | `#portfolio-stage` | `innerHTML` | Renders featured stats, highlight reels, and quick links |
| Nav: Videos Hub | `./partials/videos-hub.html` | `#portfolio-stage` | `innerHTML` | Renders filter bar + default All Videos grid |
| Nav: Travel Routes | `./partials/travel-map.html` | `#portfolio-stage` | `innerHTML` | Renders Waddlethon, Wobblethon, Korea & Japan expedition cards |
| Nav: Milestones | `./partials/milestones.html` | `#portfolio-stage` | `innerHTML` | Renders 2017–2026 chronological career timeline |
| Nav: About | `./partials/about.html` | `#portfolio-stage` | `innerHTML` | Renders bio, languages, gear/IRL philosophy |
| Nav: Community | `./partials/community.html` | `#portfolio-stage` | `innerHTML` | Renders channel ecosystem & social hubs |
| Nav: Press Kit | `./partials/press-kit.html` | `#portfolio-stage` | `innerHTML` | Renders brand summary, audience metrics, partnership formats |
| Filter: All | `./partials/videos-all.html` | `#video-grid-stage` | `innerHTML` | Displays all curated videos |
| Filter: Global IRL | `./partials/videos-irl.html` | `#video-grid-stage` | `innerHTML` | Displays IRL travel episodes |
| Filter: Waddlethon | `./partials/videos-waddlethon.html` | `#video-grid-stage` | `innerHTML` | Displays Taiwan Waddlethon & Europe Wobblethon series |
| Filter: Music & Variety | `./partials/videos-music.html` | `#video-grid-stage` | `innerHTML` | Displays piano, singing, and variety highlights |

---

## 6. Accessibility, Security & Performance Constraints

- **Accessibility (WCAG 2.1 AA):** Semantic landmarks (`<header>`, `<nav>`, `<main>`, `<section>`, `<article>`, `<footer>`), skip-to-content link, `aria-live="polite"` on `#portfolio-stage` and `#video-grid-stage`, visible keyboard focus styles, high-contrast text, and `prefers-reduced-motion` support.
- **Security & Privacy:** Strict local assets (`default-src 'self'`), `rel="noopener noreferrer"` on all external `target="_blank"` YouTube/social links, zero third-party tracking beacons or runtime CDNs.
- **Performance:** Zero heavy JS frameworks; single minified local `htmx.min.js` (~16 KB gzipped) + purged Tailwind CSS + lightweight CSS3 stylesheet.
