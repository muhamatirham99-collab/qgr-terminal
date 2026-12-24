# QGR Terminal Architecture

## System Overview

QGR Terminal is built with a **hybrid architecture** combining an ultra-responsive client-side Single Page Application (SPA) in Vanilla HTML5/CSS3/ES6 JavaScript with a robust Python quantitative backend CLI and validation test suite.

```
┌────────────────────────────────────────────────────────┐
│                   QGR Terminal SPA                     │
│  (index.html: 11 Interactive Tabs, Chart.js, LocalStorage) │
└───────────────┬────────────────────────┬───────────────┘
                │                        │
         Browser Export           Python CLI & Engine
         (PDF / Word)             (qgr_engine.py)
                                         │
                                   Unit Tests
                                 (tests/test_qgr.py)
```

## Key Architectural Principles

1. **Zero External Runtime Dependencies for Web**: The frontend runs in any modern browser without npm packages or bundlers (Chart.js loaded async with CDN fallbacks).
2. **Single Source of Truth**: All derived metrics (WACC, DCF, Dupont, Altman Z) are computed via a unified calculation pipeline (`buildMetrics`), preventing data drift across tabs.
3. **Fail-Safe Robustness**: Division by zero, negative equity, and zero debt are explicitly guarded, replacing NaN with clean dash indicators (`—`) and red flag warnings.
4. **Reproducible Stochastic Modeling**: Monte Carlo simulation uses a seeded pseudorandom number generator (Mulberry32 in JS, Mersenne Twister in Python) to ensure reproducible probability distributions.
