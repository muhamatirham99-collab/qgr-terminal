#!/usr/bin/env python3
"""
QGR Terminal Quantitative Engine & CLI
Author: Muhammad Irham (muhamatirham99-collab)
Description: Institutional-grade equity research backend engine implementing
WACC, CAPM, Altman Z-Score, Beneish M-Score, DCF, and Monte Carlo simulation.
"""

import argparse
import json
import math
import random
import sys

# Ensure UTF-8 output on Windows
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass


def compute_metrics(p):
    """Computes all core financial metrics from input parameters."""
    rev = p["revenue"]
    cogs = p["cogs"]
    opex = p["opex"]
    da = p["da"]
    interest = p["interest"]
    tax_rate = p["tax_rate"]
    ta = p["total_assets"]
    debt = p["total_debt"]
    equity = p["total_equity"]
    price = p["share_price"]
    shares = p["shares_outstanding"]
    rf = p["risk_free_rate"]
    mrp = p["market_risk_premium"]
    beta = p["beta"]
    crp = p["country_risk_premium"]

    gross_profit = rev - cogs
    ebitda = gross_profit - opex
    ebit = ebitda - da
    ebt = ebit - interest
    tax = max(0.0, ebt * tax_rate)
    net_income = ebt - tax
    nopat = ebit * (1.0 - tax_rate)

    mkt_cap = price * shares
    total_liab = ta - equity
    wc = p.get("current_assets", ta * 0.4) - p.get("current_liabilities", total_liab * 0.5)

    # Cost of Capital
    ke = rf + beta * mrp + crp
    total_cap = mkt_cap + debt
    we = mkt_cap / total_cap if total_cap > 0 else 1.0
    wd = debt / total_cap if total_cap > 0 else 0.0
    kd_after_tax = p.get("cost_of_debt", 0.08) * (1.0 - tax_rate)
    wacc = we * ke + wd * kd_after_tax

    # Distress models
    re = p.get("retained_earnings", equity * 0.5)
    # Altman Z (Public)
    z_score = (
        1.2 * (wc / ta)
        + 1.4 * (re / ta)
        + 3.3 * (ebit / ta)
        + 0.6 * (mkt_cap / total_liab if total_liab > 0 else 0)
        + 1.0 * (rev / ta)
    )

    # Beneish M-Score components (mock or supplied)
    dsri = p.get("dsri", 1.02)
    gmi = p.get("gmi", 0.98)
    aqi = p.get("aqi", 1.01)
    sgi = p.get("sgi", 1.05)
    depi = p.get("depi", 1.00)
    sgai = p.get("sgai", 0.99)
    tata = p.get("tata", 0.02)
    lvgi = p.get("lvgi", 1.03)

    m_score = (
        -4.84
        + 0.920 * dsri
        + 0.528 * gmi
        + 0.404 * aqi
        + 0.892 * sgi
        + 0.115 * depi
        - 0.172 * sgai
        + 4.679 * tata
        - 0.327 * lvgi
    )

    return {
        "gross_profit": gross_profit,
        "ebitda": ebitda,
        "ebit": ebit,
        "net_income": net_income,
        "nopat": nopat,
        "market_cap": mkt_cap,
        "working_capital": wc,
        "ke": ke,
        "wacc": wacc,
        "altman_z": z_score,
        "beneish_m": m_score,
        "manipulator": m_score > -1.78,
    }


def run_dcf(p, wacc, nopat_base):
    """Runs a 5-year explicit FCFF DCF valuation."""
    g = p.get("terminal_growth", 0.025)
    rev_growth = p.get("rev_growth", 0.08)
    capex_pct = p.get("capex_pct", 0.06)
    nwc_pct = p.get("nwc_pct", 0.02)

    rev = p["revenue"]
    fcffs = []
    pv_fcff = 0.0

    current_nopat = nopat_base
    for yr in range(1, 6):
        rev *= 1.0 + rev_growth
        current_nopat *= 1.0 + rev_growth
        capex = rev * capex_pct
        da = capex * 0.8  # proxy D&A
        dnwc = rev * nwc_pct * rev_growth
        fcff = current_nopat + da - capex - dnwc
        disc = (1.0 + wacc) ** yr
        pv = fcff / disc
        fcffs.append({"year": yr, "fcff": fcff, "pv": pv})
        pv_fcff += pv

    # Terminal Value
    terminal_fcff = fcffs[-1]["fcff"] * (1.0 + g)
    terminal_value = terminal_fcff / (wacc - g) if wacc > g else 0.0
    pv_tv = terminal_value / ((1.0 + wacc) ** 5)

    ev = pv_fcff + pv_tv
    net_debt = p["total_debt"] - p.get("cash", p["total_assets"] * 0.1)
    equity_val = ev - net_debt
    shares = p["shares_outstanding"]
    val_per_share = equity_val / shares if shares > 0 else 0.0

    return {
        "enterprise_value": ev,
        "equity_value": equity_val,
        "value_per_share": val_per_share,
        "pv_fcff": pv_fcff,
        "pv_terminal_value": pv_tv,
        "fcff_schedule": fcffs,
    }


def run_monte_carlo(p, wacc, nopat_base, simulations=1000):
    """Runs stochastic Monte Carlo valuation simulation."""
    random.seed(42)
    results = []
    for _ in range(simulations):
        g_sim = random.gauss(0.08, 0.02)
        margin_sim = random.gauss(0.18, 0.03)
        wacc_sim = max(0.06, random.gauss(wacc, 0.015))
        t_sim = max(0.01, min(0.04, random.gauss(0.025, 0.005)))

        sim_p = dict(p)
        sim_p["rev_growth"] = g_sim
        sim_p["terminal_growth"] = t_sim
        res = run_dcf(sim_p, wacc_sim, nopat_base * (1 + random.gauss(0, 0.05)))
        results.append(res["value_per_share"])

    results.sort()
    n = len(results)
    return {
        "simulations": n,
        "p10": results[int(0.1 * n)],
        "p25": results[int(0.25 * n)],
        "median": results[int(0.5 * n)],
        "p75": results[int(0.75 * n)],
        "p90": results[int(0.9 * n)],
        "mean": sum(results) / n,
    }


def main():
    parser = argparse.ArgumentParser(description="QGR Terminal Institutional Equity Research CLI")
    parser.add_argument("--revenue", type=float, default=1000000.0, help="Revenue")
    parser.add_argument("--cogs", type=float, default=600000.0, help="COGS")
    parser.add_argument("--opex", type=float, default=200000.0, help="Opex")
    parser.add_argument("--da", type=float, default=50000.0, help="D&A")
    parser.add_argument("--interest", type=float, default=20000.0, help="Interest expense")
    parser.add_argument("--tax-rate", type=float, default=0.25, help="Tax rate")
    parser.add_argument("--total-assets", type=float, default=1500000.0, help="Total Assets")
    parser.add_argument("--total-debt", type=float, default=400000.0, help="Total Debt")
    parser.add_argument("--total-equity", type=float, default=800000.0, help="Total Equity")
    parser.add_argument("--share-price", type=float, default=12.0, help="Share price")
    parser.add_argument("--shares", type=float, default=100000.0, help="Shares outstanding")
    parser.add_argument("--risk-free", type=float, default=0.065, help="Risk-free rate")
    parser.add_argument("--mrp", type=float, default=0.055, help="Market risk premium")
    parser.add_argument("--beta", type=float, default=1.2, help="Beta")
    parser.add_argument("--crp", type=float, default=0.01, help="Country risk premium")
    parser.add_argument("--simulations", type=int, default=1000, help="Monte Carlo simulations")

    args = parser.parse_args()

    p = {
        "revenue": args.revenue,
        "cogs": args.cogs,
        "opex": args.opex,
        "da": args.da,
        "interest": args.interest,
        "tax_rate": args.tax_rate,
        "total_assets": args.total_assets,
        "total_debt": args.total_debt,
        "total_equity": args.total_equity,
        "share_price": args.share_price,
        "shares_outstanding": args.shares,
        "risk_free_rate": args.risk_free,
        "market_risk_premium": args.mrp,
        "beta": args.beta,
        "country_risk_premium": args.crp,
    }

    metrics = compute_metrics(p)
    dcf = run_dcf(p, metrics["wacc"], metrics["nopat"])
    mc = run_monte_carlo(p, metrics["wacc"], metrics["nopat"], args.simulations)

    output = {
        "status": "success",
        "model": "QGR Terminal Quantitative Engine v1.0",
        "metrics": metrics,
        "dcf": dcf,
        "monte_carlo": mc,
    }

    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
