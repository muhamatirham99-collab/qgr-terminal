# QGR Terminal — Institutional Equity Research & Quant Workbench

[![CI/CD Pipeline](https://github.com/muhamatirham99-collab/qgr-terminal/actions/workflows/ci.yml/badge.svg)](https://github.com/muhamatirham99-collab/qgr-terminal/actions/workflows/ci.yml)
[![Live Demo](https://img.shields.io/badge/Live_Demo-Open_App-002d72?style=for-the-badge&logo=githubpages&logoColor=white)](https://muhamatirham99-collab.github.io/qgr-terminal/)
[![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)](qgr_engine.py)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.x-3178C6?style=flat-square&logo=typescript&logoColor=white)](src/qgr-financial.ts)
[![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?style=flat-square&logo=docker&logoColor=white)](Dockerfile)
[![License: MIT](https://img.shields.io/badge/License-MIT-047857?style=flat-square)](LICENSE)

**An institutional-grade equity research and quantitative valuation workbench.** Built to bridge advanced financial modeling (forensic accounting, Altman Z, Beneish M, DCF, Monte Carlo) with clean full-stack engineering (Vanilla JS frontend, Python quant CLI, TypeScript core library, Docker deployment, and GitHub Actions CI/CD).

![QGR Terminal — Summary tab](docs/screenshot-overview.png)

---

## 🚀 Why This Repository Stands Out for Recruiters & Hiring Managers

Designed for roles in **Investment Banking, Equity Research, Quantitative Finance, and Financial Engineering**, this project demonstrates:
1. **Domain Expertise**: Implements rigorous corporate finance standards (WACC build-up, 5-year FCFF DCF, Reverse DCF, DuPont 5-step, Merton Distance-to-Default, Beneish M-Score, Altman Z-Score).
2. **Full-Stack Engineering**:
   - **Frontend (UI/UX)**: 11 interactive tabs, Chart.js visualizations, localStorage state persistence, PDF/Word export, fully responsive and accessible.
   - **Backend / Quantitative Engine (`qgr_engine.py`)**: Python command-line engine for programmatic valuation and automated report generation.
   - **Type-Safe Core (`src/qgr-financial.ts`)**: Enterprise TypeScript class models.
   - **DevOps & Automation (`Dockerfile`, `docker-compose.yml`, `.github/workflows/ci.yml`)**: Containerized service with automated unit testing on every push.

---

## 📂 Repository Structure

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
├── .github/workflows/ci.yml  # Automated CI/CD pipeline
├── README.md
└── LICENSE                   # MIT License
```

---

## 📊 Feature Tour (11 Interactive Research Tabs)

| # | Tab | What it computes |
|---|-----|------------------|
| 1 | **Summary** | KPI summary cards, 6-axis financial health radar, valuation conviction rating |
| 2 | **Quant** | Altman Z / Z′-Score, Ohlson O-Score, Sloan accrual ratio, QoE, Piotroski 9-point score, 5-step DuPont |
| 3 | **Forensic** | Full 8-variable Beneish M-Score with manipulation probability flag ($M > -1.78$) |
| 4 | **Comps** | Peer comparison matrix, median/mean/σ multiples, EV/EBITDA vs ROE regression analysis |
| 5 | **Historical** | 5Y CSV parser, CAGR, growth consistency, common-size financial statements |
| 6 | **Ratios** | Profitability, liquidity, leverage, efficiency ratios benchmarked against industry templates |
| 7 | **Credit** | Implied credit rating, Merton distance-to-default, covenant headroom tests |
| 8 | **Valuation** | Multiples triangulation, DDM (Gordon, two-stage, H-model), weighted fair value |
| 9 | **DCF** | WACC builder, 5-year explicit FCFF, bull/bear scenarios, Reverse DCF, sensitivity heat-map |
| 10 | **Monte Carlo** | 1,000 stochastic simulations over growth, margins, WACC; P10–P90 distribution & football field |
| 11 | **Model Audit** | Rules-based self-audit flagging balance sheet anomalies, WACC mismatches, and data gaps |

---

## 🛠️ Quick Start & Local Development

### 1. Run the Web Terminal
```bash
# Clone and run local static server
python -m http.server 8765
# Open http://127.0.0.1:8765/index.html
```

### 2. Run Python CLI Valuation Engine
```bash
python qgr_engine.py --revenue 1500000 --total-debt 300000 --share-price 14.5
```

### 3. Run Python Unit Tests
```bash
python -m unittest discover -s tests
```

### 4. Run via Docker
```bash
docker-compose up --build
```

---

## 📜 License

[MIT](LICENSE) — Free for personal, academic, and commercial use.

---

**Author:** [Muhammad Irham](https://github.com/muhamatirham99-collab)  
*Open for opportunities in Investment Banking, Equity Research, and Quantitative Finance.*
