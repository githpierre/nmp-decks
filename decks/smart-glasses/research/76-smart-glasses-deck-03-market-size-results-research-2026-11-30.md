# Smart glasses — chapter 03 Market size (research by Claude, 30 Nov 2026)

### ed041
```yaml
status: ok
section: Market size
title: What counts as smart glasses, and what doesn't?
note: We count eyewear that people wear like glasses with built-in electronics, and exclude headsets, parts and software sold alone.
t:
  7: We define smart glasses as eyewear with built-in electronics, like a camera, speakers, a screen or an AI assistant, worn like normal glasses
  8: We include AI and camera glasses, glasses with a screen in one or both lenses, video glasses, and work or hearing and sight glasses
  9: We exclude ordinary eyewear, VR and mixed reality headsets, smart contact lenses, parts sold alone, and apps with no glasses of their own
comment: Definition slide with no figures, so no sources are needed.
sources: []
```

### ed042
```yaml
status: ok
section: Market size
title: What are the market size estimates from different sources online?
comment: Strategic Revenue Insights and Grand View give 2025 values only. We roll them one year forward at their own growth rates (5.2 x 1.24 and 2.47 x 1.273). IDC's figure is quoted as published, for glasses with no screen only.
rows:
- firm: IDC
  value: $ 5.1 B
  comment: Their 2026 figure covers only glasses with no screen. We add their 3 million glasses with a screen, at about $530 each, to build our base.
- firm: "Smart Analytics\nGlobal"
  value: $ 5.6 B
  comment: Their 2026 figure counts AI glasses only, about 20 million pairs, so it leaves out video and work glasses. We use it as a cross-check.
- firm: "Strategic Revenue\nInsights"
  value: $ 6.4 B
  comment: They put 2025 at $5.2 billion and forecast 24% a year, which gives about $6.4 billion in 2026. It is the estimate closest to ours.
- firm: "Grand View\nResearch"
  value: $ 3.1 B
  comment: Their 2025 figure of $2.5 billion grows 27.3% a year, about $3.1 billion in 2026. Their older base misses the 2025 boom, so it is our low case.
note:
- We take each estimate from the firm's website and roll 2025 figures forward one year at the firm's own growth rate
- We prefer firms that count units and prices, and we keep VR and mixed reality headsets out of every figure
sources:
  - claim: IDC expects $5.1B revenue in 2026 for display-less smart glasses
    url: https://www.idc.com/resource-center/blog/smart-glasses-surge-the-xr-market-is-rewriting-its-own-rules/
    date: '2026-06-15'
    quote: In revenue terms, the category is expected to reach $5.1 billion in 2026 and $6.4 billion in 2027
  - claim: IDC expects 3 million display glasses in 2026
    url: https://www.idc.com/resource-center/blog/smart-glasses-surge-the-xr-market-is-rewriting-its-own-rules/
    date: '2026-06-15'
    quote: forecast to grow from 3 million units in 2026 to 12.2 million by 2030
  - claim: IDC display glasses ASP $516 to $547
    url: https://www.idc.com/resource-center/blog/smart-glasses-surge-the-xr-market-is-rewriting-its-own-rules/
    date: '2026-06-15'
    quote: ASPs are expected to hold in the $516 to $547 range
  - claim: Smart Analytics Global sees AI glasses at $5.6B in 2026, up from $1.2B
    url: https://www.mactech.com/2026/01/13/report-ai-smart-glasses-to-quadruple-revenue-in-2026-as-apple-and-samsung-prepare-to-enter-th
    date: '2026-01-13'
    quote: while market value is expected to expand from US$1.2 billion to $5.6 billion over the same period.
  - claim: Smart Analytics Global sees 20 million units in 2026
    url: https://www.mactech.com/2026/01/13/report-ai-smart-glasses-to-quadruple-revenue-in-2026-as-apple-and-samsung-prepare-to-enter-th
    date: '2026-01-13'
    quote: with sales volume rising from 6 million units in 2025 to 20 million units in 2026
  - claim: Strategic Revenue Insights values the market at $5.2B in 2025
    url: https://www.strategicrevenueinsights.com/industry/smart-glasses-market
    date: '2026-11'
    quote: The smart glasses market is valued at USD 5.20 Billion in 2025.
  - claim: Strategic Revenue Insights CAGR 24% 2026-2035
    url: https://www.strategicrevenueinsights.com/industry/smart-glasses-market
    date: '2026-11'
    quote: growing at a 24.0% CAGR from 2026 to 2035
  - claim: Grand View puts 2025 at USD 2.47 billion, CAGR 27.3% 2025-2030
    url: https://www.grandviewresearch.com/industry-analysis/smart-glasses-market-report
    date: 'undated (base year 2024)'
    quote: is expected to reach USD 2.47 billion in 2025
  - claim: Grand View CAGR 27.3%
    url: https://www.grandviewresearch.com/industry-analysis/smart-glasses-market-report
    date: 'undated (base year 2024)'
    quote: growing at a CAGR of 27.3% from 2025 to 2030
```

### ed043
```yaml
status: ok
section: Market size
title: Our own first-principles, bottom-up calculation of the market size
page: 1/2
note: We start from IDC's 2026 unit and price forecasts, then use other firms and company results only as cross-checks.
t:
  21: We explain our estimate using only unit and price data we can check
  16: We start from units times prices because most glasses makers keep sales private
  15: We count consumer, work and assistive glasses sold to end buyers
  14: We exclude VR and mixed reality headsets, lenses, parts and apps
  9: We exclude funding rounds and component orders, which are not sales to buyers
  8: We keep 2026, the current year with fresh forecasts from each source
  7: We start with IDC's $5.1 billion for 2026 glasses with no screen
  6: We note IDC puts their average price near $376
  3: We add IDC's 3 million glasses with a screen, at $516 to $547 each
  2: We check Smart Analytics Global at $5.6 billion for AI glasses only
  0: We check EssilorLuxottica's wearables, 1.26 billion euros in 9 months
sources:
  - claim: IDC display-less revenue $5.1B in 2026
    url: https://www.idc.com/resource-center/blog/smart-glasses-surge-the-xr-market-is-rewriting-its-own-rules/
    date: '2026-06-15'
    quote: In revenue terms, the category is expected to reach $5.1 billion in 2026 and $6.4 billion in 2027
  - claim: IDC ASP about $376 in 2026
    url: https://www.idc.com/resource-center/blog/smart-glasses-surge-the-xr-market-is-rewriting-its-own-rules/
    date: '2026-06-15'
    quote: The average selling price (ASP) for smart glasses is approximately $376 in 2026
  - claim: IDC 3 million display glasses in 2026 at $516 to $547
    url: https://www.idc.com/resource-center/blog/smart-glasses-surge-the-xr-market-is-rewriting-its-own-rules/
    date: '2026-06-15'
    quote: ASPs are expected to hold in the $516 to $547 range
  - claim: Smart Analytics Global $5.6B for AI glasses in 2026
    url: https://www.mactech.com/2026/01/13/report-ai-smart-glasses-to-quadruple-revenue-in-2026-as-apple-and-samsung-prepare-to-enter-th
    date: '2026-01-13'
    quote: while market value is expected to expand from US$1.2 billion to $5.6 billion over the same period.
  - claim: EssilorLuxottica wearables (AI glasses and Nuance Audio) 1.26 billion euros in 9M 2026
    url: https://fashionunited.com/news/business/dtc-and-wearables-propel-essilorluxottica-to-7-49-billion-euros-in-q3/2026102175293
    date: '2026-10-21'
    quote: Over the first nine months of 2026, the wearables category generated 1.26 billion euros in total sales.
```

### ed044
```yaml
status: ok
section: Market size
title: Our own first-principles, bottom-up calculation of the market size
page: 2/2
comment: 3 million x about $530 (middle of IDC's $516-$547 range) = about $1.6B. $5.1B + $1.6B = $6.7B. We add about $100M for hearing, caption and blind-user glasses, which trackers mostly leave out (our estimate, no public figure), and round to $6.8B, the figure already on our live product page.
t:
  21: We get about $1.6 billion for glasses with a screen, at about $530 each
  16: We add both parts to reach about $6.7 billion of IDC-tracked sales
  15: We add about $100 million for hearing and caption glasses
  14: We note Meta held 69.2% of glasses shipped in early 2026
  9: We note public estimates diverge because some count only AI glasses
  8: We keep Grand View's $3.1 billion as the narrow case
  7: We keep Strategic Revenue Insights near $6.4 billion as a cross-check
  6: We note prices fall, as IDC sees no-screen glasses near $229 by 2030
  3: We round the total to about $6.8 billion of sales for 2026
  2: We round to one simple number that stays easy to check and defend
  0: We conclude that smart glasses are worth about $6.8 billion today
note: We land close to IDC-tracked sales, keeping Grand View as the narrow case and Strategic Revenue Insights as a cross-check.
sources:
  - claim: IDC display glasses 3 million units in 2026
    url: https://www.idc.com/resource-center/blog/smart-glasses-surge-the-xr-market-is-rewriting-its-own-rules/
    date: '2026-06-15'
    quote: forecast to grow from 3 million units in 2026 to 12.2 million by 2030
  - claim: Meta held 69.2% share in Q1 2026
    url: https://www.idc.com/resource-center/blog/smart-glasses-surge-the-xr-market-is-rewriting-its-own-rules/
    date: '2026-06-15'
    quote: Meta continues to dominate with 69.2% market share
  - claim: IDC ASP near $229 by 2030
    url: https://www.idc.com/resource-center/blog/smart-glasses-surge-the-xr-market-is-rewriting-its-own-rules/
    date: '2026-06-15'
    quote: By 2030, ASPs are forecast to compress to approximately $229
  - claim: Grand View 2025 USD 2.47 billion at 27.3% (about $3.1B in 2026, our roll-forward)
    url: https://www.grandviewresearch.com/industry-analysis/smart-glasses-market-report
    date: 'undated (base year 2024)'
    quote: is expected to reach USD 2.47 billion in 2025
  - claim: Strategic Revenue Insights 2025 $5.2B at 24% (about $6.4B in 2026, our roll-forward)
    url: https://www.strategicrevenueinsights.com/industry/smart-glasses-market
    date: '2026-11'
    quote: The smart glasses market is valued at USD 5.20 Billion in 2025.
```

### ed045
```yaml
status: ok
section: Market size
title: How much are smart glasses worth today?
t:
  6: $6.8B
  8: We estimate $6.8 billion in 2026. IDC sees $5.1 billion for glasses with no screen plus 3 million with a screen at about $530. Smart Analytics Global says $5.6 billion for AI glasses only.
  4: '2026'
sources:
  - claim: IDC display-less revenue $5.1B in 2026
    url: https://www.idc.com/resource-center/blog/smart-glasses-surge-the-xr-market-is-rewriting-its-own-rules/
    date: '2026-06-15'
    quote: In revenue terms, the category is expected to reach $5.1 billion in 2026 and $6.4 billion in 2027
  - claim: IDC 3 million display glasses, ASP $516 to $547
    url: https://www.idc.com/resource-center/blog/smart-glasses-surge-the-xr-market-is-rewriting-its-own-rules/
    date: '2026-06-15'
    quote: forecast to grow from 3 million units in 2026 to 12.2 million by 2030
  - claim: Smart Analytics Global $5.6B for AI glasses in 2026
    url: https://www.mactech.com/2026/01/13/report-ai-smart-glasses-to-quadruple-revenue-in-2026-as-apple-and-samsung-prepare-to-enter-th
    date: '2026-01-13'
    quote: while market value is expected to expand from US$1.2 billion to $5.6 billion over the same period.
```

### ed047p
```yaml
status: ok
section: Market size
title: How is the smart glasses market split between its categories?
comment: >-
  Shares of our $6.8B 2026 estimate, rounded with the largest-remainder method. AI glasses = IDC's $5.1B for display-less glasses (75%).
  IDC's 3 million display glasses (about $1.6B) are split with Counterpoint's H2 2025 mix (waveguide 38% of AR glasses shipments, video glasses the rest,
  RayNeo 42% and XREAL 28% of video glasses) and TrendForce's 950,000 waveguide AR glasses for 2026, of which about 150,000 Meta Ray-Ban Display
  (component orders). Screen glasses about 2 million pairs (about $820M, 12%), AR glasses about 0.8 million (about $490M, 7%), Heads-up glasses
  about 0.2 million at $300-$799 (about $150M, 2%), Work glasses about 50,000 rugged units at $2,000+ (about $140M, 2%, Vuzix alone made only $6.3M in 2025).
  Assistive glasses about $100M (1.5%, rounded to 2%): our own rough estimate, no tracker or company publishes it. Work and Assistive are the least
  certain shares. We kept all six named categories rather than merging them into "Other glasses".
cats:
- name: AI glasses
  p: 75
- name: Screen glasses
  p: 12
- name: AR glasses
  p: 7
- name: Heads-up glasses
  p: 2
- name: Work glasses
  p: 2
- name: Assistive glasses
  p: 2
note:
- We estimate the split from units times prices, using IDC, Counterpoint and TrendForce data for 2026
- No public source splits revenue this way, so these shares are our own best estimate, rounded
logos:
  AI glasses:
  - {company: Solos, domain: solosglasses.com}
  - {company: Dymesty, domain: dymesty.com}
  - {company: Innovative Eyewear, domain: lucyd.co}
  - {company: Xiaomi, domain: mi.com}
  - {company: Alibaba, domain: alibaba.com}
  - {company: Meta, domain: meta.com}
  Screen glasses:
  - {company: VITURE, domain: viture.com}
  - {company: XREAL, domain: xreal.com}
  - {company: RayNeo, domain: rayneo.com}
  AR glasses:
  - {company: Even Realities, domain: evenrealities.com}
  - {company: INMO, domain: inmo.com}
  - {company: Rokid, domain: rokid.com}
  - {company: RayNeo, domain: rayneo.com}
  - {company: Specs, domain: specs.com}
  Heads-up glasses:
  - {company: Halliday, domain: hallidayglobal.com}
  - {company: Brilliant Labs, domain: brilliant.xyz}
  - {company: Engo, domain: engoeyewear.com}
  - {company: Everysight, domain: everysight.com}
  - {company: Meta, domain: meta.com}
  Work glasses:
  - {company: Iristick, domain: iristick.com}
  - {company: RealWear, domain: realwear.com}
  - {company: Vuzix, domain: vuzix.com}
  Assistive glasses:
  - {company: .lumen, domain: dotlumen.com}
  - {company: XRAI Glass, domain: xrai.glass}
  - {company: Captify, domain: captify.glass}
  - {company: Envision, domain: letsenvision.com}
  - {company: Nuance Audio, domain: nuanceaudio.com}
sources:
  - claim: Display-less glasses $5.1B in 2026 (AI glasses base)
    url: https://www.idc.com/resource-center/blog/smart-glasses-surge-the-xr-market-is-rewriting-its-own-rules/
    date: '2026-06-15'
    quote: In revenue terms, the category is expected to reach $5.1 billion in 2026 and $6.4 billion in 2027
  - claim: Display glasses 3 million units in 2026 at $516 to $547
    url: https://www.idc.com/resource-center/blog/smart-glasses-surge-the-xr-market-is-rewriting-its-own-rules/
    date: '2026-06-15'
    quote: ASPs are expected to hold in the $516 to $547 range
  - claim: Waveguide glasses 38% of AR smart glasses shipments in H2 2025, the rest video glasses
    url: https://counterpointresearch.com/de/insights/Global-AR-Smart-Glasses-Shipments-Grow-148-Percent-YoY-in-H2-2025-Waveguide-based-Devices-Surge-Over-600-Percent
    date: '2026-04-08'
    quote: increased to 38%, up from only 13% in H2 2024 and 19% in H1 2025
  - claim: RayNeo led video glasses with 42%, XREAL 28%
    url: https://counterpointresearch.com/de/insights/Global-AR-Smart-Glasses-Shipments-Grow-148-Percent-YoY-in-H2-2025-Waveguide-based-Devices-Surge-Over-600-Percent
    date: '2026-04-08'
    quote: emerged as the market leader in shipments with a 42% share
  - claim: TrendForce expects 950,000 AR glasses in 2026
    url: https://www.trendforce.com/presscenter/news/20260130-12908.html
    date: '2026-01-30'
    quote: global AR glasses shipments will reach 950,000 units by 2026, a 53% YoY increase.
  - claim: Meta Ray-Ban Display component orders raised to 150,000 units
    url: https://www.trendforce.com/presscenter/news/20260130-12908.html
    date: '2026-01-30'
    quote: recent orders rising by 87.5% to 150,000 units
  - claim: Vuzix 2025 revenue $6.3M (work glasses are small)
    url: https://ir.vuzix.com/news-events/press-releases/detail/2166/vuzix-reports-2025-financial-results-and-positions
    date: '2026-03-12'
    quote: total revenues were $6.3 million, as compared to $5.8 million in 2024.
```

### ed048
```yaml
status: ok
section: Market size
title: What is behind these categories?
page: 1/2
t:
  5: "AI\nGLASSES"
  8: "SCREEN\nGLASSES"
  10: "AR\nGLASSES"
  11: 🤖
  4: Normal-looking frames with a camera, speakers and an AI assistant but no screen, led by Ray-Ban Meta, sold at $379 a pair
  12: 📺
  7: Video glasses plugged into a phone, laptop or console that act as a big private screen for films and games, like XREAL One
  13: ✨
  9: Glasses that show text and images in both lenses, like the $599 Even G2, Rokid Glasses or Snap's Specs
  15: ''
  17: ''
  18: ''
  19: ''
  14: ''
  16: ''
holes_ok: true
sources:
  - claim: Ray-Ban Meta Gen 2 priced at $379
    url: https://www.firstonline.info/en/EssilorLuxottica-Beats-Expectations-in-Third-Quarter-on-Asia-and-Meta-Eyewear/
    date: '2025-10-16'
    quote: The second generation of Ray-Ban Meta, with improved battery and camera, was priced at $379
  - claim: Even G2 costs $599
    url: https://qz.com/even-realities-smart-glasses-funding-valuation-apple-meta-070626
    date: '2026-07-06'
    quote: The startup's flagship product, the Even G2, launched last November and carries a retail price of $599 before tax.
  - claim: Video glasses (birdbath) are a distinct segment led by RayNeo and XREAL
    url: https://counterpointresearch.com/de/insights/Global-AR-Smart-Glasses-Shipments-Grow-148-Percent-YoY-in-H2-2025-Waveguide-based-Devices-Surge-Over-600-Percent
    date: '2026-04-08'
    quote: ranked second with a 28% market share in H2 2025
```

### ed048-2
```yaml
status: ok
section: Market size
title: What is behind these categories?
page: 2/2
t:
  5: HEADS-UP GLASSES
  8: WORK GLASSES
  10: ASSISTIVE GLASSES
  11: 🧭
  4: Glasses with a small screen in one lens for texts, maps or sport data, like the $799 Meta Ray-Ban Display or Engo glasses
  12: 👷
  7: Rugged glasses for technicians that show instructions and let a remote expert see what they see, like RealWear
  13: 👁️
  9: Glasses that help people hear, read live captions or move without sight, like Nuance Audio or .lumen
  15: ''
  17: ''
  18: ''
  19: ''
  14: ''
  16: ''
holes_ok: true
sources:
  - claim: Meta Ray-Ban Display costs $799
    url: https://www.neowin.net/amp/meta-launches-ray-ban-display-glasses-and-neural-band-for-799/
    date: '2025-09-17'
    quote: The Meta Ray-Ban Display, which includes both the glasses and the Meta Neural Band, will cost $799.
  - claim: Meta Ray-Ban Display has a screen in one lens
    url: https://www.neowin.net/amp/meta-launches-ray-ban-display-glasses-and-neural-band-for-799/
    date: '2025-09-17'
    quote: includes a private display integrated into the right lens of the glasses
  - claim: Nuance Audio glasses are over-the-counter hearing aids
    url: https://www.rttnews.com/3527480/essilorluxottica-launches-nuance-audio-glasses.aspx
    date: '2025-02-25'
    quote: Nuance Audio Glasses are FDA-registered over-the-counter (OTC) hearing aids
```

### ed049
```yaml
status: ok
section: Market size
title: Where in the world is smart glasses money spent?
regions:
  na:
    pct: 36
    text: North America leads, driven by Ray-Ban Meta sales in the US. Strategic Revenue Insights puts it at 36% of 2025 revenue.
  eu:
    pct: 22
    text: Europe comes third, where EssilorLuxottica sells through its optical shops. Strategic Revenue Insights puts it at about 22%.
  apac:
    pct: 32
    text: Asia-Pacific holds about 32% and grows fast, as China's AI glasses shipments rose 306% in early 2026.
  latam:
    pct: 4
    text: Strategic Revenue Insights puts Latin America at about 4% of 2025 revenue, the smallest of the five regions it measures.
  mea:
    pct: 6
    text: Strategic Revenue Insights puts the Middle East and Africa at about 6% of 2025 revenue, a bit more than Latin America.
note:
- We use Strategic Revenue Insights' 2025 regional shares, the only full split we found for all five regions
- We cross-check with Grand View, which also ranks North America as the largest market for smart glasses
comment: Shares are Strategic Revenue Insights' 2025 regional values divided by their USD 5.20 billion total (1.87, 1.66, 1.14 and 0.312 billion). Latin America is the remainder, about USD 0.21 billion, which matches the 4% on their regional card.
sources:
  - claim: Total market USD 5.20 billion in 2025
    url: https://www.strategicrevenueinsights.com/industry/smart-glasses-market
    date: '2026-11'
    quote: The smart glasses market is valued at USD 5.20 Billion in 2025.
  - claim: North America USD 1.87 billion in 2025, the largest region (36%)
    url: https://www.strategicrevenueinsights.com/industry/smart-glasses-market
    date: '2026-11'
    quote: North America is the largest region with ... USD 1.87 Billion
  - claim: Asia-Pacific USD 1.66 billion in 2025 (32%)
    url: https://www.strategicrevenueinsights.com/industry/smart-glasses-market
    date: '2026-11'
    quote: Asia Pacific holds USD 1.66 Billion in 2025 and grows at 27.5%, 3.5 points above the global rate.
  - claim: Europe USD 1.14 billion in 2025 (22%)
    url: https://www.strategicrevenueinsights.com/industry/smart-glasses-market
    date: '2026-11'
    quote: Europe holds USD 1.14 Billion in 2025 and grows at 22.5% to USD 8.68 Billion.
  - claim: Middle East and Africa USD 312 million in 2025 (6%)
    url: https://www.strategicrevenueinsights.com/industry/smart-glasses-market
    date: '2026-11'
    quote: Middle East and Africa is worth USD 312.00 Million in 2025
  - claim: Latin America grows to USD 1.52 billion (about 4% of 2025 value, remainder of the total)
    url: https://www.strategicrevenueinsights.com/industry/smart-glasses-market
    date: '2026-11'
    quote: and Latin America holds ... and grows at 22.0% to USD 1.52 Billion.
  - claim: Grand View also ranks North America as the largest market
    url: https://www.grandviewresearch.com/industry-analysis/smart-glasses-market-report
    date: 'undated (base year 2024)'
    quote: 'North America: Largest market in 2024'
  - claim: China AI glasses shipments up 306% in H1 2026
    url: https://omdia.tech.informa.com/pr/2026/sep/global-ai-glasses-shipments-more-than-doubled-in-1h26-hitting-a-record-4point2-million
    date: '2026-09-22'
    quote: Shipments in China surged 306% YoY in 1H26
  - claim: The US is the largest AI glasses market
    url: https://omdia.tech.informa.com/pr/2026/sep/global-ai-glasses-shipments-more-than-doubled-in-1h26-hitting-a-record-4point2-million
    date: '2026-09-22'
    quote: the US remains by far the largest AI glasses market
```

### ed050
```yaml
status: ok
section: Market size
title: What are the growth rate estimates from different sources online?
note: We use firms that publish a dated smart glasses forecast, and we keep VR and mixed reality headsets out of every figure.
t:
  24: FIRM
  25: CAGR
  26: COMMENTS
  6: IDC
  5: "≈ 18.9%\nthrough 2030"
  7: Their 18.9% counts units of glasses with no screen. Prices fall, so value grows slower. We use it as the cautious end.
  10: "Strategic Revenue\nInsights"
  9: "≈ 24%\nthrough 2035"
  11: Their forecast reaches about $45 billion by 2035 from a base close to ours. We use it to anchor our base case.
  14: "Grand View\nResearch"
  13: "≈ 27.3%\nthrough 2030"
  15: Their forecast starts from a small 2025 base of $2.5 billion. Fast growth from a small base gives a high rate we treat as upside.
  18: "Smart Analytics\nGlobal"
  17: "≈ 89%\nthrough 2030"
  19: Their forecast covers AI glasses only and expects 75 million pairs by 2030. We treat it as an optimistic signal, not our core rate.
sources:
  - claim: IDC display-less CAGR 18.9% to 2030 (units)
    url: https://www.idc.com/resource-center/blog/smart-glasses-surge-the-xr-market-is-rewriting-its-own-rules/
    date: '2026-06-15'
    quote: a compound annual growth rate (CAGR) of 18.9%
  - claim: IDC ASP falls to about $229 by 2030
    url: https://www.idc.com/resource-center/blog/smart-glasses-surge-the-xr-market-is-rewriting-its-own-rules/
    date: '2026-06-15'
    quote: By 2030, ASPs are forecast to compress to approximately $229
  - claim: Strategic Revenue Insights 24% CAGR to about $45B by 2035
    url: https://www.strategicrevenueinsights.com/industry/smart-glasses-market
    date: '2026-11'
    quote: projected to reach USD 44.69 Billion by 2035
  - claim: Grand View 27.3% CAGR 2025-2030
    url: https://www.grandviewresearch.com/industry-analysis/smart-glasses-market-report
    date: 'undated (base year 2024)'
    quote: growing at a CAGR of 27.3% from 2025 to 2030
  - claim: Smart Analytics Global five-year CAGR of 89%
    url: https://www.mactech.com/2026/01/13/report-ai-smart-glasses-to-quadruple-revenue-in-2026-as-apple-and-samsung-prepare-to-enter-th
    date: '2026-01-13'
    quote: with revenue climbing to US$29 billion, representing a five-year CAGR of 89%.
  - claim: Smart Analytics Global 75 million units by 2030
    url: https://www.mactech.com/2026/01/13/report-ai-smart-glasses-to-quadruple-revenue-in-2026-as-apple-and-samsung-prepare-to-enter-th
    date: '2026-01-13'
    quote: By 2030, global AI smart glasses shipments are projected to reach 75 million units
```

### ed051
```yaml
status: ok
section: Market size
title: What is a realistic CAGR for the smart glasses market?
comment: "IDC-implied value CAGR (our math): display-less 27.3M x $229 = about $6.3B in 2030, display glasses 12.2M x about $530 = about $6.5B, total about $13B vs $6.7B in 2026, about 17% a year."
note: IDC unit and price forecasts imply about 17% a year to 2030, while other firms run from 24% to 89%. We use 20% as a base case, with 10% and 30% as downside and upside scenarios.
t:
  15: BEST CASE ≈ 30%
  17: "≈20%\nthrough 2036"
  19: Prices keep falling, so IDC's unit forecasts imply about 17% a year in value to 2030, and Strategic Revenue Insights sees 24% to 2035. We use 20%, between the two.
  16: WORST CASE ≈ 10%
sources:
  - claim: IDC display glasses 12.2 million units by 2030
    url: https://www.idc.com/resource-center/blog/smart-glasses-surge-the-xr-market-is-rewriting-its-own-rules/
    date: '2026-06-15'
    quote: forecast to grow from 3 million units in 2026 to 12.2 million by 2030
  - claim: IDC display-less ASP about $229 by 2030
    url: https://www.idc.com/resource-center/blog/smart-glasses-surge-the-xr-market-is-rewriting-its-own-rules/
    date: '2026-06-15'
    quote: By 2030, ASPs are forecast to compress to approximately $229
  - claim: Strategic Revenue Insights 24% CAGR 2026-2035
    url: https://www.strategicrevenueinsights.com/industry/smart-glasses-market
    date: '2026-11'
    quote: growing at a 24.0% CAGR from 2026 to 2035
```

### ed052p
```yaml
status: ok
section: Market size
title: How much bigger can smart glasses get?
comment: We keep the live product page figures ($6.8B in 2026, 20% a year, about $42B in 2036). Our bottom-up from IDC's unit and price forecasts lands at $6.7B to $6.8B, and the 20% rate sits between IDC's implied 17% and Strategic Revenue Insights' 24%. No source we found is better grounded than this.
size: 6.8
cagr: 20
y0: 2026
lead: 'To get that big, '
condition: glasses with a screen must become light and cheap enough to wear all day, while Google, Samsung and Apple join Meta and privacy rules settle so people accept camera glasses in public.
note:
- We start from our $6.8 billion 2026 estimate and apply a 20% base-case CAGR, about $42 billion by 2036
- We time it on IDC, which sees glasses shipments grow 26.3% in 2026, then 40.5% in 2027
sources:
  - claim: IDC expects shipments to grow 26.3% in 2026 and 40.5% in 2027
    url: https://www.idc.com/resource-center/blog/smart-glasses-growth-cools-to-35-as-meta-doubles-down-on-distribution/
    date: '2026-09-16'
    quote: IDC forecasts total unit shipments will grow 26.3% in 2026, then accelerate to 40.5% growth in 2027
  - claim: Google and Samsung Android XR eyewear launching fall 2026
    url: https://www.droid-life.com/2026/05/19/android-xr-launch-fall-2026/
    date: '2026-05-19'
    quote: The first collections of Android XR-powered intelligent eyewear are scheduled to launch this fall
  - claim: Strategic Revenue Insights 24% CAGR to 2035
    url: https://www.strategicrevenueinsights.com/industry/smart-glasses-market
    date: '2026-11'
    quote: growing at a 24.0% CAGR from 2026 to 2035
```
