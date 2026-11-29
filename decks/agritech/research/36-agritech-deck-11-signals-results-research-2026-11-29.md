# AgriTech | Extra slide research

Research date: November 29, 2026. Ranked by total score. 11 retained candidates, including seven Market opportunity candidates. Values preceded by `>` are reported lower bounds. Estimates and calculations are identified in notes. The target of 12–20 candidates was not reached rather than padding the selection. Funding-round formats were excluded as requested.

## 01 | 20/20

```yaml
format: icon-grid
title: One in five New Zealand dairy cows now wears a Halter collar
chapter: Market opportunity
why_it_matters: Virtual fencing is already a mainstream purchase in a major dairy market. Farmer referrals are helping a young technology spread without requiring physical fences.
data:
  - {label: New Zealand dairy cows wearing Halter collars, value: 21, unit: '%', date: '2026-11-16'}
  - {label: Other New Zealand dairy cows, value: 79, unit: '%', date: '2026-11-16'}
fresh: {period: total, end: '2026-11'}
note: We use the November 16, 2026 Farmers Weekly report based on Halter's disclosed milestone of 1 million cows out of a national herd of 4.72 million. The remaining share is calculated as 100% minus the rounded 21% penetration rate.
scores: {surprise: 5, importance: 5, clarity: 5, durability: 5}
sources:
  - {claim: Current national dairy herd penetration, url: 'https://www.farmersweekly.co.nz/news/halter-collars-now-on-one-million-nz-dairy-cows/', date: '2026-11-16', quote: 'Halter collars are now worn by 1 million New Zealand dairy cows, representing around 21% of the national herd'}
```

## 02 | 19/20

```yaml
format: key-trend
title: India has created 110 million digital farmer IDs
chapter: Market opportunity
why_it_matters: India is rapidly building digital infrastructure for farmer-facing products at national scale. Verified identities can make agricultural credit, insurance and public services easier to deliver.
data:
  - {label: Aug 2025, value: 70.45, unit: million farmer IDs, date: '2025-08-04'}
  - {label: Feb 2026, value: '>84.8', unit: million farmer IDs, date: '2026-02-04'}
  - {label: Jul 2026, value: '>101.8', unit: million farmer IDs, date: '2026-07-20'}
  - {label: Oct 2026, value: 110, unit: million farmer IDs, date: '2026-10-23'}
fresh: {period: total, end: '2026-10'}
note: We use India's Ministry of Agriculture progress releases from August 2025 to October 2026, converting crore to millions. The cumulative count grew approximately 1.56x and reached the March 2027 target early; IDs are not commercial software customers.
scores: {surprise: 4, importance: 5, clarity: 5, durability: 5}
sources:
  - {claim: August 2025 baseline, url: 'https://www.pib.gov.in/PressReleasePage.aspx?PRID=2154178&lang=2&reg=48', date: '2025-08', quote: 'As of 04.08.2025, a total of 7,04,49,809 Farmer IDs have been generated.'}
  - {claim: February 2026 milestone, url: 'https://www.pib.gov.in/PressReleasePage.aspx?PRID=2225978&lang=1&reg=3', date: '2026-02', quote: 'As of 04.02.2026, more than 8.48 Crore Farmer IDs have been generated across the country.'}
  - {claim: July 2026 milestone, url: 'https://www.pib.gov.in/PressReleasePage.aspx?PRID=2289025&lang=1&reg=3', date: '2026-07', quote: 'As of 20th July, 2026, more than 10.18 Crore Farmer IDs have been created'}
  - {claim: October 2026 milestone, url: 'https://www.pib.gov.in/PressReleasePage.aspx?PRID=2327905&lang=1&reg=48', date: '2026-10-24', quote: 'the creation of 11 crore Farmer IDs was successfully completed by the night of October 23.'}
```

## 03 | 19/20

```yaml
format: fallen-star
title: Local Bounti trades more than 99% below its peak
chapter: Startup killers
why_it_matters: Public investors have largely erased the indoor farming company's original valuation premium. Controlled growing technology does not eliminate the capital intensity and operating risks of growing food.
data:
  - {label: Peak daily close, value: 138.06, unit: USD per share, date: '2021-11-24'}
  - {label: Latest daily close, value: 0.75, unit: USD per share, date: '2026-11-27'}
  - {label: Peak-to-current decline, value: 99.46, unit: '%', date: '2026-11-27'}
fresh: {period: month, end: '2026-11'}
note: We compare split-adjusted daily closing prices from Macrotrends and Quiver Quantitative, with the peak independently corroborated by Quotelinks. The calculated decline is 1 minus 0.75 divided by 138.06; show only the two share-price bars and use the decline as an annotation.
scores: {surprise: 5, importance: 5, clarity: 5, durability: 4}
sources:
  - {claim: Split-adjusted historical closing peak, url: 'https://www.macrotrends.net/stocks/charts/LOCL/local-bounti/stock-price-history', date: '2026-08-07', quote: 'The all-time high Local Bounti stock closing price was 138.06 on November 24, 2021.'}
  - {claim: Latest closing price, url: 'https://www.quiverquant.com/stock/LOCL/historical-prices/', date: '2026-11-27', quote: 'Local Bounti Corporation (LOCL) closed at $0.7500 on November 27, 2026.'}
  - {claim: Independent peak confirmation, url: 'https://www.quotelinks.com/chart/locl.html', date: '2026-10-16', quote: 'The highest closing price for LOCL was $138.06 on November 24, 2021 (adjusted for stock splits).'}
```

## 04 | 19/20

```yaml
format: key-trend
title: Bacterial inoculants now reach 8.9M hectares of Brazil's second corn crop
chapter: Market opportunity
why_it_matters: Biological crop nutrition is moving into large-scale commodity farming. Adoption across Brazil's second corn crop demonstrates that microbial inputs can reach millions of hectares beyond specialty crops.
data:
  - {label: 2020/21 season, value: 3.3742, unit: million hectares treated, date: '2021'}
  - {label: 2021/22 season, value: 5.239, unit: million hectares treated, date: '2022'}
  - {label: 2023/24 season, value: 7.5956, unit: million hectares treated, date: '2024'}
  - {label: 2024/25 season, value: 6.9892, unit: million hectares treated, date: '2025'}
  - {label: 2025/26 season, value: 8.9098, unit: million hectares treated, date: '2026'}
fresh: {period: year, end: '2026-07'}
note: We use the Kynetec FarmTrak 2026 series for Azospirillum brasilense inoculants on Brazil's second maize crop, reported in an October 2026 peer-reviewed study. The treated area increased 2.64x from the 2020/21 season; the 2026 crop-season end month is approximate.
scores: {surprise: 5, importance: 5, clarity: 4, durability: 5}
sources:
  - {claim: Baseline and next season, url: 'https://link.springer.com/article/10.1007/s42729-026-03647-1', date: '2026-10', quote: 'from 3,374.2 to 5,239.0 thousand hectares in second crop'}
  - {claim: Subsequent seasons, url: 'https://link.springer.com/article/10.1007/s42729-026-03647-1', date: '2026-10', quote: '7,595.6 thousand hectares in 2023/24 before receding to 6,989.2 thousand hectares in 2024/25.'}
  - {claim: Latest season, url: 'https://link.springer.com/article/10.1007/s42729-026-03647-1', date: '2026-10', quote: '8,909.8 thousand hectares in second crop'}
```

## 05 | 18/20

```yaml
format: country-gap
title: French farmers adopt AgriTech at over twice Spain's rate
chapter: Tech and infra
why_it_matters: Neighboring markets can have very different levels of technology readiness. Product positioning, sales channels and customer education need to reflect local adoption rather than a single European average.
data:
  - {label: France, value: 65, unit: '% of surveyed farmers', date: '2026-07'}
  - {label: Germany, value: 50, unit: '% of surveyed farmers', date: '2026-07'}
  - {label: Spain, value: 27, unit: '% of surveyed farmers', date: '2026-07'}
fresh: {period: half, end: '2026-07'}
note: We use McKinsey's 2026 Global Farmer Insights survey, fielded April to July and published in September, with a November Europe analysis. Adoption means use of at least one agricultural technology, and the France-to-Spain ratio is approximately 2.41x.
scores: {surprise: 4, importance: 5, clarity: 5, durability: 4}
sources:
  - {claim: France and Germany adoption, url: 'https://www.mckinsey.com/industries/energy-and-materials/our-insights/blog/global-farmer-insights-2026-a-closer-look-at-europe', date: '2026-11', quote: 'Adoption is highest in France, at 65 percent, followed by Germany, at 50 percent.'}
  - {claim: Spain adoption, url: 'https://www.mckinsey.com/industries/energy-and-materials/our-insights/blog/global-farmer-insights-2026-a-closer-look-at-europe', date: '2026-11', quote: 'Spain is at an earlier stage, with 27 percent of farmers reporting agtech use.'}
  - {claim: Survey period and scope, url: 'https://www.mckinsey.com/industries/agriculture/our-insights/global-farmer-insights', date: '2026-09-08', quote: 'This edition of the survey gathered responses from 5,500 farmers across ten countries.'}
```

## 06 | 18/20

```yaml
format: kpi-trio
title: DJI has deployed more than 600,000 agricultural drones
chapter: Market opportunity
why_it_matters: Agricultural drones have become a commercial equipment category with a large installed base. A worldwide service network makes the technology easier to maintain and distribute at scale.
data:
  - {label: Agricultural drones deployed globally, value: '>600000', unit: drones, date: '2025-12-31'}
  - {label: Service and repair centers, value: 3500, unit: centers, date: '2025-12-31'}
  - {label: Geographic reach, value: '>100', unit: countries and regions, date: '2025-12-31'}
fresh: {period: total, end: '2025-12'}
note: We use DJI's April 2026 industry report announcement for the cumulative installed base and service ecosystem at year-end 2025. DJI reported approximately 400,000 drones in use at year-end 2024, implying roughly 50% growth; these are company-reported figures, not audited sales.
scores: {surprise: 4, importance: 5, clarity: 5, durability: 4}
sources:
  - {claim: Deployment and geographic coverage, url: 'https://www.dji.com/media-center/announcements/dji-global-adoption-51mt-saves-410mts-farmers', date: '2026-04-29', quote: 'over 600,000 DJI Agricultural Drones Now Deployed in 100+ Countries and regions.'}
  - {claim: Service network, url: 'https://www.dji.com/media-center/announcements/dji-global-adoption-51mt-saves-410mts-farmers', date: '2026-04-29', quote: '3,500 service and repair centers worldwide'}
  - {claim: Prior-year installed base, url: 'https://www.dji.com/media-center/announcements/dji-agricultural-annual-report-2025', date: '2025-05-06', quote: 'At the end of 2024, 400,000 DJI Agriculture drones were estimated to be in use globally'}
```

## 07 | 18/20

```yaml
format: profit-gap
title: Local Bounti still loses $1.07 from operations per $1 of sales
chapter: Value creation
why_it_matters: Better crop yields and higher sales do not automatically deliver operating profitability. Controlled-environment growers must cover substantial overhead and production expenses even after facilities begin generating revenue.
data:
  - {label: First nine months of 2025, value: -1.38, unit: USD operating result per USD of sales, date: '2025-09-30'}
  - {label: First nine months of 2026, value: -1.07, unit: USD operating result per USD of sales, date: '2026-09-30'}
fresh: {period: quarter, end: '2026-09'}
note: We divide GAAP loss from operations by sales for the comparable nine-month periods in Local Bounti's November 2026 SEC filing: -49.405/35.908 and -42.423/39.565, in millions of dollars. These are operating losses, not net losses or adjusted EBITDA.
scores: {surprise: 4, importance: 5, clarity: 5, durability: 4}
sources:
  - {claim: Nine-month sales, url: 'https://www.sec.gov/Archives/edgar/data/1840780/000162828026075497/earningsrelease-20260930.htm', date: '2026-11-23', quote: 'Sales | $ | 12,378 | $ | 12,200 | $ | 39,565 | $ | 35,908'}
  - {claim: Nine-month GAAP operating losses, url: 'https://www.sec.gov/Archives/edgar/data/1840780/000162828026075561/locl-20260930.htm', date: '2026-11-23', quote: 'Loss from operations | (14,541) | (18,221) | (42,423) | (49,405)'}
```

## 08 | 17/20

```yaml
format: icon-grid
title: 17% of surveyed farmers already use generative AI for farm tasks
chapter: Market opportunity
why_it_matters: Farmers are testing generative AI much faster than many hardware-dependent technologies can spread. This creates an opening for specialized assistants that solve real farm workflows, although willingness to pay remains limited.
data:
  - {label: Farmers using generative AI for farm tasks, value: 17, unit: '% of surveyed farmers', date: '2026-07'}
  - {label: Farmers not using generative AI for farm tasks, value: 83, unit: '% of surveyed farmers', date: '2026-07'}
fresh: {period: half, end: '2026-07'}
note: We use McKinsey's 2026 survey of 5,500 farmers in ten countries, fielded April to July 2026. The complement is calculated as 100 minus 17; general-purpose AI tools may be included and use does not imply a paid AgriTech subscription.
scores: {surprise: 4, importance: 4, clarity: 5, durability: 4}
sources:
  - {claim: Generative AI usage, url: 'https://www.mckinsey.com/industries/agriculture/our-insights/global-farmer-insights?trk=public_post_comment-text', date: '2026-09-08', quote: 'Already, 17 percent use gen AI for farm-related tasks, although only 4 percent are paying for solutions'}
```

## 09 | 17/20

```yaml
format: deal-timeline
title: Farm technology buyers are assembling broader platforms
chapter: Market opportunity
why_it_matters: Recent acquisitions show strategic buyers actively combining agricultural data, automation and crop protection capabilities. Founders building specialized products have potential exit routes through equipment groups and other AgriTech platforms.
data:
  - {label: BASF acquires AgBiTech, value: 1, unit: acquisition, date: '2026-03-31'}
  - {label: CropX acquires SCIO, value: 1, unit: acquisition, date: '2026-08-26'}
  - {label: Source.ag acquires Optimal, value: 1, unit: acquisition, date: '2026-10-09'}
  - {label: Deere acquires Orchard AI, value: 1, unit: acquisition, date: '2026-11-19'}
  - {label: StoneX acquires GrainFox, value: 1, unit: acquisition, date: '2026-11-23'}
fresh: {period: month, end: '2026-11'}
note: We use five buyer announcements dated March through November 2026, including four in the final four months of the period. Dates are acquisition announcements or the stated closing date; prices are undisclosed and this is an illustrative timeline, not a claim that total industry acquisitions increased.
scores: {surprise: 4, importance: 5, clarity: 4, durability: 4}
sources:
  - {claim: Biological insect control acquisition closed, url: 'https://www.basf.com/global/en/media/news-releases/2026/03/p-26-029', date: '2026-04-01', quote: 'On March 31, 2026, BASF Agricultural Solutions successfully closed its acquisition of AgBiTech.'}
  - {claim: Crop-quality sensing acquisition, url: 'https://cropx.com/cropx-acquires-scio/', date: '2026-08-26', quote: 'announced today the acquisition of SCIO, a global leader in portable near-infrared (NIR) spectroscopy for agriculture and the food industry.'}
  - {claim: Greenhouse AI acquisition, url: 'https://www.source.ag/news/press-release', date: '2026-10-09', quote: 'Source.ag acquires Optimal, the London AI startup that puts greenhouses on autopilot'}
  - {claim: Specialty crop intelligence acquisition, url: 'https://www.deere.com/en-us/john-deere-news/john-deere-acquires-orchard-ai', date: '2026-11-19', quote: 'announced today the acquisition of Orchard Robotics, which operates as Orchard AI'}
  - {claim: Farmer-facing grain management and marketing tools acquisition, url: 'https://www.stonex.com/en-us/media-room/press-releases/stonex-group-inc-acquires-grainfox-expanding-agricultural-technology-and-market-intelligence-capabilities/', date: '2026-11-23', quote: 'today announced the acquisition of GrainFox Corp. (“GrainFox”), a Canadian agricultural technology and grain marketing platform.'}
```

## 10 | 17/20

```yaml
format: kpi-trio
title: Source.ag's AI now runs in more than 500 greenhouses
chapter: Market opportunity
why_it_matters: Greenhouse AI is scaling across existing commercial farms rather than requiring new growing facilities. Large growers are buying software that can monitor crops, forecast harvests and automate irrigation.
data:
  - {label: Commercial greenhouses using Source, value: '>500', unit: greenhouses, date: '2026-10-09'}
  - {label: Geographic coverage, value: 25, unit: countries, date: '2026-10-09'}
  - {label: Customers among world's largest high-tech growers, value: 13, unit: growers out of 25, date: '2026-10-09'}
fresh: {period: total, end: '2026-10'}
note: We use Source.ag's October 2026 acquisition announcement and companion product page for its reported commercial reach. Its March 2025 release reported more than 300 commercial greenhouses in 19 countries; rounded lower bounds do not establish an exact growth rate, and the 500 greenhouses are not all autonomously climate-controlled.
scores: {surprise: 4, importance: 4, clarity: 5, durability: 4}
sources:
  - {claim: Current greenhouse and country footprint, url: 'https://www.source.ag/optimal', date: '2026-10', quote: 'Now it joins Source, already running in more than 500 greenhouses in 25 countries.'}
  - {claim: Largest grower coverage, url: 'https://www.source.ag/optimal', date: '2026-10', quote: 'works with 13 of the world’s 25 largest high-tech growers.'}
  - {claim: Earlier commercial footprint, url: 'https://www.source.ag/news/source-ag-launches-new-product-tiers-to-accelerate-ai-adoption-in-greenhouse-operations', date: '2025-03-11', quote: 'more than 300 commercial greenhouses covering over 1800 hectares in 19 countries rely on Source.ag’s AI solutions'}
```

## 11 | 16/20

```yaml
format: rules-wave
title: Brazil approved a record 162 biological crop inputs in 2025
chapter: Market challenges
why_it_matters: Brazil is expanding the number of products that can legally compete in biological crop protection. Registration creates market access, but it also increases competition and does not guarantee farmer purchases.
data:
  - {label: '2022', value: 136, unit: product registrations, date: '2022-12', story: 57 low-risk biological and 79 organic-approved products}
  - {label: '2023', value: 90, unit: product registrations, date: '2023-12', story: 55 low-risk biological and 35 organic-approved products}
  - {label: '2024', value: 106, unit: product registrations, date: '2024-12', story: 52 low-risk biological and 54 organic-approved products}
  - {label: '2025', value: 162, unit: product registrations, date: '2025-12', story: 87 low-risk biological and 75 organic-approved products}
fresh: {period: year, end: '2025-12'}
note: We sum the low-risk biological and organic-approved registration categories in AllierBrasil's table adapted from MAPA, and cross-check the 2025 total against the ministry's January 2026 report. This is a historical regulatory series, not a current-year momentum claim; the final year increased approximately 53% versus 2024.
scores: {surprise: 4, importance: 4, clarity: 4, durability: 4}
sources:
  - {claim: Comparable yearly counts of low-risk biological products, url: 'https://fliphtml5.com/mixdz/rbaa/', date: '2026-03', quote: 'Biological (low risk) 41 57 55 52 87'}
  - {claim: Comparable yearly counts of organic-approved products, url: 'https://fliphtml5.com/mixdz/rbaa/', date: '2026-03', quote: 'Approved for Organic Agriculture 51 79 35 54 75'}
  - {claim: Official confirmation of record total, url: 'https://revistacultivar.com/news/Bio-input-registrations-will-reach-a-historic-record-in-2025.', date: '2026-01-06', quote: '162 products classified as bio-inputs, the highest number ever recorded in the country'}
```

## Screening limitations

The retained formats are key-trend, rules-wave, country-gap, fallen-star, profit-gap, kpi-trio, deal-timeline and icon-grid. The following formats have no retained candidate in this pass: funnel, waiting-line, incident-count, announced-vs-built, idle-capacity, promise-tracker, lobbying-spend, cost-threshold, penetration-curve, adoption-race, earnings-mentions, real-world-vs-funding, incumbent-crash, challenger, dominance, contract-share, multiple-gap, revenue-per-head, dollar-split, single-customer, forecast-gap, value-ladder and funding-event. Not every rejected format received an equally exhaustive search; these are not findings that no qualifying case exists. In particular, funding-based comparisons need the internal database; dated competitor milestones, comparable forecast definitions, and independently documented utilization or backlog figures need further evidence. No Google search-volume trends or funding round candidates are included. Financial filing and table quotes are exact row excerpts with whitespace normalized; some other source quotes are short verbatim excerpts rather than whole sentences. Some sources expose only the publication month, which is preserved rather than inventing a precise date.
