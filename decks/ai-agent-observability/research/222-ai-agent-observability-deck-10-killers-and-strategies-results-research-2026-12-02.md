# AI Agent Observability, chapter 10 Startup killers and strategies (research 2 Dec 2026)

### ed204
```yaml
status: ok
section: Startup strategies
title: Which AI agent observability startups scored big recently?
page: 1/2
note: We focused on companies whose agent or LLM observability product was central to the deal. Values are announced or widely reported prices.
t:
  12: 2025 (MAY)
  13: Weights & Biases closed its sale to CoreWeave for about $1.7B, bringing its Weave agent evals into a listed AI cloud provider {1|CoreWeave}
  14: 2025 (OCT)
  15: LangChain became a unicorn with a $125M round led by IVP, backed by Cisco, Workday and Databricks after LangSmith took off {1|Fortune}
  16: 2026 (JAN)
  17: Langfuse, a 2023 Y Combinator startup from Berlin, was bought by ClickHouse during ClickHouse's $400M funding round {1|ClickHouse}
  18: 2026 (MAR)
  19: Traceloop, which raised only $6.1M, sold to ServiceNow for $60M to $80M, about ten times the money it raised {1|Calcalist}
  20: 2026 (MAY)
  21: Galileo, founded in 2021 with $68M raised, was bought by Cisco to power agent monitoring in Splunk Observability Cloud {1|Cisco}
  22: 2026 (AUG)
  23: Arize, founded in 2020 with $131M raised, agreed to sell to Dynatrace for $915M, about seven times its funding {1|Dynatrace}
sources:
  - claim: "Traceloop raised $6.1M"
    url: https://entrepreneurloop.com/servicenow-acquires-traceloop-ai-governance-acquisition/
    date: '2026-03'
    quote: "Traceloop has raised $6.1 million to date from investors including Sorenson Capital, Ibex Investors, Samsung NEXT, Y Combinator"
  - claim: "LangChain Series B backers"
    url: https://dataconomy.com/?p=80897
    date: '2025-10-21'
    quote: "Alphabet's CapitalG, Databricks, Cisco, and ServiceNow joined the funding"
```

### ed206
```yaml
status: ok
section: Startup strategies
title: How does success look like in this market?
note: We based this view on the companies that raised large rounds or sold at a premium in 2025 and 2026. It summarizes recurring patterns rather than a single formula.
t:
  9: "EVALS\nLOOP"
  18: "OPEN\nSOURCE"
  7: They win by turning failures into tests that run daily
  16: They win by giving tracing away and selling the cloud
  12: "AGENT\nFOCUS"
  10: They win by tracing whole agent runs, not single calls
  21: "NAMED\nCUSTOMERS"
  19: They win when AI leaders like Notion pay and say so
  15: "FRAMEWORK\nREACH"
  13: They win by plugging into every agent framework
  24: STRATEGIC EXIT
  22: They win when a big platform buys them at a premium
```

### ed210
```yaml
status: ok
section: Startup strategies
title: How Arize turned ML monitoring into a $915M sale
left: A REGULAR AI TOOLS STARTUP
right: ARIZE AI
logo: arize
logos:
  - {name: Arize AI, domain: arize.com}
rows:
- - They watch only classic ML models for drift in their data
  - They moved from ML drift to tracing LLM and agent runs
- - They keep their tracing code closed and proprietary
  - They built Phoenix, an open-source tracer, for any stack
- - They sell only to data science teams in large companies
  - They sell to AI engineers, SREs and platform teams alike
- - They raise money only from generalist venture funds
  - Microsoft's M12, Datadog and PagerDuty invested in them
- - They stay small, with a few pilot customers and no logos
  - They count Uber, Chime, eBay and Spotify as customers
- - They build one tool tied to a single model provider
  - They stay agnostic across every major framework and model
- - They raise far less than the rivals they compete with
  - They raised $131M, including a $70M Series C in 2025
- - They sell late, at a modest price, after growth stalls
  - Dynatrace agreed to pay $915M for them in August 2026
note:
- We used Arize's funding releases, its customer pages and Dynatrace's acquisition release
- We treated "a regular AI tools startup" as a fictional baseline, shown only for contrast
sources:
  - claim: "Arize customers Uber, Chime, eBay, Spotify"
    url: https://arize.com/blog/arize-ais-next-era-of-growth
    date: '2022-09-07'
    quote: "proud to count Uber, Chime, Ebay, New York Life, ShareChat, Spotify, and Stitch Fix as customers and design partners"
  - claim: "Arize serves AI engineers, developers, SREs and platform teams"
    url: https://www.dynatrace.com/news/press-release/dynatrace-intends-to-acquire-arize/
    date: '2026-08-13'
    quote: "AI Observability delivers the insights AI engineers, developers, SREs, and platform teams need"
```

### ed211
```yaml
status: ok
section: Startup strategies
title: How Braintrust went from $150M to $800M in 16 months
left: A REGULAR AI TOOLS STARTUP
right: BRAINTRUST
logo: braintrust
logos:
  - {name: Braintrust, domain: braintrust.dev}
rows:
- - They start from a guess about what developers may need
  - Its founder built eval tools twice, at Impira and Figma
- - They sell evals and tracing as two separate products
  - They join evals and production tracing in one workflow
- - They store AI logs in a generic, off-the-shelf database
  - They built their own database for AI observability data
- - They charge for every seat as the team keeps growing
  - Their Pro plan costs $249 a month for the whole team
- - They sign small startups that cannot be named publicly
  - Notion, Stripe, Zapier, Vercel and Ramp use them openly
- - They stay a tool for testing prompts one at a time
  - They added Patterns and a Debugger for failing agents
- - They raise a small Series A at a modest valuation
  - They raised $36M at about $150M in October 2024
- - They raise again a year later at a flat or lower valuation
  - They raised $80M at $800M, led by ICONIQ, in February 2026
note:
- We used Braintrust's blog, its pricing page and the funding coverage of Axios and SiliconANGLE
- We treated "a regular AI tools startup" as a fictional baseline, shown only for contrast
sources:
  - claim: "Founder built internal eval tools at Impira and Figma"
    url: https://www.braintrust.dev/blog/announcing-series-b
    date: '2026-02-17'
    quote: "At both Impira and Figma, I had to go through the difficult process of building internal tools for evals."
```

### ed212
```yaml
status: ok
section: Startup strategies
title: How Langfuse turned open source into a ClickHouse deal
left: A REGULAR AI TOOLS STARTUP
right: LANGFUSE
logo: langfuse
logos:
  - {name: Langfuse, domain: langfuse.com}
rows:
- - They keep their code closed to protect their revenue
  - They release their core under the MIT open-source license
- - They only offer a hosted cloud that customers must trust
  - Teams can self-host Langfuse at production scale for free
- - They charge for each seat on every one of their plans
  - Their cloud plans start at $29 a month with unlimited users
- - They build on a generic database that slows at scale
  - They moved Langfuse v3 onto ClickHouse to handle scale
- - They stay a small regional project without backers
  - They came out of Y Combinator in 2023 from Berlin
- - They sell only to other startups and small product teams
  - Intuit, Twilio, 7-Eleven and Merck all use Langfuse today
- - They pick a buyer with no link to their technology
  - Their buyer already powered Langfuse's own data layer
- - They lose their open-source community once the sale closes
  - ClickHouse kept Langfuse open source and self-hostable
note:
- We used Langfuse's acquisition post, ClickHouse's release and Langfuse's pricing page
- We treated "a regular AI tools startup" as a fictional baseline, shown only for contrast
sources:
  - claim: "Langfuse v3 switched data layer to ClickHouse"
    url: https://langfuse.com/blog/joining-clickhouse
    date: '2026-01-16'
    quote: "With Langfuse v3, we switched the core data layer to ClickHouse to make Langfuse scale for production workloads"
```

### ed213
```yaml
status: ok
section: Startup strategies
title: How LangChain turned free code into a $3B company
left: A REGULAR AI TOOLS STARTUP
right: LANGCHAIN
logo: langchain
logos:
  - {name: LangChain, domain: langchain.com}
rows:
- - They charge for the framework that developers rely on
  - They give LangChain and LangGraph away as open source
- - They have no paid product on top of their free code
  - They sell LangSmith to trace, test and deploy agents
- - They price their product only by the number of seats
  - LangSmith Plus costs $39 a seat plus each traced run
- - They sign a handful of enterprise pilots each year
  - More than 7,000 organizations now use LangSmith
- - They serve startups only, with no large companies
  - NVIDIA, Toyota and Salesforce are among LangSmith users
- - They raise each round from a single lead investor
  - Their $125M Series B drew Cisco, Workday and Databricks
- - They grow their valuation slowly between two rounds
  - Their valuation rose 2.4x to $3B in about 13 months
- - They raise money without any big strategic backer
  - Alphabet's CapitalG led their $300M Series C in 2026
note:
- We used LangChain's funding news, its pricing page and coverage by Fortune and Sacra
- We treated "a regular AI tools startup" as a fictional baseline, shown only for contrast
```

### ed214
```yaml
status: ok
section: Startup strategies
title: How Raindrop raised $50M in nine months
left: A REGULAR AI TOOLS STARTUP
right: RAINDROP
logo: raindrop
logos:
  - {name: Raindrop, domain: raindrop.ai}
rows:
- - They sell evals that only run before a product launch
  - They watch agents live, after launch, in real traffic
- - They wait for the error codes that classic monitoring reports
  - They detect silent failures that throw no error at all
- - They use one large model to judge every single answer
  - They train small custom models for each AI product
- - They alert on generic metrics like latency and uptime
  - They flag signals like user frustration or agent loops
- - They sign only small startups that cannot be named
  - Vercel, Clay and Framer run Raindrop in production
- - They raise a small seed round from generalist funds
  - Their $15M seed was led by Lightspeed in December 2025
- - They take two years or more to go from seed to Series A
  - They raised a CRV-led Series A nine months later
- - They stop at monitoring and never test before launch
  - They added Simulations to test changes before launch
note:
- We used Raindrop's announcements, Lightspeed's post and the coverage of its Series A
- We treated "a regular AI tools startup" as a fictional baseline, shown only for contrast
```
