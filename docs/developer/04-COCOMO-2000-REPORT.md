# Jinnytty Portfolio — COCOMO II.2000 Post-Architecture & AI Tools Estimation Report

> **Project:** Jinnytty YouTube Creator Portfolio (`https://youtube.com/@jinnytty_`)  
> **Repository:** [`cyberia-org/jinnytty`](https://github.com/cyberia-org/jinnytty)  
> **Live Site:** [`https://cyberia-org.github.io/jinnytty/`](https://cyberia-org.github.io/jinnytty/)  
> **Maintainer:** Dr. Abyss (`dr.abyss@outlook.com`)  
> **Measured Snapshot:** `main` @ `5dba28c` (2026-12-16, post-Sprint 0–6 incl. vendored `@jinnytty_` profile portrait, `.aurora-avatar::before` CSS isolation, live `@jinnytty_` / `@JinnyttyVods` handles & Headless Chromium pixel TDD)  
> **Model Applied:** **COCOMO II.2000 Post-Architecture** (Boehm et al., 2000: $A=2.94,\; B=0.91,\; C=3.67,\; D=0.28$) — Nominal, Classical Calibrated, and **AI-Tools Calibrated** + Observed AI-Assisted Delivery & Device Depreciation TCO  
> **Verified Test Suite:** `21/21` automated TDD & Headless Chromium CDP E2E tests passing locally

---

## 1. Executive Summary

This report presents a complete, reproducible **COCOMO II.2000 Post-Architecture** effort, schedule, and economic cost evaluation of the **Jinnytty** frontend portfolio — a zero-CDN, hypermedia-driven web application built exclusively with **Tailwind CSS v4.3.5**, **HTMX 2.0.11**, and **CSS3** under Red-Green-Refactor TDD and **Headless Chromium** verification — with explicit modeling of **AI coding tools**.

At `main @ 5dba28c` (post-Sprint 6), the primary authored codebase totals **2,114 Source Lines of Code (2.114 KSLOC)** across **21 authored source files** (`1,181` SLOC authored frontend production code + `933` SLOC Python TDD & Headless Chromium CDP E2E tests; **79.00%** test-to-production ratio). Vendored third-party libraries (`vendor/htmx/htmx.min.js`), compiled CSS output (`assets/css/tailwind.css`), vendored media (`assets/img/jinnytty-profile.jpg`, `70,130` B, `900×900` JPEG), and Markdown prose (`docs/`, `README.md`) are strictly excluded to prevent artificial KSLOC inflation.

| COCOMO II.2000 Model (Primary Scope: **2.114 KSLOC**) | Effort ($E$, PM) | Effort (Hours @ 152 h/PM) | Schedule ($T_{\text{dev}}$, mo) | Avg. Staff ($P$, FTE) | Productivity (SLOC/PM) | Est. Cost @ `$56,286/yr` | Est. Cost @ `$120k/yr` | Est. Cost @ `$180k/yr` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **COCOMO II.2000 — Nominal** ($E_{\text{exp}}=1.0997,\; \text{EAF}=1.000000$) | **6.70** | 1,017.9 | 6.72 | 1.00 | 315.7 | $31,411 | $66,968 | $100,452 |
| **COCOMO II.2000 — Classical Calibrated** ($E_{\text{exp}}=1.0114,\; \text{EAF}=0.287114$) | **1.80** | 273.6 | 4.38 | 0.41 | 1,174.6 | $8,442 | $17,998 | $26,996 |
| **COCOMO II.2000 — AI-Tools Calibrated** ($E_{\text{exp}}=0.9724,\; \text{EAF}=0.138723$) | **0.84** | 128.4 | 3.49 | 0.24 | 2,503.1 | $3,961 | $8,446 | $12,668 |
| **Observed Solo AI-Assisted Session** *(Sprints 0–6 cumulative)* | **0.0122** | **1.85** | ~0.005 | 1.00 (solo) | 173,698 | *$2.02–$3.96 non-labor TCO* | *$123.73–$125.67 incl. solo time* | *$184.59–$186.53 incl. solo time* |

**Key Findings:**
- Even at the most optimistic classical **COCOMO II.2000 AI-Tools Calibrated** floor allowed by Boehm et al. (2000) scale factors and effort multipliers (`TOOL = Very High 0.78`, `ACAP = Very High 0.71`, `PCAP = Very High 0.76`, `TEAM = Extra High 0.00`, `PMAT = Very High 1.56`), COCOMO II.2000 predicts **0.84 PM (128.4 hours)** (`$8,446` at `$120k/yr`) for `2.114 KSLOC` of production HTML/HTMX/CSS3 + automated Headless Chromium CDP pixel & E2E tests.
- Real-world execution using frontier agentic AI coding tools compressed all 7 sprints (Sprints 0–6: SDLC, SDD, Agile Sprint Plan, direct package vendoring, Tailwind v4.3.5 build, 11 HTMX partials, Headless Chromium CDP E2E + `<canvas>` pixel-readback suite, crimson/ruby theme overhaul, local `gh-pages` publishing, and verified `@jinnytty_` profile picture integration) into **~1.85 hours (`0.0122 PM`)** — a **69.4×** compression beyond the standard COCOMO II.2000 AI-Tools floor (**147.9×** vs. Classical Calibrated, **550.2×** vs. Nominal).

---

## 2. Measurement Methodology & Codebase Inventory (`main @ 5dba28c`)

### 2.1 SLOC Counting Rules

Physical non-blank, non-comment Source Lines of Code (SLOC) are counted across `git ls-files` at `main @ 5dba28c`:

- **Authored Frontend Production Scope (`1.181 KSLOC`, 15 files):** `index.html`, `partials/*.html` (11 HTMX fragments), `assets/css/custom.css`, `src/css/input.css`, and `tailwind.config.js`.
- **Primary Authored Scope — Headline (`2.114 KSLOC`, 21 files):** Authored Frontend Production + all 6 automated Python TDD & Headless Chromium CDP test suites (`tests/*.py`).
- **Full Engineering Scope (`2.208 KSLOC`, 24 files):** Primary Authored Scope + `scripts/build.sh`, `vendor/packages.json`, and `vendor/cdn-backups.json`.
- **Strictly Excluded from KSLOC:** Vendored `vendor/htmx/htmx.min.js` (`52,182 B`), `vendor/htmx/LICENSE`, generated `assets/css/tailwind.css`, binary vendored portrait `assets/img/jinnytty-profile.jpg` (`70,130 B`, `900×900` JPEG), `.gitignore`, Markdown prose (`docs/developer/*.md`, `README.md`), and this COCOMO report.

### 2.2 Artifact & Language Breakdown

| Artifact / Language | Files | Total Lines | Blank Lines | Comment Lines | Executable SLOC | Share of Full Eng. |
|---|---:|---:|---:|---:|---:|---:|
| **Python — TDD & Headless Chromium E2E** (`tests/*.py`) | 6 | 1,099 | 144 | 22 | **933** | 42.26% |
| **HTML — HTMX Partials** (`partials/*.html`) | 11 | 693 | 36 | 0 | **657** | 29.76% |
| **HTML — Application Shell** (`index.html`) | 1 | 304 | 8 | 1 | **295** | 13.36% |
| **CSS3 & Tailwind Source** (`custom.css`, `input.css`) | 2 | 253 | 31 | 13 | **209** | 9.47% |
| **JavaScript — Tailwind Config** (`tailwind.config.js`) | 1 | 21 | 0 | 1 | **20** | 0.91% |
| **Primary Authored Subtotal** *(Headline)* | **21** | **2,370** | **219** | **37** | **2,114** | **95.74%** |
| **JSON — Direct Package & Backup CDN Manifests** | 2 | 59 | 0 | 0 | 59 | 2.67% |
| **Shell — Local Build & Publish Script** (`scripts/build.sh`) | 1 | 41 | 5 | 1 | 35 | 1.59% |
| **Full Engineering Subtotal** | **24** | **2,470** | **224** | **38** | **2,208** | **100.00%** |
| Markdown Docs (`docs/developer/*.md`, `README.md`) | 6 | 574 | 122 | 0 | 452 | *(Excluded)* |
| Vendored / Compiled (`htmx.min.js`, `LICENSE`, `tailwind.css`) | 3 | 16 | 2 | 1 | 13 | *(Excluded)* |
| Repo Config (`.gitignore`) | 1 | 14 | 2 | 0 | 12 | *(Excluded)* |
| Vendored Media (`assets/img/jinnytty-profile.jpg`, `70,130 B`) | 1 | — | — | — | — | *(Excluded binary)* |

### 2.3 Per-Component Proportional Effort Allocation (`Primary Scope: 2.114 KSLOC`)

| Component | Files | SLOC | Share of Primary | Classical Cal. (PM / hrs) | AI-Tools Cal. (PM / hrs) |
|---|---:|---:|---:|---:|---:|
| **TDD & Headless Chromium E2E** (`tests/*.py`) | 6 | 933 | 44.13% | 0.79 PM / 120.8 hrs | 0.37 PM / 56.7 hrs |
| **HTMX Partials** (`partials/*.html`) | 11 | 657 | 31.08% | 0.56 PM / 85.0 hrs | 0.26 PM / 39.9 hrs |
| **Application Shell** (`index.html`) | 1 | 295 | 13.95% | 0.25 PM / 38.2 hrs | 0.12 PM / 17.9 hrs |
| **CSS3 & Tailwind Config/Input** | 3 | 229 | 10.83% | 0.19 PM / 29.6 hrs | 0.09 PM / 13.9 hrs |
| **Total (Primary Authored Scope)** | **21** | **2,114** | **100.00%** | **1.80 PM / 273.6 hrs** | **0.84 PM / 128.4 hrs** |

### 2.4 Sprint 5 (`790b2f9`) → Sprint 6 (`5dba28c`) Delta

| Metric | Sprint 5 (`790b2f9`) | Sprint 6 (`5dba28c`) | Delta |
|---|---:|---:|---:|
| **Primary Authored KSLOC** | `1.740` | `2.114` | `+0.374 KSLOC` (`+21.5%`) |
| **Automated TDD & Chromium Tests** | `17 / 17` (`575` SLOC) | `21 / 21` (`933` SLOC) | `+4` tests (`+358` SLOC) |
| **COCOMO II.2000 Nominal** | `5.41 PM` (`$54,060` @ `$120k/yr`) | `6.70 PM` (`$66,968` @ `$120k/yr`) | `+1.29 PM` (`+$12,908`) |
| **COCOMO II.2000 Classical Calibrated** | `1.48 PM` (`$14,781` @ `$120k/yr`) | `1.80 PM` (`$17,998` @ `$120k/yr`) | `+0.32 PM` (`+$3,217`) |
| **COCOMO II.2000 AI-Tools Calibrated** | `0.70 PM` (`$6,989` @ `$120k/yr`) | `0.84 PM` (`$8,446` @ `$120k/yr`) | `+0.14 PM` (`+$1,457`) |

---

## 3. COCOMO II.2000 Post-Architecture Governing Equations

Per Boehm et al. (*Software Cost Estimation with COCOMO II*, 2000), with calibrated constants $A = 2.94,\; B = 0.91,\; C = 3.67,\; D = 0.28$:

$$E_{\text{exp}} = B + 0.01 \cdot \sum_{i=1}^{5} \text{SF}_i$$

$$\text{EAF} = \prod_{j=1}^{17} \text{EM}_j$$

$$E = A \cdot (\text{KSLOC})^{E_{\text{exp}}} \cdot \text{EAF} \quad [\text{Person-Months, } 1\text{ PM} = 152\text{ hours}]$$

$$F = D + 0.2 \cdot (E_{\text{exp}} - B)$$

$$T_{\text{dev}} = C \cdot (E_{\text{NS}})^{F} \cdot \frac{\text{SCED}\%}{100} \quad [\text{Calendar Months}], \qquad P = \frac{E}{T_{\text{dev}}} \quad [\text{Average FTE}]$$

*(With `SCED = Nominal (1.00)`, $\text{SCED}\% = 100$ and $E_{\text{NS}} = E$.)*

---

## 4. Driver Calibration: Classical Team vs. AI-Tools Augmented

### 4.1 Five Scale Factors ($\text{SF}_i$)

| Scale Factor | Description | Nominal | Classical Cal. Rating ($\text{SF}_i$) | AI-Tools Cal. Rating ($\text{SF}_i$) | AI-Tools Rationale |
|---|---|---:|---:|---:|---|
| `PREC` | Precedentedness | 3.72 | High (2.48) | **Very High (1.24)** | LLM models possess extensive prior mastery of HTML5, Tailwind CSS v4, HTMX 2.0, CSS3, and CDP WebSockets. |
| `FLEX` | Development Flexibility | 3.04 | High (2.03) | **High (2.03)** | Strict local-only packaging + zero-CDN CSP constraints balanced by flexible static hypermedia layout. |
| `RESL` | Architecture / Risk Resolution | 4.24 | Very High (1.41) | **Very High (1.41)** | SDLC, SDD, Agile Sprint Run, and partial contracts defined upfront before writing code. |
| `TEAM` | Team Cohesion | 3.29 | Very High (1.10) | **Extra High (0.00)** | Single maintainer orchestrating an AI coding agent — zero cross-team communication overhead. |
| `PMAT` | Process Maturity | 4.68 | High (3.12) | **Very High (1.56)** | Automated Red-Green-Refactor TDD + Headless Chromium CDP pixel verification + scripted local Tailwind build/publish. |
| **Sum ($\sum \text{SF}_i$)** | — | **18.97** | **10.14** | **6.24** | — |
| **Effort Exponent ($E_{\text{exp}}$)** | $0.91 + 0.01 \sum \text{SF}_i$ | **1.0997** | **1.0114** | **0.9724** | Sub-linear scale economy under AI-Tools calibration ($E_{\text{exp}} < 1.0$). |
| **Schedule Exponent ($F$)** | $0.28 + 0.2(E_{\text{exp}} - 0.91)$ | **0.31794** | **0.30028** | **0.29248** | — |

### 4.2 Seventeen Post-Architecture Effort Multipliers ($\text{EM}_j$)

| Group | Driver | Description | Classical Cal. Rating ($\text{EM}_j$) | AI-Tools Cal. Rating ($\text{EM}_j$) | Engineering Justification |
|---|---|---|---:|---:|---|
| **Product** | `RELY` | Required Reliability | Nominal (1.00) | Nominal (1.00) | Static frontend portfolio with CSP & automated E2E verification; non-safety-critical. |
| **Product** | `DATA` | Database Size | Low (0.90) | Low (0.90) | Lightweight static HTML partials, local portrait JPEG, and JSON vendor manifests; no relational DB. |
| **Product** | `CPLX` | Product Complexity | Low (0.87) | Low (0.87) | Declarative HTMX swaps + Tailwind/CSS3 (zero SPA framework state complexity). |
| **Product** | `RUSE` | Reusability | Nominal (1.00) | Nominal (1.00) | Single-project creator portfolio with modular partials. |
| **Product** | `DOCU` | Documentation Match | High (1.11) | High (1.11) | Full SDLC, SDD, Agile Sprint Run, README, and COCOMO II.2000 Markdown suite. |
| **Platform** | `TIME` | Execution Time Constraint | Nominal (1.00) | Nominal (1.00) | Standard browser rendering latency; lightweight static assets. |
| **Platform** | `STOR` | Main Storage Constraint | Nominal (1.00) | Nominal (1.00) | Standard browser/static hosting headroom (`< 200 KB` total local payload). |
| **Platform** | `PVOL` | Platform Volatility | Low (0.87) | Low (0.87) | Stable web standards (HTML5, CSS3, HTMX 2.0.11, Tailwind CSS v4.3.5). |
| **Personnel** | `ACAP` | Analyst Capability | High (0.85) | **Very High (0.71)** | AI-assisted rapid domain research, SRS/SDD synthesis, and contract specification. |
| **Personnel** | `PCAP` | Programmer Capability | High (0.88) | **Very High (0.76)** | Agentic TDD code generation + instant root-cause debugging (e.g. CSS3 ring isolation, OKLCH, `@jinnytty_` 404 fix). |
| **Personnel** | `PCON` | Personnel Continuity | High (0.90) | **Very High (0.81)** | Continuous single-maintainer context across all sprints. |
| **Personnel** | `APEX` | Applications Experience | High (0.88) | High (0.88) | Established static web portfolio & hypermedia domain. |
| **Personnel** | `PLEX` | Platform Experience | High (0.91) | High (0.91) | High proficiency with Linux CLI, Git, Chromium CDP, and GitHub Pages. |
| **Personnel** | `LTEX` | Language & Tool Experience | High (0.91) | **Very High (0.84)** | Fluent simultaneous authoring across HTML5, Tailwind v4, CSS3, Python `unittest`, and Bash. |
| **Project** | `TOOL` | Use of Software Tools | High (0.90) | **Very High (0.78)** | Frontier LLM coding agent + standalone Tailwind CLI + Headless Chromium CDP + `gh` CLI. |
| **Project** | `SITE` | Multisite Development | Very High (0.86) | **Extra High (0.80)** | Single local workspace + agent loop; zero geographic/timezone handoff delay. |
| **Project** | `SCED` | Required Dev Schedule | Nominal (1.00) | Nominal (1.00) | Uncompressed baseline schedule factor. |
| **Product ($\text{EAF}$)** | $\prod_{j=1}^{17} \text{EM}_j$ | — | **0.287114** | **0.138723** | AI-Tools drivers reduce EAF by **51.7%** relative to Classical Calibrated. |

---

## 5. Step-by-Step Evaluation & Sensitivity Across Scopes

### 5.1 Step-by-Step Primary Authored Scope (`KSLOC = 2.114`)

1. **Nominal Baseline** ($E_{\text{exp}} = 1.0997,\; F = 0.31794,\; \text{EAF} = 1.000000$):
   - $E_{\text{nom}} = 2.94 \times 2.114^{1.0997} \times 1.000000 = \mathbf{6.70\text{ PM}}$ (`1,017.9 hours`)
   - $T_{\text{dev,nom}} = 3.67 \times 6.70^{0.31794} = \mathbf{6.72\text{ months}}$, $P_{\text{nom}} = \mathbf{1.00\text{ FTE}}$
2. **Classical Calibrated** ($E_{\text{exp}} = 1.0114,\; F = 0.30028,\; \text{EAF} = 0.287114$):
   - $E_{\text{cal}} = 2.94 \times 2.114^{1.0114} \times 0.287114 = \mathbf{1.80\text{ PM}}$ (`273.6 hours`)
   - $T_{\text{dev,cal}} = 3.67 \times 1.80^{0.30028} = \mathbf{4.38\text{ months}}$, $P_{\text{cal}} = \mathbf{0.41\text{ FTE}}$
3. **AI-Tools Calibrated** ($E_{\text{exp}} = 0.9724,\; F = 0.29248,\; \text{EAF} = 0.138723$):
   - $E_{\text{AI}} = 2.94 \times 2.114^{0.9724} \times 0.138723 = \mathbf{0.84\text{ PM}}$ (`128.4 hours`)
   - $T_{\text{dev,AI}} = 3.67 \times 0.84^{0.29248} = \mathbf{3.49\text{ months}}$, $P_{\text{AI}} = \mathbf{0.24\text{ FTE}}$

### 5.2 Sensitivity Across All Three Codebase Scopes

| Scope | KSLOC | Nominal (PM / hrs / mo) | Classical Cal. (PM / hrs / mo) | AI-Tools Cal. (PM / hrs / mo) | AI-Tools Cost @ `$120k/yr` |
|---|---:|---:|---:|---:|---:|
| **Authored Frontend Prod Only** | 1.181 | 3.53 PM / 536.6 h / 5.48 mo | 1.00 PM / 151.8 h / 3.67 mo | **0.48 PM** / 72.9 h / 2.96 mo | **$4,795** |
| **Primary Authored (+ TDD/E2E)** | 2.114 | 6.70 PM / 1,017.9 h / 6.72 mo | 1.80 PM / 273.6 h / 4.38 mo | **0.84 PM** / 128.4 h / 3.49 mo | **$8,446** |
| **Full Engineering (+ Build/JSON)** | 2.208 | 7.02 PM / 1,067.8 h / 6.82 mo | 1.88 PM / 285.9 h / 4.44 mo | **0.88 PM** / 133.9 h / 3.54 mo | **$8,811** |

### 5.3 COCOMO II.2000 MBASE / RUP Phase Distribution (`Primary Scope: 2.114 KSLOC`)

Per Boehm et al. (2000) Table 2.50, core effort (`100%`) covers Elaboration (`24%`) + Construction (`76%`), while Inception (`+6%` effort / `+12.5%` schedule) and Transition (`+12%` effort / `+12.5%` schedule) are additive:

| MBASE / RUP Phase | Effort % | Classical Cal. (PM / hrs) | AI-Tools Cal. (PM / hrs) | Schedule % | AI-Tools Duration (mo) |
|---|---:|---:|---:|---:|---:|
| Inception *(additive)* | +6.0% | 0.11 PM / 16.4 hrs | 0.05 PM / 7.7 hrs | +12.5% | 0.44 |
| **Elaboration** *(core)* | 24.0% | 0.43 PM / 65.7 hrs | 0.20 PM / 30.8 hrs | 37.5% | 1.31 |
| **Construction** *(core)* | 76.0% | 1.37 PM / 207.9 hrs | 0.64 PM / 97.6 hrs | 62.5% | 2.18 |
| Transition *(additive)* | +12.0% | 0.22 PM / 32.8 hrs | 0.10 PM / 15.4 hrs | +12.5% | 0.44 |
| **Core (Elaboration + Construction)** | **100.0%** | **1.80 PM / 273.6 hrs** | **0.84 PM / 128.4 hrs** | **100.0%** | **3.49** |
| **Full Lifecycle (Incl. Inception & Transition)** | **118.0%** | **2.12 PM / 322.8 hrs** | **1.00 PM / 151.5 hrs** | **125.0%** | **4.37** |

---

## 6. AI Tools Acceleration, Device Depreciation & Session TCO

Because COCOMO II.2000 was calibrated on 1990s human-only projects, its lowest standard `TOOL` multiplier (`0.78`) only captures ~`22%` effort reduction from conventional IDE/CASE tools. Modern agentic LLM coding tools operate as an additional empirical productivity factor $\kappa_{\text{AI}}$ on top of standard COCOMO II.2000:

$$E_{\text{observed}} = \frac{E_{\text{AI-Tools Cal.}}}{\kappa_{\text{AI}}} \qquad \Longrightarrow \qquad \kappa_{\text{AI}} = \frac{0.84\text{ PM}}{0.0122\text{ PM}} \approx \mathbf{69.4\times}$$

### 6.1 Prorated Device Depreciation & AI Tooling TCO (`1.85 hr` Cumulative Delivery, Sprints 0–6)

Using straight-line hardware depreciation $D_{\text{mo}} = P(1 - s)/L$ (`10%` salvage across Workstation `$1,500`/36 mo = `$37.50/mo`, ARM64 Mobile Linux Host `$600`/36 mo = `$15.00/mo`, Peripherals `$400`/48 mo = `$7.50/mo` → `$60.00/mo` = `$0.375/active-hr` at 160 hrs/mo):

| Cost Component | Billing / Depreciation Basis | Observed Session (Subscription Basis) | Observed Session (Metered API Basis) | COCOMO II AI-Tools Calibrated (`0.84 PM` @ `$120k/yr`) | COCOMO II Classical Calibrated (`1.80 PM` @ `$120k/yr`) |
|---|---|---:|---:|---:|---:|
| **Hardware Device Depreciation** | `$60.00 / mo` (`$0.375 / hr`) | **$0.69** | **$0.69** | $48 | $103 |
| **Utilities (Power & Broadband)** | `$15.00 / mo` (`$0.094 / hr`) | **$0.17** | **$0.17** | *(in loaded rate)* | *(in loaded rate)* |
| **AI Coding Tools (LLM Agent)** | `$100/mo` sub (`$0.625/hr`) or ~500K in / 155K out API tokens | **$1.16** | **$3.10** | $84 | $0 *(human-only)* |
| **Hosting & Local Build** | Public GitHub Pages (`$0`) + Local `scripts/build.sh` (`$0`) | **$0.00** | **$0.00** | $0 | $0 |
| **Non-Labor + Depreciation Subtotal** | — | **$2.02** | **$3.96** | **$132** | **$103** |
| **Engineering Labor (at `$120k/yr` / `$10k/mo`)** | Solo opportunity cost (`1.85 h` @ `$65.79/hr` ≈ `$121.71`) vs. COCOMO II | $121.71 *(optional)* | $121.71 *(optional)* | $8,446 | $17,998 |
| **Total Economic Cost (Incl. Labor)** | — | **$123.73** | **$125.67** | **$8,578** | **$18,101** |

---

## 7. References

1. B. W. Boehm, C. Abts, A. W. Brown, S. Chulani, B. K. Clark, E. Horowitz, R. Madachy, D. J. Reifer, and B. Steece, *Software Cost Estimation with COCOMO II*, Prentice-Hall, 2000.
2. Jinnytty Portfolio Engineering Baselines: [01-SDLC.md](./01-SDLC.md), [02-SDD.md](./02-SDD.md), and [03-AGILE-SPRINT-RUN.md](./03-AGILE-SPRINT-RUN.md).
---

## 8. Refreshed USD & INR Summary (`85 INR/USD`, Web Report Sync)

- **Web Report (`gh-pages`):** https://cyberia-org.github.io/jinnytty/cocomo.html
- **Measured Code & Configs:** **2,162 SLOC** (`22` files) · **All Tracked Text:** **2,484 SLOC** (`28` files)

| Model (Code & Configs, $K = 2.162$) | $K$ | Effort $E$ (PM) | Hours (@152h) | Schedule $T$ (mo) | Team $P$ | Est. Cost (USD) | Est. Cost (INR) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Basic COCOMO 81 — Organic | 2.162 | 5.39 | 819.7 | 4.74 | 1.14 | **$60,707** | **51,60,111** |
| Basic COCOMO 81 — Semi-Detached | 2.162 | 7.11 | 1,081.4 | 4.97 | 1.43 | **$80,092** | **68,07,834** |
| COCOMO II.2000 — Nominal | 2.162 | 6.86 | 1,043.4 | 6.77 | 1.01 | **$77,271** | **65,68,065** |
| COCOMO II.2000 — Classical Calibrated | 2.162 | 3.01 | 457.3 | 5.12 | 0.59 | **$33,870** | **28,78,933** |
| COCOMO II.2000 — AI-Tools Calibrated | 2.162 | 1.27 | 192.9 | 3.93 | 0.32 | **$14,285** | **12,14,220** |

<!-- BEGIN_BRAIN_DATA_ADDENDUM -->

---

## Antigravity Brain Data & AI Session Telemetry (`COCOMO II.2000 AI-Tools Calibrated Addendum`)

> Measured from `/home/userland/.gemini/antigravity-cli/brain` across **10** attributed AI session(s) and enriched via `gh` for `cyberia-org/jinnytty`.

| Metric | Value |
| :--- | ---: |
| **GitHub Repository (`gh`)** | [`cyberia-org/jinnytty`](https://github.com/cyberia-org/jinnytty) (Public, `227 KB` on GitHub) |
| **Primary Language (`gh`)** | `HTML` |
| **Attributed AI Sessions** | **10** |
| **Deduplicated Brain Data** | **2.87 MB** (`2,938.2 KB`) |
| **Raw Brain On-Disk Footprint** | 5.37 MB (`5,494.2 KB`) |
| **Estimated AI Tokens (`chars / 4`)** | **160,005** tokens |
| **Recorded Tool Calls** | 0 |
| **Brain Density (`KB / Code SLOC`)** | `1.36 KB/SLOC` (`74.0 tokens/SLOC`) |
| **Brain-to-GitHub Repo Size Ratio** | `12.94x` |
| **COCOMO II.2000 AI-Tools Calibrated Cost** | **$14,291** (`12,14,761 INR`, `1.27 PM`) |
| **Brain-Weighted Pro LLM Allocation (3.37% share)** | **$12** (`1,012 INR`) |

### Brain Data Category Breakdown (Deduplicated)

| Brain Category | Size (KB) | Size (MB) | Share |
| :--- | ---: | ---: | ---: |
| Transcripts (`transcript_full.jsonl`) | 1,197.8 KB | 1.17 MB | 40.8% |
| Steps, Tasks & Messages | 410.9 KB | 0.40 MB | 14.0% |
| Scratch Scripts (`scratch/`) | 780.0 KB | 0.76 MB | 26.5% |
| Artifacts & Media (`.md`, `.png`, `.jpg`) | 549.6 KB | 0.54 MB | 18.7% |

<!-- END_BRAIN_DATA_ADDENDUM -->
