<div align="center">

# 🏛️ QGR Terminal — Institutional Equity Research & Quantitative Workbench

**A professional single-file equity valuation workbench & Python/TypeScript quantitative engine integrating forensic accounting, Altman/Beneish distress models, WACC & DCF valuation, Monte Carlo stochastic simulations, peer comps, and automated model auditing.**

[![Python Engine](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)](qgr_engine.py)
[![TypeScript Core](https://img.shields.io/badge/TypeScript-5.x-3178C6?logo=typescript&logoColor=white)](src/qgr-financial.ts)
[![Web SPA](https://img.shields.io/badge/Frontend-Vanilla_JS_%2F_HTML5-E34F26?logo=html5&logoColor=white)](index.html)
[![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?logo=docker&logoColor=white)](Dockerfile)
[![CI/CD Pipeline](https://img.shields.io/badge/Tests-Passing-1A7F37)](#)
[![License: MIT](https://img.shields.io/badge/License-MIT-1A7F37.svg)](LICENSE)
[![Live Demo](https://img.shields.io/badge/Live_Demo-Open_App-002d72?logo=githubpages&logoColor=white)](https://muhamatirham99-collab.github.io/qgr-terminal/)

</div>

---

## 🚀 Why a 100% Client-Side Single-File Architecture is an Engineering Feature (Not a Bug)

Many developers ask: *"Is building a financial terminal in a single HTML file bad?"* 

**Not at all.** For institutional research sandboxes, **100% Vanilla HTML5/CSS3/ES6 in a single self-contained file** is an architectural flex:
1. **Zero-Latency Execution**: Calculations happen instantly in the browser thread without round-trip API latency.
2. **Absolute Privacy & Zero Infrastructure Cost**: Zero user financial data ever leaves the local browser session; no cloud database or server maintenance required.
3. **Universal Compatibility**: Runs offline, on any evergreen browser, and can be saved locally or printed directly to PDF.
4. **Hybrid Engineering**: To demonstrate full-stack versatility, this repository pairs the frontend SPA with a **Python Quantitative CLI Engine (`qgr_engine.py`)** and a **Type-Safe TypeScript Library (`src/qgr-financial.ts`)**, backed by automated unit tests and Docker containerization.

---

## 🔎 Feature Matrix & Architecture

| Module | What It Computes | Implementation |
|:---|:---|:---|
| 📊 **Summary & Radar** | KPI cards, 6-axis financial health radar, valuation conviction rating | SPA (Tab 1) |
| 🧮 **Quantitative Scorecard** | Altman Z / Z′-Score, Ohlson O-Score, Sloan accrual ratio, QoE, Piotroski 9-point score, DuPont 5-step | SPA (Tab 2) & Python |
| 🩺 **Forensic Accounting** | Full 8-variable **Beneish M-Score** with manipulation probability threshold ($M > -1.78$) | SPA (Tab 3) & Python |
| 📉 **Peer Comps & Regression** | Editable peer matrix, median/mean/σ statistics, EV/EBITDA vs ROE regression with implied valuation | SPA (Tab 4) |
| 📈 **Historical 5Y Analysis** | CAGR, growth consistency score, common-size financial statements | SPA (Tab 5) |
| 📐 **Financial Ratios** | Profitability, liquidity, leverage, efficiency benchmarked against 12 industry templates | SPA (Tab 6) |
| 🏦 **Credit & Merton Model** | Implied credit rating scorecard, **Merton distance-to-default** (Black-Scholes asset value iterative solve) | SPA (Tab 7) |
| 💰 **Valuation Triangulation** | Multiples, EV bridge, DDM (Gordon, two-stage, H-model), weighted fair value with confidence score | SPA (Tab 8) |
| 🎯 **DCF & WACC Builder** | CAPM cost of equity, 5-year explicit FCFF projection, bull/bear scenarios, **Reverse DCF**, sensitivity grid | SPA (Tab 9) & Python |
| 🎲 **Monte Carlo Simulation** | 1,000 stochastic iterations (seeded PRNG) over growth, margins, WACC; P10–P90 distribution & football field | SPA (Tab 10) & Python |
| 🛡️ **Automated Model Audit** | Rules-based self-audit flagging balance sheet anomalies, WACC mismatches, leverage risks | SPA (Tab 11) |

---

## 🧮 Mathematical Methodology

### 1. Cost of Capital & WACC
- **Cost of Equity ($K_e$)**:
  $$K_e = R_f + \beta \times MRP + CRP$$
- **Weighted Average Cost of Capital ($WACC$)**:
  $$WACC = w_e K_e + w_d K_d (1 - t)$$

### 2. Forensic & Distress Scoring
- **Altman Z-Score (Public)**:
  $$Z = 1.2\left(\frac{WC}{TA}\right) + 1.4\left(\frac{RE}{TA}\right) + 3.3\left(\frac{EBIT}{TA}\right) + 0.6\left(\frac{MktCap}{TL}\right) + 1.0\left(\frac{Sales}{TA}\right)$$
- **Beneish M-Score**:
  $$M = -4.84 + 0.920 \cdot DSRI + 0.528 \cdot GMI + 0.404 \cdot AQI + 0.892 \cdot SGI + 0.115 \cdot DEPI - 0.172 \cdot SGAI + 4.679 \cdot TATA - 0.327 \cdot LVGI$$
  *(Threshold: $M > -1.78$ indicates heightened earnings manipulation risk).*

### 3. Valuation & Monte Carlo
- **DCF (FCFF)**: 5-year explicit free cash flows discounted at WACC plus Gordon growth terminal value.
- **Reverse DCF**: Solves the constant growth rate equating intrinsic value to the current market price.
- **Monte Carlo**: 1,000 runs using normal distributions for revenue growth, operating margins, WACC, and terminal growth.

---

## 📸 Application Screenshots

| DCF Model & Sensitivity | Monte Carlo Stochastic Distribution |
|:-------------------------:|:------------------------------------:|
| ![DCF Tab](docs/screenshot-dcf.png) | ![Monte Carlo Tab](docs/screenshot-mc.png) |

| Automated Model Audit | Credit Analysis & Merton Distance-to-Default |
|:---------------------:|:------------------------------------------:|
| ![Audit Tab](docs/screenshot-audit.png) | ![Credit Tab](docs/screenshot-credit.png) |

---

## ⚡ Quickstart & Local Development

### 1. Run the Web Terminal
```bash
# Clone and run local static server
git clone https://github.com/muhamatirham99-collab/qgr-terminal.git
cd qgr-terminal
python -m http.server 8765
# Open http://127.0.0.1:8765/index.html in your browser
```

### 2. Run Python Quantitative Engine CLI
```bash
python qgr_engine.py --revenue 1500000 --total-debt 400000 --share-price 14.5
```

### 3. Run Unit Tests
```bash
python -m unittest discover -s tests
```

### 4. Run via Docker
```bash
docker-compose up --build
```

---

## 📂 Repository Architecture

```
qgr-terminal/
├── index.html                # Zero-dependency frontend SPA (11 tabs)
├── qgr_engine.py             # Python quantitative valuation engine & CLI
├── src/
│   └── qgr-financial.ts      # TypeScript core financial model library
├── tests/
│   └── test_qgr.py           # Python unit test suite
├── docs/
│   ├── ARCHITECTURE.md       # System design & engineering rationale
│   ├── FINANCIAL_MODELS.md   # Mathematical specifications & formulas
│   └── screenshot-*.png      # Application screenshots
├── Dockerfile                # Multi-stage container setup
├── docker-compose.yml        # Docker compose orchestration
├── README.md
└── LICENSE                   # MIT License
```

---

<div align="center">

**⭐ If you find this project useful, consider giving it a star!**

*Built by [Muhammad Irham](https://github.com/muhamatirham99-collab) · Open for opportunities in Investment Banking, Equity Research, and Quantitative Finance.*

</div>
