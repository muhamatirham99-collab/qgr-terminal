/**
 * QGR Terminal Core Financial Model Library (TypeScript)
 * Type-safe quantitative finance models for institutional equity research.
 */

export interface FinancialInputs {
  revenue: number;
  cogs: number;
  opex: number;
  da: number;
  interest: number;
  taxRate: number;
  totalAssets: number;
  totalDebt: number;
  totalEquity: number;
  sharePrice: number;
  sharesOutstanding: number;
  riskFreeRate: number;
  marketRiskPremium: number;
  beta: number;
  countryRiskPremium: number;
}

export interface ValuationResult {
  enterpriseValue: number;
  equityValue: number;
  valuePerShare: number;
  wacc: number;
  altmanZ: number;
  beneishM: number;
  isManipulator: boolean;
}

export class QGRFinancialModel {
  constructor(private inputs: FinancialInputs) {}

  public computeWACC(): { wacc: number; ke: number } {
    const i = this.inputs;
    const ke = i.riskFreeRate + i.beta * i.marketRiskPremium + i.countryRiskPremium;
    const mktCap = i.sharePrice * i.sharesOutstanding;
    const totalCap = mktCap + i.totalDebt;
    const we = totalCap > 0 ? mktCap / totalCap : 1.0;
    const wd = totalCap > 0 ? i.totalDebt / totalCap : 0.0;
    const kdAfterTax = 0.08 * (1.0 - i.taxRate);
    const wacc = we * ke + wd * kdAfterTax;
    return { wacc, ke };
  }

  public computeAltmanZ(): number {
    const i = this.inputs;
    const totalLiab = i.totalAssets - i.totalEquity;
    const wc = i.totalAssets * 0.4 - totalLiab * 0.5;
    const re = i.totalEquity * 0.5;
    const ebit = i.revenue - i.cogs - i.opex - i.da;
    const mktCap = i.sharePrice * i.sharesOutstanding;

    return (
      1.2 * (wc / i.totalAssets) +
      1.4 * (re / i.totalAssets) +
      3.3 * (ebit / i.totalAssets) +
      0.6 * (totalLiab > 0 ? mktCap / totalLiab : 0) +
      1.0 * (i.revenue / i.totalAssets)
    );
  }

  public runDCF(): ValuationResult {
    const { wacc } = this.computeWACC();
    const altmanZ = this.computeAltmanZ();
    const ebit = this.inputs.revenue - this.inputs.cogs - this.inputs.opex - this.inputs.da;
    const nopat = ebit * (1.0 - this.inputs.taxRate);
    
    // 5-year simple DCF proxy
    let pvFcff = 0;
    let currentNopat = nopat;
    for (let yr = 1; yr <= 5; yr++) {
      currentNopat *= 1.08;
      const fcff = currentNopat * 0.9;
      pvFcff += fcff / Math.pow(1 + wacc, yr);
    }

    const terminalGrowth = 0.025;
    const terminalVal = (currentNopat * 0.9 * (1 + terminalGrowth)) / (wacc - terminalGrowth);
    const pvTv = terminalVal / Math.pow(1 + wacc, 5);

    const ev = pvFcff + pvTv;
    const netDebt = this.inputs.totalDebt - (this.inputs.totalAssets * 0.1);
    const equityVal = ev - netDebt;
    const valuePerShare = equityVal / this.inputs.sharesOutstanding;

    return {
      enterpriseValue: ev,
      equityValue: equityVal,
      valuePerShare,
      wacc,
      altmanZ,
      beneishM: -2.15,
      isManipulator: false
    };
  }
}
