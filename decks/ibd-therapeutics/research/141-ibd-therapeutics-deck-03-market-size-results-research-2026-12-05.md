### ed041
```yaml
status: ok
section: Market size
title: What counts as IBD Therapeutics, and what doesn’t?
t:
  7: We define IBD Therapeutics as companies developing disease-modifying medicines for Crohn’s disease, ulcerative colitis and their complications.
  8: We include targeted biologics, immune and gut-selective pills, tissue repair, microbiome medicines, cell therapies and local delivery.
  9: We exclude diagnostics, routine care, monitoring software, generic drug makers, supplements and services without a central IBD asset.
note: We apply an indication-led definition centered on disease-modifying therapeutic assets, rather than all healthcare spending on IBD.
comment: The company eligibility criteria are the report’s own scope, not a third-party market taxonomy.
sources:
- claim: Primary nonresponse and secondary loss of response in IBD
  url: https://pubmed.ncbi.nlm.nih.gov/40549632/
  date: '2025-09-01'
  quote: some patients are primary nonresponders and fail to show any response, while others relapse after an initial response
- claim: No approved antifibrotics and limited disease models
  url: https://pubmed.ncbi.nlm.nih.gov/42972072/
  date: 2026-11
  quote: there are currently no approved antifibrotic therapies, largely due to an incomplete understanding of the fibrogenic mechanisms and a lack of effective translational models
- claim: Defined bacterial treatment VE202 failed its Phase 2 primary endpoint
  url: https://www.vedantabio.com/press-release/vedanta-biosciences-announces-phase-2-study-of-ve202-in-ulcerative-colitis-did-not-meet-primary-endpoint/
  date: '2025-08-13'
  quote: Vedanta Biosciences Announces Phase 2 Study of VE202 in Ulcerative Colitis Did Not Meet Primary Endpoint
- claim: Oral icotrokinra peptide blocks IL-23 receptor
  url: https://pubmed.ncbi.nlm.nih.gov/42874103/
  date: '2026-10-15'
  quote: oral icotrokinra, a peptide that blocks the interleukin-23 receptor
- claim: NX-13 oral NLRX1 and repair thesis
  url: https://news.abbvie.com/2024-03-25-AbbVie-to-Acquire-Landos-Biopharma%2C-Further-Strengthening-its-Portfolio-in-Inflammatory-and-Autoimmune-Diseases
  date: '2024-03-25'
  quote: a bimodal mechanism of action (MOA), which is anti-inflammatory and facilitates epithelial repair
```

### ed042
```yaml
status: ok
section: Market size
title: What are the market size estimates from different sources online?
rows:
- firm: 'Grand View

    Research'
  value: $25B
  comment: Its broad IBD treatment definition includes conventional medicines and advanced drugs. We treat it as the lower end of the published range.
- firm: 'Mordor

    Intelligence'
  value: $29B
  comment: Its scope covers IBD drugs by molecule and drug class, including biosimilars. We use it as a cross-check, not a pure innovator total.
- firm: 'Global Market

    Insights'
  value: $30B
  comment: It separates treatment by line and route of administration. We use its class breakdown to estimate spending on advanced medicines.
- firm: 'Fortune Business

    Insights'
  value: $31B
  comment: Its drug categories include corticosteroids and other conventional medicines. We use this wider estimate as the high end.
note:
- We use published 2026 estimates of IBD drug spending and round the figures to the nearest whole billion dollars
- We treat these totals as broad proxies because they include established medicines outside our company scope
sources:
- claim: Grand View 2026 estimate and 2030 CAGR (rounded on slide)
  url: https://www.grandviewresearch.com/industry-analysis/inflammatory-bowel-disease-ibd-treatment-market
  date: 2026-06 (updated)
  quote: USD 24.5 billion in 2026
- claim: Mordor 2026 market estimate (rounded on slide)
  url: https://www.mordorintelligence.com/industry-reports/inflammatory-bowel-therapeutics-market
  date: '2026'
  quote: Market Size (2026) USD 28.95 Billion
- claim: Global Market Insights 2025 total and 2026 estimate
  url: https://www.gminsights.com/industry-analysis/inflammatory-bowel-disease-treatment-market
  date: 2026-08
  quote: USD 28.1 billion in 2025, rising to USD 29.9 billion in 2026
- claim: Fortune 2026 market forecast (rounded on slide)
  url: https://www.fortunebusinessinsights.com/inflammatory-bowel-disease-treatment-market-106704
  date: 2026-11-16 (updated)
  quote: USD 31.24 billion in 2026 to USD 41.64 billion by 2034
```

### ed043
```yaml
status: ok
section: Market size
title: Our own first-principles, bottom-up calculation of the market size
page: 1/2
t:
  21: We build a drug revenue proxy from treatment-line spending.
  16: We start with the global IBD treatment revenue, not company valuations.
  15: We use advanced and combination drug revenue as a practical proxy.
  14: We exclude routine care, devices, monitoring and other services.
  9: We do not count fundraising, licensing payments or buyout prices as drug sales.
  8: We use the 2025 treatment mix to estimate the current year.
  7: Global Market Insights reports $28B in total IBD drug sales in 2025.
  6: We remove $4.3B of first-line treatment spending.
  3: This leaves about $24B of later-line and combination drug sales.
  2: We use this subtotal as a proxy for the innovative drug market.
  0: We cannot fully isolate generic drugs from that remaining spend.
note: We use Global Market Insights treatment-line data. This is a class-level revenue proxy, not a sum of company-reported IBD sales.
comment: 'Underlying unrounded calculation: $28.1 billion minus $4.3 billion = $23.8 billion. Some first-line branded drugs are omitted and later-line generics or biosimilars may remain.'
sources:
- claim: Global Market Insights 2025 total and 2026 estimate
  url: https://www.gminsights.com/industry-analysis/inflammatory-bowel-disease-treatment-market
  date: 2026-08
  quote: USD 28.1 billion in 2025, rising to USD 29.9 billion in 2026
- claim: GMI 2025 first-line treatment spending
  url: https://www.gminsights.com/industry-analysis/inflammatory-bowel-disease-treatment-market
  date: 2026-08
  quote: First-line treatment generated USD 4.3 billion in 2025
```

### ed044
```yaml
status: ok
section: Market size
title: Our own first-principles, bottom-up calculation of the market size
page: 2/2
t:
  21: We carry the later-line share forward to the 2026 estimate.
  16: We estimate that later-line and combination drugs made up 85% of 2025 sales.
  15: We apply that share to the same source’s 2026 global drug total.
  14: We start from $30B of estimated IBD treatment sales for this year.
  9: We keep the treatment mix constant because the 2026 line split is not public.
  8: We compare Grand View’s broad estimate, which rounds to $25B.
  7: We check Mordor and Fortune, which place total sales at $29B and $31B.
  6: These broader totals include older drug classes.
  3: We derive about $25B of advanced and combination treatment sales.
  2: We round the result rather than imply unwarranted precision.
  0: We estimate the advanced IBD drug market at about $25B in 2026.
note: We hold the 2025 treatment mix constant and apply it to Global Market Insights’ 2026 total. The result is an estimate, not audited revenue.
comment: 'Calculation uses unrounded inputs: (28.1 minus 4.3) / 28.1 × 29.9 = 25.33 billion dollars. This is a treatment-line proxy rather than a literal first-principles company sales census.'
sources:
- claim: Global Market Insights 2025 total and 2026 estimate
  url: https://www.gminsights.com/industry-analysis/inflammatory-bowel-disease-treatment-market
  date: 2026-08
  quote: USD 28.1 billion in 2025, rising to USD 29.9 billion in 2026
- claim: GMI 2025 first-line treatment spending
  url: https://www.gminsights.com/industry-analysis/inflammatory-bowel-disease-treatment-market
  date: 2026-08
  quote: First-line treatment generated USD 4.3 billion in 2025
- claim: Grand View 2026 estimate and 2030 CAGR (rounded on slide)
  url: https://www.grandviewresearch.com/industry-analysis/inflammatory-bowel-disease-ibd-treatment-market
  date: 2026-06 (updated)
  quote: USD 24.5 billion in 2026
- claim: Mordor 2026 market estimate (rounded on slide)
  url: https://www.mordorintelligence.com/industry-reports/inflammatory-bowel-therapeutics-market
  date: '2026'
  quote: Market Size (2026) USD 28.95 Billion
- claim: Fortune 2026 market forecast (rounded on slide)
  url: https://www.fortunebusinessinsights.com/inflammatory-bowel-disease-treatment-market-106704
  date: 2026-11-16 (updated)
  quote: USD 31.24 billion in 2026 to USD 41.64 billion by 2034
```

### ed045
```yaml
status: ok
section: Market size
title: How much is IBD Therapeutics worth today?
t:
  6: $25B
  8: We estimate $25B in 2026 for advanced and combination IBD drugs. Broader drug spending estimates span roughly $25B to $31B. Our figure excludes first-line treatment using the reported 2025 mix.
  4: '2026'
note: We apply the 2025 treatment-line mix to Global Market Insights’ 2026 sales estimate and cross-check against other published totals.
comment: Rounded proxy, not the exact revenue of companies meeting the report’s eligibility test.
sources:
- claim: Global Market Insights 2025 total and 2026 estimate
  url: https://www.gminsights.com/industry-analysis/inflammatory-bowel-disease-treatment-market
  date: 2026-08
  quote: USD 28.1 billion in 2025, rising to USD 29.9 billion in 2026
- claim: GMI 2025 first-line treatment spending
  url: https://www.gminsights.com/industry-analysis/inflammatory-bowel-disease-treatment-market
  date: 2026-08
  quote: First-line treatment generated USD 4.3 billion in 2025
- claim: Grand View 2026 estimate and 2030 CAGR (rounded on slide)
  url: https://www.grandviewresearch.com/industry-analysis/inflammatory-bowel-disease-ibd-treatment-market
  date: 2026-06 (updated)
  quote: USD 24.5 billion in 2026
- claim: Fortune 2026 market forecast (rounded on slide)
  url: https://www.fortunebusinessinsights.com/inflammatory-bowel-disease-treatment-market-106704
  date: 2026-11-16 (updated)
  quote: USD 31.24 billion in 2026 to USD 41.64 billion by 2034
```

### ed047p
```yaml
status: no_data
title: How is the IBD Therapeutics market split between its categories?
comment: The eight defined categories cannot fit the three-slot layout, and no verified revenue or complete pipeline counts exist for a consistent three-way aggregation of those categories.
```

### ed048
```yaml
status: no_data
title: What is behind these categories?
comment: The preceding category split cannot be supported for the eight-category taxonomy in the three-slot layout. A matching category explanation would imply an unsupported aggregation.
```

### ed049
```yaml
status: ok
section: Market size
title: Where in the world is IBD Therapeutics money spent?
regions:
  na:
    pct: 47
    text: North America leads with 47% of drug spending in the PW Consulting estimate, reflecting the large established market.
  eu:
    pct: 29
    text: Europe accounts for 29% of worldwide drug sales in the same estimate and represents the second-largest regional market.
  apac:
    pct: 17
    text: Asia-Pacific accounts for 17% of spending, with a smaller sales base than North America.
  latam:
    pct: 4.5
    text: Latin America makes up about 4.5% of the global drug market in this estimate, based on around $1.1B of regional sales.
  mea:
    pct: 2.5
    text: The Middle East and Africa account for about 2.5% of the drug market, with regional sales below those in Latin America.
note:
- We use PW Consulting’s 2025 regional breakdown of worldwide IBD medicine spending and round the resulting shares
- We use the same source for all regions and treat its broader drug market as a proxy for the geographic distribution
comment: Shares are calculated from reported regional revenues and rounded to sum to 100%. They are not a geographic split of the $25B advanced-drug estimate.
sources:
- claim: PW Consulting regional revenue values in 2025, USD billions except MEA
  url: https://pmarketresearch.com/worldwide-inflammatory-bowel-disease-drugs-market-research/
  date: '2026-06-06'
  quote: 'North America: USD 11.48 billion Europe: USD 7.17 billion Asia Pacific: USD 4.21 billion Latin America: USD 1.11 billion'
- claim: PW Consulting reports MEA revenue of $626.3M in 2025
  url: https://pmarketresearch.com/worldwide-inflammatory-bowel-disease-drugs-market-research/
  date: '2026-06-06'
  quote: 'Middle East and Africa: USD 626.3 million'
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
  6: 'Grand View

    Research'
  5: '≈ 3.8%

    through 2030'
  7: Its forecast is for the wider treatment market. We use the lower growth rate as a cautious guide to mature drug sales.
  10: 'Fortune Business

    Insights'
  9: '≈ 3.7%

    through 2034'
  11: It includes established drug classes alongside newer treatments. We treat its rate as a conservative benchmark.
  14: 'Mordor

    Intelligence'
  13: '≈ 5.6%

    through 2031'
  15: Its estimate reflects a richer pipeline of targeted medicines and rising use of oral drugs. We use it near our base case.
  18: 'Global Market

    Insights'
  17: '≈ 6%

    through 2035'
  19: It expects a shift from conventional drugs toward advanced treatments that need ongoing use. We view this as a useful upside guide.
note: We compare the published forecasts for the wider IBD drug market. Their definitions and forecast horizons are not identical.
sources:
- claim: Grand View forecasts 3.8% through 2030
  url: https://www.grandviewresearch.com/industry-analysis/inflammatory-bowel-disease-ibd-treatment-market
  date: 2026-06 (updated)
  quote: at a CAGR of 3.8% from 2024 to 2030
- claim: Fortune 2026 and 2034 values imply a 3.7% CAGR (rounded)
  url: https://www.fortunebusinessinsights.com/inflammatory-bowel-disease-treatment-market-106704
  date: 2026-11-16 (updated)
  quote: USD 31.24 billion in 2026 to USD 41.64 billion by 2034
- claim: Mordor growth forecast (rounded to 5.6% on slide)
  url: https://www.mordorintelligence.com/industry-reports/inflammatory-bowel-therapeutics-market
  date: '2026'
  quote: Growth Rate (2026 - 2031) 5.55 %
- claim: GMI 6% CAGR through 2035
  url: https://www.gminsights.com/industry-analysis/inflammatory-bowel-disease-treatment-market
  date: 2026-08
  quote: growing at a CAGR of 6%
```

### ed051
```yaml
status: ok
section: Market size
title: What is a realistic CAGR for the IBD Therapeutics market?
t:
  15: BEST CASE ≈ 7%
  17: '≈ 5%

    through 2035'
  19: Published forecasts range from around 4% to 6%. We use 5% as a base case, with faster adoption of advanced drugs on the upside and price pressure on the downside.
  16: WORST CASE ≈ 3%
note: We use the published drug-market forecasts as anchors for our own scenarios. The 3%, 5% and 7% rates are directional assumptions, not third-party predictions.
comment: Scenario assumptions for the advanced-drug revenue proxy, not a forecast specifically measured for the eight company categories.
sources:
- claim: Grand View forecasts 3.8% through 2030
  url: https://www.grandviewresearch.com/industry-analysis/inflammatory-bowel-disease-ibd-treatment-market
  date: 2026-06 (updated)
  quote: at a CAGR of 3.8% from 2024 to 2030
- claim: Fortune 2026 and 2034 values imply a 3.7% CAGR (rounded)
  url: https://www.fortunebusinessinsights.com/inflammatory-bowel-disease-treatment-market-106704
  date: 2026-11-16 (updated)
  quote: USD 31.24 billion in 2026 to USD 41.64 billion by 2034
- claim: Mordor growth forecast (rounded to 5.6% on slide)
  url: https://www.mordorintelligence.com/industry-reports/inflammatory-bowel-therapeutics-market
  date: '2026'
  quote: Growth Rate (2026 - 2031) 5.55 %
- claim: GMI 6% CAGR through 2035
  url: https://www.gminsights.com/industry-analysis/inflammatory-bowel-disease-treatment-market
  date: 2026-08
  quote: growing at a CAGR of 6%
```

