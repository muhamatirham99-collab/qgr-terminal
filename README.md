# QGR Terminal — Institutional Equity Research

**A complete equity-research workbench in a single HTML file.** Forensic accounting, distress models, DCF & WACC, Monte Carlo, peer comps, credit analysis, and an automated model audit — all running 100% client-side in the browser.

[![Live Demo](https://img.shields.io/badge/Live_Demo-Open_App-002d72?style=for-the-badge&logo=githubpages&logoColor=white)](https://muhamatirham99-collab.github.io/qgr-terminal/)
[![HTML](https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white)](#)
[![CSS](https://img.shields.io/badge/CSS3-1572B6?style=flat-square&logo=css3&logoColor=white)](#)
[![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)](#)
[![Chart.js](https://img.shields.io/badge/Chart.js-4.x-FF6384?style=flat-square&logo=chartdotjs&logoColor=white)](#)
[![License: MIT](https://img.shields.io/badge/License-MIT-047857?style=flat-square)](LICENSE)
[![No build step](https://img.shields.io/badge/build-none-brightgreen?style=flat-square)](#)

![QGR Terminal — Summary tab](docs/screenshot-overview.png)

---

## Why this exists

Most retail valuation spreadsheets are **black boxes**: you type numbers, get a target price, and have no idea where the assumptions break. QGR Terminal is the opposite — it shows the full audit trail: the forensic ratios, the Z-Score components, the DuPont decomposition, the WACC build-up, the sensitivity grid, the 1,000-path Monte Carlo distribution, and a **Model Audit** tab that flags its own bad assumptions before a supervisor (or you) relies on the output.

It is intentionally **one self-contained HTML file** — zero build tools, zero servers, zero data leaves the browser. Open it, type a company's numbers, and you have an investment-committee-ready report you can print to PDF or export to Word.

> ⚠️ Educational / research tool. Default inputs are illustrative placeholders. Nothing here is investment advice.

---

## Feature tour

| # | Tab | What you get |
|---|-----|--------------|
| 1 | **Summary** | KPI cards, 6-axis financial health radar, rating + conviction badge, executive summary & investment thesis |
| 2 | **Quant** | Altman Z / Z′-Score breakdown, Ohlson O-Score probability, Sloan accrual ratio, QoE (CFO/NI), Magic Formula, Piotroski-inspired 9-point checklist, 5-step DuPont, economic profit (ROIC − WACC) |
| 3 | **Forensic** | Full 8-variable **Beneish M-Score** with per-variable signals, thresholds and plain-language diagnosis (needs prior-year inputs) |
| 4 | **Comps** | Editable peer matrix (P/E, P/BV, EV/EBITDA, ROE, DER, net margin), median/mean/σ/min/max stats, **EV/EBITDA vs ROE regression** with implied value, implied valuation from peer median, private-mode illiquidity discount |
| 5 | **Historical** | 5Y CSV import, revenue/EBITDA/NI CAGR, growth consistency score, common-size analysis, ROIC trajectory vs WACC |
| 6 | **Ratios** | Profitability, liquidity, leverage, efficiency — all benchmarked against 12 industry templates; plus breakeven analysis, DOL/DFL/DTL and margin of safety |
| 7 | **Credit** | Implied credit rating scorecard, **Merton distance-to-default** (iterative Black-Scholes asset value solve), covenant tests with headroom, CFO/Debt, FFO/Debt |
| 8 | **Valuation** | Multiples, EV bridge, DDM (Gordon + two-stage + H-model average), precedent transactions CSV, and a **weighted triangulation** across methods with dispersion-based confidence score |
| 9 | **DCF** | WACC builder (CAPM with CRP), editable growth path, bull/bear scenarios, **Reverse DCF** (implied growth priced in), FCFF projection, WACC × terminal-growth sensitivity heat-map |
| 10 | **Monte Carlo** | 1,000 deterministic (seeded) simulations over growth / margin / WACC / terminal growth; P10–P90, probability of upside, distribution chart and **football-field** valuation chart |
| 11 | **Model Audit** | Rules-based self-audit (balance-sheet integrity, WACC vs risk-free, terminal growth vs WACC, leverage, working capital, valuation dispersion, unit/scale mismatches…) with severity-ranked findings and an audit score |

**Extras**

- 🖨️ **Save PDF** via a dedicated print stylesheet (all 11 tabs, charts included)
- 📄 **Download Word** (`.doc`) with input values materialised as text and charts embedded as images
- 💾 **Auto-save** to `localStorage` — inputs, peers, mode and industry survive a refresh; "Reset All Data" restores defaults
- 🔒 **Private-entity mode** — book-equity proxy, illiquidity discount, no market metrics
- 📱 **Responsive** — sticky input panel on desktop, collapsible drawer on mobile
- ♿ **Accessible** — pinch-zoom enabled, labelled controls, keyboard-dismissible menu, semantic table headers
- 🛡️ **Hardened** — HTML escaping for all user text, sanitised export filenames, division-by-zero and negative-equity guards, offline-tolerant Chart.js loader with CDN fallback

---

## Screenshots

| DCF — WACC, scenarios, Reverse DCF, sensitivity | Monte Carlo — distribution & football field |
|---|---|
| ![DCF tab](docs/screenshot-dcf.png) | ![Monte Carlo tab](docs/screenshot-mc.png) |

| Model Audit — self-diagnosis | Credit — Merton DD & covenants |
|---|---|
| ![Model Audit tab](docs/screenshot-audit.png) | ![Credit tab](docs/screenshot-credit.png) |

| Valuation triangulation | Comps — peer matrix & regression |
|---|---|
| ![Valuation tab](docs/screenshot-valuation.png) | ![Comps tab](docs/screenshot-comps.png) |

| Forensic — Beneish M-Score | Quant — scorecard |
|---|---|
| ![Forensic tab](docs/screenshot-forensic.png) | ![Quant tab](docs/screenshot-quant.png) |

---

## Methodology (what is actually computed)

**Distress & quality**

- **Altman Z-Score** (public): `1.2·WC/TA + 1.4·RE/TA + 3.3·EBIT/TA + 0.6·MktCap/TL + 1.0·Sales/TA` — if retained earnings are not supplied, RE is proxied at 50% of equity and **labelled as such**.
- **Altman Z′-Score** (private): `0.717·WC/TA + 0.847·RE/TA + 3.107·EBIT/TA + 0.420·Eq/TL + 0.998·Sales/TA`.
- **Ohlson O-Score**: 9-variable logit, `PD = 1 / (1 + e^(−O))`.
- **Beneish M-Score**: `−4.84 + 0.920·DSRI + 0.528·GMI + 0.404·AQI + 0.892·SGI + 0.115·DEPI − 0.172·SGAI + 4.679·TATA − 0.327·LVGI`; threshold `−1.78`.
- **Sloan accrual ratio** `(NI − CFO) / TA`, **QoE** `CFO / NI`, **DuPont 5-step** ROE reconciliation, **economic profit** `(ROIC − WACC) × invested capital`.

**Cost of capital & valuation**

- **CAPM / WACC**: `Ke = rf + β·MRP + CRP`, `WACC = We·Ke + Wd·Kd·(1 − t)`.
- **DCF**: 5-year explicit FCFF `NOPAT + D&A − Capex − ΔNWC` with revenue growth path; terminal value via Gordon growth; sensitivity grid ±2 pp WACC × ±1 pp g; **Reverse DCF** solves implied constant growth that equates intrinsic value to the market price.
- **DDM**: Gordon growth, two-stage, and H-model averaged.
- **Triangulation**: DCF (base), Comps EV/EBITDA, Comps P/E, DDM average, Precedent transactions — weights normalised; **confidence = f(dispersion of methods)**.

**Credit & probability**

- **Merton model**: equity as a call option on firm assets; asset value and asset volatility solved iteratively; `DD = [ln(V/D) + (r − ½σV²)T] / (σV√T)`, `PD = N(−DD)`. Shows **N/A** when debt or equity is non-positive.
- **Monte Carlo**: 1,000 paths, seeded PRNG (Mulberry32) for reproducible results; growth/margin/WACC/terminal-growth drawn from normal distributions; outputs P10/P25/P50/P75/P90, mean, probability of upside and a football-field chart.

---

## Architecture

```
qgr-terminal/
├── index.html            # the entire app (UI + CSS + JS, no build)
├── README.md
├── LICENSE
└── docs/screenshot-*.png
```

Key engineering decisions:

- **Single source of truth** — `buildMetrics(state)` computes every derived metric once; `run()`, `runAudit()`, `runMC()` and `drawRadar()` all consume it. (The original draft had two diverging calculators, which silently broke the audit tab.)
- **Debounced recompute** — inputs trigger `runSoon()` (120 ms), so typing does not rebuild 3 charts and re-run 1,000 simulations per keystroke.
- **Graceful degradation** — Chart.js is loaded asynchronously with a second CDN fallback; if both fail the app still renders every table with a "chart unavailable" note instead of throwing.
- **Fail-safe ratios** — negative or zero denominators (EBITDA ≤ 0 with debt, debt = 0 in Merton, zero CL) produce `—`/`N/A` with a red flag rather than a misleading `0.00x`.
- **State persistence** — all form controls, peers, mode and industry are serialised to `localStorage`; destructive resets ask for confirmation when peer data was hand-edited.
- **Security hygiene** — user text is escaped before entering `innerHTML`, export filenames are stripped of illegal characters, no external requests beyond the Chart.js CDN.

---

## Run locally

No install, no build:

```bash
# option 1 — just open the file
start index.html

# option 2 — tiny static server
python -m http.server 8765
# → http://127.0.0.1:8765/index.html
```

Works in any modern evergreen browser (Chrome, Edge, Firefox, Safari).

---

## Roadmap

- [ ] Import real financial statements (CSV / IDX / SEC) instead of manual entry
- [ ] Expose DCF capex & working-capital intensity as editable inputs (currently 6% and 2% of revenue)
- [ ] Multi-year DCF with explicit margin fade
- [ ] Save/compare multiple scenarios per company
- [ ] Optional i18n (English / Bahasa Indonesia)

---

## Author

**Muhammad Irham** — [github.com/muhamatirham99-collab](https://github.com/muhamatirham99-collab)

If this project helped you or you have feedback on the models, open an issue or reach out.

## License

[MIT](LICENSE) — free to use, fork and adapt.
