# AI Agent Observability, chapter 09 Investor bets and top players (research 2 Dec 2026)

### iv_deals
```yaml
status: ok
section: Investor bets
title: Which deals shaped agent observability?
note: We used announced deal values from company releases and, when the price was not disclosed, the most cited press estimate.
t:
  13: 2026 (NOV)
  15: 2026 (AUG)
  17: 2026 (APR)
  19: 2026 (MAR)
  21: 2026 (FEB)
  23: 2026 (JAN)
  14: LangChain raised $300M led by Alphabet's CapitalG at a $3B valuation to grow LangSmith, its paid agent platform {1|LangChain}
  16: Dynatrace agreed to buy Arize for $915M in cash and stock, adding agent evals and the open-source Phoenix tracer {1|Dynatrace}
  18: Cisco agreed to buy Galileo to add agent evals and guardrails to Splunk, and closed the deal in May {1|Cisco}
  20: ServiceNow bought Traceloop, maker of the open-source OpenLLMetry, for $60M to $80M per Calcalist {1|Calcalist}
  22: Braintrust raised $80M led by ICONIQ at an $800M valuation, with a16z and Greylock returning, 5x its 2024 value {1|Axios}
  24: ClickHouse bought Langfuse, the open-source LLM tracing tool, while raising $400M at a reported $15B valuation {1|ClickHouse}
sources:
  - claim: "ClickHouse raised $400M, acquired Langfuse"
    url: https://siliconangle.com/?p=728064
    date: '2026-01-16'
    quote: "Database maker ClickHouse raises $400M, acquires AI observability startup Langfuse"
  - claim: "$15B valuation"
    url: https://www.webpronews.com/clickhouse-acquires-langfuse-raises-400m-at-15b-valuation-for-ai-push
    date: '2026-01'
    quote: "ClickHouse Acquires Langfuse, Raises $400M at $15B Valuation for AI Push"
```

### pp_s06
```yaml
status: ok
section: Investor bets
title: "Buyers and investors now pay\nhundreds of millions for this market"
deals:
- {name: Arize, date: '2025-02', value_m: 70, v: $70M, kind: round}
- {name: Weights & Biases, date: '2025-05', value_m: 1700, v: about $1.7B, kind: buyout}
- {name: LangChain, date: '2025-10', value_m: 125, v: $125M, kind: round}
- {name: Braintrust, date: '2026-02', value_m: 80, v: $80M, kind: round}
- {name: Traceloop, date: '2026-03', value_m: 80, v: up to $80M, kind: buyout}
- {name: Patronus AI, date: '2026-06', value_m: 50, v: $50M, kind: round}
- {name: Arize, date: '2026-08', value_m: 915, v: $915M, kind: buyout}
- {name: LangChain, date: '2026-11', value_m: 300, v: $300M, kind: round}
note:
- Each logo is one deal, placed at its date and its value, on a scale where each line is ten times the one below
- Buyouts show the price paid and rounds the money raised, with all the sources at the end of the report
sources:
  - claim: "CoreWeave-W&B about $1.7B per The Information"
    url: https://www.aol.com/news/nvidia-backed-cloud-firm-coreweave-080719515.html
    date: '2025-03-04'
    quote: "The Information reported the deal could be valued at around $1.7 billion"
```

### ed172
```yaml
status: ok
section: Top players
title: What are the different types of startup?
note: We grouped the 54 companies of our base by what their main product does to an agent run, from recording it to testing and watching it.
t:
  8: "🔍\n\nStartups tracing every step of an agent run"
  6: "🧪\n\nStartups scoring agent answers with evals"
  5: "⚠️\n\nStartups watching live agents for silent failures"
  7: "💰\n\nStartups tracking token cost and usage per agent"
  12: "🎙️\n\nStartups testing voice agents with simulated calls"
  10: "🌐\n\nStartups simulating whole software worlds for agents"
  9: "🔓\n\nStartups giving away open-source tracers"
  11: "📜\n\nStartups keeping audit records of what agents did"
```

### ed173
```yaml
status: ok
section: Top players
title: Who owns what?
note: We compare six companies of our base. The matrix is simplified and reflects public product and funding information, not every feature.
t:
  10: "OPEN-SOURCE\n\nTRACER"
  14: "VOICE\n\nFOCUS"
  28: "RAISED\n\n$50M+"
  32: "BOUGHT\n\nIN 2026"
  40: "US\n\nBASED"
  6: BRAINTRUST
  9: 'NO'
  13: 'NO'
  27: 'YES'
  31: 'NO'
  39: 'YES'
  7: LANGCHAIN
  11: 'NO'
  15: 'NO'
  29: 'YES'
  33: 'NO'
  41: 'YES'
  8: ARIZE AI
  12: 'YES'
  16: 'NO'
  30: 'YES'
  34: 'YES'
  42: 'YES'
  19: LANGFUSE
  21: 'YES'
  23: 'NO'
  35: 'NO'
  37: 'YES'
  43: 'NO'
  20: RAINDROP
  22: 'NO'
  24: 'NO'
  36: 'YES'
  38: 'NO'
  44: 'YES'
  46: COVAL
  47: 'NO'
  48: 'YES'
  49: 'NO'
  50: 'NO'
  51: 'YES'
sources:
  - claim: "Arize Phoenix open source, Dynatrace deal Aug 2026"
    url: https://www.dynatrace.com/news/press-release/dynatrace-intends-to-acquire-arize/
    date: '2026-08-13'
    quote: "It is the only platform that is simultaneously OSS-native and stack-agnostic"
  - claim: "Langfuse Berlin, MIT, acquired by ClickHouse"
    url: https://www.invest-in.berlin/n/berlins-langfuse-joins-clickhouse/
    date: '2026-01'
    quote: "The deal brings Berlin-based Langfuse and its entire team into the ClickHouse ecosystem"
  - claim: "Coval total $31M"
    url: https://siliconangle.com/?p=773355
    date: '2026-06-25'
    quote: "The round brings Coval's total funding to $31 million since its 2024 launch."
```

### ed174
```yaml
status: ok
section: Top players
title: What have been the different waves of 'hot' startups over time?
note: We grouped companies by when their approach became visibly important through launches, funding rounds or acquisitions. It is a directional history, not a formal taxonomy.
t:
  6: "2019 - 2022\n\n\nArize, Fiddler, WhyLabs and Galileo formed around ML and data monitoring. Investors backed the idea that models need watching once live."
  7: "2023 - 2024\n\n\nLLM tooling took over. LangSmith, Langfuse, Helicone, Braintrust and HoneyHive launched, many from Y Combinator, to log and test prompts."
  8: "2025\n\n\nAgents moved to production. Raindrop, Laminar, Coval and Hamming built agent-first monitoring, simulation and voice testing."
  9: "TODAY\n\n\nBig groups bought Langfuse, Galileo, Traceloop and Arize, leaving LangChain and Braintrust as the large independents."
  10: "?\n\n\nFuture winners may close the loop from failure to fix, with evals teams trust and audit trails that regulators accept. Proof will decide."
```

### ed175
```yaml
status: ok
section: Top players
title: Which AI agent observability startups stand out?
note: We selected companies that recur in recent funding, customer and product news. This is a curated view, not an objective ranking.
t:
  19: LANGCHAIN
  18: It raised $300M at $3B, and 7,000+ groups use LangSmith
  21: RAINDROP
  20: It reached $50M of funding in nine months to watch live agents
  23: BRAINTRUST
  22: It raised $80M at $800M, with Notion, Stripe and Ramp as users
  25: PATRONUS
  24: It raised $50M as revenue grew more than 15 times in a year
  27: COVAL
  26: It raised $28M to test voice agents for 60+ organizations
```

### ed176
```yaml
status: ok
section: Top players
title: Which startups are in the news lately?
page: 1/2
note: We focused on companies whose main product traces, tests or monitors AI agents.
t:
  12: 2026 (NOV)
  13: LangChain raised $300M at a $3B valuation led by CapitalG, saying LangSmith is used by more than 7,000 organizations {1|LangChain}
  14: 2026 (SEP)
  15: Raindrop raised a CRV-led Series A, bringing its funding to $50M, and opened early access to Simulations for agents {1|Raindrop}
  16: 2026 (SEP)
  17: Braintrust put Patterns and a Debugger into public preview to group failing agent traces and find their causes {1|Braintrust}
  18: 2026 (AUG)
  19: Dynatrace agreed to buy Arize for $915M, with founders Jason Lopatecki and Aparna Dhinakaran joining at closing {1|Dynatrace}
  20: 2026 (JUN)
  21: Patronus AI raised a $50M Series B led by Greenfield Partners, with Datadog and Samsung joining, and unveiled DWM {1|TechCrunch}
  22: 2026 (JUN)
  23: Coval raised a $28M Series A led by Norwest to test and monitor voice agents, with Zoom and Deepgram as customers {1|SiliconANGLE}
sources:
  - claim: "Arize founders join Dynatrace"
    url: https://www.hpcwire.com/bigdatawire/this-just-in/dynatrace-to-acquire-ai-observability-leader-arize/
    date: '2026-08-13'
    quote: "Arize's two founders, Jason Lopatecki and Aparna Dhinakaran, will both join Dynatrace at closing."
```

### ed177
```yaml
status: ok
section: Top players
title: Which startups are in the news lately?
page: 2/2
note: We focused on companies whose main product traces, tests or monitors AI agents.
t:
  13: 2026 (MAY)
  14: Cisco completed its purchase of Galileo, whose agent evals and guardrails now feed AI Agent Monitoring in Splunk {1|Cisco}
  15: 2026 (MAR)
  16: Laminar raised a $3M seed led by Atlantic.vc for open-source tracing of long-running agents, used by Browser Use and OpenHands {1|Tech.eu}
  17: 2026 (MAR)
  18: ServiceNow bought Traceloop, the maker of OpenLLMetry, to add agent observability to its own AI Control Tower {1|Calcalist}
  19: 2026 (MAR)
  20: Mintlify bought Helicone, an open-source LLM tracing proxy used by 16,000 organizations, and put it in maintenance mode {1|HackerNoon}
  21: 2026 (FEB)
  22: Braintrust raised $80M led by ICONIQ at an $800M valuation to become the observability layer for production AI {1|Braintrust}
  23: 2026 (JAN)
  24: ClickHouse bought Langfuse, keeping it MIT open source, the same day it raised $400M at a reported $15B valuation {1|ClickHouse}
```

### ed178
```yaml
status: ok
section: Top players
title: Who are the current market leaders?
note: We use funding, customers, usage and product depth. This is directional because the market is young and no objective leaderboard exists.
t:
  9: "LIFECYCLE\nPLATFORMS"
  21: "PRODUCTION\nMONITORING"
  7: LangChain's LangSmith and Braintrust lead the all-in-one agent platforms
  19: Raindrop leads startups catching silent agent failures in live traffic
  12: "EVALS AND\nTESTING"
  10: Patronus AI and Braintrust lead agent evals and simulation
  24: "Voice and\nchat QA"
  22: Coval and Hamming AI lead simulated calls for voice agent testing
  15: "TRACING AND\nREPLAY"
  13: Langfuse, now in ClickHouse, and Arize Phoenix lead open-source tracing
  27: COST ANALYTICS
  25: Datadog leads token and cost tracking inside its wider platform
```

### ed182
```yaml
status: ok
section: Top players
title: Who leads each agent observability link, from trace to scale?
note: We selected leaders by visible usage, product depth and funding. The value chain is simplified for clarity.
t:
  11: CAPTURE
  12: EVALUATE
  13: MONITOR
  14: SIMULATE
  15: SCALE-UP
  16: LangSmith, Langfuse and Arize Phoenix lead trace capture, while OpenTelemetry formats spread across agent frameworks
  17: Braintrust and Patronus AI lead evals, turning traces into test sets and scores that decide whether a change ships
  18: Raindrop and Datadog lead live monitoring, flagging silent failures, loops and cost spikes in production traffic
  19: Coval, Hamming AI and Patronus AI lead simulation, testing agents against synthetic users before launch
  20: Datadog, Dynatrace, Cisco and ClickHouse now own or sell these tools at enterprise scale
```

### ed183
```yaml
status: ok
section: Top players
title: And at different regions of the world?
note: We mapped leadership by company headquarters and visible customers. Tools are sold worldwide, so regions show centers of activity.
regions:
  apac:
    name: INDIA
    text: India is home to OpenLIT and RagaAI, and Asia's spending on these tools grows about 34% a year.
  au:
    name: AUSTRALIA
    text: 'Australia hosts a flagship buyer: Commonwealth Bank runs dozens of AI apps on HoneyHive, serving 17M+ customers.'
  eu:
    name: EUROPE
    text: Europe produced Langfuse in Berlin, Giskard in Paris and Laminar in the UK, and ClickHouse bought Langfuse in January 2026.
  na:
    name: NORTH AMERICA
    text: 'North America is the deepest cluster: LangChain, Braintrust, Arize, Raindrop, Patronus AI and Coval are based there.'
sources:
  - claim: "HoneyHive supports dozens of AI apps at Commonwealth Bank"
    url: https://ai.engineer/orgs/honeyhive
    date: '2026-08'
    quote: "HoneyHive reported supporting dozens of AI applications at Commonwealth Bank (CBA), whose production agents serve 17M+ consumers"
```

### ed184
```yaml
status: ok
section: Top players
title: Any new disruptive startups emerging recently?
note: We selected younger companies with recent product launches or funding rounds tied directly to watching or testing AI agents.
t:
  12: 2026 (SEP)
  13: Raindrop, founded in 2023, raised a Series A led by CRV that took its funding to $50M in nine months {1|Raindrop}
  14: 2026 (JUN)
  15: Patronus AI, founded in 2023, unveiled Digital World Models that simulate software to test agents {1|Patronus AI}
  16: 2026 (JUN)
  17: Coval, launched in 2024 by an ex-Waymo engineer, raised $28M to test voice agents before they reach callers {1|Coval}
  18: 2026 (MAR)
  19: Laminar, a Y Combinator startup, raised $3M to trace long-running browser agents and replay each step {1|Laminar}
  20: 2025 (JUL)
  21: Cekura, a Y Combinator startup, raised $2.4M to test voice and chat agents with simulated conversations {1|Cekura}
  22: 2025 (APR)
  23: HoneyHive launched publicly with $7.4M, after AI requests on its platform grew 50 times in 2024 {1|HoneyHive}
```

### ed185
```yaml
status: ok
section: Top players
title: Which ones are disrupting the value chain?
t:
  11: CAPTURE
  12: EVALUATE
  13: MONITOR
  14: SIMULATE
  15: SCALE-UP
  16: Open-source tracers from Langfuse and Arize Phoenix let teams record agent runs for free on their own servers, undercutting paid tools
  17: Braintrust turns production failures into versioned test sets, so every prompt change is scored before it ships
  18: Raindrop uses small custom models to spot silent failures, such as wrong answers or agents stuck in a loop, that classic alerts miss
  19: Coval and Patronus AI test agents against simulated users and software before any customer sees them
  20: Dynatrace, Cisco and ClickHouse bought specialists to sell agent observability inside platforms enterprises already pay for
sources:
  - claim: "Braintrust turns production failures into versioned test datasets"
    url: https://research.contrary.com/report/braintrust
    date: '2026-11-10'
    quote: "It records how an application handles real requests and turns production failures into versioned test datasets."
```

### ed186
```yaml
status: ok
section: Top players
title: Which ones are working on moonshots?
note: A moonshot is a highly ambitious technical goal with major uncertainty, even when the company already sells a working product.
t:
  10: "🌐\n\nPatronus AI aims to simulate whole software worlds to test agents"
  8: "🔁\n\nBraintrust aims to let agents debug and improve other agents"
  7: "🤖\n\nRaindrop aims to catch every silent agent failure automatically"
  9: "🎙️\n\nCoval aims to make voice agents as reliable as a website"
  14: "🔗\n\nOpenTelemetry members aim for one trace format for every agent"
  12: "📜\n\nAudit-trail tools aim for agent records that regulators accept"
  11: "🧠\n\nJudge-model makers aim for evals as reliable as human reviewers"
  13: "⚡\n\nLaminar aims to trace agent runs that last days with thousands of steps"
```

### ed188
```yaml
status: no_data
comment: Only LangChain ($3B round) and Weights & Biases (about $1.7B buyout) clearly passed $1B among the companies of this market, and Datadog is a listed giant. Arize sold for $915M. The slide needs four companies.
```

### ed189
```yaml
status: no_data
comment: Same reason as ed188, too few companies passed $1B to fill the timeline.
```
