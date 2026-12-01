### ed041
```yaml
status: ok
section: Market size
title: What counts as the space economy, and what doesn’t?
t:
  7: We define the space economy as products and services built to access, operate or use assets in space, or deliver satellite signals and data
  8: We include rockets, spacecraft, space hardware, ground systems, satellite data and connectivity, orbital services and lunar missions
  9: We exclude generic devices and software that merely use satellite feeds, agency operations and unrelated lines of diversified firms
note: We use a product-level boundary for addressable demand and a separate independently financed company screen for the startup universe.
comment: The product and startup boundaries are the report definitions, not external estimates.
sources:
- claim: Space market scope and estimate
  url: https://www.oecd.org/en/publications/the-space-economy-at-a-glance-2026_cbf9b240-en/full-report/executive-summary_a0f22eba.html
  date: 2026-09
  quote: Global space-related revenues are estimated at USD 550-600 billion in 2025, depending on scope
```

### ed042
```yaml
status: ok
section: Market size
title: What are the market size estimates from different sources online?
rows:
- firm: Novaspace
  value: $236B
  comment: Their narrower 2025 space market excludes much of the broader economic footprint. We use it as a direct-market comparison.
- firm: SIA / BryceTech
  value: $303B
  comment: Their 2025 commercial satellite revenue covers hardware, launch, services and ground equipment. It is our measurable proxy.
- firm: 'Global Market

    Insights'
  value: $462B
  comment: Their 2026 space economy estimate uses a wider industry definition and includes established firms. We use it as a cross-check.
- firm: 'Fortune Business

    Insights'
  value: $691B
  comment: Their 2026 estimate covers the full space economy, including broad infrastructure and downstream activity. It is not our startup total.
note:
- We compare published 2025 results and 2026 estimates, but the figures measure different product and buyer groups
- We use the narrower direct markets as anchors, not the full downstream economic footprint or company valuations
sources:
- claim: Novaspace narrower space market $236 billion in 2025, $323 billion in 2034
  url: https://nova.space/press-release/global-space-economy-reaches-626-billion-marking-a-new-phase-of-growth/
  date: '2026-01-29'
  quote: The space market is positioned to expand from $236 billion in 2025 to $323 billion in 2034
- claim: 2025 total space economy $429 billion, commercial satellite sector $303 billion
  url: https://sia.org/affordability-productivity-drive-historic-satellite-industry-growth-satellite-industry-association-releases-29th-annual-state-of-the-satellite-industry-report/
  date: '2026-05-13'
  quote: increasing to $303 billion
- claim: GMI 2026 estimate $462.4 billion and growth forecast approximately 7%
  url: https://www.gminsights.com/industry-analysis/space-economy-market
  date: 2026-09
  quote: projected to rise from USD 462.4 billion in 2026 to USD 851.8 billion by 2035, expanding at an approximately 7% CAGR
- claim: Fortune Business Insights 2026 and 2034 estimates, CAGR rounded to 6.6%
  url: https://www.fortunebusinessinsights.com/space-economy-market-117858
  date: '2026-11-02'
  quote: USD 691.36 billion in 2026 to USD 1154.55 billion by 2034
```

### ed043
```yaml
status: ok
section: Market size
title: Our own first-principles, bottom-up calculation of the market size
page: 1/2
t:
  21: We start with the satellite industry revenue groups from SIA
  16: We take the latest full-year commercial satellite sales reported for 2025
  15: We start with $105 billion in satellite services, such as data links
  14: We add $20 billion from the manufacture of commercial satellites
  9: We add $12 billion from commercially procured launches that carry satellites
  8: We add $165 billion in ground equipment, including receivers
  7: We use the unrounded figures behind those four reported revenue groups
  6: We get $303 billion in commercial satellite sales
  3: We keep that sum separate from the wider value created by space
  2: We exclude investment rounds and company sales from our revenue sum
  0: We treat the sum as an industry proxy, not a startup total
note: 'We sum the unrounded 2025 SIA industry segments: 105, 20.4, 12.4 and 165.2 billion dollars. The proxy includes some generic receiver hardware.'
comment: Exact eligible revenue cannot be isolated from public sector totals. Some out-of-scope receiver hardware remains and non-satellite markets are underrepresented.
sources:
- claim: 2025 satellite services revenue $105 billion
  url: https://sia.org/affordability-productivity-drive-historic-satellite-industry-growth-satellite-industry-association-releases-29th-annual-state-of-the-satellite-industry-report/
  date: '2026-05-13'
  quote: totaled $105.0 billion
- claim: 2025 satellite manufacturing revenue $20.4 billion
  url: https://sia.org/affordability-productivity-drive-historic-satellite-industry-growth-satellite-industry-association-releases-29th-annual-state-of-the-satellite-industry-report/
  date: '2026-05-13'
  quote: grew to $20.4 billion
- claim: 2025 launch revenue $12.4 billion, up 33% from 2024
  url: https://www.orbitalintel.org/satellites/state-of-the-satellite-industry-report/
  date: undated
  quote: Launch services demonstrated the fastest percentage growth, expanding from $9.3 billion to $12.4 billion, a 33.3 percent increase.
- claim: 2025 satellite ground segment $165.2 billion
  url: https://sia.org/affordability-productivity-drive-historic-satellite-industry-growth-satellite-industry-association-releases-29th-annual-state-of-the-satellite-industry-report/
  date: '2026-05-13'
  quote: $165.2 billion in 2025
- claim: 2025 total space economy $429 billion, commercial satellite sector $303 billion
  url: https://sia.org/affordability-productivity-drive-historic-satellite-industry-growth-satellite-industry-association-releases-29th-annual-state-of-the-satellite-industry-report/
  date: '2026-05-13'
  quote: increasing to $303 billion
```

### ed044
```yaml
status: ok
section: Market size
title: Our own first-principles, bottom-up calculation of the market size
page: 2/2
t:
  21: We use $303 billion in actual 2025 sales as our starting point
  16: We compare the narrower Novaspace direct space market at $236 billion in 2025
  15: We note that the broader SIA total of $429 billion is not our scope
  14: We use the published 5.5% broad space economy growth rate as a proxy
  9: We apply that rate for one year to estimate current commercial sector sales
  8: We multiply the 2025 total by 1.055 to project 2026 sales
  7: We obtain about $320 billion after rounding the projected result
  6: We avoid adding budgets, funding or indirect value
  3: We know this approach is an estimate, not a full census of sales
  2: We retain a rounded figure because the scope cannot be isolated
  0: We conclude that the commercial proxy is about $320 billion
note: We project the 2025 SIA commercial satellite total forward at the Novaspace broad-market CAGR. This is an approximate benchmark, not an audited startup revenue total.
comment: 'Calculation: 303 × 1.055 = 319.665 billion dollars. Rate transfer is an explicit assumption.'
sources:
- claim: 2025 total space economy $429 billion, commercial satellite sector $303 billion
  url: https://sia.org/affordability-productivity-drive-historic-satellite-industry-growth-satellite-industry-association-releases-29th-annual-state-of-the-satellite-industry-report/
  date: '2026-05-13'
  quote: increasing to $303 billion
- claim: 2025 overall space economy $429 billion
  url: https://sia.org/affordability-productivity-drive-historic-satellite-industry-growth-satellite-industry-association-releases-29th-annual-state-of-the-satellite-industry-report/
  date: '2026-05-13'
  quote: generating revenue of $429 billion.
- claim: Novaspace narrower space market $236 billion in 2025, $323 billion in 2034
  url: https://nova.space/press-release/global-space-economy-reaches-626-billion-marking-a-new-phase-of-growth/
  date: '2026-01-29'
  quote: The space market is positioned to expand from $236 billion in 2025 to $323 billion in 2034
- claim: Novaspace 2025-2034 space economy forecast, 5.5% CAGR
  url: https://nova.space/press-release/global-space-economy-reaches-626-billion-marking-a-new-phase-of-growth/
  date: '2026-01-29'
  quote: positioned to expand from $626.4 billion in 2025 to $1.01 trillion by 2034, a significant 5.5% CAGR.
```

### ed045
```yaml
status: ok
section: Market size
title: How much is the space economy worth today?
t:
  6: $320B
  8: We estimate about $320 billion in 2026 using the SIA commercial satellite total and a published growth forecast. This is a direct-industry proxy, not the revenue of eligible startups alone.
  4: '2026'
note: We project SIA’s 2025 commercial satellite total at Novaspace’s 5.5% forecast growth rate. Some included ground equipment is outside our exact product screen.
comment: Approximate addressable-industry benchmark. Exact eligible-product revenue is unavailable.
sources:
- claim: 2025 total space economy $429 billion, commercial satellite sector $303 billion
  url: https://sia.org/affordability-productivity-drive-historic-satellite-industry-growth-satellite-industry-association-releases-29th-annual-state-of-the-satellite-industry-report/
  date: '2026-05-13'
  quote: increasing to $303 billion
- claim: Novaspace 2025-2034 space economy forecast, 5.5% CAGR
  url: https://nova.space/press-release/global-space-economy-reaches-626-billion-marking-a-new-phase-of-growth/
  date: '2026-01-29'
  quote: positioned to expand from $626.4 billion in 2025 to $1.01 trillion by 2034, a significant 5.5% CAGR.
```

### ed047p
```yaml
status: ok
section: Market size
title: How is the space economy split between its categories?
cats:
- name: Ground equipment
  p: 54.5
- name: Satellite services
  p: 34.7
- name: Launch and spacecraft
  p: 10.8
note:
- We group the four SIA revenue sectors into three buckets using the 2025 commercial satellite total
- We show sector revenue shares, not the split of the eight company categories in our startup universe
comment: The fixed three-bucket chart cannot show the eight database categories. Shares are calculated as 165.2 / 303, 105 / 303, and 32.8 / 303.
sources:
- claim: 2025 satellite ground segment $165.2 billion
  url: https://sia.org/affordability-productivity-drive-historic-satellite-industry-growth-satellite-industry-association-releases-29th-annual-state-of-the-satellite-industry-report/
  date: '2026-05-13'
  quote: $165.2 billion in 2025
- claim: 2025 satellite services revenue $105 billion
  url: https://sia.org/affordability-productivity-drive-historic-satellite-industry-growth-satellite-industry-association-releases-29th-annual-state-of-the-satellite-industry-report/
  date: '2026-05-13'
  quote: totaled $105.0 billion
- claim: 2025 satellite manufacturing revenue $20.4 billion
  url: https://sia.org/affordability-productivity-drive-historic-satellite-industry-growth-satellite-industry-association-releases-29th-annual-state-of-the-satellite-industry-report/
  date: '2026-05-13'
  quote: grew to $20.4 billion
- claim: 2025 launch revenue $12.4 billion, up 33% from 2024
  url: https://www.orbitalintel.org/satellites/state-of-the-satellite-industry-report/
  date: undated
  quote: Launch services demonstrated the fastest percentage growth, expanding from $9.3 billion to $12.4 billion, a 33.3 percent increase.
- claim: 2025 total space economy $429 billion, commercial satellite sector $303 billion
  url: https://sia.org/affordability-productivity-drive-historic-satellite-industry-growth-satellite-industry-association-releases-29th-annual-state-of-the-satellite-industry-report/
  date: '2026-05-13'
  quote: increasing to $303 billion
```

### ed048
```yaml
status: ok
section: Market size
title: What is behind these categories?
holes_ok: true
t:
  5: GROUND EQUIPMENT
  8: SATELLITE SERVICES
  10: LAUNCH AND SPACECRAFT
  11: 📡
  4: Ground equipment includes the antennas, terminals, receiver hardware and networks that connect satellites to their users
  12: 🛰️
  7: Satellite services cover the sale of communication links, broadcast capacity, broadband connections and remote sensing data
  9: Launch and manufacturing include the rockets that carry satellites into orbit and the work of building spacecraft
  15: ''
  17: ''
  18: ''
  19: ''
  14: ''
  16: ''
note: We describe the three aggregated SIA revenue buckets used in the preceding chart.
comment: Launch and spacecraft groups satellite manufacturing and launch services, matching the preceding chart.
sources:
- claim: 2025 satellite ground segment $165.2 billion
  url: https://sia.org/affordability-productivity-drive-historic-satellite-industry-growth-satellite-industry-association-releases-29th-annual-state-of-the-satellite-industry-report/
  date: '2026-05-13'
  quote: $165.2 billion in 2025
- claim: 2025 satellite services revenue $105 billion
  url: https://sia.org/affordability-productivity-drive-historic-satellite-industry-growth-satellite-industry-association-releases-29th-annual-state-of-the-satellite-industry-report/
  date: '2026-05-13'
  quote: totaled $105.0 billion
- claim: 2025 launch revenue $12.4 billion, up 33% from 2024
  url: https://www.orbitalintel.org/satellites/state-of-the-satellite-industry-report/
  date: undated
  quote: Launch services demonstrated the fastest percentage growth, expanding from $9.3 billion to $12.4 billion, a 33.3 percent increase.
- claim: 2025 satellite manufacturing revenue $20.4 billion
  url: https://sia.org/affordability-productivity-drive-historic-satellite-industry-growth-satellite-industry-association-releases-29th-annual-state-of-the-satellite-industry-report/
  date: '2026-05-13'
  quote: grew to $20.4 billion
```

### ed049
```yaml
status: no_data
section: Market size
title: Where in the world is space economy money spent?
comment: No consistent current five-region revenue breakdown for the defined direct-product scope was verified. Investment location and broad market forecasts are not equivalent to customer spending.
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
  6: "Novaspace\n\n(Paris)"
  5: '≈ 5.5%

    through 2034'
  7: They forecast the broader economy, including space-enabled activity. We use their rate as a cautious reference for growth.
  10: 'Global Market

    Insights'
  9: '≈ 7%

    through 2035'
  11: Their forecast covers the wider space industry. We use it as a check for our base case, not a direct startup forecast.
  14: 'Fortune Business

    Insights'
  13: '≈ 6.6%

    through 2034'
  15: Their estimate includes upstream and downstream space activity and government demand. It provides a second middle-range forecast.
  18: 'Business Research

    Company'
  17: '≈ 8.4%

    through 2030'
  19: Their forecast expects satellite communications and reusable rockets to lift industry sales. We treat it as a stronger growth case.
note: We compare published market-wide revenue forecasts rather than funding growth or valuation changes. None isolates eligible startup products.
sources:
- claim: Novaspace 2025-2034 space economy forecast, 5.5% CAGR
  url: https://nova.space/press-release/global-space-economy-reaches-626-billion-marking-a-new-phase-of-growth/
  date: '2026-01-29'
  quote: positioned to expand from $626.4 billion in 2025 to $1.01 trillion by 2034, a significant 5.5% CAGR.
- claim: GMI 2026 estimate $462.4 billion and growth forecast approximately 7%
  url: https://www.gminsights.com/industry-analysis/space-economy-market
  date: 2026-09
  quote: projected to rise from USD 462.4 billion in 2026 to USD 851.8 billion by 2035, expanding at an approximately 7% CAGR
- claim: Fortune Business Insights 2026 and 2034 estimates, CAGR rounded to 6.6%
  url: https://www.fortunebusinessinsights.com/space-economy-market-117858
  date: '2026-11-02'
  quote: USD 691.36 billion in 2026 to USD 1154.55 billion by 2034
- claim: TBRC forecast to 2030, 8.4%
  url: https://www.thebusinessresearchcompany.com/report/space-economy-market-report
  date: 2026-09
  quote: It will grow to $646.60 billion in 2030 at a compound annual growth rate (CAGR) of 8.4%.
```

### ed051
```yaml
status: ok
section: Market size
title: What is a realistic CAGR for the space economy?
t:
  15: BEST CASE ≈ 9%
  17: '≈ 6%

    through 2034'
  19: Market forecasts cluster around mid-single-digit to high-single-digit growth. We use 6% as a base case, with faster growth if new space services scale widely.
  16: WORST CASE ≈ 3%
note: We use a 6% directional base case, with 3% and 9% scenarios. Novaspace’s narrower direct market grows more slowly than its broad economy forecast.
comment: Scenario rates are our assumptions, not quoted consensus forecasts.
sources:
- claim: Novaspace 2025-2034 space economy forecast, 5.5% CAGR
  url: https://nova.space/press-release/global-space-economy-reaches-626-billion-marking-a-new-phase-of-growth/
  date: '2026-01-29'
  quote: positioned to expand from $626.4 billion in 2025 to $1.01 trillion by 2034, a significant 5.5% CAGR.
- claim: Novaspace narrower space market $236 billion in 2025, $323 billion in 2034
  url: https://nova.space/press-release/global-space-economy-reaches-626-billion-marking-a-new-phase-of-growth/
  date: '2026-01-29'
  quote: The space market is positioned to expand from $236 billion in 2025 to $323 billion in 2034
- claim: GMI 2026 estimate $462.4 billion and growth forecast approximately 7%
  url: https://www.gminsights.com/industry-analysis/space-economy-market
  date: 2026-09
  quote: projected to rise from USD 462.4 billion in 2026 to USD 851.8 billion by 2035, expanding at an approximately 7% CAGR
- claim: Fortune Business Insights 2026 and 2034 estimates, CAGR rounded to 6.6%
  url: https://www.fortunebusinessinsights.com/space-economy-market-117858
  date: '2026-11-02'
  quote: USD 691.36 billion in 2026 to USD 1154.55 billion by 2034
- claim: TBRC forecast to 2030, 8.4%
  url: https://www.thebusinessresearchcompany.com/report/space-economy-market-report
  date: 2026-09
  quote: It will grow to $646.60 billion in 2030 at a compound annual growth rate (CAGR) of 8.4%.
```

