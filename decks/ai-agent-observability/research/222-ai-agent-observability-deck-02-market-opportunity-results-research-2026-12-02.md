# AI Agent Observability, chapter 02 Market opportunity (research 2 Dec 2026)

### ed027
```yaml
status: ok
section: Market opportunity
title: When did the AI agent observability market become real?
note: We chose 2023 because LangSmith, Langfuse, Helicone and Braintrust all launched that year, turning AI tracing into a product teams pay for.
t:
  13: '2023'
  12: In July 2023, LangChain opened LangSmith, a paid tool that records each step of an AI app so teams can debug it
  8: Before that, teams debugged AI apps with print statements and generic monitoring tools that could not read prompts
sources:
  - claim: "LangSmith launched in July 2023"
    url: https://blog.langchain.dev/announcing-langsmith/
    date: '2023-07-18'
    quote: "Announcing LangSmith, a unified platform for debugging, testing, evaluating, and monitoring your LLM applications"
  - claim: "Braintrust raised its first $3M in September 2023"
    url: https://techcrunch.com/2023/09/28/the-newest-new-thing-continuous-feedback-platforms-that-keep-bad-results-from-ai-created-code-from-making-it-into-production/
    date: '2023-09-28'
    quote: "a months-old, four-person, Bay Area-startup called Braintrust is taking the wraps off its own fresh funding round of $3 million"
```

### ed028
```yaml
status: ok
section: Market opportunity
title: When did it become hot?
note: We chose 2026 because large software groups started buying the specialists, led by Dynatrace agreeing to pay $915M for Arize in August.
t:
  7: '2026'
  6: In 2026, ClickHouse, ServiceNow, Cisco and Dynatrace bought specialists, and Dynatrace paid $915M for Arize
  12: Before that, the field was young startups selling tracing and tests to AI-native developers, with rounds under $100M
sources:
  - claim: "Dynatrace agreed to acquire Arize for $915M"
    url: https://www.dynatrace.com/news/press-release/dynatrace-intends-to-acquire-arize/
    date: '2026-08-13'
    quote: "has signed a definitive agreement to acquire Arize in a cash and stock transaction valued at $915 million"
  - claim: "Cisco completed the Galileo acquisition"
    url: https://blogs.cisco.com/news/cisco-announces-the-intent-to-acquire-galileo
    date: '2026-05-22'
    quote: "We are pleased to have completed the acquisition of Galileo"
  - claim: "ClickHouse acquired Langfuse"
    url: https://clickhouse.com/blog/clickhouse-acquires-langfuse-open-source-llm-observability
    date: '2026-01-16'
    quote: "We are thrilled to announce that ClickHouse has acquired Langfuse"
  - claim: "ServiceNow bought Traceloop for $60M to $80M"
    url: https://www.calcalistech.com/ctechnews/article/sjghwiqf11e
    date: '2026-03-02'
    quote: "ServiceNow buys Traceloop in $60-$80 million deal"
```

### ed029
```yaml
status: ok
section: Market opportunity
title: What happened in-between?
t:
  13: 🔍
  15: 📈
  16: 💰
  5: '2023'
  7: '2024'
  9: Early 2025
  11: Late 2025
  6: LangChain launched LangSmith in July. Langfuse and Helicone came out of Y Combinator, and Braintrust raised its first $3M to sell AI tests.
  8: LangSmith opened to all in February. Galileo raised a $45M Series B in October, and Braintrust a $36M Series A at about $150M.
  10: Arize raised $70M in February, with Datadog and PagerDuty among its backers. CoreWeave closed its $1.7B purchase of Weights & Biases in May.
  12: Anthropic hired the Humanloop team, whose platform went offline in September. LangChain became a unicorn in October with a $125M round.
sources:
  - claim: "Galileo $45M Series B, total $68M"
    url: https://www.apmdigest.com/galileo-raises-45m-series-b-funding
    date: '2024-10-15'
    quote: "Galileo announced it raised $45M in Series B funding led by Scale Venture Partners"
  - claim: "Braintrust Series A $36M at about $150M"
    url: https://multiples.vc/private-comps/braintrust
    date: '2024-10-08'
    quote: "valuation has grown 5.3x from $150M at its Series A in October 2024 to $800M in February 2026"
  - claim: "Arize $70M Series C with Datadog and PagerDuty"
    url: https://techcrunch.com/2025/02/20/arize-ai-hopes-it-has-first-mover-advantage-in-ai-observability
    date: '2025-02-20'
    quote: "Datadog and PagerDuty. This brings the company's total funding to more than $130 million to date."
  - claim: "CoreWeave completed the Weights & Biases acquisition, about $1.7B"
    url: https://coreweave.com/blog/coreweave-completes-acquisition-of-weights-biases-2
    date: '2025-05-05'
    quote: "CoreWeave, Inc. (Nasdaq: CRWV) today announced that it has completed its acquisition of Weights & Biases."
  - claim: "Humanloop platform sunset 8 September 2025 after Anthropic hired the team"
    url: https://humanloop.com/docs/changelog
    date: '2025-08-13'
    quote: "Following our acquisition, the Humanloop platform will be sunset on September 8th, 2025."
  - claim: "LangChain $125M round, unicorn valuation"
    url: https://techcrunch.com/2025/10/21/open-source-agentic-startup-langchain-hits-1-25b-valuation
    date: '2025-10-21'
    quote: "LangChain raised $125 million at a $1.25 billion valuation, the company announced on Monday."
```

### ed030
```yaml
status: ok
section: Market opportunity
title: And what happened since then?
t:
  16: 🚀
  5: Q1 2026
  7: Q2 2026
  9: Q3 2026
  11: TODAY
  6: ClickHouse bought Langfuse in January and Braintrust raised $80M at an $800M value in February. ServiceNow bought Traceloop in March.
  8: Cisco closed its purchase of Galileo in May. In June, Patronus AI raised $50M and Coval $28M to test agents before launch.
  10: Dynatrace agreed in August to buy Arize for $915M. In September, Raindrop raised a Series A that took its funding to $50M.
  12: LangChain raised $300M at a $3B valuation in November, and LangSmith now serves 7,000 organizations. Few large independents remain.
sources:
  - claim: "Braintrust $80M Series B at $800M"
    url: https://www.axios.com/pro/enterprise-software-deals/2026/02/17/ai-observability-braintrust-80-million-800-million
    date: '2026-02-17'
    quote: "raised an $80 million Series B led by Iconiq at an $800 million post-money valuation"
  - claim: "Patronus AI $50M Series B"
    url: https://techcrunch.com/2026/06/25/patronus-ai-lands-50m-to-build-digital-worlds-that-stress-test-ai-agents/
    date: '2026-06-25'
    quote: "Patronus AI lands $50M to build 'digital worlds' that stress-test AI agents"
  - claim: "Coval $28M Series A"
    url: https://www.fiercehealthcare.com/ai-and-machine-learning/coval-raises-28m-series-address-ai-voice-agent-reliability-compliance
    date: '2026-06-25'
    quote: "Coval secured a $28 million series A funding round"
  - claim: "Raindrop Series A, total funding $50M"
    url: https://www.citybiz.co/article/905526/raindrop-raises-series-a-bringing-total-funding-to-50-million/
    date: '2026-09-17'
    quote: "Raindrop has raised a Series A led by CRV, bringing total funding for the San Francisco-based AI agent reliability company to $50 million."
  - claim: "LangChain $300M at $3B, 7,000 organizations on LangSmith"
    url: https://www.unite.ai/?p=517318
    date: '2026-11-13'
    quote: "LangChain reports a LangSmith user base of more than 7,000 organizations."
```

### ed031
```yaml
status: ok
section: Market opportunity
title: Usually, why do people get excited about this market?
t:
  9: "🤖\n\nAgents now act alone, so silent errors cost real money"
  7: "🔍\n\nAgents fail quietly, without the errors old tools catch"
  6: "💰\n\nEvery agent run burns tokens that teams must track"
  8: "📈\n\n57% of teams surveyed already run agents in production"
  13: "🧪\n\nEach model update can break an agent that worked before"
  11: "🏢\n\nBig software groups paid up to $915M for leaders"
  10: "📊\n\nUsage pricing grows with every trace an agent produces"
  12: "⚖️\n\nRegulators will ask for logs of what AI systems did"
sources:
  - claim: "57% of organizations have agents in production"
    url: https://www.langchain.com/state-of-agent-engineering
    date: '2025-12'
    quote: "This marks clear growth from last year's survey, where 51% reported having agents in production."
  - claim: "Dynatrace $915M for Arize"
    url: https://www.dynatrace.com/news/press-release/dynatrace-intends-to-acquire-arize/
    date: '2026-08-13'
    quote: "acquire Arize in a cash and stock transaction valued at $915 million"
  - claim: "EU AI Act high-risk duties incl. record-keeping apply from 2 December 2027"
    url: https://www.pinsentmasons.com/out-law/news/rules-high-risk-ai-delayed-under-eu-omnibus-deal
    date: '2026-05-07'
    quote: "the rules applicable to stand-alone high-risk AI systems would apply from 2 December 2027"
```

### ed032
```yaml
status: ok
section: Market opportunity
title: What signals suggest the market is hot right now?
note: We picked seven recent signals of money, deals, customers and revenue. Each one is shown in detail on the next seven slides.
t:
  5: Dynatrace agreed to pay $915M for Arize in August
  7: LangChain raised $300M at a $3B value in November
  9: Six specialists were bought by bigger groups in 2026
  11: Braintrust went from $150M to $800M in 16 months
  13: Raindrop reached $50M of funding in nine months
  15: Datadog now counts more than 850 AI customers
  19: Patronus says its revenue grew 15x in a year
sources:
  - claim: "Dynatrace-Arize $915M"
    url: https://www.dynatrace.com/news/press-release/dynatrace-intends-to-acquire-arize/
    date: '2026-08-13'
    quote: "signed a definitive agreement to acquire Arize in a cash and stock transaction valued at $915 million"
  - claim: "LangChain $300M Series C at $3B"
    url: https://sacra.com/c/langchain
    date: '2026-11-13'
    quote: "LangChain raised a $300 million Series C at a $3 billion valuation in November 2026."
  - claim: "Six acquisitions in 2026 (ClickHouse-Langfuse, Mintlify-Helicone, ServiceNow-Traceloop, OpenAI-Promptfoo, Cisco-Galileo, Dynatrace-Arize)"
    url: https://www.developersdigest.tech/blog/llm-observability-acquisitions-2026
    date: '2026'
    quote: "Langfuse is part of ClickHouse, Promptfoo is part of OpenAI, Galileo is part of Cisco, Traceloop is joining ServiceNow, Helicone joined Mintlify"
  - claim: "Braintrust $150M to $800M"
    url: https://multiples.vc/private-comps/braintrust
    date: '2026-02-17'
    quote: "grown 5.3x from $150M at its Series A in October 2024 to $800M in February 2026"
  - claim: "Raindrop $15M seed Dec 2025, total $50M Sep 2026"
    url: https://lsvp.com/stories/production-monitoring-for-an-increasingly-agentic-world-announcing-raindrops-series-a/
    date: '2026-09-17'
    quote: "In December 2025, we led Raindrop's seed round"
  - claim: "Datadog 850+ AI customers"
    url: https://www.zacks.com/stock/news/3024643/datadog-q3-earnings-revenues-surpass-estimates-both-rise-y-y
    date: '2026-11-04'
    quote: "DDOG served more than 850 AI customers, up from about 750 in the preceding quarter"
  - claim: "Patronus revenue up 15x in a year (company claim)"
    url: https://valueaddvc.com/pulse/patronus-ai-50m-series-b-agent-testing-2026
    date: '2026-06-25'
    quote: "15x revenue growth and 'nearly insatiable' demand"
```

### ed039p
```yaml
status: no_data
comment: No Google Trends export was provided for this market, and recent search curves are distorted by Google's mid-2025 counting change. The slide is dropped.
```
