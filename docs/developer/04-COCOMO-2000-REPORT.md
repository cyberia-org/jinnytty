# Jinnytty Portfolio — COCOMO II.2000 Post-Architecture & AI Tools Estimation Report

> **Project:** Jinnytty YouTube Creator Portfolio (`https://youtube.com/@jinnytty_`)  
> **Repository:** [`cyberia-org/jinnytty`](https://github.com/cyberia-org/jinnytty)  
> **Live Site:** [`https://cyberia-org.github.io/jinnytty/`](https://cyberia-org.github.io/jinnytty/)  
> **Maintainer:** Dr. Abyss (`dr.abyss@outlook.com`)  
> **Measured Snapshot:** `main` @ `790b2f9` (2026-12-10, post-Sprint 0–5 + Crimson/Ruby Reddish Theme + Local Build)  
> **Model Applied:** **COCOMO II.2000 Post-Architecture** (Boehm et al., 2000: $A=2.94,\; B=0.91,\; C=3.67,\; D=0.28$) — Nominal, Classical Calibrated, and **AI-Tools Calibrated** + Observed AI-Assisted Delivery & Hardware/LLM TCO  
> **Verified Test Suite:** `17/17` automated TDD & Headless Chromium 158 CDP E2E tests passing locally

---

## 1. Executive Summary

This report presents a complete, reproducible **COCOMO II.2000 Post-Architecture** effort, schedule, and economic cost evaluation of the **Jinnytty** frontend portfolio — a zero-CDN, hypermedia-driven web application built exclusively with **Tailwind CSS v4.3.5**, **HTMX 2.0.11**, and **CSS3** under Red-Green-Refactor TDD and **Headless Chromium** verification — with explicit modeling of **AI coding tools**.

At `main @ 790b2f9`, the primary authored codebase totals **1,740 Source Lines of Code (1.740 KSLOC)** across **20 authored source files** (`1,165` SLOC authored frontend production code + `575` SLOC Python TDD & Headless Chromium CDP E2E tests; **49.36%** test-to-production ratio). Vendored third-party libraries (`vendor/htmx/htmx.min.js`), compiled CSS output (`assets/css/tailwind.css`), and Markdown prose (`docs/`, `README.md`) are strictly excluded to prevent artificial KSLOC inflation.

| COCOMO II.2000 Model (Primary Scope: **1.740 KSLOC**) | Effort ($E$, PM) | Effort (Hours @ 152 h/PM) | Schedule ($T_{\text{dev}}$, mo) | Avg. Staff ($P$, FTE) | Productivity (SLOC/PM) | Est. Cost @ `$56,286/yr` | Est. Cost @ `$120k/yr` | Est. Cost @ `$180k/yr` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **COCOMO II.2000 — Nominal** ($E_{\text{exp}}=1.0997,\; \text{EAF}=1.000000$) | **5.41** | 821.7 | 6.28 | 0.86 | 321.9 | $25,357 | $54,060 | $81,091 |
| **COCOMO II.2000 — Classical Calibrated** ($E_{\text{exp}}=1.0114,\; \text{EAF}=0.287114$) | **1.48** | 224.7 | 4.13 | 0.36 | 1,177.2 | $6,933 | $14,781 | $22,171 |
| **COCOMO II.2000 — AI-Tools Calibrated** ($E_{\text{exp}}=0.9724,\; \text{EAF}=0.138723$) | **0.70** | 106.2 | 3.30 | 0.21 | 2,489.7 | $3,278 | $6,989 | $10,483 |
| **Observed Solo AI-Assisted Session** *(Antigravity + LLM Agent + Local Build)* | **0.0099** | **1.50** | ~0.004 | 1.00 (solo) | 176,320 | *$1.64–$3.20 non-labor TCO* | *$151.64–$153.20 incl. solo time* | *$226.64–$228.20 incl. solo time* |

**Key Findings:**
- Even at the most optimistic classical **COCOMO II.2000 AI-Tools Calibrated** floor allowed by Boehm et al. (2000) scale factors and effort multipliers (`TOOL = Very High 0.78`, `ACAP = Very High 0.71`, `PCAP = Very High 0.76`, `TEAM = Extra High 0.00`, `PMAT = Very High 1.56`), COCOMO II.2000 predicts **0.70 PM (106.2 hours)** (`$6,989` at `$120k/yr`) for `1.740 KSLOC` of production HTML/HTMX/CSS3 + automated Headless Chromium CDP tests.
- Real-world execution using frontier agentic AI coding tools compressed all 6 sprints (SDLC, SDD, Agile Sprint Plan, direct package vendoring, Tailwind v4.3.5 build, 11 HTMX partials, Headless Chromium CDP E2E suite, crimson/ruby theme overhaul, and local `gh-pages` publishing) into **~1.50 hours (`0.0099 PM`)** — a **70.8×** compression beyond the standard COCOMO II.2000 AI-Tools floor (**149.8×** vs. Classical Calibrated, **547.8×** vs. Nominal).

---

## 2. Measurement Methodology & Codebase Inventory (`main @ 790b2f9`)

### 2.1 SLOC Counting Rules

Physical non-blank, non-comment Source Lines of Code (SLOC) are counted across `git ls-files` at `main @ 790b2f9`:

- **Authored Frontend Production Scope (`1.165 KSLOC`, 15 files):** `index.html`, `partials/*.html` (11 HTMX fragments), `assets/css/custom.css`, `src/css/input.css`, and `tailwind.config.js`.
- **Primary Authored Scope — Headline (`1.740 KSLOC`, 20 files):** Authored Frontend Production + all 5 automated Python TDD & Headless Chromium CDP test suites (`tests/*.py`).
- **Full Engineering Scope (`1.816 KSLOC`, 23 files):** Primary Authored Scope + `scripts/build.sh`, `vendor/packages.json`, and `vendor/cdn-backups.json`.
- **Strictly Excluded from KSLOC:** Vendored `vendor/htmx/htmx.min.js` (`52,182 B`), `vendor/htmx/LICENSE`, generated `assets/css/tailwind.css`, `.gitignore`, Markdown prose (`docs/developer/*.md`, `README.md`), and this COCOMO report.

### 2.2 Artifact & Language Breakdown

| Artifact / Language | Files | Total Lines | Blank Lines | Comment Lines | Executable SLOC | Share of Full Eng. |
|---|---:|---:|---:|---:|---:|---:|
| **HTML — HTMX Partials** (`partials/*.html`) | 11 | 693 | 36 | 0 | **657** | 36.18% |
| **Python — TDD & Headless Chromium E2E** (`tests/*.py`) | 5 | 696 | 107 | 14 | **575** | 31.66% |
| **HTML — Application Shell** (`index.html`) | 1 | 297 | 8 | 1 | **288** | 15.86% |
| **CSS3 & Tailwind Source** (`custom.css`, `input.css`) | 2 | 243 | 30 | 13 | **200** | 11.01% |
| **JavaScript — Tailwind Config** (`tailwind.config.js`) | 1 | 21 | 0 | 1 | **20** | 1.10% |
| **Primary Authored Subtotal** *(Headline)* | **20** | **1,950** | **181** | **29** | **1,740** | **95.81%** |
| **JSON — Direct Package & Backup CDN Manifests** | 2 | 41 | 0 | 0 | 41 | 2.26% |
| **Shell — Local Build & Publish Script** (`scripts/build.sh`) | 1 | 41 | 5 | 1 | 35 | 1.93% |
| **Full Engineering Subtotal** | **23** | **2,032** | **186** | **30** | **1,816** | **100.00%** |
| Markdown Docs (`docs/developer/*.md`, `README.md`) | 5 | 365 | 71 | 0 | 294 | *(Excluded)* |
| Vendored / Compiled (`htmx.min.js`, `LICENSE`, `tailwind.css`) | 3 | 16 | 2 | 1 | 13 | *(Excluded)* |
| Repo Config (`.gitignore`) | 1 | 14 | 2 | 0 | 12 | *(Excluded)* |

### 2.3 Per-Component Proportional Effort Allocation (`Primary Scope: 1.740 KSLOC`)

| Component | Files | SLOC | Share of Primary | Classical Cal. (PM / hrs) | AI-Tools Cal. (PM / hrs) |
|---|---:|---:|---:|---:|---:|
| **HTMX Partials** (`partials/*.html`) | 11 | 657 | 37.76% | 0.56 PM / 84.8 hrs | 0.26 PM / 40.1 hrs |
| **TDD & Headless Chromium E2E** (`tests/*.py`) | 5 | 575 | 33.05% | 0.49 PM / 74.3 hrs | 0.23 PM / 35.1 hrs |
| **Application Shell** (`index.html`) | 1 | 288 | 16.55% | 0.24 PM / 37.2 hrs | 0.12 PM / 17.6 hrs |
| **CSS3 & Tailwind Config/Input** | 3 | 220 | 12.64% | 0.19 PM / 28.4 hrs | 0.09 PM / 13.4 hrs |
| **Total (Primary Authored Scope)** | **20** | **1,740** | **100.00%** | **1.48 PM / 224.7 hrs** | **0.70 PM / 106.2 hrs** |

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
| `PMAT` | Process Maturity | 4.68 | High (3.12) | **Very High (1.56)** | Automated Red-Green-Refactor TDD + Headless Chromium CDP + scripted local Tailwind build/publish. |
| **Sum ($\sum \text{SF}_i$)** | — | **18.97** | **10.14** | **6.24** | — |
| **Effort Exponent ($E_{\text{exp}}$)** | $0.91 + 0.01 \sum \text{SF}_i$ | **1.0997** | **1.0114** | **0.9724** | Sub-linear scale economy under AI-Tools calibration ($E_{\text{exp}} < 1.0$). |
| **Schedule Exponent ($F$)** | $0.28 + 0.2(E_{\text{exp}} - 0.91)$ | **0.31794** | **0.30028** | **0.29248** | — |

### 4.2 Seventeen Post-Architecture Effort Multipliers ($\text{EM}_j$)

| Group | Driver | Description | Classical Cal. Rating ($\text{EM}_j$) | AI-Tools Cal. Rating ($\text{EM}_j$) | Engineering Justification |
|---|---|---|---:|---:|---|
| **Product** | `RELY` | Required Reliability | Nominal (1.00) | Nominal (1.00) | Static frontend portfolio with CSP & automated E2E verification; non-safety-critical. |
| **Product** | `DATA` | Database Size | Low (0.90) | Low (0.90) | Lightweight static HTML partials and JSON vendor manifests; no relational DB. |
| **Product** | `CPLX` | Product Complexity | Low (0.87) | Low (0.87) | Declarative HTMX swaps + Tailwind/CSS3 (zero SPA framework state complexity). |
| **Product** | `RUSE` | Reusability | Nominal (1.00) | Nominal (1.00) | Single-project creator portfolio with modular partials. |
| **Product** | `DOCU` | Documentation Match | High (1.11) | High (1.11) | Full SDLC, SDD, Agile Sprint Run, README, and COCOMO II.2000 Markdown suite. |
| **Platform** | `TIME` | Execution Time Constraint | Nominal (1.00) | Nominal (1.00) | Standard browser rendering latency; lightweight static assets. |
| **Platform** | `STOR` | Main Storage Constraint | Nominal (1.00) | Nominal (1.00) | Standard browser/static hosting headroom (`< 100 KB` total local payload). |
| **Platform** | `PVOL` | Platform Volatility | Low (0.87) | Low (0.87) | Stable web standards (HTML5, CSS3, HTMX 2.0.11, Tailwind CSS v4.3.5). |
| **Personnel** | `ACAP` | Analyst Capability | High (0.85) | **Very High (0.71)** | AI-assisted rapid domain research, SRS/SDD synthesis, and contract specification. |
| **Personnel** | `PCAP` | Programmer Capability | High (0.88) | **Very High (0.76)** | Agentic TDD code generation + instant root-cause debugging (e.g. ViewTransition `AbortError`, OKLCH). |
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

### 5.1 Step-by-Step Primary Authored Scope (`KSLOC = 1.740`)

1. **Nominal Baseline** ($E_{\text{exp}} = 1.0997,\; F = 0.31794,\; \text{EAF} = 1.000000$):
   - $E_{\text{nom}} = 2.94 \times 1.740^{1.0997} \times 1.000000 = \mathbf{5.41\text{ PM}}$ (`821.7 hours`)
   - $T_{\text{dev,nom}} = 3.67 \times 5.41^{0.31794} = \mathbf{6.28\text{ months}}$, $P_{\text{nom}} = \mathbf{0.86\text{ FTE}}$
2. **Classical Calibrated** ($E_{\text{exp}} = 1.0114,\; F = 0.30028,\; \text{EAF} = 0.287114$):
   - $E_{\text{cal}} = 2.94 \times 1.740^{1.0114} \times 0.287114 = \mathbf{1.48\text{ PM}}$ (`224.7 hours`)
   - $T_{\text{dev,cal}} = 3.67 \times 1.48^{0.30028} = \mathbf{4.13\text{ months}}$, $P_{\text{cal}} = \mathbf{0.36\text{ FTE}}$
3. **AI-Tools Calibrated** ($E_{\text{exp}} = 0.9724,\; F = 0.29248,\; \text{EAF} = 0.138723$):
   - $E_{\text{AI}} = 2.94 \times 1.740^{0.9724} \times 0.138723 = \mathbf{0.70\text{ PM}}$ (`106.2 hours`)
   - $T_{\text{dev,AI}} = 3.67 \times 0.70^{0.29248} = \mathbf{3.30\text{ months}}$, $P_{\text{AI}} = \mathbf{0.21\text{ FTE}}$

### 5.2 Sensitivity Across All Three Codebase Scopes

| Scope | KSLOC | Nominal (PM / hrs / mo) | Classical Cal. (PM / hrs / mo) | AI-Tools Cal. (PM / hrs / mo) | AI-Tools Cost @ `$120k/yr` |
|---|---:|---:|---:|---:|---:|
| **Authored Frontend Prod Only** | 1.165 | 3.48 PM / 528.6 h / 5.45 mo | 0.99 PM / 149.7 h / 3.65 mo | **0.47 PM** / 71.9 h / 2.95 mo | **$4,731** |
| **Primary Authored (+ TDD/E2E)** | 1.740 | 5.41 PM / 821.7 h / 6.28 mo | 1.48 PM / 224.7 h / 4.13 mo | **0.70 PM** / 106.2 h / 3.30 mo | **$6,989** |
| **Full Engineering (+ Build/JSON)** | 1.816 | 5.67 PM / 861.3 h / 6.37 mo | 1.54 PM / 234.6 h / 4.18 mo | **0.73 PM** / 110.7 h / 3.35 mo | **$7,286** |

### 5.3 COCOMO II.2000 MBASE / RUP Phase Distribution (`Primary Scope: 1.740 KSLOC`)

Per Boehm et al. (2000) Table 2.50, core effort (`100%`) covers Elaboration (`24%`) + Construction (`76%`), while Inception (`+6%` effort / `+12.5%` schedule) and Transition (`+12%` effort / `+12.5%` schedule) are additive:

| MBASE / RUP Phase | Effort % | Classical Cal. (PM / hrs) | AI-Tools Cal. (PM / hrs) | Schedule % | AI-Tools Duration (mo) |
|---|---:|---:|---:|---:|---:|
| Inception *(additive)* | +6.0% | 0.09 PM / 13.5 hrs | 0.04 PM / 6.4 hrs | +12.5% | 0.41 |
| **Elaboration** *(core)* | 24.0% | 0.35 PM / 53.9 hrs | 0.17 PM / 25.5 hrs | 37.5% | 1.24 |
| **Construction** *(core)* | 76.0% | 1.12 PM / 170.7 hrs | 0.53 PM / 80.7 hrs | 62.5% | 2.07 |
| Transition *(additive)* | +12.0% | 0.18 PM / 27.0 hrs | 0.08 PM / 12.7 hrs | +12.5% | 0.41 |
| **Core (Elaboration + Construction)** | **100.0%** | **1.48 PM / 224.7 hrs** | **0.70 PM / 106.2 hrs** | **100.0%** | **3.30** |
| **Full Lifecycle (Incl. Inception & Transition)** | **118.0%** | **1.74 PM / 265.1 hrs** | **0.82 PM / 125.4 hrs** | **125.0%** | **4.13** |

---

## 6. AI Tools Acceleration, Device Depreciation & Session TCO

Because COCOMO II.2000 was calibrated on 1990s human-only projects, its lowest standard `TOOL` multiplier (`0.78`) only captures ~`22%` effort reduction from conventional IDE/CASE tools. Modern agentic LLM coding tools operate as an additional empirical productivity factor $\kappa_{\text{AI}}$ on top of standard COCOMO II.2000:

$$E_{\text{observed}} = \frac{E_{\text{AI-Tools Cal.}}}{\kappa_{\text{AI}}} \qquad \Longrightarrow \qquad \kappa_{\text{AI}} = \frac{0.70\text{ PM}}{0.0099\text{ PM}} \approx \mathbf{70.8\times}$$

### 6.1 Prorated Device Depreciation & AI Tooling TCO (`1.50 hr` End-to-End Delivery)

Using straight-line hardware depreciation $D_{\text{mo}} = P(1 - s)/L$ (`10%` salvage across Workstation `$1,500`/36 mo = `$37.50/mo`, ARM64 Mobile Linux Host `$600`/36 mo = `$15.00/mo`, Peripherals `$400`/48 mo = `$7.50/mo` → `$60.00/mo` = `$0.375/active-hr` at 160 hrs/mo):

| Cost Component | Billing / Depreciation Basis | Observed Session (Subscription Basis) | Observed Session (Metered API Basis) | COCOMO II AI-Tools Calibrated (`0.70 PM` @ `$120k/yr`) | COCOMO II Classical Calibrated (`1.48 PM` @ `$120k/yr`) |
|---|---|---:|---:|---:|---:|
| **Hardware Device Depreciation** | `$60.00 / mo` (`$0.375 / hr`) | **$0.56** | **$0.56** | $42 | $89 |
| **Utilities (Power & Broadband)** | `$15.00 / mo` (`$0.094 / hr`) | **$0.14** | **$0.14** | *(in loaded rate)* | *(in loaded rate)* |
| **AI Coding Tools (LLM Agent)** | `$100/mo` sub (`$0.625/hr`) or ~400K in / 120K out API tokens | **$0.94** | **$2.50** | $70 | $0 *(human-only)* |
| **Hosting & Local Build** | Public GitHub Pages (`$0`) + Local `scripts/build.sh` (`$0`) | **$0.00** | **$0.00** | $0 | $0 |
| **Non-Labor + Depreciation Subtotal** | — | **$1.64** | **$3.20** | **$112** | **$89** |
| **Engineering Labor (at `$120k/yr` / `$10k/mo`)** | Solo opportunity cost (`1.50 h` @ `$65.79/hr` ≈ `$98.68`) vs. COCOMO II | $98.68 *(optional)* | $98.68 *(optional)* | $6,989 | $14,781 |
| **Total Economic Cost (Incl. Labor)** | — | **$100.32** | **$101.88** | **$7,101** | **$14,870** |

---

## 7. References

1. B. W. Boehm, C. Abts, A. W. Brown, S. Chulani, B. K. Clark, E. Horowitz, R. Madachy, D. J. Reifer, and B. Steece, *Software Cost Estimation with COCOMO II*, Prentice-Hall, 2000.
2. Jinnytty Portfolio Engineering Baselines: [01-SDLC.md](./01-SDLC.md), [02-SDD.md](./02-SDD.md), and [03-AGILE-SPRINT-RUN.md](./03-AGILE-SPRINT-RUN.md).
