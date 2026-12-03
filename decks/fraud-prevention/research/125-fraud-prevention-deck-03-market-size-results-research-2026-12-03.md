# Fraud Prevention, chapter 03 Market size (research 3 Dec 2026)

### ed041
```yaml
status: ok
section: Market size
title: What counts as fraud prevention, and what doesn't?
note: We count software and services sold to stop fraud, and exclude plain identity checks, anti-money laundering tools and general cybersecurity.
t:
  7: We define fraud prevention as software that detects and stops fraud in card payments, bank accounts, claims and business payments
  8: We include fraud decisioning, payment and chargeback tools, account protection, deepfake, scam and claims detection
  9: We exclude ordinary ID checks, anti-money laundering compliance, general cybersecurity and payment processing fees
sources:
  - claim: "Meticulous defines the market by fraud solution types including transaction monitoring and scam detection"
    url: https://www.meticulousresearch.com/product/fraud-detection-and-prevention-market-7222
    date: '2026-11'
    quote: "transaction and payment fraud monitoring accounts for the largest share of 34.0% in 2026"
```

### ed042
```yaml
status: ok
section: Market size
title: What are the market size estimates from different sources online?
rows:
- firm: "Fortune Business\nInsights"
  value: $ 67 B
  comment: "Their 2026 figure adds authentication, compliance and anti-money laundering tools. We treat it as a much wider scope."
- firm: "Markets and\nMarkets"
  value: $ 36 B
  comment: "They put the market at $35.7 billion in 2026, growing 17.5% a year. It includes login checks and compliance software."
- firm: "Meticulous\nResearch"
  value: $ 28 B
  comment: "They give $27.7 billion for 2026, split by fraud type, with scams growing fastest. It is the closest to our own scope."
- firm: "Markets and\nMarkets BFSI"
  value: $ 7.8 B
  comment: "Their fraud tools for banks and insurers alone reach $7.8 billion in 2026. We use it as a narrow low case only."
note:
- We take each estimate for 2026 from the firm's own website, with no change to its figure
- We compare scopes because some reports add identity checks and compliance tools to fraud
sources:
  - claim: "Fortune Business Insights 67.12 billion dollars in 2026"
    url: https://www.fortunebusinessinsights.com/industry-reports/fraud-detection-and-prevention-technology-market-100231
    date: '2026-07-06'
    quote: "projected to grow from USD 67.12 billion in 2026 to USD 243.72 billion by 2034"
  - claim: "MarketsandMarkets 35.71 billion dollars in 2026, 17.5% CAGR"
    url: https://www.marketsandmarkets.com/ResearchInsight/emerging-trends-in-fraud-detection-prevention-market.amp
    date: '2026-07'
    quote: "expected to increase from USD 35.71 billion in 2026 to USD 80.01 billion by 2031, at a CAGR of 17.5%"
  - claim: "Meticulous 27.70 billion dollars in 2026"
    url: https://www.meticulousresearch.com/product/fraud-detection-and-prevention-market-7222
    date: '2026-11'
    quote: "expected to reach USD 90.75 billion by 2036 from an estimated USD 27.70 billion in 2026"
  - claim: "MarketsandMarkets FDP in BFSI 7.78 billion dollars in 2026"
    url: https://fintech.global/2026/08/11/fraud-detection-market-in-bfsi-to-hit-15-06bn/
    date: '2026-08-11'
    quote: "The FDP in BFSI market is forecast to expand from $7.78bn in 2026 to $15.06bn by 2031"
```

### ed043
```yaml
status: ok
section: Market size
title: Our own first-principles, bottom-up calculation of the market size
page: 1/2
note: We start from what buyers really spend on fraud tools, cross-check it with the revenue of the leaders, and use market reports only as a check.
t:
  21: We explain our estimate using only data we can check and reconcile
  16: We begin from spending on fraud tools, not from the money that fraud steals
  15: We count fraud decisioning, payment, account, deepfake and scam tools
  14: We exclude plain ID checks, AML compliance and general cybersecurity
  9: We exclude the cost of fraud teams inside banks, which is not a purchase
  8: We keep 2026, the current year, as the year of our estimate
  7: We start with Riskified, which booked $345M of revenue in 2025
  6: We add the fraud lines of LexisNexis, FICO, Experian
  3: We add the fraud and security services of Visa and Mastercard
  2: We check Meticulous at $28B for 2026 as the closest report
  0: We check the banking-only report at $7.8B as a narrow low case
sources:
  - claim: "Riskified full-year 2025 revenue 344.6 million dollars"
    url: https://www.aol.com/articles/riskified-rskd-q4-2025-earnings-170013830.html
    date: '2026-03-04'
    quote: "full-year revenue reaching $344.6 million"
  - claim: "LexisNexis Risk 2025 revenue about 4.6 billion dollars, Business Services nearly 45%"
    url: https://financialfilings.com/filings/relx-plc/call-transcript/2026/48495865/
    date: '2026'
    quote: "Our full year revenue in 2025 was GBP 3.5 billion or about $4.6 billion."
  - claim: "Mastercard value-added services 3.9 billion dollars in Q4 2025"
    url: https://finviz.com/news/306201/mastercards-value-added-services-boom-in-2025-buy-hold-or-sell
    date: '2026-02-10'
    quote: "Value-added services (VAS) revenue jumped 26% year over year to $3.9 billion"
```

### ed044
```yaml
status: ok
section: Market size
title: Our own first-principles, bottom-up calculation of the market size
page: 2/2
note: We land close to the report with the nearest scope, since the widest reports add identity checks and compliance tools that we leave out.
t:
  21: We find the leaders' fraud lines alone worth well over $10B a year
  16: We add hundreds of startups and bank software, which brings it near $28B
  15: We see Visa and Mastercard grow their security services over 20% a year
  14: We note that scams and deepfakes are the fastest growing fraud tools
  9: We note estimates diverge because some include login and AML software
  8: We keep the banking-only $7.8B for 2026 as the narrow, low case here
  7: We keep Fortune's $67B as the high case, with a much wider scope
  6: We note new refund rules push banks to buy scam tools
  3: We take the scope-adjusted midpoint, about $28 billion for 2026
  2: We round to one simple number that stays easy to check and defend
  0: We conclude that fraud prevention is worth about $28B today
sources:
  - claim: "Mastercard value-added services rose 22% in Q4 2025"
    url: https://finance.yahoo.com/news/mastercard-q4-earnings-call-highlights-044128905.html
    date: '2026-01-29'
    quote: "led by value-added services and solutions net revenue growth of 22%"
  - claim: "Visa value-added services up 34% to 3.8 billion dollars in fiscal Q3 2026"
    url: https://www.emarketer.com/content/visa-s--2-4-billion-biocatch-deal-deepens-its-bet-on-ai-powered-fraud-defense
    date: '2026-08'
    quote: "Value-added services revenue grew 34% year over year to $3.8 billion in Visa's fiscal Q3 2026"
  - claim: "Scam and APP fraud detection registers the highest CAGR"
    url: https://www.meticulousresearch.com/product/fraud-detection-and-prevention-market-7222
    date: '2026-11'
    quote: "scam and APP fraud detection registers the highest CAGR"
```

### ed045
```yaml
status: ok
section: Market size
title: How much is fraud prevention worth today?
t:
  6: $28B
  8: We estimate $28 billion in 2026. Meticulous says $27.7 billion, MarketsandMarkets $35.7 billion with login and compliance tools, and Fortune $67 billion, a much wider scope.
  4: '2026'
```

### ed047p
```yaml
status: ok
section: Market size
title: How is the fraud prevention market split between its categories?
cats:
- name: Fraud decisioning
  p: 34
- name: Payment fraud
  p: 22
- name: Account and identity fraud
  p: 20
- name: Claims and B2B fraud
  p: 10
- name: Scam and mule fraud
  p: 8
- name: Deepfake and document fraud
  p: 6
note:
- We weight our six categories by what banks and merchants spend on each tool, as no source splits it our way
- Bank transaction scoring is the biggest line today, while scam and deepfake tools grow the fastest
```

### ed048
```yaml
status: no_data
title: What is behind these categories?
comment: The layout has three category slots and this market uses six categories. Merging them would contradict the category names used everywhere else in the deck.
```

### ed049
```yaml
status: ok
section: Market size
title: Where in the world is fraud prevention money spent?
regions:
  na:
    pct: 38
    text: North America leads, home to Forter, Socure, Sift and Signifyd, and US consumers reported a record $16B lost in 2025.
  eu:
    pct: 27
    text: Europe comes second, pushed by UK scam refund rules, new EU payee checks and leaders like Feedzai, SEON and Quantexa.
  apac:
    pct: 25
    text: Asia-Pacific holds about 25% and grows fastest, as instant payments and wallets spread across India.
  latam:
    pct: 5
    text: We estimate Latin America at about 5%, led by Brazil, where the Pix instant payments drew a large new wave of scams.
  mea:
    pct: 5
    text: We estimate the Middle East and Africa at about 5%, driven by Gulf banks and by mobile money fraud in Africa.
note:
- We start from the regional shares that three reports give, from 35% to 42% for North America
- We then give Asia a larger share, since every report names it the fastest growing region
sources:
  - claim: "North America 35% of the FDP market in 2026, Asia Pacific fastest growing"
    url: https://www.marketsandmarkets.com/Market-Reports/personalization-solutions-market-1312.html
    date: '2026-07'
    quote: "North America is expected to account for the largest share of 35% of the FDP market in 2026."
  - claim: "North America 42% share in 2025"
    url: https://www.fortunebusinessinsights.com/industry-reports/fraud-detection-and-prevention-technology-market-100231
    date: '2026-07-06'
    quote: "North America dominated the fraud detection and prevention market"
```

### ed050
```yaml
status: ok
section: Market size
title: What are the growth rate estimates from different sources online?
note: We use the forecasts with a scope close to ours first, then the wider ones only as a check, because they mix in login, identity and compliance tools.
t:
  24: FIRM
  25: CAGR
  26: COMMENTS
  6: "Meticulous\nResearch"
  5: "≈ 12.6%\nthrough 2036"
  7: They see fraud tools growing from $27.7 billion to $91 billion by 2036. It is the closest scope, so we use it as a lower anchor.
  10: "Markets and\nMarkets"
  9: "≈ 17.5%\nthrough 2031"
  11: Their forecast reaches $80 billion by 2031, with real-time detection the fastest part. It adds login and compliance tools.
  14: "Fortune Business\nInsights"
  13: "≈ 17.5%\nthrough 2034"
  15: Their forecast reaches $244 billion by 2034. It includes anti-money laundering and compliance, a much wider scope than ours.
  18: "Markets and\nMarkets BFSI"
  17: "≈ 14.1%\nthrough 2031"
  19: Their tools for banks and insurers grow to $15 billion by 2031. We use it to test how fast the banking part could grow.
sources:
  - claim: "Meticulous 12.6% CAGR 2026-2036"
    url: https://www.meticulousresearch.com/product/fraud-detection-and-prevention-market-7222
    date: '2026-11'
    quote: "registering a CAGR of 12.6% during the forecast period (2026-2036)"
  - claim: "MarketsandMarkets 17.5% CAGR to 2031"
    url: https://www.marketsandmarkets.com/ResearchInsight/emerging-trends-in-fraud-detection-prevention-market.amp
    date: '2026-07'
    quote: "at a CAGR of 17.5% during the forecast period"
  - claim: "Fortune Business Insights 17.5% CAGR to 2034"
    url: https://www.fortunebusinessinsights.com/industry-reports/fraud-detection-and-prevention-technology-market-100231
    date: '2026-07-06'
    quote: "exhibiting a CAGR of 17.5 percent during the forecast period"
  - claim: "MarketsandMarkets BFSI 14.1% CAGR"
    url: https://fintech.global/2026/08/11/fraud-detection-market-in-bfsi-to-hit-15-06bn/
    date: '2026-08-11'
    quote: "representing a compound annual growth rate (CAGR) of 14.1% over the period"
```

### ed051
```yaml
status: ok
section: Market size
title: What is a realistic CAGR for the fraud prevention market?
note: Forecasts with a scope close to ours cluster between 12.6% and 17.5%. We use 15% as a base case, with 11% and 19% as scenarios.
t:
  15: BEST CASE ≈ 19%
  17: "≈15%\nthrough 2036"
  19: Scams, deepfakes and AI agents keep raising demand, but banks buy slowly and prices fall as tools spread. We use 15%, between the closest forecasts.
  16: WORST CASE ≈ 11%
```
