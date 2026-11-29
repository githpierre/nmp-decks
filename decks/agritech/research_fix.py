import re,glob
R='/home/claude/nmp-decks/decks/agritech/research/'
# round 1 (29 Nov 2026): ed045 and ed051 came back no_data. Our own estimate (rule: never copy a study, own best estimate
# explained in the note): $35B in 2026 = midpoint of Compare ($34B) and Econ ($36B), Emergen ($25B) too narrow (no inputs),
# TBRC ($39B) too wide (supply chain). Same as the live S03 slide (size 35, cagr 11). CAGR 11% base, 10% / 14% range.
ED045='''### ed045
```yaml
status: ok
title: How much is AgriTech worth today?
section: Market size
t:
  6: $35B
  8: We estimate about $35B in 2026, between Compare at $34B and Econ at $36B. Emergen's $25B leaves out farm inputs, and The Business Research Company's $39B adds supply chain tools.
  4: '2026'
note: We use the midpoint of the Compare and Econ figures as a working proxy, since conventional seed and chemical sales sit outside our technology-led scope.
sources:
- claim: Compare 2026 estimate
  url: https://www.comparemarketresearch.com/markets/agritech-market/
  date: 2026-11
  quote: The global agritech market is forecast to grow from USD 34.4 bn in 2026 to USD 97.7 bn by 2036
- claim: Econ 2026 estimate
  url: https://www.econmarketresearch.com/industry-report/agritech-market
  date: '2026-07-13'
  quote: the Global Agritech Market accounted for US$ 36.49 Billion in 2026
- claim: Emergen 2026 estimate
  url: https://www.emergenresearch.com/industry-report/agtech-market
  date: '2026-09-10'
  quote: 'Estimated market size in 2026: USD 25.10 Billion'
- claim: TBRC 2026 estimate
  url: https://www.thebusinessresearchcompany.com/report/agritech-global-market-report
  date: 2026-09
  quote: The agritech market was valued at $34.58 billion in 2025, increased to $38.56 billion in 2026
comment: Rounded midpoint of 34.4 and 36.5. No full vendor revenue census was available.
```
'''
ED051='''### ed051
```yaml
status: ok
title: What is a realistic CAGR for the AgriTech market?
section: Market size
t:
  15: BEST CASE ≈ 14%
  17: '≈11%

    through 2035'
  19: We use 11% annual growth as a base case, close to the Compare and TBRC forecasts. A slower 10% or faster 14% reflects the range of published AgriTech projections.
  16: WORST CASE ≈ 10%
note: We use 11% as a planning scenario, with 10% and 14% as downside and upside assumptions. These are not statistical confidence bounds.
sources:
- claim: Lower forecast of 9.9%
  url: https://www.emergenresearch.com/industry-report/agtech-market
  date: '2026-09-10'
  quote: 'CAGR (2026-2035): 9.9%'
- claim: Central reference forecast
  url: https://www.thebusinessresearchcompany.com/report/agritech-global-market-report
  date: 2026-09
  quote: The global Agritech market is expected to grow at a CAGR of 11.1% from 2026 to 2030
- claim: Upper forecast of 14.4%
  url: https://www.econmarketresearch.com/industry-report/agritech-market
  date: '2026-07-13'
  quote: expected to surpass US$ 121.2 Billion by 2035
```
'''
for f in glob.glob(R+'*03-market-size*'):
    t=open(f).read(); o=t
    t=re.sub(r'### ed045\n```yaml\nstatus: no_data.*?```\n',ED045,t,flags=re.S)
    t=re.sub(r'### ed051\n```yaml\nstatus: no_data.*?```\n?',ED051,t,flags=re.S)
    if t!=o: open(f,'w').write(t)

# round 2 (first build, 29 Nov 2026): word splits, line counts, half-filled and too-full boxes
REP=[("Their scope centers on precision application, autonomous equipment and farm software. It does not cover the full agricultural input market.","Their scope centers on precision spraying, self-driving machines and farm software. It leaves out farm inputs."),
("Their estimate covers agritech offerings including hardware and software. It is a useful benchmark for the technology portion of the market.","Their estimate covers agritech hardware and software. It is a useful benchmark for the tech part of the market."),
("Their 2026 figure is another agritech estimate. We do not assume it includes all sales of seeds, crop protection and livestock health products.","Their 2026 figure is another agritech estimate. We do not assume it includes all seed, spray and animal health sales."),
("Their report also includes supply chain and marketplace applications. That is broader in some areas and narrower in others than our definition.","Their report also adds supply chain and marketplace tools, so it is wider in places than our own definition."),
("'REGISTRATION\n\n\n    The regulator","'APPROVAL\n\n\n    The regulator"),
("'DISTRIBUTION\n\n\n    Dealers and agronomists","'DEALERS\n\n\n    Dealers and agronomists"),
("'INDOOR FARM COSTS\n\n\n    Plenty","'INDOOR FARMS\n\n\n    Plenty"),
("'Autonomous harvest support required\n\n    custom-built equipment'","'Autonomous harvest help\n\n    needed custom machines'"),
("'Farm equipment upgrades often meant\n\n    replacing an entire machine'","'Farm upgrades often meant\n\n    buying a whole new machine'"),
("  19: Halter has sold a million smart collars","  19: 'Halter has sold one million\n\n    collars to 2,000+ farms'"),
("'Indoor berries were largely a promise\n\n    of high-tech farms'","'Indoor berries were a promise\n\n    of high-tech farms'"),
("  12: Broad farm apps that try to do it all","  12: Broad farm apps that try to do every job at once"),
("Each compatible machine gives software a wider potential customer base","Each compatible machine gives software more potential buyers"),
("  - They acquired SCIO to measure the quality of harvested crops","  - They bought SCIO to measure the quality of crops"),
("  - They aim to link farm recommendations to measured outcomes","  - They link their farm advice to measured crop results"),
("  - They launched a mobile app that accepts voice measurements","  - They launched an app that takes voice measurements")]
for f in glob.glob(R+'*.md'):
    t=open(f).read(); o=t
    for a,b in REP: t=t.replace(a,b)
    if t!=o: open(f,'w').write(t)

REP3=[("'Upgrades often meant\n\n    buying a new machine'","'Farm upgrades often meant\n\n    buying a whole new machine'"),
("'Halter has sold one million collars\n\n    to more than 2,000 farms'","'Halter has sold one million\n\n    collars to 2,000+ farms'"),
("They link farm advice to measured results","They link their farm advice to measured crop results"),
("They launched an app that takes voice notes","They launched an app that takes voice measurements")]
for f in glob.glob(R+'*.md'):
    t=open(f).read(); o=t
    for a,b in REP3: t=t.replace(a,b)
    if t!=o: open(f,'w').write(t)
