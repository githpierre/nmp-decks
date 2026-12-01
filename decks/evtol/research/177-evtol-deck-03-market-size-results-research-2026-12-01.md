# eVTOL deck, chapter 03: Market size (research 2026-12-01)

Framing used for the whole chapter: the market is the revenue booked by eVTOL aircraft makers (aircraft sales plus the services they sell, such as flights and support), counted from company filings, not orders, deposits or funding. Market reports are compared with that figure and adjusted for scope.

### ed041
```yaml
status: ok
section: Market size
title: What counts as eVTOL, and what doesn’t?
note: We count companies whose main product is an electric vertical-lift aircraft, with the aircraft and flight services they sell, and exclude helicopters and suppliers.
t:
  7: We define eVTOL as aircraft that take off and land vertically on electric lift, built by companies whose main business is that aircraft program
  8: We include battery, hydrogen and hybrid-electric designs, piloted or self-flying, for passengers, cargo, medical or personal flights
  9: We exclude helicopters, runway-only electric planes, ordinary drone makers, part suppliers, vertiports and airlines without their own eVTOL
sources: []
```

### ed042
```yaml
status: ok
section: Market size
title: What are the market size estimates from different sources online?
rows:
- firm: "Precedence\nResearch"
  value: $ 5.1 B
  comment: Their 2026 figure is the highest we found, about 20 times what makers report in sales. We treat it as an outer bound only.
- firm: "The Business\nResearch Company"
  value: $ 150 M
  comment: Their scope is narrow, factory sales of eVTOL aircraft only, with no flight services. We use it as the low case.
- firm: "Fortune Business\nInsights"
  value: $ 1.4 B
  comment: Their 2026 figure is the base of the 37% growth rate on our page. It sits far above reported sales, so we use it as a high check.
- firm: "Grand View\nResearch"
  value: $ 5 B
  comment: They name surveillance and monitoring as the top use in 2025, a sign of a scope wider than ours. We use it only as an upper bound.
note:
- We take each estimate from the firm's website and compare its 2026 figure with the revenue makers report
- We keep these estimates apart from orders, backlogs and funding rounds, which are not yet sales
sources:
  - claim: Precedence Research puts the eVTOL aircraft market at $5.1B in 2026
    url: https://www.precedenceresearch.com/evtol-aircraft-market
    date: '2026-10-12'
    quote: The global eVTOL aircraft market size is predicted to increase from USD 5.13 billion in 2026
  - claim: The Business Research Company puts eVTOL aircraft sales at $150M in 2026
    url: https://www.thebusinessresearchcompany.com/report/evtol-aircraft-global-market-report
    date: '2026'
    quote: It will grow from $0.12 billion in 2025 to $0.15 billion in 2026 at a compound annual growth rate (CAGR) of 26.9%.
  - claim: TBRC counts sales of eVTOL aircraft at factory-gate value
    url: https://www.thebusinessresearchcompany.com/report/evtol-aircraft-global-market-report
    date: '2026'
    quote: consists of sales of eVTOL aircraft
  - claim: Fortune Business Insights puts the market at $1.4B in 2026
    url: https://www.fortunebusinessinsights.com/evtol-aircraft-market-106298
    date: '2026'
    quote: projected to grow from USD 1.42 billion in 2026 to USD 17.39 billion by 2034
  - claim: Grand View Research puts the market at $5B in 2026
    url: https://www.grandviewresearch.com/industry-analysis/evtol-aircraft-market-report
    date: '2026'
    quote: projected to grow from USD 5.0 billion in 2026 to USD 107.8 billion by 2033
  - claim: Grand View names surveillance and monitoring as the largest application in 2025
    url: https://www.grandviewresearch.com/industry-analysis/evtol-aircraft-market-report
    date: '2026'
    quote: held the largest revenue share in 2025
```

### ed043
```yaml
status: ok
section: Market size
title: Our own first-principles, bottom-up calculation of the market size
page: 1/2
note: We build the size from the revenue that listed eVTOL makers report, as private makers publish none, then compare it with the market reports.
t:
  21: We explain our estimate using only figures that makers publish
  16: We begin from reported revenue because few eVTOL aircraft are sold so far
  15: We count aircraft sales, flight services and support that makers book
  14: We exclude helicopter makers, part suppliers, vertiports and airlines
  9: We exclude orders, deposits and funding rounds because those are not sales yet
  8: We keep 2026, using each maker's latest full-year guidance
  7: We start with Joby, which guides $135 million to $140 million in 2026
  6: We add Beta, which guides $52 million to $57 million
  3: We add Archer, with $11.7 million booked in its first three quarters
  2: We add EHang, with $15.3 million booked in the first half of 2026
  0: We note EHang withdrew its RMB600 million guidance for 2026
sources:
  - claim: Joby full-year 2026 revenue outlook of $135M to $140M
    url: https://www.jobyaviation.com/news/joby-reports-third-quarter-2026-financial-results
    date: '2026-11-04'
    quote: Full Year 2026 revenue outlook raised 15% to a range of $135 million to $140 million.
  - claim: Beta full-year 2026 revenue guidance of $52M to $57M
    url: https://www.sec.gov/Archives/edgar/data/0001784570/000162828026069120/q32026earningsrelease.htm
    date: '2026-11-03'
    quote: BETA increases full year 2026 revenue guidance to be in the range of $52 million to $57 million.
  - claim: Archer Q1 2026 revenue of $1.6M
    url: https://investors.archer.com/news/news-details/2026/Archer-Announces-First-Quarter-2026-Results-Highlighting-Record-FAA-Certification-Progress-With-Initial-US-Operations-Expected-In-2026/
    date: '2026-05-11'
    quote: Our Q1 2026 Revenue increased by $1.3 million from Q4 2025 to $1.6 million
  - claim: Archer Q2 2026 revenue of $5M and Q3 2026 revenue of $5.1M (total $11.7M over three quarters)
    url: https://www.sec.gov/Archives/edgar/data/0001824502/000182450226000087/archerq326earningspressr.htm
    date: '2026-11-09'
    quote: Our Q3 2026 Revenue was $5.1 million compared to $5.0 million in Q2 2026.
  - claim: EHang first-half 2026 revenue of RMB103.5M ($15.3M), from the six-month income statement
    url: https://www.sec.gov/Archives/edgar/data/0001759783/000119312526364154/d415442dex991.htm
    date: '2026-08-25'
    quote: Total revenues were RMB77.9 million (US$11.5 million).
  - claim: EHang withdrew its 2026 revenue guidance of RMB600M
    url: https://www.sec.gov/Archives/edgar/data/0001759783/000119312526364154/d415442dex991.htm
    date: '2026-08-25'
    quote: decided to withdraw our previously issued 2026 revenue guidance of RMB600 million
```

### ed044
```yaml
status: ok
section: Market size
title: Our own first-principles, bottom-up calculation of the market size
page: 2/2
note: We land between the aircraft-only figure of The Business Research Company and the wider Fortune figure, because we add flight services but leave out orders.
t:
  21: We note Blade's helicopter and seaplane flights drive most Joby sales
  16: We count them, as they are services sold by an eVTOL maker to its own riders
  15: We extend Archer's third quarter to reach about $17 million for 2026
  14: We put EHang near $35 million, between its first-half and Q2 pace
  9: We find about $244 million across the four makers that publish their revenue
  8: We add little for private makers, as few aircraft are sold yet
  7: We note that the $150 million from TBRC covers aircraft sales alone
  6: We see Fortune's $1.4 billion as far above sales
  3: We round the total to about $250 million of revenue for 2026
  2: We keep one simple number that stays easy to check and defend
  0: We conclude that eVTOL makers earn about $250 million today
sources:
  - claim: Joby's Q3 2026 revenue came mainly from Blade
    url: https://www.jobyaviation.com/news/joby-reports-third-quarter-2026-financial-results
    date: '2026-11-04'
    quote: Q3 2026 revenue of $55 million primarily from Blade.
  - claim: Joby bought Blade's passenger business, with terminals in New York and Southern Europe
    url: https://www.jobyaviation.com/news/joby-completes-acquisition-of-blades-passenger-business
    date: '2025-08-29'
    quote: Blade’s established network of terminals and loyal flyers in key markets like New York and in Southern Europe
  - claim: Archer Q3 2026 revenue of $5.1M, the run rate extended to Q4
    url: https://www.sec.gov/Archives/edgar/data/0001824502/000182450226000087/archerq326earningspressr.htm
    date: '2026-11-09'
    quote: Our Q3 2026 Revenue was $5.1 million compared to $5.0 million in Q2 2026.
  - claim: EHang Q2 2026 revenue of RMB77.9M ($11.5M), used for the second-half pace
    url: https://www.sec.gov/Archives/edgar/data/0001759783/000119312526364154/d415442dex991.htm
    date: '2026-08-25'
    quote: Total revenues were RMB77.9 million (US$11.5 million).
  - claim: TBRC counts aircraft sales only, $150M in 2026
    url: https://www.thebusinessresearchcompany.com/report/evtol-aircraft-global-market-report
    date: '2026'
    quote: It will grow from $0.12 billion in 2025 to $0.15 billion in 2026 at a compound annual growth rate (CAGR) of 26.9%.
  - claim: Fortune Business Insights puts 2026 at $1.4B
    url: https://www.fortunebusinessinsights.com/evtol-aircraft-market-106298
    date: '2026'
    quote: projected to grow from USD 1.42 billion in 2026 to USD 17.39 billion by 2034
comment: "Bottom-up sum, our arithmetic: Joby $137.5M (guidance midpoint) + Beta $54.5M (midpoint) + Archer $17M (Q1 to Q3 actuals $11.7M plus Q4 at the Q3 pace) + EHang about $35M (between H1 doubled, $30.6M, and H1 plus two quarters at the Q2 pace, $38.3M) = about $244M, rounded to $250M. Vertical Aerospace and Eve report no revenue. Private makers (AutoFlight, TCab, ARIDGE, Volant) publish no sales."
```

### ed045
```yaml
status: ok
section: Market size
title: How much is eVTOL worth today?
t:
  6: $250M
  8: We estimate $250 million in 2026, from what makers report. TBRC says $150 million for aircraft sales only, Fortune $1.4 billion and Grand View $5 billion for wider scopes.
  4: '2026'
sources:
  - claim: Joby 2026 revenue outlook $135M to $140M (largest part of the total)
    url: https://www.jobyaviation.com/news/joby-reports-third-quarter-2026-financial-results
    date: '2026-11-04'
    quote: Full Year 2026 revenue outlook raised 15% to a range of $135 million to $140 million.
  - claim: TBRC $150M in 2026
    url: https://www.thebusinessresearchcompany.com/report/evtol-aircraft-global-market-report
    date: '2026'
    quote: It will grow from $0.12 billion in 2025 to $0.15 billion in 2026 at a compound annual growth rate (CAGR) of 26.9%.
  - claim: Fortune Business Insights $1.4B in 2026
    url: https://www.fortunebusinessinsights.com/evtol-aircraft-market-106298
    date: '2026'
    quote: projected to grow from USD 1.42 billion in 2026 to USD 17.39 billion by 2034
  - claim: Grand View Research $5B in 2026
    url: https://www.grandviewresearch.com/industry-analysis/evtol-aircraft-market-report
    date: '2026'
    quote: projected to grow from USD 5.0 billion in 2026 to USD 107.8 billion by 2033
```

### ed047p
```yaml
status: ok
section: Market size
title: How is the eVTOL market split between its categories?
cats:
- name: Passenger air taxis
  p: 63
- name: Regional passenger eVTOL
  p: 22
- name: Autonomous passenger eVTOL
  p: 15
note:
- We split the 2026 revenue of the four makers that publish it, using each maker's category in our database
- Private makers publish no sales, so these shares are our own best estimate, rounded to whole points
sources:
  - claim: Joby (Passenger air taxis) 2026 outlook $135M to $140M
    url: https://www.jobyaviation.com/news/joby-reports-third-quarter-2026-financial-results
    date: '2026-11-04'
    quote: Full Year 2026 revenue outlook raised 15% to a range of $135 million to $140 million.
  - claim: Archer (Passenger air taxis) Q3 2026 revenue $5.1M
    url: https://www.sec.gov/Archives/edgar/data/0001824502/000182450226000087/archerq326earningspressr.htm
    date: '2026-11-09'
    quote: Our Q3 2026 Revenue was $5.1 million compared to $5.0 million in Q2 2026.
  - claim: Beta (Regional passenger eVTOL) 2026 guidance $52M to $57M
    url: https://www.sec.gov/Archives/edgar/data/0001784570/000162828026069120/q32026earningsrelease.htm
    date: '2026-11-03'
    quote: BETA increases full year 2026 revenue guidance to be in the range of $52 million to $57 million.
  - claim: EHang (Autonomous passenger eVTOL) Q2 2026 revenue RMB77.9M
    url: https://www.sec.gov/Archives/edgar/data/0001759783/000119312526364154/d415442dex991.htm
    date: '2026-08-25'
    quote: Total revenues were RMB77.9 million (US$11.5 million).
comment: "Shares of the $244M bottom-up sum: Joby plus Archer $154.5M (63%), Beta $54.5M (22%), EHang about $35M (14.3%, shown as 15 so the total is 100). Categories come from our startups base (market_fit.csv, evtol). Personal, cargo, hybrid, hydrogen and emergency-response makers book no public revenue in 2026."
```

### ed048
```yaml
status: ok
section: Market size
title: What is behind these categories?
t:
  5: PASSENGER AIR TAXIS
  8: REGIONAL PASSENGER EVTOL
  10: AUTONOMOUS PASSENGER EVTOL
  11: 🚗
  4: Piloted aircraft that fly a few riders across a city. Joby leads, and its sales now come mostly from Blade passenger flights
  12: 🧭
  7: Longer-range aircraft for passengers, cargo and medical trips, led by Beta, which booked $17.7 million in its third quarter
  9: Aircraft that fly riders with no pilot on board, led by EHang, which delivered 36 of them from April to June 2026
  15: ''
  17: ''
  18: ''
  19: ''
  14: ''
  16: ''
holes_ok: true
sources:
  - claim: Joby's Q3 2026 revenue came primarily from Blade
    url: https://www.jobyaviation.com/news/joby-reports-third-quarter-2026-financial-results
    date: '2026-11-04'
    quote: Q3 2026 revenue of $55 million primarily from Blade.
  - claim: Beta Q3 2026 revenue $17.7M
    url: https://www.sec.gov/Archives/edgar/data/0001784570/000162828026069120/q32026earningsrelease.htm
    date: '2026-11-03'
    quote: Revenues for the quarter ended September 30, 2026 were $17.7 million.
  - claim: EHang delivered 36 eVTOL aircraft in Q2 2026 (35 EH216 series and one VT35)
    url: https://www.sec.gov/Archives/edgar/data/0001759783/000119312526364154/d415442dex991.htm
    date: '2026-08-25'
    quote: 35 units of the EH216 series
```

### ed049
```yaml
status: no_data
section: Market size
title: Where in the world is eVTOL money spent?
comment: "No source splits eVTOL revenue by region. Fortune gives only North America (38.74% in 2025) and Grand View only North America (40.0% in 2025), with no figure for Europe, Asia-Pacific, Latin America or MEA. A bottom-up split is not possible either: Joby, the largest earner, does not split Blade revenue between New York and Southern Europe."
```

### ed050
```yaml
status: ok
section: Market size
title: What are the growth rate estimates from different sources online?
note: We use forecasts with a clear 2026 starting point first, then the wider-scope forecasts only as an upside check, because their definitions are broader than ours.
t:
  24: FIRM
  25: CAGR
  26: COMMENTS
  6: "Fortune Business\nInsights"
  5: "≈ 36.8%\nthrough 2034"
  7: Their forecast starts from $1.4B in 2026 and is the source of the 37% rate on our page. It is the lowest long-run one we found.
  10: "The Business\nResearch Co."
  9: "≈ 44.1%\nthrough 2030"
  11: Their forecast covers factory sales of aircraft only, from a tiny base. The short run to 2030 lifts the yearly rate.
  14: "Precedence\nResearch"
  13: "≈ 51.9%\nthrough 2035"
  15: Their 2026 base of $5.1B is the highest we found. We treat their rate as an optimistic signal, not our core revenue CAGR.
  18: "Grand View\nResearch"
  17: "≈ 54.9%\nthrough 2033"
  19: Their forecast covers a wider market, starting from $5B in 2026. We use it only to test how fast eVTOL could grow if air taxis spread.
sources:
  - claim: Fortune Business Insights CAGR of about 36.8% from 2026 to 2034
    url: https://www.fortunebusinessinsights.com/evtol-aircraft-market-106298
    date: '2026'
    quote: projected to grow from USD 1.42 billion in 2026 to USD 17.39 billion by 2034
  - claim: TBRC CAGR 44.1% to 2030
    url: https://www.thebusinessresearchcompany.com/report/evtol-aircraft-global-market-report
    date: '2026'
    quote: It will grow to $0.65 billion in 2030 at a compound annual growth rate (CAGR) of 44.1%.
  - claim: Precedence CAGR of about 51.9% from 2026 to 2035
    url: https://www.precedenceresearch.com/evtol-aircraft-market
    date: '2026-10-12'
    quote: to approximately USD 216.02 billion by 2035, expanding at a CAGR of
  - claim: Grand View CAGR 54.9% from 2026 to 2033
    url: https://www.grandviewresearch.com/industry-analysis/evtol-aircraft-market-report
    date: '2026'
    quote: growing at a CAGR of 54.9% from 2026 to 2033
```

### ed051
```yaml
status: ok
section: Market size
title: What is a realistic CAGR for the eVTOL market?
note: Long-run forecasts run from 37% to 55%, and the lowest fits our narrower scope best. We use 37% as a base case, with 25% and 50% as downside and upside scenarios.
t:
  15: BEST CASE ≈ 50%
  17: "≈37%\nthrough 2034"
  19: Sales start from a small base, so new passenger services can lift them fast, but approval delays after recent incidents are a risk. We keep 37%, in line with Fortune.
  16: WORST CASE ≈ 25%
sources:
  - claim: Fortune Business Insights CAGR of about 36.8% through 2034 ($1.4B in 2026 to about $17B in 2034)
    url: https://www.fortunebusinessinsights.com/evtol-aircraft-market-106298
    date: '2026'
    quote: projected to grow from USD 1.42 billion in 2026 to USD 17.39 billion by 2034
  - claim: Recent incidents created uncertainty on passenger service approvals in China
    url: https://www.sec.gov/Archives/edgar/data/0001759783/000119312526364154/d415442dex991.htm
    date: '2026-08-25'
    quote: near-term uncertainty around the timing of passenger commercial service approvals in China
  - claim: Archer has not started passenger service but received an FAA Market Survey certificate unlocking LA operations
    url: https://www.sec.gov/Archives/edgar/data/0001824502/000182450226000087/archerq326earningspressr.htm
    date: '2026-11-09'
    quote: operations in Los Angeles in coming weeks
```
