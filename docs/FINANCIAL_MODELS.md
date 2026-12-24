# Financial Models & Mathematical Reference

## 1. Cost of Capital & WACC
- **Cost of Equity ($K_e$)**:
  $$K_e = R_f + \beta \times MRP + CRP$$
- **Weighted Average Cost of Capital ($WACC$)**:
  $$WACC = w_e K_e + w_d K_d (1 - t)$$
  where $w_e = \frac{MarketCap}{TotalCapital}$, $w_d = \frac{Debt}{TotalCapital}$.

## 2. Forensic Accounting & Distress Models
- **Altman Z-Score (Public)**:
  $$Z = 1.2\left(\frac{WC}{TA}\right) + 1.4\left(\frac{RE}{TA}\right) + 3.3\left(\frac{EBIT}{TA}\right) + 0.6\left(\frac{MktCap}{TL}\right) + 1.0\left(\frac{Sales}{TA}\right)$$
- **Beneish M-Score (8-Variable Forensic Model)**:
  $$M = -4.84 + 0.920 \cdot DSRI + 0.528 \cdot GMI + 0.404 \cdot AQI + 0.892 \cdot SGI + 0.115 \cdot DEPI - 0.172 \cdot SGAI + 4.679 \cdot TATA - 0.327 \cdot LVGI$$
  Threshold: $M > -1.78$ indicates high probability of earnings manipulation.

## 3. Valuation & Monte Carlo
- **DCF (Free Cash Flow to Firm)**:
  $$EV = \sum_{t=1}^{n} \frac{FCFF_t}{(1 + WACC)^t} + \frac{FCFF_n \times (1 + g)}{(WACC - g)(1 + WACC)^n}$$
- **Monte Carlo Simulation**:
  1,000 stochastic iterations drawing growth rates, operating margins, WACC, and terminal growth from normal distributions bounded by empirical standard deviations.
