# eVTOL deck, chapter 09: Investor bets and top players (research 2026-12-01)

### iv_deals
```yaml
status: ok
section: Investor bets
title: Which deals shaped the eVTOL market?
note: We used announced deal values from company releases, SEC filings and first-tier press. Amounts are left out where the parties did not disclose them.
t:
  13: 2026 (AUG)
  15: 2026 (AUG)
  17: 2026 (APR)
  19: 2025 (NOV)
  21: 2025 (OCT)
  23: 2025 (MAR)
  14: "Archer agreed to buy Boeing's Wisk, Insitu and SkyGrid in an all-stock deal that gives Boeing about 16% of Archer {1|Archer}"
  16: "Joby agreed to buy defense firm Resonant Sciences for $500M, about $450M in cash and $50M in stock, to create Joby Defense {1|Joby}"
  18: "Volant raised $300M in a Series C led by UAE firm Stone, the largest round yet for a Chinese eVTOL maker {1|Volant}"
  20: "Beta listed on the NYSE at a $7.4B valuation and raised $1.2B in its IPO, counting the extra shares sold to underwriters {1|Beta}"
  22: "Archer won the bidding for about 300 patents of insolvent German air taxi maker Lilium, paying €18M for the portfolio {1|Archer}"
  24: "Wanfeng, the Chinese owner of Diamond Aircraft, bought insolvent Volocopter's assets and IP for just €10M {1|Wanfeng}"
logos:
  - name: Archer Aviation
    domain: archer.com
  - name: Joby Aviation
    domain: jobyaviation.com
  - name: VOLANT Aerotech
    domain: volantaero.com
  - name: BETA Technologies
    domain: beta.team
  - name: Wanfeng Auto Holding Group
    domain: wfjt.com
comment: "Volant's Series C ($300M) and Beta's IPO ($1,167,249,988 gross, so $1.2B) match the startups base. The Volant domain and the Wanfeng domain should be checked before the logos are fetched."
sources:
  - claim: Archer to buy Wisk, Insitu and SkyGrid from Boeing, all-stock
    url: https://www.axios.com/2026/08/10/boeing-archer-air-taxis-deal
    date: '2026-08-10'
    quote: Archer Aviation is buying Boeing subsidiaries Wisk Aero, Insitu and SkyGrid in an all-stock deal
  - claim: Boeing gets roughly 16% of Archer
    url: https://www.axios.com/2026/08/10/boeing-archer-air-taxis-deal
    date: '2026-08-10'
    quote: giving it roughly a 16% stake immediately after the issuance
  - claim: Joby to buy Resonant Sciences for $500M ($450M cash, $50M stock)
    url: https://breakingdefense.com/2026/08/joby-to-buy-resonant-sciences-establish-defense-business-in-500-million-deal/
    date: '2026-08-11'
    quote: The $500 million acquisition consists of roughly $450 million in cash and $50 million in Joby common stock.
  - claim: Resonant becomes Joby Defense
    url: https://techcrunch.com/2026/08/16/techcrunch-mobility-the-shifting-flight-path-of-electric-air-taxis/
    date: '2026-08-16'
    quote: will become a dedicated defense business under Joby aptly called Joby Defense
  - claim: Volant raised $300M, Series C led by Stone Venture (UAE), record for Chinese eVTOL
    url: https://www.yicaiglobal.com/news/volant-sets-new-record-for-largest-fundraiser-in-chinese-evtol-aircraft-industry
    date: '2026-04-28'
    quote: The Series C financing round was led by Emirati investment firm Stone Venture.
  - claim: Beta IPO gross proceeds $1,167,249,988 including full over-allotment
    url: https://www.sec.gov/Archives/edgar/data/1784570/000119312525269718/d60712d8k.htm
    date: '2025-11-05'
    quote: The gross proceeds to the Company from the IPO were $1,167,249,988
  - claim: Beta valued at $7.4B at IPO
    url: https://techcrunch.com/2025/11/04/beta-technologies-ends-first-day-on-nyse-in-the-green-and-1b-raised
    date: '2025-11-04'
    quote: Beta Technologies sold 29.9 million shares to raise more $1 billion at a valuation of $7.4 billion.
  - claim: Archer bought ~300 Lilium patents for €18M
    url: https://investors.archer.com/news/news-details/2025/Archer-Wins-Competitive-Bid-Process-to-Acquire-Liliums-Patent-Portfolio/default.aspx
    date: '2025-10-15'
    quote: won the competitive bid process to acquire Lilium GmbH's portfolio of ~300 advanced air mobility patent assets for €18M
  - claim: Wanfeng paid €10M for Volocopter assets
    url: https://ainonline.com/aviation-news/futureflight/2025-03-14/wanfengs-diamond-aircraft-absorbs-evtol-developer-volocopter
    date: '2025-03-14'
    quote: Wanfeng is paying just €10 million
```

### pp_s06
```yaml
status: ok
section: Investor bets
title: 'Investors are still putting

  billions into eVTOL'
vlines:
- x: 200.6
  l: '2025'
- x: 430
  l: '2026'
hlines:
- y: 300
  l: $1B
deals:
- x: 294
  y: 423
  v: $250M
  name: Joby
  side: r
- x: 304
  y: 314
  v: $850M
  name: Archer
  side: r
- x: 394
  y: 286
  v: $1.2B
  name: Beta
  side: r
- x: 476
  y: 443
  v: $200M
  name: Aridge
  side: l
- x: 504
  y: 407
  v: $300M
  name: Volant
  side: r
- x: 571
  y: 361
  v: $500M
  name: Joby
  side: l
logos:
  - name: Joby Aviation
    domain: jobyaviation.com
  - name: Archer Aviation
    domain: archer.com
  - name: BETA Technologies
    domain: beta.team
  - name: Aridge
    domain: aridge.com
  - name: VOLANT Aerotech
    domain: volantaero.com
note:
- Each logo is one deal, placed at its date and its amount, on a scale where each line is ten times the one below
- Deals are equity rounds, an IPO and one buyout at announced amounts, with all the sources at the end of the report
comment: "x follows the date (2025 line at 200.6, 2026 line at 430, so about 229 px per year) and y = 300 - 204 x log10(amount / $1B), the same log step as the model. Joby $250M is Toyota's May 2025 tranche, Joby $500M is the Resonant Sciences buyout. Archer's $850M (June 2025) is a public-company share sale that is not in the startups base. The Aridge domain should be checked."
sources:
  - claim: Toyota $250M tranche into Joby, May 2025
    url: https://www.jobyaviation.com/news/joby-aviation-announces-closing-of-250-million-investment
    date: '2025-05-27'
    quote: announced the successful closing of the first $250 million tranche of a previously announced strategic investment
  - claim: Archer raised $850M, June 2025
    url: https://investors.archer.com/news/news-details/2025/Archer-Raises-850M-Following-White-House-Executive-Order-To-Accelerate-U-S--eVTOL-Rollout-Cementing-Its-Industry-Leading-Liquidity-Position-Of-Approximately-2B/default.aspx
    date: '2025-06-12'
    quote: 'Today Archer Aviation Inc. (NYSE: ACHR) raised an additional $850M'
  - claim: Beta IPO gross proceeds $1.2B
    url: https://www.sec.gov/Archives/edgar/data/1784570/000119312525269718/d60712d8k.htm
    date: '2025-11-05'
    quote: The gross proceeds to the Company from the IPO were $1,167,249,988
  - claim: Aridge raised nearly $200M, March 2026
    url: https://kr-asia.com/xpeng-backed-aridge-raises-funding-to-advance-modular-flying-car-production
    date: '2026-03-13'
    quote: has raised nearly USD 200 million in a new round of equity financing
  - claim: Volant $300M Series C, April 2026
    url: https://www.yicaiglobal.com/news/volant-sets-new-record-for-largest-fundraiser-in-chinese-evtol-aircraft-industry
    date: '2026-04-28'
    quote: Volant Aerotech has raised USD300 million in its latest funding round
  - claim: Joby to buy Resonant Sciences for $500M, August 2026
    url: https://breakingdefense.com/2026/08/joby-to-buy-resonant-sciences-establish-defense-business-in-500-million-deal/
    date: '2026-08-11'
    quote: The $500 million acquisition consists of roughly $450 million in cash and $50 million in Joby common stock.
```

### ed172
```yaml
status: ok
section: Top players
title: What are the different types of startup?
note: We grouped eVTOL makers by the main mission and power source of their lead aircraft, as shown on company sites and in specialist press.
t:
  8: "👥\n\nStartups building piloted air taxis for city trips"
  6: "🤖\n\nStartups flying passengers with no pilot on board"
  5: "🌍\n\nStartups linking nearby cities, not just one downtown"
  7: "🧑\n\nStartups making small eVTOLs people can own and fly"
  12: "📦\n\nStartups moving cargo and parcels without a runway"
  10: "⛽\n\nStartups adding a fuel engine to fly farther on each trip"
  9: "💧\n\nStartups using hydrogen fuel cells for longer range"
  11: "🚑\n\nStartups built for medical, rescue and firefighting missions"
sources:
  - claim: EHang flies pilotless passenger eVTOLs and targets firefighting and other uses
    url: https://www.financialcontent.com/article/gnwcq-2026-8-25-ehang-reports-second-quarter-2026-unaudited-financial-results
    date: '2026-08-25'
    quote: including aerial tourism, intra-city transport, intercity travel, logistics and emergency firefighting
  - claim: AMSL Aero designs Vertiia to run on hydrogen
    url: https://www.australianmanufacturing.com.au/amsl-aero-partners-advance-hydrogen-electric-aircraft-manufacturing-with-liquid-hydrogen-refuelling-milestone/
    date: '2025-10-28'
    quote: Vertiia is the world's first eVTOL designed from inception to be powered by hydrogen
  - claim: Elroy Air builds a hybrid-electric cargo VTOL
    url: https://faa.gov/newsroom/faa-announces-key-demonstrations-first-remotely-piloted-hybrid-electric-flight-cargo
    date: '2026-08-31'
    quote: a highly automated hybrid-electric vertical takeoff and landing (vTOL) system
```

### ed173
```yaml
status: ok
section: Top players
title: Who owns what?
note: We compare six leading eVTOL makers on five simple questions. The matrix is simplified and reflects public filings and company releases, not every program.
t:
  10: "TYPE\nCERTIFIED"
  14: "PILOTLESS\nAIRCRAFT"
  28: "DEFENSE\nCONTRACTS"
  32: "STOCK\nLISTED"
  40: "US\nBASED"
  6: JOBY AVIATION
  9: 'NO'
  13: 'NO'
  27: 'YES'
  31: 'YES'
  39: 'YES'
  7: ARCHER AVIATION
  11: 'NO'
  15: 'NO'
  29: 'YES'
  33: 'YES'
  41: 'YES'
  8: EHANG
  12: 'YES'
  16: 'YES'
  30: 'NO'
  34: 'YES'
  42: 'NO'
  19: BETA TECHNOLOGIES
  21: 'NO'
  23: 'NO'
  35: 'YES'
  37: 'YES'
  43: 'YES'
  20: EVE AIR MOBILITY
  22: 'NO'
  24: 'NO'
  36: 'NO'
  38: 'YES'
  44: 'NO'
  46: VOLANT AEROTECH
  47: 'NO'
  48: 'NO'
  49: 'NO'
  50: 'NO'
  51: 'NO'
comment: "Pilotless means the company's own passenger eVTOL flies with no pilot today: Archer's Wisk purchase had not closed by 1 Dec 2026, so Archer stays NO. Eve is listed in New York but run from Brazil as an Embraer company, so US BASED is NO. Volant was preparing a Hong Kong IPO and no public defense contract was found for Eve or Volant."
sources:
  - claim: EHang EH216-S holds the world's first type certificate for a pilotless eVTOL
    url: https://www.financialcontent.com/article/gnwcq-2026-8-25-ehang-reports-second-quarter-2026-unaudited-financial-results
    date: '2026-08-25'
    quote: has obtained the world's first type certificate, production certificate and standard airworthiness certificate
  - claim: Joby still in FAA type certification testing
    url: https://www.jobyaviation.com/news/joby-reports-third-quarter-2026-financial-results
    date: '2026-11-04'
    quote: Wide range of “for credit” testing completed as part of fifth and final stage of FAA type certification
  - claim: Joby Air Force contracts
    url: https://www.jobyaviation.com/news/joby-expands-autonomous-flight-contracts-with-us-air-force-to-nearly-37-million-following-record-coast-to-coast-tour
    date: '2026-11-04'
    quote: Joby Expands Autonomous Flight Contracts with U.S. Air Force to Nearly $37 Million
  - claim: Archer develops a hybrid defense VTOL with Anduril
    url: https://www.sec.gov/Archives/edgar/data/1824502/000182450226000019/achr-20251231.htm
    date: '2026-02'
    quote: this aircraft platform is intended to meet the vertical lift needs of the U.S. and its Allies
  - claim: Beta collected about $50M from Air Force and Army contracts
    url: https://www.sec.gov/Archives/edgar/data/1784570/000162828026015838/bta-20251231.htm
    date: '2026-03'
    quote: Since our inception, we have collected approximately $50 million through U.S. Air Force and U.S. Army contracts
  - claim: EHang is Nasdaq-listed
    url: https://www.caixinglobal.com/2026-03-13/ehang-posts-first-ever-quarterly-profit-102422665.html
    date: '2026-03-13'
    quote: The Nasdaq-listed company booked a net profit of 10.5 million yuan ($1.5 million) in the fourth quarter of 2025.
  - claim: Volant preparing a Hong Kong IPO
    url: https://www.caixinglobal.com/2026-05-28/flying-car-startup-volant-raises-147-million-ahead-of-potential-ipo-102448361.html
    date: '2026-05-28'
    quote: as it gears up for a Hong Kong initial public offering
```

### ed174
```yaml
status: ok
section: Top players
title: What have been the different waves of ‘hot’ startups over time?
note: We grouped companies by when they drew the most money, attention or trouble, based on filings, deals and specialist press. It is a directional history, not a formal taxonomy.
t:
  6: "2017 - 2021\n\n\nBeta in 2017 and Archer in 2018 joined Joby, Lilium and Volocopter. Investment in eVTOL makers peaked in 2021, per Alton Aviation."
  7: "2022 - 2024\n\n\nThe cash crunch began. Kittyhawk wound down, Hanwha stopped funding Overair, and Lilium and Volocopter filed for insolvency."
  8: "2025\n\n\nSurvivors bulked up. Beta raised $1.2B in its NYSE listing, Joby bought Blade, and Archer bought Lilium's patents."
  9: "TODAY\n\n\nArcher agreed to buy Boeing's Wisk and Joby to buy Resonant for $500M. Both now aim for US riders in 2027."
  10: "?\n\n\nFuture winners will be the first to win full type certification, build aircraft at scale and fly paying riders daily. Cash will decide who gets there."
sources:
  - claim: Beta founded in 2017
    url: https://techcrunch.com/2025/11/04/beta-technologies-ends-first-day-on-nyse-in-the-green-and-1b-raised
    date: '2025-11-04'
    quote: founded Beta Technologies in 2017
  - claim: Archer incorporated in 2018
    url: https://www.sec.gov/Archives/edgar/data/1824502/000182450226000019/achr-20251231.htm
    date: '2026-02'
    quote: We were incorporated in October 2018 and have a limited operating history
  - claim: eVTOL investment peaked in 2021 (Alton Aviation, via Reuters)
    url: https://www.thestar.com.my/tech/tech-news/2024/11/25/analysis-lilium039s-fall-throws-spotlight-on-air-taxi-cash-crunch
    date: '2024-11-25'
    quote: the pace of annual investments has fallen after peaking in 2021
  - claim: Kittyhawk wound down
    url: https://www.theregister.com/2022/09/22/kittyhawk_winds_down/
    date: '2022-09-22'
    quote: We have made the decision to wind down Kittyhawk.
  - claim: Overair lost Hanwha funding
    url: https://evtol.news/news/overair-loses-hanwha
    date: '2024-08-31'
    quote: There will be no additional investment in Overair.
  - claim: Volocopter filed for insolvency in December 2024
    url: https://volocopter.com/en/newsroom/volocopter-files-for-insolvency-in-germany
    date: '2024-12-30'
    quote: filed an application for the opening of insolvency proceedings at the Karlsruhe Local Court on 26 December 2024
  - claim: Lilium set to file for insolvency in October 2024
    url: https://ainonline.com/aviation-news/futureflight/2024-10-25/lilium-set-file-insolvency-protection-salvage-evtol-aircraft
    date: '2024-10-25'
    quote: Lilium is about to file self-administration proceedings in a German court
  - claim: Joby completed the Blade passenger business purchase
    url: https://ir.jobyaviation.com/news-events/press-releases/detail/141/joby-completes-acquisition-of-blades-passenger-business
    date: '2025-08-29'
    quote: today announced it has completed its acquisition of Blade Air Mobility's passenger business
  - claim: Joby and Archer now point to 2027 for passenger operations
    url: https://www.ainonline.com/aviation-news/futureflight/2026-11-10/joby-and-archer-push-evtol-passenger-flights-2027
    date: '2026-11-10'
    quote: Joby Aviation and Archer Aviation now point to 2027 for early commercial passenger operations with their eVTOL air taxis
```

### ed175
```yaml
status: ok
section: Top players
title: Which eVTOL startups stand out?
note: We selected companies that recur in recent certification, financing, acquisition and flight news. This is a curated view, not an objective ranking.
t:
  19: JOBY
  18: It has $2.2B in cash and its Blade unit flew 44,000+ riders in Q3
  21: ARCHER
  20: It agreed in August 2026 to buy Boeing's Wisk, Insitu and SkyGrid
  23: EHANG
  22: It holds the first type certificate for a pilotless passenger eVTOL
  25: BETA
  24: It raised $1.2B on the NYSE and won a US passenger flight permit
  27: VOLANT
  26: It raised $300M in April 2026, then nearly $147M more in May
logos:
  - name: Joby Aviation
    domain: jobyaviation.com
  - name: Archer Aviation
    domain: archer.com
  - name: EHang
    domain: ehang.com
  - name: BETA Technologies
    domain: beta.team
  - name: VOLANT Aerotech
    domain: volantaero.com
sources:
  - claim: Joby $2.2B cash, Blade 44,000+ passengers in Q3 2026
    url: https://www.jobyaviation.com/news/joby-reports-third-quarter-2026-financial-results
    date: '2026-11-04'
    quote: $2.2 billion in cash, cash equivalents, and short-term investments as of September 30, 2026
  - claim: Blade record quarter
    url: https://www.jobyaviation.com/news/joby-reports-third-quarter-2026-financial-results
    date: '2026-11-04'
    quote: Record quarter for Blade, flying 44,000+ passengers
  - claim: Archer to buy Wisk, Insitu, SkyGrid
    url: https://boeing.mediaroom.com/2026-08-10-Archer-to-Shape-Physical-AI-Future-of-Aerospace-and-Defense-with-Acquisition-of-Boeings-Wisk-Aero,-Insitu-and-SkyGrid-Subsidiaries-Boeing-to-Invest-in-Archer-and-Collaborate
    date: '2026-08-10'
    quote: Boeing to take stake and become a strategic partner to Archer
  - claim: EHang first type certificate for pilotless eVTOL
    url: https://www.financialcontent.com/article/gnwcq-2026-8-25-ehang-reports-second-quarter-2026-unaudited-financial-results
    date: '2026-08-25'
    quote: has obtained the world's first type certificate, production certificate and standard airworthiness certificate
  - claim: Beta first US approval to carry passengers in an eVTOL
    url: https://www.aerospacetestinginternational.com/news/beta-wins-first-us-approval-to-carry-passengers-in-evtol-aircraft.html
    date: '2026-10-21'
    quote: Beta Technologies has become the first company cleared to carry passengers in an eVTOL aircraft in the USA
  - claim: Volant raised nearly $147M in May 2026
    url: https://www.caixinglobal.com/2026-05-28/flying-car-startup-volant-raises-147-million-ahead-of-potential-ipo-102448361.html
    date: '2026-05-28'
    quote: has raised nearly 1 billion yuan ($147 million) in a new funding round
```

### ed176
```yaml
status: ok
section: Top players
title: Which startups are in the news lately?
page: 1/2
note: We focused on companies whose main business is building or flying their own eVTOL aircraft, using company releases and specialist press.
t:
  12: 2026 (NOV)
  13: "EHang flew Sri Lanka's first human-carrying eVTOL flights in Colombo on November 11 with its pilotless EH216-S, cleared by CAASL {1|EHang}"
  14: 2026 (NOV)
  15: "Joby and Archer both now point to 2027 for their first US passenger flights, two years after the 2025 dates they once targeted {1|Joby}"
  16: 2026 (NOV)
  17: "Joby said its US Air Force autonomy contracts grew to nearly $37M after a fully autonomous flight across the US {1|Joby}"
  18: 2026 (OCT)
  19: "Beta became the first company cleared to carry passengers in an eVTOL in the US, through an FAA permit for market survey flights {1|Beta}"
  20: 2026 (OCT)
  21: "Joby flew its first flights under the White House-backed eIPP program in Texas and Florida, including over Tampa on October 29 {1|Joby}"
  22: 2026 (AUG)
  23: "EHang delivered 36 eVTOLs in Q2 2026 but withdrew its 2026 revenue goal as Chinese passenger approvals slowed {1|EHang}"
sources:
  - claim: EHang Sri Lanka flights November 11
    url: https://finviz.com/news/421726/ehang-marks-sri-lankas-first-human-carrying-evtol-flights-advancing-its-global-fast-track-program
    date: '2026-11-12'
    quote: completed Sri Lanka's first human-carrying eVTOL flights in Colombo on November 11
  - claim: Joby and Archer point to 2027
    url: https://www.ainonline.com/aviation-news/futureflight/2026-11-10/joby-and-archer-push-evtol-passenger-flights-2027
    date: '2026-11-10'
    quote: Joby Aviation and Archer Aviation now point to 2027 for early commercial passenger operations with their eVTOL air taxis
  - claim: Joby Air Force contracts nearly $37M
    url: https://www.jobyaviation.com/news/joby-expands-autonomous-flight-contracts-with-us-air-force-to-nearly-37-million-following-record-coast-to-coast-tour
    date: '2026-11-04'
    quote: Joby Expands Autonomous Flight Contracts with U.S. Air Force to Nearly $37 Million Following Record Coast-to-Coast Tour
  - claim: Beta FAA certificate for market surveys
    url: https://www.aerospacetestinginternational.com/news/beta-wins-first-us-approval-to-carry-passengers-in-evtol-aircraft.html
    date: '2026-10-21'
    quote: Beta Technologies has become the first company cleared to carry passengers in an eVTOL aircraft in the USA
  - claim: Joby first eIPP flights in Texas and Florida, Tampa on Oct 29
    url: https://www.jobyaviation.com/news/joby-reports-third-quarter-2026-financial-results
    date: '2026-11-04'
    quote: First flights completed in Texas and Florida as part of White House-backed eIPP program
  - claim: EHang 36 eVTOLs delivered in Q2 2026
    url: https://www.financialcontent.com/article/gnwcq-2026-8-25-ehang-reports-second-quarter-2026-unaudited-financial-results
    date: '2026-08-25'
    quote: 36 units of electric vertical take-off and landing
  - claim: EHang withdrew 2026 revenue guidance
    url: https://finviz.com/news/385059/ehang-reports-second-quarter-2026-unaudited-financial-results
    date: '2026-08-25'
    quote: we have decided to withdraw our previously issued 2026 revenue guidance of RMB600 million
```

### ed177
```yaml
status: ok
section: Top players
title: Which startups are in the news lately?
page: 2/2
note: We focused on companies whose main business is building or flying their own eVTOL aircraft, using company releases and specialist press.
t:
  13: 2026 (AUG)
  14: "Elroy Air flew the first remotely piloted cargo flight of the FAA eIPP program in Louisiana with its hybrid-electric Chaparral {1|Elroy Air}"
  15: 2026 (AUG)
  16: "Joby agreed to buy Resonant Sciences for $500M, about $450M in cash and $50M in stock, to set up a new arm called Joby Defense {1|Joby}"
  17: 2026 (AUG)
  18: "Archer agreed to buy Wisk, Insitu and SkyGrid from Boeing in an all-stock deal that gives Boeing about 16% of Archer {1|Archer}"
  19: 2026 (JUL)
  20: "Archer's Midnight flew a piloted round trip from Salinas to Monterey, about 9 minutes each way against 35+ minutes by car {1|Archer}"
  21: 2026 (JUL)
  22: "Eve resumed flight tests of its eVTOL prototype, added 46 orders from two new customers and aims for certification in 2028 {1|Eve}"
  23: 2026 (JUL)
  24: "Vertical pushed certification of its Valo air taxi to 2029 at the earliest and plans a hybrid version to fly in 2027 {1|Vertical}"
sources:
  - claim: Elroy Air first remotely piloted eIPP flight
    url: https://faa.gov/newsroom/faa-announces-key-demonstrations-first-remotely-piloted-hybrid-electric-flight-cargo
    date: '2026-08-31'
    quote: first remotely piloted aircraft test flight under the FAA's eVTOL Integration Pilot Program (eIPP)
  - claim: Joby Resonant Sciences $500M
    url: https://breakingdefense.com/2026/08/joby-to-buy-resonant-sciences-establish-defense-business-in-500-million-deal/
    date: '2026-08-11'
    quote: The $500 million acquisition consists of roughly $450 million in cash and $50 million in Joby common stock.
  - claim: Archer to buy Boeing units, Boeing about 16%
    url: https://www.axios.com/2026/08/10/boeing-archer-air-taxis-deal
    date: '2026-08-10'
    quote: giving it roughly a 16% stake immediately after the issuance
  - claim: Archer Salinas to Monterey round trip, about 9 minutes each leg
    url: https://investors.archer.com/news/news-details/2026/Archers-Midnight-Completes-City-to-City-Flights-in-California-Ahead-of-White-Houses-eIPP/default.aspx
    date: '2026-08-03'
    quote: Each leg of the roundtrip journey was completed in ~9 minutes
  - claim: Eve resumed flight testing, 46 more orders
    url: https://www.ainonline.com/aviation-news/futureflight/2026-07-19/eve-100-starts-next-phase-flight-testing
    date: '2026-07-21'
    quote: Eve Air Mobility has resumed flight testing of its initial eVTOL engineering prototype.
  - claim: Vertical Valo certification 2029, hybrid in 2027
    url: https://www.flyingmag.com/uk-air-taxi-leader-vertical-delay-cert-2029/
    date: '2026-07-13'
    quote: delayed the certification and delivery timeline for its Valo eVTOL air taxi to 2029 at the earliest
```

### ed178
```yaml
status: ok
section: Top players
title: Who are the current market leaders?
note: We use certification progress, cash, major deals and specialist coverage. This is directional because no eVTOL carries paying riders at scale yet and no objective leaderboard exists.
t:
  9: "PASSENGER\nAIR TAXIS"
  21: "CHINESE\nNEWCOMERS"
  7: Joby leads, with for-credit tests in the final FAA certification stage
  19: Volant and Aridge lead China's new wave after $300M and $200M rounds
  12: "PILOTLESS\nFLIGHT"
  10: EHang leads with the first type certificate for a pilotless eVTOL
  24: "DEFENSE\nWORK"
  22: Joby and Archer lead, with the Resonant and Insitu deals of 2026
  15: "CARGO AND\nMEDICAL"
  13: Beta leads, with firm orders from UPS and Bristow and a US passenger permit
  27: CASH ON HAND
  25: Joby held $2.2B at the end of September, Archer about $1.4B
sources:
  - claim: Joby final FAA stage
    url: https://www.jobyaviation.com/news/joby-reports-third-quarter-2026-financial-results
    date: '2026-11-04'
    quote: Wide range of “for credit” testing completed as part of fifth and final stage of FAA type certification
  - claim: Volant $300M, Aridge nearly $200M
    url: https://kr-asia.com/xpeng-backed-aridge-raises-funding-to-advance-modular-flying-car-production
    date: '2026-03-13'
    quote: has raised nearly USD 200 million in a new round of equity financing
  - claim: EHang first type certificate
    url: https://www.financialcontent.com/article/gnwcq-2026-8-25-ehang-reports-second-quarter-2026-unaudited-financial-results
    date: '2026-08-25'
    quote: has obtained the world's first type certificate, production certificate and standard airworthiness certificate
  - claim: Beta firm orders from UPS and Bristow
    url: https://www.sec.gov/Archives/edgar/data/1784570/000162828026015838/bta-20251231.htm
    date: '2026-03'
    quote: Customers including UPS and Bristow have placed Firm Orders for BETA aircraft.
  - claim: Archer cash about $1.4B
    url: https://aiaa.org/?p=37727
    date: '2026-11-10'
    quote: Archer ended the quarter with $1.4 billion in cash, cash equivalents, and short-term investments
  - claim: Joby cash $2.2B
    url: https://www.jobyaviation.com/news/joby-reports-third-quarter-2026-financial-results
    date: '2026-11-04'
    quote: $2.2 billion in cash, cash equivalents, and short-term investments as of September 30, 2026
```

### ed182
```yaml
status: ok
section: Top players
title: Who leads each eVTOL link, from aircraft to network?
note: We selected leaders by certification progress, production, operations and strategic deals. The value chain is simplified for clarity.
t:
  11: AIRCRAFT
  12: APPROVAL
  13: FACTORY
  14: SERVICE
  15: NETWORK
  16: Joby, Archer and Beta lead piloted designs, while EHang leads two-seat aircraft that fly with no pilot on board
  17: EHang holds the first type certificate for a pilotless eVTOL. Joby is in the last of the five FAA certification stages
  18: Joby has 17 aircraft in production, EHang delivered 36 eVTOLs in Q2 2026 and Volant is funding mass production
  19: Joby owns Blade, which flew 44,000+ riders in Q3 2026, so it has routes and customers before its own eVTOL launches
  20: Archer bought Hawthorne airport in Los Angeles for $126M and is buying SkyGrid for airspace software
sources:
  - claim: EHang pilotless eVTOL type certificate
    url: https://www.financialcontent.com/article/gnwcq-2026-8-25-ehang-reports-second-quarter-2026-unaudited-financial-results
    date: '2026-08-25'
    quote: has obtained the world's first type certificate, production certificate and standard airworthiness certificate
  - claim: Joby fifth and final FAA stage, 17 aircraft in production, Blade 44,000+ passengers
    url: https://www.jobyaviation.com/news/joby-reports-third-quarter-2026-financial-results
    date: '2026-11-04'
    quote: Manufacturing output significantly increased, with 17 aircraft now in production
  - claim: EHang 36 eVTOLs delivered in Q2 2026
    url: https://www.financialcontent.com/article/gnwcq-2026-8-25-ehang-reports-second-quarter-2026-unaudited-financial-results
    date: '2026-08-25'
    quote: 36 units of electric vertical take-off and landing
  - claim: Volant funds go to certification and mass production
    url: https://www.yicaiglobal.com/news/volant-sets-new-record-for-largest-fundraiser-in-chinese-evtol-aircraft-industry
    date: '2026-04-28'
    quote: The new funds will go to hasten the airworthiness certification and mass production.
  - claim: Archer bought Hawthorne airport for $126M
    url: https://www.investors.archer.com/news/news-details/2025/Archer-To-Acquire-Los-Angeles-Airport-As-Strategic-Air-Taxi-Network-Hub-and-AI-Testbed/default.aspx
    date: '2025-11-06'
    quote: for $126M* in cash
  - claim: SkyGrid makes airspace software
    url: https://electrek.co/2026/08/10/archer-acquires-boeing-wisk-insitu-skygrid
    date: '2026-08-10'
    quote: SkyGrid rounds out the deal with aircraft-agnostic air traffic management software.
```

### ed183
```yaml
status: ok
section: Top players
title: And at different regions of the world?
note: We mapped leaders by company headquarters and visible flight, certification and funding activity. Programs are global, so regional labels show where each company is run from.
regions:
  apac:
    name: CHINA
    text: "China is led by EHang, first to be certified for a pilotless passenger eVTOL, ahead of Volant and Aridge"
  au:
    name: AUSTRALIA
    text: "Australia has AMSL Aero in Sydney, building Vertiia, which it calls the first eVTOL designed from the start to run on hydrogen."
  eu:
    name: EUROPE
    text: "Europe lost Lilium and Volocopter to insolvency in 2024. Vertical Aerospace in the UK now aims to certify its Valo in 2029."
  na:
    name: NORTH AMERICA
    text: "North America is the deepest cluster: Joby, Archer and Beta all trade in New York, and Archer agreed to buy Boeing's Wisk in 2026."
sources:
  - claim: EHang first type certificate for pilotless eVTOL
    url: https://www.financialcontent.com/article/gnwcq-2026-8-25-ehang-reports-second-quarter-2026-unaudited-financial-results
    date: '2026-08-25'
    quote: for pilotless eVTOL issued by the Civil Aviation Administration of China
  - claim: AMSL Aero Sydney, Vertiia hydrogen
    url: https://www.australianmanufacturing.com.au/amsl-aero-partners-advance-hydrogen-electric-aircraft-manufacturing-with-liquid-hydrogen-refuelling-milestone/
    date: '2025-10-28'
    quote: Vertiia is the world's first eVTOL designed from inception to be powered by hydrogen
  - claim: Lilium insolvency 2024
    url: https://ainonline.com/aviation-news/futureflight/2024-10-25/lilium-set-file-insolvency-protection-salvage-evtol-aircraft
    date: '2024-10-25'
    quote: Lilium is about to file self-administration proceedings in a German court
  - claim: Volocopter insolvency December 2024
    url: https://volocopter.com/en/newsroom/volocopter-files-for-insolvency-in-germany
    date: '2024-12-30'
    quote: filed an application for the opening of insolvency proceedings at the Karlsruhe Local Court on 26 December 2024
  - claim: Vertical Valo certification 2029
    url: https://www.flyingmag.com/uk-air-taxi-leader-vertical-delay-cert-2029/
    date: '2026-07-13'
    quote: delayed the certification and delivery timeline for its Valo eVTOL air taxi to 2029 at the earliest
  - claim: Archer to buy Wisk from Boeing
    url: https://techcrunch.com/2026/08/16/techcrunch-mobility-the-shifting-flight-path-of-electric-air-taxis/
    date: '2026-08-16'
    quote: Boeing agreed to sell Wisk Aero and two other subsidiaries to Archer in exchange for an ownership stake in the company.
```

### ed184
```yaml
status: ok
section: Top players
title: Any new disruptive startups emerging recently?
note: We selected younger or fast-rising eVTOL makers with recent financings, flight milestones or new technology tied to their own aircraft.
t:
  12: 2026 (AUG)
  13: "Elroy Air flew its hybrid-electric cargo Chaparral remotely under the FAA eIPP program in Louisiana {1|Elroy Air}"
  14: 2026 (MAY)
  15: "Volant raised nearly $147M, led by a China Life-backed fund, as it prepares a Hong Kong IPO {1|Volant}"
  16: 2026 (APR)
  17: "Volant raised $300M in a Series C led by UAE firm Stone, a record round for a Chinese eVTOL maker {1|Volant}"
  18: 2026 (MAR)
  19: "Aridge, backed by XPeng, raised nearly $200M to build its modular flying car in Guangzhou {1|Aridge}"
  20: 2026 (JAN)
  21: "Eve raised $150M in five-year debt from four banks, bringing its total funding to $1.2B {1|Eve}"
  22: 2025 (OCT)
  23: "AMSL Aero refueled liquid-hydrogen tanks for Vertiia, a Sydney eVTOL designed to fly on hydrogen {1|AMSL Aero}"
comment: "All four round amounts (Volant $147M and $300M, Aridge $200M, Eve $150M) match the startups base."
sources:
  - claim: Elroy Air eIPP flight in Louisiana
    url: https://faa.gov/newsroom/faa-announces-key-demonstrations-first-remotely-piloted-hybrid-electric-flight-cargo
    date: '2026-08-31'
    quote: first remotely piloted aircraft test flight under the FAA's eVTOL Integration Pilot Program (eIPP)
  - claim: Volant nearly $147M ahead of Hong Kong IPO
    url: https://www.caixinglobal.com/2026-05-28/flying-car-startup-volant-raises-147-million-ahead-of-potential-ipo-102448361.html
    date: '2026-05-28'
    quote: has raised nearly 1 billion yuan ($147 million) in a new funding round
  - claim: Volant $300M Series C, record
    url: https://www.yicaiglobal.com/news/volant-sets-new-record-for-largest-fundraiser-in-chinese-evtol-aircraft-industry
    date: '2026-04-28'
    quote: The Series C financing round was led by Emirati investment firm Stone Venture.
  - claim: Aridge nearly $200M, Guangzhou plant
    url: https://kr-asia.com/xpeng-backed-aridge-raises-funding-to-advance-modular-flying-car-production
    date: '2026-03-13'
    quote: Production will be centered at a manufacturing facility in Guangzhou
  - claim: Eve $150M debt, total funding $1.2B
    url: https://www.aviationpros.com/aircraft-maintenance-technology/aircraft-technology/press-release/55353742/eve-air-mobility-announces-150-million-in-financing-for-evtol-and-uam-development
    date: '2026-01-29'
    quote: This transaction brings Eve's total funding to $1.2 billion.
  - claim: AMSL Aero hydrogen tank refueling
    url: https://www.australianmanufacturing.com.au/amsl-aero-partners-advance-hydrogen-electric-aircraft-manufacturing-with-liquid-hydrogen-refuelling-milestone/
    date: '2025-10-28'
    quote: the successful refuelling of composite liquid-hydrogen aviation tanks
```

### ed185
```yaml
status: ok
section: Top players
title: Which ones are disrupting the value chain?
note: We describe how leading companies are changing each link of the chain, from company releases, filings and specialist press. The chain is simplified for clarity.
t:
  11: AIRCRAFT
  12: APPROVAL
  13: FACTORY
  14: SERVICE
  15: NETWORK
  16: Pilotless aircraft from EHang and Wisk take the pilot out of the cabin, so every seat can carry a rider and no pilot is needed
  17: Beta won the first US permit to carry passengers in an eVTOL, and eIPP flights let companies fly real routes before full approval
  18: Aridge plans a Guangzhou plant able to build up to 10,000 flying modules a year, a scale closer to cars than to aircraft
  19: Joby bought Blade to bring its flyers along, and Uber riders will book Joby air taxis right in the Uber app
  20: Archer, Beta and Macquarie plan more than 250 US charging sites by 2030, and Archer is buying SkyGrid to manage low-altitude airspace
sources:
  - claim: EHang pilotless eVTOL
    url: https://www.financialcontent.com/article/gnwcq-2026-8-25-ehang-reports-second-quarter-2026-unaudited-financial-results
    date: '2026-08-25'
    quote: a diversified portfolio of pilotless electric vertical take-off and landing
  - claim: Wisk Generation 6 autonomous eVTOL
    url: https://wisk.aero/newsroom/archeracquireswisk
    date: '2026-08-10'
    quote: Wisk Generation 6 autonomous eVTOL
  - claim: Beta first US passenger permit
    url: https://www.aerospacetestinginternational.com/news/beta-wins-first-us-approval-to-carry-passengers-in-evtol-aircraft.html
    date: '2026-10-21'
    quote: Beta Technologies has become the first company cleared to carry passengers in an eVTOL aircraft in the USA
  - claim: Aridge Guangzhou plant capacity up to 10,000 modules a year
    url: https://kr-asia.com/xpeng-backed-aridge-raises-funding-to-advance-modular-flying-car-production
    date: '2026-03-13'
    quote: Production will be centered at a manufacturing facility in Guangzhou
  - claim: Joby bought Blade for faster entry into service
    url: https://ir.jobyaviation.com/news-events/press-releases/detail/141/joby-completes-acquisition-of-blades-passenger-business
    date: '2025-08-29'
    quote: positioning Joby for a faster entry into commercial service with its quiet, all-electric vertical takeoff and landing (eVTOL) aircraft once certified
  - claim: Uber riders will book Joby in the Uber app
    url: https://ir.jobyaviation.com/news-events/press-releases/detail/173/get-ready-for-takeoff-with-uber-and-joby
    date: '2026-02-25'
    quote: 'book a Joby Aviation (NYSE: JOBY) all-electric air taxi directly in the Uber app'
  - claim: 250+ charging sites by 2030 (Archer, Beta, Macquarie)
    url: https://electrive.com/2026/07/21/archer-and-beta-plan-250-charging-sites-for-electric-aircraft
    date: '2026-07-21'
    quote: By 2030, the new ACES consortium aims to equip more than 250 locations with interoperable CCS charging infrastructure.
  - claim: SkyGrid air traffic software
    url: https://electrek.co/2026/08/10/archer-acquires-boeing-wisk-insitu-skygrid
    date: '2026-08-10'
    quote: SkyGrid rounds out the deal with aircraft-agnostic air traffic management software.
```

### ed186
```yaml
status: ok
section: Top players
title: Which ones are working on moonshots?
note: A moonshot is a highly ambitious technical goal with major uncertainty, even when a prototype has already flown.
t:
  10: "💧\n\nJoby flew a hydrogen-electric demonstrator 523 miles to show regional trips"
  8: "🫧\n\nAMSL Aero designed Vertiia from day one to fly on hydrogen"
  7: "🚗\n\nAridge wants a car that carries its own flying module, built in Guangzhou"
  9: "🤖\n\nWisk, now being bought by Archer, aims for air taxis with no pilot at all"
  14: "🧭\n\nEHang's pilotless VT35 aims to fly between cities, not just over one"
  12: "🛡️\n\nArcher and Anduril are building a hybrid, autonomous VTOL for the military"
  11: "⛽\n\nVertical plans a hybrid-electric Valo to fly in 2027"
  13: "🚚\n\nElroy Air wants pilotless hybrid cargo aircraft that need no runway"
sources:
  - claim: Joby hydrogen-electric demonstrator flew 523 miles
    url: https://www.jobyaviation.com/news/joby-demonstrates-potential-regional-journeys-landmark-hydrogen-electric-flight
    date: '2024-07-11'
    quote: successfully flown a first-of-its-kind hydrogen-electric air taxi demonstrator 523 miles
  - claim: AMSL Vertiia designed for hydrogen
    url: https://www.australianmanufacturing.com.au/amsl-aero-partners-advance-hydrogen-electric-aircraft-manufacturing-with-liquid-hydrogen-refuelling-milestone/
    date: '2025-10-28'
    quote: Vertiia is the world's first eVTOL designed from inception to be powered by hydrogen
  - claim: Aridge modular flying car, Guangzhou
    url: https://kr-asia.com/xpeng-backed-aridge-raises-funding-to-advance-modular-flying-car-production
    date: '2026-03-13'
    quote: Production will be centered at a manufacturing facility in Guangzhou
  - claim: Wisk autonomous eVTOL
    url: https://wisk.aero/newsroom/archeracquireswisk
    date: '2026-08-10'
    quote: Wisk Generation 6 autonomous eVTOL
  - claim: EHang VT35 long-range intercity
    url: https://www.financialcontent.com/article/gnwcq-2026-8-25-ehang-reports-second-quarter-2026-unaudited-financial-results
    date: '2026-08-25'
    quote: EHang's VT35 expands its reach into long-range and intercity scenarios
  - claim: Archer and Anduril hybrid, autonomous VTOL
    url: https://www.sec.gov/Archives/edgar/data/1824502/000182450226000019/achr-20251231.htm
    date: '2026-02'
    quote: this aircraft platform is intended to meet the vertical lift needs of the U.S. and its Allies
  - claim: Vertical hybrid-electric variant to fly in 2027
    url: https://www.flyingmag.com/uk-air-taxi-leader-vertical-delay-cert-2029/
    date: '2026-07-13'
    quote: developing a hybrid-electric variant planned to fly in 2027
  - claim: Elroy Chaparral automated hybrid VTOL
    url: https://faa.gov/newsroom/faa-announces-key-demonstrations-first-remotely-piloted-hybrid-electric-flight-cargo
    date: '2026-08-31'
    quote: a highly automated hybrid-electric vertical takeoff and landing (vTOL) system
```

### ed188
```yaml
status: no_data
title: Which eVTOL startups passed $1B?
comment: "Only two dated valuations above $1B could be sourced in this run (Beta valued at $7.4B at its November 2025 IPO, TechCrunch, and Archer non-affiliate float of about $6.5B at 30 June 2025, 10-K). Joby, Lilium, Volocopter, EHang and Volant valuations could not be verified with a quoted page, so four solid items are missing."
```

### ed189
```yaml
status: no_data
title: How long did it take them to pass $1B?
comment: "Depends on ed188. The year each company first passed a $1B valuation (not the listing year) could not be verified for four companies with quoted sources."
```
