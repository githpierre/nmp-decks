# Military Drones, deck chapter 03: Market size (research 2026-12-01)

All market-size estimates found (publisher | scope | year | size | CAGR | url):
- Fortune Business Insights | military drones (MALE, tactical, nano/micro) | 2025: $19.83B, 2026: $22.49B, 2034: $52.31B | 11.1% (2026-2034) | https://www.fortunebusinessinsights.com/military-drone-market-102181
- Fortune Business Insights | combat drones (sister report, overlapping) | 2025: $23.24B, 2026: $27.01B, 2034: $61.70B | 10.9% | https://www.fortunebusinessinsights.com/combat-drone-market-119057
- Global Market Insights | military drones by platform and mission (ISR, strike, EW, logistics, relay, loitering) | 2025: $18.2B, 2026: $20.9B, 2035: $62.3B | 12.9% (2026-2035) | https://www.gminsights.com/industry-analysis/military-drone-market
- Precedence Research | military drones | 2026: $18.23B, 2035: $35.96B | 7.85% (2026-2035) | https://www.precedenceresearch.com/military-drones-market
- Mordor Intelligence | military UAVs | 2026: $18.55B, 2032: $28.34B | 7.38% (2027-2032) | https://www.mordorintelligence.com/industry-reports/military-unmanned-aerial-vehicles-market
- MarketsandMarkets | military drones incl. target drones, by MTOW | 2026: $34.85B, 2031: $109.22B | 25.7% (2026-2031) | https://www.marketsandmarkets.com/PressReleases/military-drone.asp
- Grand View Research | military drones | 2025: $47.4B, 2026: $54.2B, 2033: $98.2B | 8.9% (2026-2033) | https://www.grandviewresearch.com/industry-analysis/military-drone-market-report
- Grand View Research | drone warfare (sister report, 2024 edition) | 2023: $21.3B, 2030: $42.1B | 10.2% (2024-2030) | https://www.grandviewresearch.com/industry-analysis/drone-warfare-market-report
- Exactitude Consultancy (press release only, not used) | military drones | 2034: $187B | 12% | https://www.globenewswire.com/fr/news-release/2025/06/03/3092935/0/en/Military-Drones-Market-to-Soar-to-187-Billion-by-2034-Driven-by-12-CAGR-Exactitude-Consultancy.html

### ed041
```yaml
status: ok
section: Market size
title: What counts as military drones, and what doesn’t?
note: We count uncrewed aircraft and their flight and mission software bought by armed forces, and exclude civilian drones, crewed aircraft and robots on land or sea.
t:
  7: We define military drones as uncrewed aircraft built or configured for armed forces, plus the autonomy and mission software that flies and tasks them
  8: We include ISR, strike, loitering munitions, cargo, electronic warfare, swarm and interceptor drones, and the software that pilots them
  9: We exclude civilian-first drones, crewed aircraft, ground and sea robots, generic chips or analytics, and jammers without a drone
sources:
  - claim: Market definition of the NewMarketPitch military drones database
    url: https://www.gminsights.com/industry-analysis/military-drone-market
    date: '2026-10'
    quote: The military drone market was valued at USD 18.2 billion in 2025
comment: The definition comes from our own database rules, so the source above only anchors the market name. ISR means intelligence, surveillance and reconnaissance (watching the battlefield).
```

### ed042
```yaml
status: ok
section: Market size
title: What are the market size estimates from different sources online?
rows:
- firm: 'Fortune

    Business Insights'
  value: $ 22.5 B
  comment: Their 2026 figure covers military drones from tiny scouts to large long-range planes. It is the closest scope to ours, so we use it as our anchor.
- firm: 'Global Market

    Insights'
  value: $ 20.9 B
  comment: Their 2026 figure is split by mission, from watching to striking and supply. We use it for the category and regional mix.
- firm: 'Precedence

    Research'
  value: $ 18.2 B
  comment: Their 2026 figure is the lowest of the four and leans on large fixed-wing drones. We use it as the low case.
- firm: 'Marketsand-

    Markets'
  value: $ 34.9 B
  comment: Their 2026 figure counts heavier drones and target drones and runs well above the others. We use it only as an upper check.
note:
- We take each estimate from the firm's website and adjust it when its scope is broader or narrower than ours
- We compare 2026 figures only, and we leave out venture rounds and buyouts, which are financing, not sales
sources:
  - claim: Fortune Business Insights, USD 22.49 billion in 2026, USD 19.83 billion in 2025, 11.1% CAGR
    url: https://www.fortunebusinessinsights.com/military-drone-market-102181
    date: '2026-11-16'
    quote: projected to grow from USD 22.49 billion in 2026 to USD 52.31 billion by 2034
  - claim: Global Market Insights, USD 18.2 billion in 2025 and USD 20.9 billion in 2026
    url: https://www.gminsights.com/industry-analysis/military-drone-market
    date: '2026-10'
    quote: The military drone market was valued at USD 18.2 billion in 2025, is projected to reach USD 20.9 billion in 2026
  - claim: Precedence Research, USD 18.23 billion in 2026
    url: https://www.precedenceresearch.com/military-drones-market
    date: '2026-10-21'
    quote: The global military drones market size is projected to hit around USD 18.23 billion by 2026
  - claim: Precedence, fixed-wing leads
    url: https://www.precedenceresearch.com/military-drones-market
    date: '2026-10-21'
    quote: the fixed-wing segment is predicted to generate the largest market share
  - claim: MarketsandMarkets, USD 34.85 billion in 2026
    url: https://www.marketsandmarkets.com/PressReleases/military-drone.asp
    date: '2026-05-22'
    quote: The military drones market is estimated at USD 34.85 billion in 2026
comment: MarketsandMarkets is written Marketsand-/Markets on two lines because the 17-letter name does not fit the narrow column. Its segments include target drones and an MTOW split up to 2,000 kg.
```

### ed043
```yaml
status: ok
section: Market size
title: Our own first-principles, bottom-up calculation of the market size
page: 1/2
note: We triangulate current market reports, leave out venture money and buyouts, and use mission-level data only as a cross-check.
t:
  21: We explain our estimate using only data we can check and reconcile
  16: We count what armed forces pay for military drones and the software flying them
  15: We count ISR, strike, loitering, cargo, EW, swarm and interceptor drones
  14: We exclude crewed aircraft, ground and sea robots, and civilian drones
  9: We exclude venture rounds and buyouts, because they are financing, not drone sales
  8: We keep 2026, the current year with fresh estimates from each source
  7: We start with Precedence at $18.2 billion in 2026, the narrowest view
  6: We compare Fortune, which puts 2026 at $22.5 billion
  3: We treat Grand View's $54.2 billion as a broad upper bound for 2026
  2: We check GMI's $20.9 billion for 2026, built from mission-level data
  0: We check that ISR and strike make up 83% of GMI's 2025 market
sources:
  - claim: Precedence USD 18.23 billion in 2026
    url: https://www.precedenceresearch.com/military-drones-market
    date: '2026-10-21'
    quote: The global military drones market size is projected to hit around USD 18.23 billion by 2026
  - claim: Fortune USD 22.49 billion in 2026
    url: https://www.fortunebusinessinsights.com/military-drone-market-102181
    date: '2026-11-16'
    quote: projected to grow from USD 22.49 billion in 2026 to USD 52.31 billion by 2034
  - claim: Grand View USD 47.4 billion in 2025, about USD 54.2 billion in 2026, USD 98.2 billion in 2033
    url: https://www.grandviewresearch.com/industry-analysis/military-drone-market-report
    date: '2026-06'
    quote: The global military drone market size was valued at USD 47.4 billion in 2025
  - claim: GMI USD 20.9 billion in 2026
    url: https://www.gminsights.com/industry-analysis/military-drone-market
    date: '2026-10'
    quote: is projected to reach USD 20.9 billion in 2026
  - claim: GMI ISR USD 10.03 billion of USD 18.2 billion (55.1%) in 2025
    url: https://www.gminsights.com/industry-analysis/military-drone-market
    date: '2026-10'
    quote: ISR/Reconnaissance generated USD 10.03 billion in 2025
  - claim: GMI strike 28% in 2025 (55.1% + 28% = 83.1%)
    url: https://www.gminsights.com/industry-analysis/military-drone-market
    date: '2026-10'
    quote: Strike/Combat accounted for 28.0% of market revenue in 2025
```

### ed044
```yaml
status: ok
section: Market size
title: Our own first-principles, bottom-up calculation of the market size
page: 2/2
note: We start from the median of six current reports and add the cheap attack drones that they barely count, then keep Precedence and Grand View as the low and high cases.
t:
  21: We take the median of six 2026 estimates, which lands at $21.7 billion
  16: We note GMI counts only $233 million of loitering munitions in 2025, a tiny share
  15: We add Ukraine, which received a record 3 million FPV drones in 2025
  14: We add Russia, able to build 2,700 Geran drones a month at about $70,000
  9: We add about $3 billion a year for these cheap drones, which the reports undercount
  8: We check that the US asked $9.4 billion for aerial drones in 2026
  7: We keep Precedence's $18.2 billion as the narrow case for 2026
  6: We keep Grand View's $54.2 billion as the high case
  3: We note MarketsandMarkets, at $34.9 billion, counts a wider scope
  2: We round to one simple number that stays easy to check and defend
  0: We conclude that military drones are worth about $25 billion today
sources:
  - claim: Six 2026 estimates (Precedence USD 18.23 billion, Mordor USD 18.55 billion, GMI USD 20.9 billion, Fortune USD 22.49 billion, MarketsandMarkets USD 34.85 billion, Grand View USD 54.2 billion), median USD 21.7 billion
    url: https://www.mordorintelligence.com/industry-reports/military-unmanned-aerial-vehicles-market
    date: '2026-10-23'
    quote: The unmanned aerial vehicles market size was valued at USD 18.55 billion in 2026
  - claim: GMI loitering munitions USD 233 million in 2025
    url: https://www.gminsights.com/industry-analysis/military-drone-market
    date: '2026-10'
    quote: Loitering munitions were valued at USD 233 million in 2025 and are projected to reach USD 2.49 billion by 2035.
  - claim: Ukraine received 3 million FPV drones in 2025
    url: https://mod.gov.ua/en/news/45-billion-from-partners-over-3-million-strike-drones-more-ukrainian-weapons-key-ministry-of-defence-highlights
    date: '2025-12-27'
    quote: This year, Ukraine’s military received a record 3 million FPV drones
  - claim: Russia can make up to 2,700 Geran-2 a month
    url: https://www.pravda.com.ua/eng/news/2025/09/06/7529592/
    date: '2025-09-06'
    quote: Russia's current production capacity allows it to manufacture up to 2,700 Geran-2 drones
  - claim: Shahed-type unit cost about $70,000
    url: https://united24media.com/latest-news/from-300k-to-70k-how-russia-mass-produced-cheaper-shahed-drones-11029
    date: '2025-08-24'
    quote: to lower the per-unit cost of these drones to approximately $70,000.
  - claim: US FY2026 request USD 9.4 billion for unmanned aerial vehicles
    url: https://defensescoop.com/2025/06/26/dod-fy26-budget-request-autonomy-unmanned-systems/
    date: '2025-06-26'
    quote: For unmanned and remotely-operated aerial vehicles, it’s $9.4 billion
  - claim: MarketsandMarkets USD 34.85 billion in 2026
    url: https://www.marketsandmarkets.com/PressReleases/military-drone.asp
    date: '2026-05-22'
    quote: The military drones market is estimated at USD 34.85 billion in 2026
comment: The $3 billion add-on is our own estimate. Russia at 2,700 Geran drones a month and about $70,000 each is about USD 2.3 billion a year, and 3 million Ukrainian FPV drones at a few hundred dollars each add roughly USD 1 billion, so USD 3 billion is a cautious figure. USD 21.7 billion plus USD 3 billion is USD 24.7 billion, rounded to USD 25 billion.
```

### ed045
```yaml
status: ok
section: Market size
title: How much are military drones worth today?
t:
  6: $25B
  8: We estimate $25 billion in 2026. Precedence says $18.2 billion, Fortune $22.5 billion and Grand View $54.2 billion for a wider scope. The median plus cheap attack drones gives ours.
  4: '2026'
sources:
  - claim: Precedence USD 18.23 billion in 2026
    url: https://www.precedenceresearch.com/military-drones-market
    date: '2026-10-21'
    quote: The global military drones market size is projected to hit around USD 18.23 billion by 2026
  - claim: Fortune USD 22.49 billion in 2026
    url: https://www.fortunebusinessinsights.com/military-drone-market-102181
    date: '2026-11-16'
    quote: projected to grow from USD 22.49 billion in 2026 to USD 52.31 billion by 2034
  - claim: Grand View USD 47.4 billion in 2025, USD 54.2 billion in 2026
    url: https://www.grandviewresearch.com/industry-analysis/military-drone-market-report
    date: '2026-06'
    quote: The global military drone market size was valued at USD 47.4 billion in 2025
```

### ed047p
```yaml
status: ok
section: Market size
title: How is the military drones market split between its categories?
cats:
- name: ISR Drones
  p: 55
- name: Strike Drones
  p: 28
- name: EW, Cargo and Other
  p: 17
note:
- We take the split by mission from Global Market Insights, the only firm that publishes one
- Strike includes loitering munitions, and the rest groups jamming, supply and relay drones
sources:
  - claim: ISR USD 10.03 billion of USD 18.2 billion in 2025 (55%)
    url: https://www.gminsights.com/industry-analysis/military-drone-market
    date: '2026-10'
    quote: ISR/Reconnaissance generated USD 10.03 billion in 2025
  - claim: Strike 28% in 2025
    url: https://www.gminsights.com/industry-analysis/military-drone-market
    date: '2026-10'
    quote: Strike/Combat accounted for 28.0% of market revenue in 2025
  - claim: EW USD 1.46 billion (8%)
    url: https://www.gminsights.com/industry-analysis/military-drone-market
    date: '2026-10'
    quote: Electronic Warfare generated USD 1.46 billion in 2025
  - claim: Logistics 5%
    url: https://www.gminsights.com/industry-analysis/military-drone-market
    date: '2026-10'
    quote: after accounting for 5.0% of market revenue in 2025
  - claim: Communications relay USD 729 million (4%)
    url: https://www.gminsights.com/industry-analysis/military-drone-market
    date: '2026-10'
    quote: Communications Relay generated USD 729 million in 2025
comment: EW 8% + logistics 5% + relay 4% = 17%. GMI's split is 2025, applied to 2026. Our extra USD 3 billion of cheap FPV and one-way attack drones would push Strike Drones higher (about 34%), but we keep the published split.
```

### ed048
```yaml
status: ok
section: Market size
title: What is behind these categories?
t:
  5: ISR DRONES
  8: STRIKE DRONES
  10: EW, CARGO AND OTHER
  11: 👁️
  4: Drones that watch the battlefield day and night, find targets and guide artillery, from hand-launched planes to large ones
  12: 🎯
  7: Drones that carry a warhead or dive onto a target, including loitering munitions that circle until they find what to hit
  9: Drones that jam enemy signals, carry supplies or relay radio links, plus interceptor drones and swarm software
  15: ''
  17: ''
  18: ''
  19: ''
  14: ''
  16: ''
holes_ok: true
sources:
  - claim: Mission categories used by GMI (ISR, strike, EW, logistics, relay, loitering munitions)
    url: https://www.gminsights.com/industry-analysis/military-drone-market
    date: '2026-10'
    quote: Loitering munitions were valued at USD 233 million in 2025
```

### ed049
```yaml
status: ok
section: Market size
title: Where in the world is military drone money spent?
regions:
  na:
    pct: 38
    text: 'North America leads: the US alone asked $9.4 billion for aerial drones in fiscal 2026. GMI puts the region at 38.2% of 2025 value.'
  eu:
    pct: 25
    text: Europe comes second, rearming fast since 2022 with Ukraine as its test ground. GMI puts Europe at $4.5 billion, about 25% of 2025.
  apac:
    pct: 29
    text: Asia-Pacific holds about 29.5% of 2025 value per GMI, the second largest region by that count.
  latam:
    pct: 2
    text: We estimate Latin America at about 2%, the share GMI leaves once the other regions are counted. Drone budgets there are small.
  mea:
    pct: 6
    text: The Middle East and Africa hold 5.9% of 2025 value per GMI. MarketsandMarkets instead ranks the Middle East first in 2025.
note:
- We use the regional shares of Global Market Insights for North America, Asia-Pacific and the Middle East
- We derive Europe from its $4.5 billion, and Latin America is what remains once the rest is counted
sources:
  - claim: North America 38.2% in 2025
    url: https://www.gminsights.com/industry-analysis/military-drone-market
    date: '2026-10'
    quote: North America accounted for 38.2% of military drone market revenue in 2025
  - claim: Asia Pacific 29.5% in 2025
    url: https://www.gminsights.com/industry-analysis/military-drone-market
    date: '2026-10'
    quote: Asia Pacific held a 29.5% share of military drone market revenue in 2025
  - claim: Europe USD 4.47 billion in 2025 (24.6% of USD 18.2 billion)
    url: https://www.gminsights.com/industry-analysis/military-drone-market
    date: '2026-10'
    quote: Europe generated USD 4.47 billion in military drone revenue in 2025
  - claim: Middle East and Africa 5.9%
    url: https://www.gminsights.com/industry-analysis/military-drone-market
    date: '2026-10'
    quote: The Middle East & Africa accounted for 5.9% of military drone market revenue in 2025
  - claim: MarketsandMarkets ranks Middle East first
    url: https://www.marketsandmarkets.com/PressReleases/military-drone.asp
    date: '2026-05-22'
    quote: By region, the Middle East accounted for the largest market share in 2025.
  - claim: US FY2026 USD 9.4 billion for unmanned aerial vehicles
    url: https://defensescoop.com/2025/06/26/dod-fy26-budget-request-autonomy-unmanned-systems/
    date: '2025-06-26'
    quote: For unmanned and remotely-operated aerial vehicles, it’s $9.4 billion
comment: Latin America = 100 - 38.2 - 29.5 - 24.6 - 5.9 = 1.8%, rounded to 2%. Pct values rounded so they sum to 100.
```

### ed050
```yaml
status: ok
section: Market size
title: What are the growth rate estimates from different sources online?
note: We use the forecasts closest to our scope first, then the widest one only as an upside check, because its definition is broader than ours.
t:
  24: FIRM
  25: CAGR
  26: COMMENTS
  6: 'Precedence

    Research'
  5: '≈ 7.9%

    through 2035'
  7: Their 2026 base is the lowest of the four, and fixed-wing, remotely flown drones lead it. We use it as the cautious end.
  10: 'Fortune

    Business Insights'
  9: '≈ 11.1%

    through 2034'
  11: Their scope is closest to ours, from tiny scouts to large planes. We use it to anchor our base case for the next decade.
  14: 'Marketsand-

    Markets'
  13: '≈ 25.7%

    through 2031'
  15: Their 2026 base of $34.9 billion is wider than ours and grows fastest. We treat it as an optimistic signal, not our core rate.
  18: 'Global Market

    Insights'
  17: '≈ 12.9%

    through 2035'
  19: Their split shows small drones growing fastest, at 17.3% a year. We use it to test how fast cheap drones could pull the market up.
sources:
  - claim: Precedence USD 18.23 billion (2026) to USD 35.96 billion (2035), which is 7.9% a year
    url: https://www.precedenceresearch.com/military-drones-market
    date: '2026-10-21'
    quote: anticipated to reach around USD 35.96 billion by 2035
  - claim: Fortune 11.1% CAGR 2026-2034
    url: https://www.fortunebusinessinsights.com/military-drone-market-102181
    date: '2026-11-16'
    quote: exhibiting a CAGR of 11.1% during the forecast period
  - claim: MarketsandMarkets 25.7% CAGR to 2031
    url: https://www.marketsandmarkets.com/PressReleases/military-drone.asp
    date: '2026-05-22'
    quote: is projected to reach USD 109.22 billion by 2031, registering a CAGR of 25.7% during the forecast period
  - claim: GMI 12.9% CAGR 2026-2035
    url: https://www.gminsights.com/industry-analysis/military-drone-market
    date: '2026-10'
    quote: is forecast to expand at a CAGR of 12.9% from 2026 to 2035, reaching USD 62.3 billion by 2035
  - claim: GMI small drones (SUAS) 17.3% CAGR
    url: https://www.gminsights.com/industry-analysis/military-drone-market
    date: '2026-10'
    quote: SUAS platforms held a 9.0% market share in 2025 and are forecast to grow at a 17.3% CAGR (2026-2035).
comment: Precedence's 7.9% is shown rounded as 7.9%. Other forecasts found, not shown - Mordor 7.4% (2027-2032), Grand View 8.9% (2026-2033).
```

### ed051
```yaml
status: ok
section: Market size
title: What is a realistic CAGR for the military drones market?
note: Forecasts closest to our scope cluster between 11% and 13%, while the widest one runs at 26%. We use 12% as a base case, with 8% and 18% as downside and upside scenarios.
t:
  15: BEST CASE ≈ 18%
  17: '≈12%

    through 2035'
  19: Armies now buy drones by the thousand, but post-war budgets and Chinese parts are real risks. We use 12%, between Fortune's 11.1% and GMI's 12.9%.
  16: WORST CASE ≈ 8%
sources:
  - claim: Fortune 11.1% CAGR
    url: https://www.fortunebusinessinsights.com/military-drone-market-102181
    date: '2026-11-16'
    quote: exhibiting a CAGR of 11.1% during the forecast period
  - claim: GMI 12.9% CAGR
    url: https://www.gminsights.com/industry-analysis/military-drone-market
    date: '2026-10'
    quote: is forecast to expand at a CAGR of 12.9% from 2026 to 2035
  - claim: MarketsandMarkets 25.7%
    url: https://www.marketsandmarkets.com/PressReleases/military-drone.asp
    date: '2026-05-22'
    quote: registering a CAGR of 25.7% during the forecast period
comment: Worst case 8% sits near Precedence (7.9%), Grand View (8.9%) and Mordor (7.4%). Best case 18% sits near GMI's small-drone rate (17.3%), well below MarketsandMarkets. Consistent with the live page (S03 USD 25 billion, 12%).
```
