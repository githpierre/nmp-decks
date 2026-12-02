# AI Agent Observability, chapter 03 Market size (research 2 Dec 2026)

### ed041
```yaml
status: ok
section: Market size
title: What counts as AI agent observability, and what doesn't?
note: We count dedicated software that makes agent runs visible and measurable, and exclude general monitoring, model training tools and agent builders.
t:
  7: We define AI agent observability as software that records what AI agents do, checks the quality of their work and flags failures and costs
  8: We include agent tracing and replay, production monitoring, evals and regression tests, token cost analytics and voice-agent QA tools
  9: We exclude general APM without agent features, model training tools, agent builders alone and guardrails that keep no evidence
```

### ed042
```yaml
status: ok
section: Market size
title: What are the market size estimates from different sources online?
rows:
- firm: "Research and\nMarkets"
  value: $ 1.1 B
  comment: "Their 2026 figure covers agentic AI monitoring, analytics and observability tools, services included. We treat it as the high end of our range."
- firm: "Mordor\nIntelligence"
  value: $ 715 M
  comment: "They put agentic AI monitoring tools at $550 million in 2025, growing 30.1% a year. We roll it to 2026 and use it as our anchor."
- firm: "Global Industry\nAnalysts"
  value: $ 709 M
  comment: "They give $539 million for 2025 with 31.4% yearly growth. Rolled to 2026, it lands within $6 million of Mordor."
- firm: "Astute\nAnalytica"
  value: $ 533 M
  comment: "Their narrow agent observability figure is $400 million for 2025. Rolled to 2026 at their 33.3% rate, it is our low case."
note:
- We take each estimate from the firm's website and roll 2025 figures to 2026 at the firm's own growth rate
- We leave out wider AI or LLM observability reports, which also count classic model monitoring
sources:
  - claim: "Research and Markets $1.1B in 2026, 32.4% CAGR"
    url: https://www.researchandmarkets.com/reports/6244028/agentic-ai-monitoring-analytics-observability
    date: '2026'
    quote: "The Agentic AI Monitoring, Analytics, and Observability Tools Market is valued at US$1.1 billion in 2026"
  - claim: "Mordor $550M in 2025, 30.1% CAGR"
    url: https://www.mordorintelligence.com/industry-reports/agentic-artificial-intelligence-monitoring-analytics-and-observability-tools-market
    date: '2025'
    quote: "market size stands at USD 0.55 billion in 2025 and is forecast to touch USD 2.05 billion by 2030"
  - claim: "Global Industry Analysts $539.4M 2025, 31.4% CAGR"
    url: https://www.marketresearch.com/Market-Glass-Inc-v1039/Agentic-AI-Monitoring-Analytics-Observability-44877166/
    date: '2026-05-01'
    quote: "estimated at US$539.4 Million in the year 2025, is expected to reach US$3.7 Billion by 2032"
  - claim: "Astute Analytica $0.4B 2025, 33.3% CAGR"
    url: https://www.astuteanalytica.com/industry-report/ai-agent-observability-market
    date: '2026'
    quote: "The AI agent observability market is estimated at USD 0.4 billion in 2025"
```

### ed043
```yaml
status: ok
section: Market size
title: Our own first-principles, bottom-up calculation of the market size
page: 1/2
note: We triangulate current market reports, leave out acquisition prices and funding, and use named vendor revenue only as a cross-check.
t:
  21: We explain our estimate using only data we can check and reconcile
  16: We begin from vendor revenue, since agent observability is sold as software
  15: We count tracing, monitoring, evals, cost analytics and voice-agent QA
  14: We exclude general APM, model training tools and pure guardrail products
  9: We exclude acquisition prices and funding, which are not sales to customers
  8: We keep 2026, the current year, rolling 2025 figures forward
  7: We start with Global Industry Analysts at $539M for agent tools in 2025
  6: We compare Mordor, which puts 2025 at about $550M
  3: We treat Research and Markets at $1.1B for 2026 as a broad upper case
  2: We check Astute Analytica at $400M for 2025 as the narrow low case
  0: We check vendors, where LangSmith had $12M to $16M of ARR by mid-2025
sources:
  - claim: "LangSmith ARR $12M-$16M mid-2025"
    url: https://techcrunch.com/2025/07/08/langchain-is-about-to-become-a-unicorn-sources-say
    date: '2025-07-08'
    quote: "LangSmith has led the company to reach annual recurring revenue (ARR) between $12 million and $16 million"
```

### ed044
```yaml
status: ok
section: Market size
title: Our own first-principles, bottom-up calculation of the market size
page: 2/2
note: We land on the two agent-tool reports rolled to 2026, keeping Astute as the narrow case and Research and Markets as the broad case.
t:
  21: We roll GIA and Mordor forward one year at their own 30% to 31% rates
  16: We get about $710M for 2026 from both firms, within $10M of each other
  15: We see Datadog with 850 AI customers, so big platforms take a real share
  14: We note Dynatrace paid $915M for Arize, about 7x its total funding
  9: We note estimates diverge because some include governance and classic ML tools
  8: We keep Astute's $400M for 2025 as the narrow, low case here
  7: We keep Research and Markets' $1.1B as the high case, with a wider scope
  6: We note free open-source tools hold prices down
  3: We take the scope-adjusted midpoint, about $700 million for 2026
  2: We round to one simple number that stays easy to check and defend
  0: We conclude that AI agent observability is worth about $700M today
sources:
  - claim: "Datadog more than 850 AI customers"
    url: https://www.zacks.com/stock/news/3024643/datadog-q3-earnings-revenues-surpass-estimates-both-rise-y-y
    date: '2026-11-04'
    quote: "DDOG served more than 850 AI customers, up from about 750 in the preceding quarter"
  - claim: "Dynatrace $915M for Arize, Arize raised $131M"
    url: https://www.techtarget.com/it-strategy/news/366648773/Dynatrace-acquires-Arize-for-AI-agent-development
    date: '2026-08-13'
    quote: "a $915 million deal to acquire a venture-backed startup"
```

### ed045
```yaml
status: ok
section: Market size
title: How much is AI agent observability worth today?
t:
  6: $700M
  8: We estimate $700 million in 2026. Astute says $400 million for 2025, Mordor and GIA about $710 million once rolled to 2026, and Research and Markets $1.1 billion, a wider scope.
  4: '2026'
```

### ed047p
```yaml
status: ok
section: Market size
title: How is the AI agent observability market split between its categories?
cats:
- name: Lifecycle platforms
  p: 30
- name: Evals and testing
  p: 24
- name: Tracing and replay
  p: 16
- name: Production monitoring
  p: 14
- name: Cost and usage analytics
  p: 9
- name: Voice and chat QA
  p: 7
note:
- We weight the 54 companies of our base by the size of each category's leaders, as no source splits it
- Platforms like LangSmith earn the most and evals count the most startups, so these are our estimates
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
title: Where in the world is AI agent observability money spent?
regions:
  na:
    pct: 45
    text: North America leads, home to LangChain, Braintrust, Datadog and most agent builders. Mordor gives it 39.4% of 2024 spending.
  eu:
    pct: 26
    text: Europe comes second, with Langfuse in Berlin and banks that must log what their AI does. We estimate about 26% of spending.
  apac:
    pct: 21
    text: Asia-Pacific holds about 21% and grows the fastest, at 34.1% a year per Mordor, led by India and Japan.
  latam:
    pct: 5
    text: We estimate Latin America at about 5%, where banks and retailers run support agents but buy few dedicated tools so far.
  mea:
    pct: 3
    text: We estimate the Middle East and Africa at about 3%, with buyers mostly in the Gulf and Israel, home of Traceloop.
note:
- We start from Mordor's regional shares and raise North America, home of most vendors
- We then split the rest between regions with each one's mix of agentic AI adoption
sources:
  - claim: "North America 39.4% in 2024, Asia-Pacific fastest at 34.1% CAGR"
    url: https://www.mordorintelligence.com/industry-reports/agentic-artificial-intelligence-monitoring-analytics-and-observability-tools-market
    date: '2025'
    quote: "By geography, North America held 39.4% of the market size in 2024"
```

### ed050
```yaml
status: ok
section: Market size
title: What are the growth rate estimates from different sources online?
note: We use agent-specific forecasts first, then the wider AI observability forecast only as an upside check, because its definition is broader than ours.
t:
  24: FIRM
  25: CAGR
  26: COMMENTS
  6: "Mordor\nIntelligence"
  5: "≈ 30.1%\nthrough 2030"
  7: They see agentic AI monitoring tools growing from $550 million to $2.05 billion. We use it as the cautious end of our range.
  10: "Global Industry\nAnalysts"
  9: "≈ 31.4%\nthrough 2032"
  11: Their agent tools forecast is close to Mordor's. We use it to anchor our base case through the end of the decade.
  14: "Astute\nAnalytica"
  13: "≈ 33.3%\nthrough 2035"
  15: Their narrow agent observability forecast reaches $7.1 billion by 2035. We treat it as a long-run signal, not our core rate.
  18: "Markets\nand Markets"
  17: "≈ 40%\nthrough 2032"
  19: Their forecast covers all AI observability, classic model monitoring included. We use it only to test how fast the category could grow.
sources:
  - claim: "MarketsandMarkets AI observability, 40% CAGR to 2032"
    url: https://www.marketsandmarkets.com/Market-Reports/ai-observability-market-1103999.html
    date: '2026-09'
    quote: "expanding at a CAGR of 40% from 2026 to 2032"
  - claim: "Astute 33.3% CAGR to $7.1B in 2035"
    url: https://www.astuteanalytica.com/industry-report/ai-agent-observability-market
    date: '2026'
    quote: "projected to reach USD 7.1 billion by 2035, growing at a CAGR of 33.3%"
```

### ed051
```yaml
status: ok
section: Market size
title: What is a realistic CAGR for the AI agent observability market?
note: Agent-specific forecasts cluster between 30% and 33%, while the wider AI observability forecast runs at 40%. We use 30% as a base case, with 20% and 40% as scenarios.
t:
  15: BEST CASE ≈ 40%
  17: "≈30%\nthrough 2032"
  19: Agents are reaching production fast, but Datadog and the clouds bundle the feature and open source caps prices. We use 30%, near the agent forecasts.
  16: WORST CASE ≈ 20%
```
