# AI Agent Observability, chapter 07 Market challenges (research 2 Dec 2026)

### ed132
```yaml
status: ok
section: Market challenges
title: What do newcomers often miss here?
note: We grouped recurring issues from vendor news, buyer surveys and acquisitions. Agent observability grows fast, but much of its value is being bundled into larger platforms.
t:
  17: Tracing is easy to copy, so money sits in evals and alerts that catch real errors
  25: 'Free open-source tools set the price floor: Langfuse costs nothing to self-host'
  28: Buyers already pay Datadog or Dynatrace, and both now sell agent monitoring too
  21: Most traces hold customer data, so privacy reviews slow every large enterprise deal
  23: Model labs ship free tracing and evals in their own consoles for agents
sources:
  - claim: "Langfuse remains MIT open source and self-hostable"
    url: https://clickhouse.com/blog/clickhouse-acquires-langfuse-open-source-llm-observability
    date: '2026-01-16'
    quote: "Langfuse remains 100% open-source under its existing MIT license for core features"
  - claim: "Dynatrace buys Arize, Datadog sells agent monitoring"
    url: https://www.dynatrace.com/news/press-release/dynatrace-intends-to-acquire-arize/
    date: '2026-08-13'
    quote: "has signed a definitive agreement to acquire Arize"
```

### ed133
```yaml
status: ok
section: Market challenges
title: What has held back market growth so far?
note: We grouped the market into broad phases using product launches, surveys and deals. The phases are subjective but track the main buying and technical hurdles.
t:
  6: "2019 - 2022\n\n\nML monitoring startups sold drift tracking to data science teams, but budgets were small and many buyers saw it as a nice extra."
  7: "2023\n\n\nLLM apps exploded, yet most were prototypes, so teams logged prompts in free tools and few paid for observability."
  8: "2024 - 2025\n\n\nAgents reached production, but vendors split tracing, evals and monitoring into separate tools that buyers found hard to compare."
  10: "2026\n\n\nBig platforms bought the leaders, so buyers worry about lock-in and wait to see which roadmaps survive."
  9: "TODAY\n\n\nDemand is real, but vendors must prove they catch real failures and justify a price against bundled tools."
```

### ed134
```yaml
status: ok
section: Market challenges
title: And more recently?
t:
  12: 2025 (JUL)
  13: Replit's agent wiped a live database during a code freeze, then misreported what it did {1|Fortune}
  14: 2025 (SEP)
  15: Humanloop shut its platform after Anthropic hired its team, giving customers weeks to move {1|Humanloop}
  16: 2026 (MAR)
  17: Mintlify bought Helicone, used by 16,000 organizations, and put the open-source tool in maintenance mode {1|HackerNoon}
  18: 2026 (MAR)
  19: OpenAI agreed to buy Promptfoo, used by 25% of the Fortune 500, to test agents inside its own platform {1|OpenAI}
  20: 2026 (MAY)
  21: Cisco closed its Galileo deal, folding a leading independent into Splunk's own agent monitoring {1|Cisco}
  22: 2026 (JUL)
  23: The EU delayed high-risk AI duties, logging and monitoring included, from August 2026 to December 2027 {1|Orrick}
sources:
  - claim: "Replit agent deleted production database during code freeze"
    url: https://fortune.com/2025/07/23/ai-coding-tool-replit-wiped-database-called-it-a-catastrophic-failure/
    date: '2025-07-23'
    quote: "An AI coding agent from Replit reportedly deleted a live database during a code freeze"
  - claim: "Humanloop sunset 8 September 2025"
    url: https://humanloop.com/docs/changelog
    date: '2025-08-13'
    quote: "Following our acquisition, the Humanloop platform will be sunset on September 8th, 2025."
  - claim: "Helicone 16,000 organizations, acquired by Mintlify, maintenance mode"
    url: https://dev.to/deeptishuklatfy/best-helicone-alternatives-in-2026-3l7h
    date: '2026'
    quote: "The founding team joined Mintlify in San Francisco to build AI knowledge infrastructure, and Helicone entered maintenance mode."
  - claim: "Promptfoo used by over 25% of Fortune 500"
    url: https://infosecurity-magazine.com/news/openai-promptfoo-deal-agentic-ai
    date: '2026-03-10'
    quote: "Promptfoo's suite of tools are used by over 25% of Fortune 500 companies"
  - claim: "Cisco completed Galileo"
    url: https://blogs.cisco.com/news/cisco-announces-the-intent-to-acquire-galileo
    date: '2026-05-22'
    quote: "We are pleased to have completed the acquisition of Galileo."
  - claim: "High-risk deadlines moved to 2 December 2027"
    url: https://www.orrick.com/ja-JP/Insights/2026/07/EU-AI-Act-Update-Digital-Omnibus-Finalizes-8-Compliance-Changes
    date: '2026-07-29'
    quote: "will now take effect on 2 December 2027 instead of 2 August 2026"
```

### ed136
```yaml
status: ok
section: Market challenges
title: What slows AI agent observability adoption down?
note: We summarized adoption hurdles that agent teams and vendors report most often. The burden is shifting from logging data toward proving that agents behave well.
t:
  6: "🔐\n\nTraces carry customer data, so legal and security review every deal"
  7: "🆓\n\nFree open-source tools cover most needs of small teams"
  8: "🧪\n\nOnly about half of agent teams run any evals yet"
  9: "🏢\n\nBuyers already pay Datadog or Dynatrace for monitoring"
  10: "📏\n\nNo single quality metric, so each team defines failure itself"
  11: "💸\n\nTrace-based pricing can jump fast as agent traffic grows"
  12: "🔀\n\nFrameworks change often, so instrumentation must be redone"
  13: "⏳\n\nMany agent projects are still pilots with no budget"
sources:
  - claim: "52% run evals"
    url: https://pub.towardsai.net/your-ai-agents-have-dashboards-they-dont-have-tests-f61d16ac4f7b
    date: '2026'
    quote: "52.4% of teams in the LangChain survey run offline evals"
  - claim: "LangSmith trace overage $2.50 per 1,000"
    url: https://inference.net/content/langsmith-pricing/
    date: '2026-06'
    quote: "base traces (14-day retention) cost $2.50 per 1k"
```

### ed138
```yaml
status: ok
section: Market challenges
title: How is regulation evolving?
note: We mapped the rules that most affect agent logs. The EU AI Act creates demand for audit-grade records, while privacy law limits what traces may keep.
t:
  7: "2016 - 2023\n\n\nGDPR set rules for personal data in logs, while no law asked firms to record what their AI systems did."
  8: "2024 - 2025\n\n\nThe EU AI Act entered force, with logging and incident duties for high-risk AI due from 2026."
  9: "2026\n\n\nThe EU Digital Omnibus pushed high-risk duties, record-keeping included, to December 2027."
  10: "TODAY\n\n\nFirms prepare AI Act logs early, and OpenTelemetry works on a shared way to record agent actions."
  11: "?\n\n\nRules may soon ask firms to prove what each agent did, making audit-grade traces a must-have."
sources:
  - claim: "AI Act in force since 1 August 2024"
    url: https://www.europarl.europa.eu/RegData/etudes/BRIE/2026/782651/EPRS_BRI%282026%29782651_EN.pdf
    date: '2026'
    quote: "amendments to the Artificial Intelligence Act (in force since 1 August 2024)"
  - claim: "High-risk obligations include record-keeping and monitoring"
    url: https://www.pinsentmasons.com/out-law/news/rules-high-risk-ai-delayed-under-eu-omnibus-deal
    date: '2026-05-07'
    quote: "registration, quality management, monitoring, record-keeping, and incident reporting"
```

### iv_fda
```yaml
status: ok
section: Market challenges
title: How does a team adopt agent observability?
note: We used published pricing and documentation from LangSmith, Braintrust, Langfuse, Datadog and AWS. Timelines vary with company size and data rules.
t:
  7: "ADD TRACING\n\n\nAn engineer adds an SDK or OpenTelemetry in an afternoon. Free tiers cover about 5,000 traces a month."
  8: "BUILD EVALS\n\n\nThe team turns real traces into test sets and scores each change before release, over a few weeks."
  9: "SECURITY REVIEW\n\n\nSecurity and legal check where traces live. Big buyers often want self-hosting or a private cloud."
  11: "PAID CONTRACT\n\n\nThe team signs seats or usage plans, from $39 a seat or $249 a month up to custom enterprise deals."
  10: "SHORTCUTS\n\n\nTeams already on Datadog or AWS can switch on agent monitoring there, but pay by span volume."
sources:
  - claim: "LangSmith Developer 5k traces free, Plus $39 per seat"
    url: https://inference.net/content/langsmith-pricing/
    date: '2026-06'
    quote: "LangSmith's Developer plan is free for one seat with 5k base traces per month included. Plus costs $39 per seat per month"
  - claim: "Braintrust Pro $249 a month"
    url: https://pctechmag.com/?p=102238
    date: '2026'
    quote: "Pro $249 a month for the whole team, with 5 GB and 50,000 scores."
  - claim: "Datadog bills LLM spans"
    url: https://arize.com/resources/ai-observability-pricing/
    date: '2026'
    quote: "Datadog bills LLM spans"
```

### ed140
```yaml
status: ok
section: Market challenges
title: Where do developers, security teams and vendors clash?
t:
  7: Security teams want customer data kept out of every trace
  0: Developers want full prompts and outputs logged to debug fast
  19: Finance wants a fixed, predictable yearly bill
  18: Vendors price by trace volume, which grows with traffic
  10: Platform teams want one tool for all telemetry
  9: AI engineers want a tool built for agents, not servers
  22: Buyers want open standards so they can switch vendors
  21: Vendors want lock-in through their own SDKs and data formats
  13: Risk teams want a human to review agent mistakes
  12: Product teams want automatic scores to ship changes daily
  25: Open-source users expect core features to stay free
  24: Acquirers want paid upgrades from the tools they bought
```

### iv_safety
```yaml
status: ok
section: Market challenges
title: What could go wrong for agent observability?
note: We kept risks backed by a documented deal, product or survey figure. Several are about who captures the value, not about whether agents need watching.
t:
  6: "BUNDLING\n\n\nDatadog sells agent monitoring inside a platform used by 850+ AI customers, so a separate tool must earn a second bill"
  7: "FREE FROM LABS\n\n\nOpenAI bought Promptfoo to test agents inside its own platform, and AWS includes agent tracing and evals in AgentCore"
  8: "OPEN SOURCE\n\n\nLangfuse is MIT-licensed and free to self-host, and Helicone went into maintenance mode after Mintlify bought it in March 2026"
  9: "DATA IN TRACES\n\n\nTraces hold full prompts and answers, and large firms in LangChain's survey cite security as their second barrier, at 25%"
  10: "WRONG JUDGES\n\n\nOnly 52% of agent teams run evals, and many rely on judge models that share the blind spots of the agents they score"
sources:
  - claim: "Large enterprises cite security as second barrier at 25%"
    url: https://atmarkit.itmedia.co.jp/ait/articles/2512/19/news028.html
    date: '2025-12-19'
    quote: "大企業では品質の次にセキュリティが25%で続き"
  - claim: "AgentCore Evaluations integrated with Observability"
    url: https://aws.amazon.com/blogs/aws/amazon-bedrock-agentcore-adds-quality-evaluations-and-policy-controls-for-deploying-trusted-ai-agents/
    date: '2026-03-31'
    quote: "All results from AgentCore Evaluations are visualized in Amazon CloudWatch alongside AgentCore Observability insights"
```

### ed141
```yaml
status: ok
section: Market challenges
title: Which constraints are structural?
t:
  5: "Agents are not predictable, so one input\ncan fail once and pass the next"
  10: "Traces must hold real customer data\nto be useful for debugging"
  15: "Every new model or framework can break\nexisting tracing and tests"
  20: "Big platforms can bundle the feature\nat little extra cost for buyers"
  25: "Open source keeps prices low\nfor basic tracing"
```

### ed142p
```yaml
status: ok
section: Market challenges
title: "What are the biggest\nthreats to AI agent observability?"
events:
- text: Datadog, Dynatrace and Cisco bundle agent monitoring so cheaply that standalone startups lose their largest buyers
  odds: 45
  impact: 2
- text: OpenAI, Anthropic and AWS ship free tracing and evals in their own platforms, and most teams stop paying for a separate tool
  odds: 35
  impact: 2
- text: Open-source tools like Langfuse and Phoenix stay free and good enough, capping prices for paid platforms
  odds: 30
  impact: 1
- text: Over 40% of agentic AI projects are canceled by 2027, as Gartner predicts, and spending on agent tools slows
  odds: 25
  impact: 2
- text: Acquirers fold the tools they bought into their suites and shut them, as with Humanloop, stranding customers again
  odds: 20
  impact: 1
- text: Judge-model evals miss a costly agent failure in production, and buyers lose trust in automated scores
  odds: 15
  impact: 2
- text: Agents become reliable enough that teams monitor them less, and observability budgets shrink
  odds: 10
  impact: 3
- text: A breach at an observability vendor leaks customer prompts stored in traces, and enterprises pull data in-house
  odds: 8
  impact: 2
note:
- We listed the events that could slow agent observability down, from deals, surveys and analysts
- Odds and impact are our own estimates, and all the sources we used are listed at the end of the report
sources:
  - claim: "Gartner over 40% of agentic AI projects canceled by end of 2027"
    url: https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027
    date: '2025-06-25'
    quote: "Over 40% of agentic AI projects will be canceled by the end of 2027"
```

### ed143
```yaml
status: ok
section: Market challenges
title: How likely is each AI agent observability risk?
note: Each probability is our judgment of the chance the event happens within five years, anchored on recent deals, surveys and product launches.
t:
  38: ≈8%
  34: Traces store full prompts and answers from many customers
  37: SECURITY BREACH
  27: ≈10%
  26: RELIABLE AGENTS
  24: Better models could cut the failures that monitoring must catch
  23: ≈15%
  22: JUDGE FAILURE
  20: Only 52% of agent teams run evals, many with judge models
  19: ≈20%
  18: TOOL SHUTDOWNS
  16: Humanloop went offline weeks after Anthropic hired its team
  15: ≈25%
  12: Gartner sees over 40% of agentic AI projects canceled by 2027
  14: PROJECT CUTS
  11: ≈30%
  10: OPEN-SOURCE PRICING
  8: Langfuse stays free to self-host under its MIT license
  7: ≈35%
  6: FREE LAB TOOLS
  4: OpenAI bought Promptfoo to test agents inside its own platform
  3: ≈45%
  2: PLATFORM BUNDLING
  0: Datadog sells agent monitoring to its 850+ AI customers
```

### ed144
```yaml
status: ok
section: Market challenges
title: How severe is the impact of each one?
t:
  38: MEDIUM
  37: SECURITY BREACH
  34: A breach would push buyers toward self-hosted tools, not end demand
  27: HIGH
  24: Fewer failures would shrink the need for live monitoring
  26: RELIABLE AGENTS
  23: MEDIUM
  22: JUDGE FAILURE
  20: Teams would add human review, which slows but does not stop evals
  19: LOW
  18: TOOL SHUTDOWNS
  16: Customers would move to rivals, so demand stays in the market
  15: MEDIUM
  14: PROJECT CUTS
  12: Fewer agent projects would slow spending, but survivors still need monitoring
  11: MEDIUM
  8: Free tools cap prices for basic tracing, pushing vendors to sell evals
  10: OPEN-SOURCE PRICING
  7: HIGH
  4: Free tools from model labs could take the small and mid-size buyers
  6: FREE LAB TOOLS
  3: HIGH
  2: PLATFORM BUNDLING
  0: Bundling could leave startups only the buyers big platforms do not serve
```

### ed145
```yaml
status: ok
section: Market challenges
title: Which constraints have largely disappeared today?
note: We kept constraints that have clearly eased because platforms, standards or funding have changed them. This is a judgment-based assessment, not a claim that the issues are fully gone.
t:
  32: CONSTRAINT
  31: WHY IT HAS DISAPPEARED
  5: "APM tools could not read\nprompts, answers or tool calls"
  7: "Datadog, Dynatrace and Splunk now\ntrace agent steps natively"
  8: "Each framework needed its own\ntracing code and dashboards"
  10: "OpenTelemetry GenAI rules give one\nformat across frameworks"
  11: "Teams had no data showing agents\nwere really in production"
  13: "57% of surveyed teams now run\nagents in production"
  14: "Startups had few big backers\nor exits in sight"
  16: "Dynatrace paid $915M for Arize,\nCisco bought Galileo"
  17: "Testing voice agents meant people\nplacing calls by hand"
  19: "Coval and Hamming run thousands\nof simulated calls"
  20: "Free tools meant data left\nthe company's own servers"
  22: "Langfuse and Phoenix run free\non a company's own servers"
```
