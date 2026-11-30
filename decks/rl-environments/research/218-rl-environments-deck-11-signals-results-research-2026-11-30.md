# RL Environments | Signal research

Research date: 2026-11-30. Ranked by total score (out of 20); ties favor direct market evidence. 10 candidates, including 6 Market opportunity candidates (one is an indirect demand signal). Broad data suppliers are included under the brief's star-test override; their company-level sales and payouts must not be described as RL-environment-only revenue. No funding-round research or Google Trends data is used.

## 01 | 20/20

```yaml
format: key-trend
title: Mercor's gross revenue run rate quadrupled to $2B
chapter: Market opportunity
why_it_matters: Demand for expert training data and environments is scaling at extraordinary speed. Mercor's gross sales include contractor payments and other services, so the figures demonstrate supplier demand rather than the size of the environment market.
data:
  - {label: Sep 2025, value: $500M, unit: annualized gross revenue, date: '2025-09'}
  - {label: Early 2026, value: $1B, unit: annualized gross revenue, date: '2026-04'}
  - {label: Jun 2026, value: $2B, unit: annualized gross revenue, date: '2026-06'}
note: We use The Information's April 9 and July 6 reporting on monthly gross revenue annualized, rounding reported lower bounds to their stated milestones. The early-2026 milestone was reported in April, not necessarily reached that month; these are not audited annual sales.
fresh: {period: month, end: '2026-06'}
scores: {surprise: 5, importance: 5, clarity: 5, durability: 5}
sources:
  - {claim: September and early-2026 milestones, url: 'https://www.theinformation.com/briefings/exclusive-mercor-hit-1-billion-annualized-revenue-breach/', date: '2026-04-09', quote: 'Mercor hit over $1 billion in annualized gross revenue earlier this year, up from a $500 million pace in September 2025'}
  - {claim: June milestone, url: 'https://www.theinformation.com/briefings/exclusive-mercor-hit-2-billion-gross-annualized-revenue', date: '2026-07-06', quote: 'Mercor hit over $2 billion in gross revenue run rate in June, double its pace earlier this year'}
```

Check: 4x growth using rounded milestones. Qualifies. June is within the specified six-month window.

## 02 | 20/20

```yaml
format: funnel
title: Only 32,079 of 805,598 coding candidates became executable tasks
chapter: Market challenges
why_it_matters: Raw software repositories are plentiful, but reliable interactive training tasks are scarce. Environment suppliers that automate setup, validation and test design can remove a costly bottleneck.
data:
  - {label: Pull requests linked to issues and tests, value: 805598, unit: candidates, date: '2026-02'}
  - {label: After repository filtering, value: 583809, unit: candidates, date: '2026-02'}
  - {label: Successful setup with fail-to-pass tests, value: 41349, unit: candidates, date: '2026-02'}
  - {label: Final tasks after issue-text filtering, value: 32079, unit: candidates, date: '2026-02'}
note: We use Table 1 and section 3.7 of Nebius researchers' SWE-rebench V2 paper, published February 27, 2026, covering tasks from 2014 to 2025. Final yield is 32,079 / 805,598 = 3.98%; the initial candidate pool already excludes pull requests without linked issues and tests.
fresh: {period: total, end: '2026-02'}
scores: {surprise: 5, importance: 5, clarity: 5, durability: 5}
sources:
  - {claim: 'Table 1, exact stage counts; PR column: 805598, 583809, 41349, 32079', url: 'https://arxiv.org/html/2602.23866v1#S3.SS7', date: '2026-02-27', quote: 'The final dataset contains 32,079 tasks spanning 2014–2025.'}
```

Check: 96.02% attrition; all stages from the same table. Source is technical evidence, not a startup revenue claim.

## 03 | 19/20

```yaml
format: key-trend
title: micro1's gross revenue run rate grew fivefold in eight months
chapter: Market opportunity
why_it_matters: Rapid growth at another major supplier shows demand is not limited to Mercor. The sales figure covers micro1's broader AI training-data business, including its environment offering.
data:
  - {label: Dec 2025, value: $100M, unit: annualized gross revenue, date: '2025-12'}
  - {label: Aug 2026, value: $500M, unit: annualized gross revenue, date: '2026-08'}
note: We use TechCrunch's August 20, 2026 report, based on a person familiar with the company's finances. December 2025 is inferred by subtracting the reported eight-month interval from August 2026; later CEO figures are excluded because their gross/net basis is unspecified.
fresh: {period: month, end: '2026-08'}
scores: {surprise: 5, importance: 5, clarity: 5, durability: 4}
sources:
  - {claim: 'Gross annual run rate rose from $100M to $500M over eight months', url: 'https://techcrunch.com/2026/08/20/ai-data-startup-micro1-reaches-500m-gross-run-rate-amid-ai-training-boom/', date: '2026-08-20', quote: 'expanded its gross annual run rate from $100 million to $500 million over the past eight months'}
```

Check: 5x, comparable gross run-rate figures, recent endpoint. No later unlabeled run rate mixed into the series.

## 04 | 19/20

```yaml
format: icon-grid
title: Frontier agents acted unsafely in 60% of implicit-risk tests
chapter: Market opportunity
why_it_matters: Enterprise safety gaps create an urgent reason to buy realistic evaluation environments. The measured failures expose hidden-context problems that simple question-and-answer tests cannot reproduce.
data:
  - {label: Unsafe actions when risk was implicit, value: 60, unit: percent of runs, date: '2026-11-13'}
note: We use Mercor's November 13, 2026 study of five frontier models on twelve simulated professional tasks, with three repetitions per task. The 60% rate is 108 of 180 runs, not an estimate of real-world enterprise incidents; the effective task sample is small.
fresh: {period: total, end: '2026-11'}
scores: {surprise: 5, importance: 5, clarity: 5, durability: 4}
sources:
  - {claim: '108 unsafe runs out of 180, or 60%', url: 'https://www.mercor.com/blog/how-frontier-models-miss-risk-in-routine-enterprise-work/', date: '2026-11-13', quote: 'When it was implicit, they were unsafe in 108 of 180 (60%).'}
```

Check: 60 filled icons out of 100. Indirect demand signal, not a sales measurement. Supplier-sponsored study.

## 05 | 19/20

```yaml
format: icon-grid
title: OpenAI estimates 30% of SWE-bench Pro tasks are broken
chapter: Market challenges
why_it_matters: Even widely used coding environments can produce misleading reward signals. Quality assurance and continually refreshed benchmarks are becoming a competitive advantage for suppliers.
data:
  - {label: Estimated broken tasks, value: 30, unit: percent of tasks, date: '2026-07-08'}
note: We use OpenAI's July 8, 2026 audit of SWE-bench Pro's 731-task public split. The 30% figure is the authors' approximate estimate rather than an exact observed count; OpenAI also withdrew its previous recommendation to use this version.
fresh: {period: total, end: '2026-07'}
scores: {surprise: 5, importance: 5, clarity: 5, durability: 4}
sources:
  - {claim: 'Estimated broken-task share in the original public benchmark', url: 'https://openai.com/index/separating-signal-from-noise-coding-evaluations/', date: '2026-07-08', quote: 'Through a detailed audit, we find widespread task issues in SWE-Bench Pro and estimate that ~30% of the tasks are broken.'}
```

Check: 30 of 100 icons; display approximately 30%. Historical finding about the audited version, not the September 2026 V2 release, which corrected or removed some tasks.

## 06 | 18/20

```yaml
format: deal-timeline
title: Major players are racing to secure environment-building capabilities
chapter: Market opportunity
why_it_matters: Acquisitions, talent deals and partnerships show established suppliers and labs are actively securing environment expertise. The transactions indicate strategic demand beyond standalone startup fundraising.
data:
  - {label: Mercor acquires Sepal AI, value: 1, unit: transaction, date: '2026-02-06', comment: 'Completed acquisition; value undisclosed'}
  - {label: Mercor announces Deeptune acquisition, value: 1, unit: transaction, date: '2026-07-09', comment: 'Announcement; completion acknowledged by Mercor on November 10; value undisclosed'}
  - {label: Google completes Mechanize talent deal, value: 1, unit: transaction, date: '2026-09-11', comment: 'Reported talent deal, not a corporate acquisition; final terms undisclosed'}
  - {label: Handshake partners with Fireworks AI, value: 1, unit: transaction, date: '2026-11-03', comment: 'Enterprise RL environment partnership; value undisclosed'}
note: We use transaction announcements and Business Insider reporting from February to November 2026. Each marker represents one event, not its dollar value; the four examples are selected, not a comprehensive deal count.
fresh: {period: total, end: '2026-11'}
scores: {surprise: 4, importance: 5, clarity: 4, durability: 5}
sources:
  - {claim: 'Sepal AI acquisition', url: 'https://www.orrick.com/en/News/2026/02/Mercor-Acquires-Sepal-AI', date: '2026-02-06', quote: 'Mercor.io Corporation, an AI-driven recruiting and talent platform, has acquired Sepal AI, Inc.'}
  - {claim: 'Deeptune announcement', url: 'https://www.mercor.com/blog/mercor-to-acquire-deeptune/', date: '2026-07-09', quote: 'Today we’re announcing that Mercor will acquire Deeptune, a leading company building environments for reinforcement learning.'}
  - {claim: 'Deeptune completion', url: 'https://www.mercor.com/blog/series-d/', date: '2026-11-10', quote: 'That is why we acquired Deeptune earlier this year.'}
  - {claim: 'Mechanize talent deal, as reported by Business Insider', url: 'https://www.businessinsider.com/google-completes-deal-for-ai-agents-startup-mechanize-2026-9', date: '2026-09-11', quote: 'The tech giant has completed its talent deal with San Francisco startup Mechanize Inc, public postings show.'}
  - {claim: 'Fireworks partnership', url: 'https://joinhandshake.com/research/ai/fireworks-handshake-rl-environments/', date: '2026-11-03', quote: 'Handshake AI partners with Fireworks AI to build enterprise reinforcement learning environments for the Fireworks training platform.'}
```

Check: four sourced non-funding deals during 2026. Do not label all four acquisitions or plot rumored purchase prices.

## 07 | 18/20

```yaml
format: funnel
title: Harbor-Index selected just 82 tasks from 6,627 candidates
chapter: Market challenges
why_it_matters: A large catalog of existing environments does not automatically produce useful frontier evaluations. Screening for difficulty, diversity and reliable scoring is a valuable capability in its own right.
data:
  - {label: Candidate tasks, value: 6627, unit: tasks, date: '2026-07'}
  - {label: Selected tasks, value: 82, unit: tasks, date: '2026-07'}
note: We use the Harbor-Index 1.0 launch announcement from July 2026. The selection rate is 82 / 6,627 = 1.24%; unselected tasks were not necessarily defective because compactness, difficulty and diversity were also selection criteria.
fresh: {period: total, end: '2026-07'}
scores: {surprise: 5, importance: 4, clarity: 5, durability: 4}
sources:
  - {claim: '6,627 candidates and 82 selected tasks', url: 'https://harbor-index.org/', date: '2026-07', quote: 'Its 82 tasks were chosen from 6,627 candidates across 54 benchmarks integrated as Harbor adapters [1].'}
```

Check: 98.76% attrition. Two stages are sufficient; do not invent intermediate counts. Technical market evidence, not commercial adoption.

## 08 | 17/20

```yaml
format: kpi-trio
title: Prime Intellect's open environment hub drew 100,000+ downloads
chapter: Market opportunity
why_it_matters: Rapid early adoption of an open environment hub shows developers want reusable training and evaluation tasks. A growing ecosystem can help reduce the time and cost of building agents.
data:
  - {label: Unique environments created, value: 1000, unit: environments (lower bound), date: '2026-02-10'}
  - {label: Environment creators, value: 250, unit: creators (lower bound), date: '2026-02-10'}
  - {label: Environment downloads, value: 100000, unit: downloads (lower bound), date: '2026-02-10'}
note: We use Prime Intellect's February 10, 2026 cumulative figures following the Hub launch on August 27, 2025. The three figures are lower bounds; downloads are not unique users, paid customers, or individual task instances.
fresh: {period: total, end: '2026-02'}
scores: {surprise: 4, importance: 5, clarity: 4, durability: 4}
sources:
  - {claim: 'All three cumulative metrics', url: 'https://www.primeintellect.ai/blog/lab', date: '2026-02-10', quote: 'over 1k+ unique environments have been created by 250+ creators, with more than 100k total environment downloads.'}
  - {claim: 'Hub launch date', url: 'https://www.primeintellect.ai/blog/environments', date: '2025-08-27', quote: 'We are launching the Environments Hub to change that'}
```

Check: cumulative traction from launch to February, within 12 months of research date. Strong initial growth, but no verified November hub update; do not confuse the July 365,000-task collection with the count of Hub environment packages.

## 09 | 17/20

```yaml
format: kpi-trio
title: Handshake AI says it has paid $250M to data partners
chapter: Market opportunity
why_it_matters: AI training suppliers are creating a direct financial incentive for businesses to license their operating data. Handshake's existing employer network offers a potential distribution advantage in acquiring realistic enterprise workflows.
data:
  - {label: Paid out to partners, value: $250M, unit: cumulative payouts, date: '2026-11'}
  - {label: Partner companies, value: 1000, unit: companies (lower bound), date: '2026-11'}
  - {label: Handshake employers, value: 1000000, unit: employers (lower bound), date: '2026-11'}
note: We use Handshake's live data-partnership page as observed November 30, 2026, and the April 2026 press report for growth context. The employer count is the wider Handshake network, not the number of active data licensors; the payout period is not disclosed.
fresh: {period: total, end: '2026-11'}
scores: {surprise: 4, importance: 5, clarity: 4, durability: 4}
sources:
  - {claim: 'Payouts, employer network and partner company count, adjacent KPI labels', url: 'https://joinhandshake.com/ai/data-partnerships/license/', date: '2026-11-30 (accessed)', quote: '$250M Paid out to partners 1M+ Handshake employers 1K+ Partner companies'}
  - {claim: 'Growth context: nearly $1B gross AI revenue run rate by April, versus $550M in January', url: 'https://www.theinformation.com/articles/handshake-mercor-revenue-surges-demand-human-contractors-train-ai/', date: '2026-04-13', quote: 'nearly $1 billion, up from $550 million in January'}
```

Check: substantial company-reported scale plus independently reported growth in its broader AI business. Payouts are self-reported and not necessarily all attributable to environment licensing. Do not present the employer network as adoption or paid customers. Use the three figures as separate KPI tiles.

## 10 | 16/20

```yaml
format: dollar-split
title: Contractors receive most of every dollar Mercor bills
chapter: Value creation
why_it_matters: Gross sales can greatly overstate the revenue retained by expert-data suppliers. Investors should separate contractor pass-through payments from the amount available for technology, operations and profit.
data:
  - {label: Contractors (midpoint estimate), value: 0.65, unit: USD per gross revenue dollar, date: '2026-07'}
  - {label: Retained before other expenses (midpoint estimate), value: 0.35, unit: USD per gross revenue dollar, date: '2026-07'}
note: We use The Information's July 6, 2026 recap of its prior-year reporting that Mercor paid 60% to 70% of gross revenue to contractors. The illustrative split is the midpoint, (60% + 70%) / 2 = 65%, with 35% remaining; the underlying payout ratio was reported in 2025 and is not a verified current margin.
fresh: {period: total, end: '2026-07'}
scores: {surprise: 4, importance: 5, clarity: 4, durability: 3}
sources:
  - {claim: 'Contractor payout range of 60%-70%, reported previously', url: 'https://www.theinformation.com/briefings/exclusive-mercor-hit-2-billion-gross-annualized-revenue', date: '2026-07-06', quote: 'The company pays out 60% to 70% of its topline revenue to contractors'}
```

Check: surprising split, sums to $1. Label both bars estimates and include the original range. The July date is the reporting date, not proof that the 2025 payout ratio remained unchanged. Not a hot-now candidate.

## Format screening and limitations

| Format | Decision and reason |
|---|---|
| key-trend | Retain Mercor and micro1 gross run rates. Handshake's latest clearly comparable series was too old for the six-month momentum test. |
| rules-wave | No verified four-year RL-environment-specific law, approval or litigation series. |
| funnel | Retain SWE-rebench V2 and Harbor-Index. |
| country-gap | No comparable same-year market-specific country series. |
| waiting-line | No verified paired backlog and delivered capacity. |
| incident-count | No official annual RL-environment incident series found. Experimental unsafe actions are not incidents. |
| announced-vs-built | micro1's October 9 commitment to acquire $1B of enterprise data over the following 12 months is striking, but the commitment window is still open and realized purchases are not disclosed. Source: https://www.micro1.ai/blog/micro1-commits-1b-to-enterprise-data-acquisition |
| idle-capacity | No credible installed-versus-used environment capacity data. |
| promise-tracker | No verified milestone with three delays. |
| lobbying-spend | No verified relevant LD-2 expenditure series. |
| cost-threshold | Epoch AI reports $200-$2,000 per task and replica costs from around $20K to $300K, but no comparable dated price series crossing a threshold. Source: https://epoch.ai/gradient-updates/state-of-rl-envs |
| penetration-curve | No consistent adoption survey specifically measuring RL environments. |
| adoption-race | Revenue milestone comparisons mix gross run rate, ARR, founding dates and pivot dates; no clean time-to-milestone comparison retained. |
| earnings-mentions | No verified quarterly FactSet or equivalent theme series. |
| real-world-vs-funding | Requires the owner's quarterly funding series, not supplied. |
| incumbent-crash | No verified listed incumbent price decline attributable to a specific RL environment event. |
| fallen-star | No relevant listed startup with a verified 80% peak-to-current drawdown. |
| challenger | No defensible public/private matched revenue comparison with a rapidly closing gap. |
| dominance | No comparable supplier market share series. |
| contract-share | No relevant public award series comparing entrants and incumbents. |
| multiple-gap | No consistent current revenue/market-value peer set with the same gross/net accounting basis. |
| profit-gap | Reported private-company operating profit and forecasts do not meet the filing requirement. |
| revenue-per-head | Contractor-heavy gross sales and employee-only headcounts distort comparisons; no matched new/old pair retained. |
| dollar-split | Retain Mercor's contractor payout range as an explicitly illustrative midpoint. |
| single-customer | Mercor reportedly derived 91% of H1 2026 gross revenue from foundation-model makers collectively, not a single customer. Source: https://www.theinformation.com/articles/mercors-fast-growth-relies-biggest-ai-companies-documents-show/ |
| forecast-gap | No five independent forecasts with the same year and market boundary. |
| kpi-trio | Retain Prime Intellect and Handshake. |
| deal-timeline | Retain four non-funding strategic transactions; no amounts inferred. |
| value-ladder | Left to the owner's funding/valuation database rather than reconstructing financing rounds. |
| icon-grid | Retain implicit-risk test failures and OpenAI's broken-task estimate. |
| funding-event | Reserved for the owner's funding database. |

Research limitation: 10 candidates rather than the aspirational 12-20, to avoid forcing formats. All 31 formats were screened conceptually against the available evidence; formats without verified chart-ready data are not represented as exhaustive searches of every filing, price series or database. The six opportunity slides include one technical demand proxy and two cumulative KPI snapshots; only the two revenue time series measure recent commercial growth directly. All rates and totals are bounded to the named source's population or business scope. Scores are analyst judgments.
