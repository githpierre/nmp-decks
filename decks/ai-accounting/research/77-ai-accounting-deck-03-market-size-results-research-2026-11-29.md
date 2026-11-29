### ed041
```yaml
status: ok
section: Market size
title: What counts as AI accounting, and what doesn’t?
t:
  7: We define AI accounting as products and technology-enabled services using AI to prepare, verify, reconcile, close, audit or report accounting records.
  8: We include AI bookkeeping, invoice-to-ledger tools, accounts receivable, close, tax, audit and accounting practice workflows.
  9: We exclude conventional software without substantive AI, general payments, spending tools, treasury and generic AI services.
note: We define the market by the accounting work performed, not by whether the vendor also sells financial products. The scope is our own research definition.
sources:
- claim: Published comparison of accounting applications
  url: https://www.thebusinessresearchcompany.com/report/artificial-intelligence-in-accounting-global-market-report
  date: 2026-09 (day not stated)
  quote: The applications include automated bookkeeping, invoice classification, and approvals, fraud and risk management, reporting, and others.
```

### ed042
```yaml
status: ok
section: Market size
title: What are the market size estimates from different sources online?
rows:
- firm: 'Compare Market

    Research'
  value: $ 7.2 B
  comment: Their scope covers accounting software and services, but also expense management and fraud detection.
- firm: 'Grand View

    Research'
  value: $ 6.7 B
  comment: Their summary labels this as 2026, but the FAQ labels the same figure as 2025. We show it with this warning and do not use it in our calculation.
- firm: 'Mordor

    Intelligence'
  value: $ 11 B
  comment: Their 2026 model includes fraud and risk management. We treat it as a broad comparison, not accounting-only sales.
- firm: 'The Business

    Research Company'
  value: $ 10 B
  comment: Their 2026 revenue estimate includes fraud and risk management and other financial work. It is a broad comparison rather than our base case.
note:
- We compare published revenue estimates for the same year and flag differences in market coverage and source labeling.
- We exclude funding and acquisition prices from revenue and do not average estimates with inconsistent definitions.
sources:
- claim: 2026 estimate
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Value 2026 | USD 7.2 bn
- claim: Summary estimate
  url: https://www.grandviewresearch.com/industry-analysis/ai-accounting-market-report
  date: not stated (accessed 2026-11-29)
  quote: 'Market Estimate, 2026


    $6,708.6M'
- claim: Conflicting FAQ year
  url: https://www.grandviewresearch.com/industry-analysis/ai-accounting-market-report
  date: not stated (accessed 2026-11-29)
  quote: is expected to reach USD 6,708.6 million in 2025.
- claim: 2026 estimate
  url: https://www.mordorintelligence.com/industry-reports/artificial-intelligence-in-accounting-market
  date: '2026-09-11'
  quote: AI in Accounting market size in 2026 is estimated at USD 10.87 billion
- claim: 2026 estimate
  url: https://www.thebusinessresearchcompany.com/report/artificial-intelligence-in-accounting-global-market-report
  date: 2026-09 (day not stated)
  quote: It will grow from $6.93 billion in 2025 to $10.4 billion in 2026
- claim: Mordor scope
  url: https://www.mordorintelligence.com/industry-reports/artificial-intelligence-in-accounting-market
  date: '2026-09-11'
  quote: fraud and risk management led with 33.58
- claim: TBRC scope
  url: https://www.thebusinessresearchcompany.com/report/artificial-intelligence-in-accounting-global-market-report
  date: 2026-09 (day not stated)
  quote: The applications include automated bookkeeping, invoice classification, and approvals, fraud and risk management, reporting, and others.
- claim: Expense segment
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Expense management | 8.0%
- claim: Fraud segment
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Fraud and risk detection | 6.0%
```

### ed043
```yaml
status: ok
section: Market size
title: Our own first-principles, bottom-up calculation of the market size
page: 1/2
comment: The exact volume input is 11,816,000 licenses. Average price is treated as annual because the source models annual revenue. Services are already included in the reported market total.
t:
  21: We build a revenue model using annual license volume and price
  16: We use Compare Market Research’s estimate of licenses sold across the world
  15: We take the report’s estimate of 11.8 million licenses in 2026
  14: We use the reported average annual revenue of $614 per license
  9: We count software and related services within the published revenue model
  8: We multiply estimated license volume by estimated annual price
  7: We obtain a broad starting value of about $7.3B before any cuts
  6: We remove adjacent work outside our core scope
  3: We exclude the 8% of revenue assigned to expense management tools
  2: We also exclude the 6% assigned to fraud and risk detection
  0: We retain the remaining 86% for core accounting work and tax
note: We reconstruct a published volume and price model, then conservatively exclude adjacent functions. The inputs are modeled, not observed vendor sales.
sources:
- claim: Estimated global licenses
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Volume 2026 | 11,816 thousand licences
- claim: Estimated price per license
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Average price 2026 | USD 614 per licence
- claim: Excluded expense share
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Expense management | 8.0%
- claim: Excluded fraud share
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Fraud and risk detection | 6.0%
- claim: Published benchmark
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Value 2026 | USD 7.2 bn
```

### ed044
```yaml
status: ok
section: Market size
title: Our own first-principles, bottom-up calculation of the market size
page: 2/2
comment: 11,816,000 × 614 × 0.86 = 6,239,320,640 USD. The underlying total is 7,255,024,000 USD before rounding. Excluding all expense and fraud work is conservative and may remove some legitimate accounting use cases.
t:
  21: We multiply 11.816 million licenses by $614 to get about $7.3B
  16: We apply the 86% retained share to the full unrounded revenue calculation
  15: We get about $6.2B after removing the two adjacent revenue groups
  14: We compare that with the published broader $7.2B market figure
  9: We do not treat the $11B Mordor estimate as revenue from core accounting
  8: We note that wider forecasts also include fraud and risk tools
  7: We allow for uncertainty in how embedded AI revenue is counted
  6: We avoid adding investment and acquisition prices
  3: We round the result because the inputs are estimates, not sales
  2: We treat the calculated value as a modeled estimate, not a census
  0: We conclude that AI accounting is worth about $6.2B in 2026
note: We multiply the published license and price inputs by the retained share. This is our scope-adjusted estimate, not independently audited industry revenue.
sources:
- claim: Estimated global licenses
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Volume 2026 | 11,816 thousand licences
- claim: Estimated price per license
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Average price 2026 | USD 614 per licence
- claim: Excluded expense share
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Expense management | 8.0%
- claim: Excluded fraud share
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Fraud and risk detection | 6.0%
- claim: Published benchmark
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Value 2026 | USD 7.2 bn
- claim: Broad benchmark
  url: https://www.mordorintelligence.com/industry-reports/artificial-intelligence-in-accounting-market
  date: '2026-09-11'
  quote: AI in Accounting market size in 2026 is estimated at USD 10.87 billion
- claim: Wider scope
  url: https://www.mordorintelligence.com/industry-reports/artificial-intelligence-in-accounting-market
  date: '2026-09-11'
  quote: fraud and risk management led with 33.58
```

### ed045
```yaml
status: ok
section: Market size
title: How much is AI accounting worth today?
t:
  6: $6.2B
  8: We estimate $6.2B in 2026 using 11.8 million modeled licenses at $614 each, then removing 14% of revenue for expense and risk tools. This is a scope-adjusted estimate, not reported sales.
  4: '2026'
note: We use the published license and pricing model from Compare Market Research, adjusted for our narrower definition.
sources:
- claim: Estimated global licenses
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Volume 2026 | 11,816 thousand licences
- claim: Estimated price per license
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Average price 2026 | USD 614 per licence
- claim: Excluded expense share
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Expense management | 8.0%
- claim: Excluded fraud share
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Fraud and risk detection | 6.0%
- claim: Published benchmark
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Value 2026 | USD 7.2 bn
```

### ed047p
```yaml
status: ok
section: Market size
title: How is the AI accounting market split between its categories?
cats:
- name: Bills and cash
  p: 31.4
- name: Books and close
  p: 37.2
- name: Audit and tax
  p: 31.4
comment: Three display groups are required. Bills and cash combines Accounts Payable Automation and Accounts Receivable Automation. Books and close combines AI Bookkeeping, Reconciliation Automation and Financial Close Automation. Audit and tax combines Audit & Compliance AI and Tax Accounting AI. Accounting Copilots & Workflow is embedded across functions and cannot be isolated in this source.
note:
- We group functional revenue shares into three accounting jobs and exclude adjacent expense and risk tools.
- We divide each group by the retained 86% of revenue. The resulting shares are estimates, not vendor-level sales.
sources:
- claim: Payables and receivables 27%
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Accounts payable and receivable automation | 27.0%
- claim: Bookkeeping and reconciliation 20%
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Bookkeeping and reconciliation | 20.0%
- claim: Close and reporting 12%
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Financial close and reporting | 12.0%
- claim: Audit and assurance 14%
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Audit and assurance | 14.0%
- claim: Tax 13%
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Tax compliance and planning | 13.0%
- claim: Expense 8%
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Expense management | 8.0%
- claim: Risk 6%
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Fraud and risk detection | 6.0%
```

### ed048
```yaml
status: ok
section: Market size
title: What is behind these categories?
holes_ok: true
comment: The labels are functional rollups, not replacements for the eight database categories.
t:
  5: BILLS AND CASH
  8: BOOKS AND CLOSE
  10: AUDIT AND TAX
  11: 🧾
  4: Tools that read supplier and customer invoices, record amounts owed, and match bills or incoming cash to accounting records.
  12: 📚
  7: Tools that classify transactions, match bank records to ledger entries and prepare the accounts for monthly reporting.
  9: Tools that check financial evidence, flag errors, prepare tax filings and help accountants apply tax rules.
  15: ''
  17: ''
  18: ''
  19: ''
  14: ''
  16: ''
note: We use three functional groups for the revenue split. Accounting assistants can serve more than one group.
sources:
- claim: Payables and receivables 27%
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Accounts payable and receivable automation | 27.0%
- claim: Bookkeeping and reconciliation 20%
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Bookkeeping and reconciliation | 20.0%
- claim: Close and reporting 12%
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Financial close and reporting | 12.0%
- claim: Audit and assurance 14%
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Audit and assurance | 14.0%
- claim: Tax 13%
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Tax compliance and planning | 13.0%
- claim: Expense 8%
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Expense management | 8.0%
- claim: Risk 6%
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Fraud and risk detection | 6.0%
```

### ed049
```yaml
status: ok
section: Market size
title: Where in the world is AI accounting money spent?
regions:
  na:
    pct: 41
    text: North America leads the enterprise AI accounting proxy, with 41% of 2025 spending. It is the largest region in the dataset.
  eu:
    pct: 28
    text: Europe accounts for about 28% of the enterprise AI accounting proxy, making it the second-largest region in the dataset.
  apac:
    pct: 22
    text: Asia-Pacific accounts for about 22% of the proxy, putting it third in the 2025 regional mix.
  latam:
    pct: 6
    text: Latin America represents about 6% of the 2025 enterprise proxy. This is a regional estimate, not a count of local vendors.
  mea:
    pct: 3
    text: The Middle East and Africa account for about 3% of the enterprise proxy, the smallest of the five reported regions.
note:
- We use PW Consulting’s 2025 enterprise accounting AI revenue mix as a proxy for regional spending in our market.
- We round the five regional shares to whole percentages. These are not independently measured 2026 accounting-only shares.
sources:
- claim: North America
  url: https://pmarketresearch.com/worldwide-ai-in-enterprise-accounting-market-research/
  date: 2026-06 (day not stated)
  quote: North America | 2373.06 | 40.77
- claim: Europe
  url: https://pmarketresearch.com/worldwide-ai-in-enterprise-accounting-market-research/
  date: 2026-06 (day not stated)
  quote: Europe | 1636.79 | 28.12
- claim: Asia Pacific
  url: https://pmarketresearch.com/worldwide-ai-in-enterprise-accounting-market-research/
  date: 2026-06 (day not stated)
  quote: Asia Pacific | 1293.19 | 22.22
- claim: Latin America
  url: https://pmarketresearch.com/worldwide-ai-in-enterprise-accounting-market-research/
  date: 2026-06 (day not stated)
  quote: Latin America | 343.6 | 5.90
- claim: Middle East and Africa
  url: https://pmarketresearch.com/worldwide-ai-in-enterprise-accounting-market-research/
  date: 2026-06 (day not stated)
  quote: Middle East and Africa | 173.86 | 2.99
```

### ed050
```yaml
status: ok
section: Market size
title: What are the growth rate estimates from different sources online?
t:
  24: FIRM
  25: CAGR
  26: COMMENTS
  6: 'Compare Market

    Research'
  5: '≈ 22%

    through 2036'
  7: Their forecast is the lowest of the four and covers several adjacent functions. We use it as a cautious growth reference.
  10: 'Grand View

    Research'
  9: '≈ 39.6%

    through 2033'
  11: Their forecast spans AI accounting software and services. We use it as a comparison, not a precise forecast for our scope.
  14: 'Mordor

    Intelligence'
  13: '≈ 44.6%

    through 2031'
  15: Their forecast includes fraud and risk management, which extends beyond accounting. We treat it as a higher growth reference.
  18: 'The Business

    Research Company'
  17: '≈ 50.6%

    through 2030'
  19: Their short forecast covers a broader set of financial applications, including risk management. We treat it as an upside comparison.
note: We compare four published compound annual growth rates over different periods. Their broader definitions prevent direct comparison with our narrower revenue estimate.
sources:
- claim: 22% forecast
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: CAGR 2026-2036 | 22.0%
- claim: 39.6% forecast
  url: https://www.grandviewresearch.com/industry-analysis/ai-accounting-market-report
  date: not stated (accessed 2026-11-29)
  quote: growing at a CAGR of 39.6% from 2025 to 2033.
- claim: 44.6% forecast
  url: https://www.mordorintelligence.com/industry-reports/artificial-intelligence-in-accounting-market
  date: '2026-09-11'
  quote: growing at 44.6% CAGR over 2026-2031.
- claim: 50.6% forecast
  url: https://www.thebusinessresearchcompany.com/report/artificial-intelligence-in-accounting-global-market-report
  date: 2026-09 (day not stated)
  quote: CAGR of 50.6% from 2026 to 2030
- claim: Mordor scope
  url: https://www.mordorintelligence.com/industry-reports/artificial-intelligence-in-accounting-market
  date: '2026-09-11'
  quote: fraud and risk management led with 33.58
- claim: TBRC scope
  url: https://www.thebusinessresearchcompany.com/report/artificial-intelligence-in-accounting-global-market-report
  date: 2026-09 (day not stated)
  quote: The applications include automated bookkeeping, invoice classification, and approvals, fraud and risk management, reporting, and others.
- claim: Expense share
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Expense management | 8.0%
- claim: Fraud share
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Fraud and risk detection | 6.0%
```

### ed051
```yaml
status: ok
section: Market size
title: What is a realistic CAGR for the AI accounting market?
t:
  15: BEST CASE ≈ 35%
  17: '≈ 25%

    through 2036'
  19: Published forecasts range from 22% to 50.6%, but only the 22% one runs to 2036 and most cover wider scopes. We use 25% as a base case over ten years.
  16: WORST CASE ≈ 20%
note: We choose a 25% annual growth scenario, above the only ten-year forecast and below the short ones. The 20% and 35% cases are assumptions, not third-party predictions.
sources:
- claim: 22% forecast
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: CAGR 2026-2036 | 22.0%
- claim: 39.6% forecast
  url: https://www.grandviewresearch.com/industry-analysis/ai-accounting-market-report
  date: not stated (accessed 2026-11-29)
  quote: growing at a CAGR of 39.6% from 2025 to 2033.
- claim: 44.6% forecast
  url: https://www.mordorintelligence.com/industry-reports/artificial-intelligence-in-accounting-market
  date: '2026-09-11'
  quote: growing at 44.6% CAGR over 2026-2031.
- claim: 50.6% forecast
  url: https://www.thebusinessresearchcompany.com/report/artificial-intelligence-in-accounting-global-market-report
  date: 2026-09 (day not stated)
  quote: CAGR of 50.6% from 2026 to 2030
- claim: Mordor scope
  url: https://www.mordorintelligence.com/industry-reports/artificial-intelligence-in-accounting-market
  date: '2026-09-11'
  quote: fraud and risk management led with 33.58
- claim: TBRC scope
  url: https://www.thebusinessresearchcompany.com/report/artificial-intelligence-in-accounting-global-market-report
  date: 2026-09 (day not stated)
  quote: The applications include automated bookkeeping, invoice classification, and approvals, fraud and risk management, reporting, and others.
- claim: Expense share
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Expense management | 8.0%
- claim: Fraud share
  url: https://www.comparemarketresearch.com/markets/ai-in-accounting-market/
  date: 2026-11
  quote: Fraud and risk detection | 6.0%
```
