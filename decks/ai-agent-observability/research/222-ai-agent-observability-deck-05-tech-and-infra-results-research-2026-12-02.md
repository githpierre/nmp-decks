# AI Agent Observability, chapter 05 Tech and infra (research 2 Dec 2026)

### ed087
```yaml
status: ok
section: Tech and infra
title: What are the tech and infra layers?
page: 1/2
t:
  7: SDKs
  10: Code libraries inside the agent record each model call, tool call and handoff
  9: STANDARDS
  11: OpenTelemetry names let one trace format work across frameworks and backends
  21: LAYERS
  12: TRACE STORES
  14: Fast column databases keep billions of spans, some of them megabytes each
  13: REPLAY
  15: Session views rebuild every step of a run so a team can see where it broke
sources:
  - claim: "OpenTelemetry GenAI conventions cover model calls, tool execution, retrieval and agent runs"
    url: https://www.dash0.com/knowledge/opentelemetry-genai-semantic-conventions-explained
    date: '2026-09-14'
    quote: "span, metric, and event definitions for model calls, tool execution, retrieval, memory, and full agent runs"
  - claim: "Langfuse runs on ClickHouse"
    url: https://clickhouse.com/blog/clickhouse-acquires-langfuse-open-source-llm-observability
    date: '2026-01-16'
    quote: "Langfuse's architecture runs entirely on ClickHouse, both in the cloud offering and for self-hosted deployments."
  - claim: "HoneyHive handles multi-megabyte spans"
    url: https://alleywatch.com/2025/04/honeyhive-ai-observability-platform-mohak-sharma/
    date: '2025-04'
    quote: "built to handle huge volumes of AI events, including multi-megabyte spans from large context windows"
```

### ed088
```yaml
status: ok
section: Tech and infra
title: What are the tech and infra layers?
page: 2/2
t:
  7: EVALS
  10: Scoring code, human review and judge models grade outputs against test datasets
  9: MONITORS
  11: Online checks flag loops, wrong answers, drift and angry users in live traffic
  21: LAYERS
  12: SIMULATE
  14: Synthetic users and fake tools test agents against thousands of scenarios
  13: COST
  15: Token, latency and spend meters show which agent step burns the budget
sources:
  - claim: "Raindrop monitors signals like user frustration and agent stuck in a loop"
    url: https://dealroom.co/companies/raindrop/
    date: '2025'
    quote: "monitoring of previously invisible signals like User Frustration or custom-defined alerts such as Agent Stuck in a Loop"
  - claim: "Coval runs tens of millions of simulated tests on voice agents"
    url: https://thenextweb.com/news/coval-28m-series-a-voice-ai-testing
    date: '2026-06-25'
    quote: "Coval runs tens of millions of simulated tests on a voice agent."
```

### ed089
```yaml
status: ok
section: Tech and infra
title: Does every layer carry the same weight?
note: We ranked these layers directionally from what the best-funded vendors sell and what agent teams report using, not from a standard industry score.
t:
  38: RANKING
  6: TRACING
  14: Captures every step of a run, so without it nothing else can be measured or fixed
  7: EVALS
  24: Turns traces into scores, which decide whether a change can ship to customers
  8: Monitors
  26: Catch failures in live traffic that no test dataset could anticipate
  9: STORAGE
  28: Keeps months of large traces searchable, which drives most of the hosting cost
  10: SIMULATE
  30: Finds rare failures before launch, but only as good as its scenarios
  11: STANDARDS
  32: Lets teams switch vendors, so it shapes lock-in more than daily value
  12: COST
  34: Matters once agents scale, because long runs can make token bills jump fast
  13: REPLAY
  36: Speeds up debugging, but adds little once tracing and evals are in place
sources:
  - claim: "89% of organizations have observability, 52% run evals"
    url: https://dev.to/syncsoftai/the-eval-gap-your-agent-has-observability-but-no-idea-if-its-any-good-1551
    date: '2026'
    quote: "89% of teams running agents in production have implemented observability, but only 52% have implemented evaluations"
```

### ed090
```yaml
status: ok
section: Tech and infra
title: Where does 80% of AI agent observability value sit?
note: We treated traces joined to evals as the main value pool because the best-funded vendors, Braintrust, LangSmith and Arize, all sell the two together.
t:
  9: "💰 💰 💰 💰 💰 💰 💰 💰 💰\n💰 💰 💰 💰 💰 💰 💰 💰 💰\n💰 💰 💰 💰 💰 💰 💰 💰 💰\n💰 💰 💰 💰 💰 💰 💰 💰 💰\n💰 💰 💰 💰 💰 💰 💰 💰 💰\n💰 💰 💰 💰 💰 💰 💰 💰 💰\n💰 💰 💰 💰 💰 💰 💰 💰 💰\n💰 💰 💰 💰 💰 💰 💰 💰 💰\n\n💰 💰 💰 💰 💰 💰 💰 💰 💰\n💰 💰 💰 💰 💰 💰 💰 💰 💰"
  8: "Most value today sits in tracing joined to evals, because teams pay to see what an agent did and to prove that a change made it better.\n\n\nProduction monitoring comes next, as agents in live traffic fail in ways that no test set predicted.\n\n\nWinners will join traces, scores and live alerts in one loop, and store very large traces cheaply as agent runs grow longer."
sources:
  - claim: "Braintrust connects evals and observability in one workflow"
    url: https://marketplace.microsoft.com/en-us/product/braintrustdev.b591885a-f8cd-49c4-9f66-fb81342dbcec
    date: '2026'
    quote: "By connecting evals and observability in one workflow, Braintrust helps teams"
```

### ed091
```yaml
status: ok
section: Tech and infra
title: How has tech and infra evolved over the years?
note: We used product launches rather than research papers because they show when each technique became something teams could use and buy.
t:
  6: "2019 - 2022\n\n\nML monitoring startups such as Arize, WhyLabs and Fiddler tracked drift in classic models, while APM tools watched servers, not answers"
  7: "2023\n\n\nLLM apps went live, and LangSmith, Langfuse and Helicone logged prompts, outputs and token costs for each model call in one view"
  8: "2024 - 2025\n\n\nTools moved to multi-step agent traces and evals, OpenTelemetry drafted GenAI rules, and Datadog launched agent monitoring"
  9: "TODAY\n\n\nAgent runs last hours with thousands of tool calls, so vendors add simulations, automatic issue detection and live evals"
  10: "?\n\n\nNext tools may let agents fix other agents, turning failed traces into new tests and prompt changes with little human work"
sources:
  - claim: "Agent runs can last days with thousands of tool calls"
    url: https://pulse2.com/raindrop-raises-series-a-led-by-crv-bringing-total-funding-to-50-million-for-ai-agent-reliability-platform/
    date: '2026-09-17'
    quote: "individual agent runs can now last for days and involve thousands of tool calls"
  - claim: "Datadog AI Agent Monitoring generally available June 2025"
    url: https://investors.datadoghq.com/news-releases/news-release-details/datadog-expands-llm-observability-new-capabilities-monitor
    date: '2025-06-10'
    quote: "Now generally available, Datadog's AI Agent Monitoring instantly maps each agent's decision path"
```

### ed092
```yaml
status: ok
section: Tech and infra
title: What were the latest tech and infra developments?
page: 1/2
note: We kept launches with a direct effect on how teams trace, test and watch agents, using company releases and documentation.
t:
  13: '2025'
  14: Datadog made AI Agent Monitoring generally available, drawing each agent's decision path as an interactive graph
  15: '2025'
  16: AWS launched AgentCore Observability, which traces agents built with any framework into Amazon CloudWatch
  17: '2025'
  18: Galileo released a free Agent Reliability Platform, with a graph engine that maps every branch and tool call of an agent
  19: '2025'
  20: W&B Weave added online evaluations that score live production agent traffic on any cloud, soon after CoreWeave bought W&B
  21: '2025'
  22: AWS made generative AI observability generally available in CloudWatch, covering agents run on Bedrock AgentCore
  23: '2025'
  24: Datadog began reading OpenTelemetry GenAI conventions natively, so teams can instrument agents once and switch tools
sources:
  - claim: "AgentCore Observability introduced at AWS Summit New York 2025"
    url: https://aws.amazon.com/blogs/machine-learning/build-trustworthy-ai-agents-with-amazon-bedrock-agentcore-observability
    date: '2025-07'
    quote: "At the AWS Summit New York City 2025, we introduced Amazon Bedrock AgentCore Observability"
  - claim: "Galileo free Agent Reliability Platform"
    url: https://www.apmdigest.com/galileo-announces-free-agent-reliability-platform
    date: '2025-07-16'
    quote: "Framework-agnostic Graph Engine that renders every branch, decision, and tool call"
  - claim: "W&B Weave Online Evaluations"
    url: https://wf.coreweave.com/news/coreweave-and-weights-biases-announce-new-products-and-capabilities-helping-ai-developers-iterate-faster-on-models-and-agents
    date: '2025-06-18'
    quote: "W&B Weave Online Evaluations gives developers real-time insights into how their AI agents are performing in production on any cloud platform"
  - claim: "CloudWatch generative AI observability GA"
    url: https://aws.amazon.com/about-aws/whats-new/2025/10/generative-ai-observability-amazon-cloudwatch
    date: '2025-10-13'
    quote: "Amazon CloudWatch announces the general availability of generative AI observability"
  - claim: "Datadog supports OTel GenAI conventions natively"
    url: https://www.datadoghq.com/blog/llm-otel-semantic-convention/
    date: '2025-12-01'
    quote: "Datadog now natively supports OpenTelemetry GenAI Semantic Conventions (v1.37 and up)"
```

### ed093
```yaml
status: ok
section: Tech and infra
title: What were the latest tech and infra developments?
page: 2/2
note: We used company releases and standards changelogs to capture the 2026 milestones that most changed how agents are traced and tested.
t:
  13: '2026'
  14: AWS made AgentCore Evaluations generally available, scoring agent quality inside the same CloudWatch dashboards
  15: '2026'
  16: Laminar raised a $3M seed for open-source tracing of long-running agents, used by Browser Use and OpenHands
  17: '2026'
  18: Patronus AI unveiled Digital World Models, simulated software worlds that stress-test AI agents before they launch
  19: '2026'
  20: OpenTelemetry moved its GenAI conventions to a dedicated repository, so agent tracing standards can ship faster
  21: '2026'
  22: Braintrust added Patterns and a Debugger in preview, grouping failing traces so teams can find root causes faster
  23: '2026'
  24: Raindrop opened Simulations in early access, testing agent changes against real behavior before they reach users
sources:
  - claim: "AgentCore Evaluations GA 31 March 2026"
    url: https://aws.amazon.com/blogs/aws/amazon-bedrock-agentcore-adds-quality-evaluations-and-policy-controls-for-deploying-trusted-ai-agents/
    date: '2026-03-31'
    quote: "Updated on March 31, 2026, Amazon Bedrock AgentCore Evaluations is now generally available."
  - claim: "Laminar $3M seed, customers Browser Use and OpenHands"
    url: https://www.thesaasnews.com/news/laminar-raises-3-million-seed-round
    date: '2026-03-18'
    quote: "the company serves customers such as Browser Use, OpenHands, Rye.com, and Alai"
  - claim: "Patronus Digital World Models"
    url: https://www.hpcwire.com/bigdatawire/this-just-in/patronus-ai-raises-50m-series-b-and-unveils-1st-digital-world-models-for-ai-agents/
    date: '2026-06-26'
    quote: "unveiled its Digital World Models, a new class of large-scale simulation environments"
  - claim: "GenAI conventions moved to semantic-conventions-genai with v1.42.0"
    url: https://pub.towardsai.net/tracing-ai-agents-what-otels-genai-spans-actually-capture-560fafc96de2
    date: '2026-06-12'
    quote: "They moved to a dedicated repository, semantic-conventions-genai, so the GenAI working group can ship faster"
  - claim: "Braintrust Patterns and Debugger public preview"
    url: https://latent.space/wiki/braintrust-539b9f91/
    date: '2026-09-03'
    quote: "On 3 September 2026, Braintrust added Patterns, Debugger, and an enhanced Loop experience in public preview."
  - claim: "Raindrop Simulations early access"
    url: https://digg.com/ai/76umcfdl
    date: '2026-09-17'
    quote: "Raindrop announced its Series A and early access to Simulations on September 17, 2026."
```

### ed094
```yaml
status: ok
section: Tech and infra
title: What are the solvable bottlenecks?
note: We selected bottlenecks that agent teams and vendors repeatedly describe in 2026 surveys and product updates as fixable but not yet solved.
t:
  39: BOTTLENECK
  38: EXPLANATION
  41: BOTTLENECK
  40: EXPLANATION
  7: "EVAL\nQUALITY"
  5: Judge models that grade agents can be wrong themselves, so scores still need human checks
  24: "OPEN\nSTANDARDS"
  22: OpenTelemetry's naming rules for agents are still in Development, not yet stable
  11: "TRACE\nSIZE"
  9: Long agent runs produce huge traces that are slow and costly to store and search
  28: "MULTI\nAGENT"
  26: Handoffs between many agents break traces into pieces that are hard to join again
  15: "DATA\nPRIVACY"
  13: Traces hold customer prompts and data that many firms cannot send to a SaaS tool
  32: "ROOT\nCAUSE"
  30: A failure can come from the prompt, the model, a tool, the data or another agent
  19: "SILENT\nFAILURES"
  17: Agents give wrong answers with no error code, so classic alerts never fire
  36: "TEST\nCOVERAGE"
  34: Test sets miss rare real-world cases, so passing evals do not prove an agent is safe
sources:
  - claim: "Every gen_ai attribute still at Development status in mid-2026"
    url: https://dev.to/azena-ai/opentelemetrys-genai-semantic-conventions-are-not-stable-yet-heres-what-actually-shipped-in-2026-3mke
    date: '2026-07-16'
    quote: "every single gen_ai.* attribute, span, metric, and event in the official OpenTelemetry registry carries the stability badge Development"
```

### ed095
```yaml
status: ok
section: Tech and infra
title: Why can't we solve them yet?
note: We tied each reason to how agents and their data actually behave rather than assuming a single product release can solve the full problem.
t:
  39: BOTTLENECK
  38: REASON WHY
  41: BOTTLENECK
  40: REASON WHY
  7: "EVAL\nQUALITY"
  5: Judges share the blind spots of the models they grade, and human reviewers are slow and costly
  24: "OPEN\nSTANDARDS"
  22: Models, frameworks and protocols like MCP change faster than standards bodies meet
  11: "TRACE\nSIZE"
  9: Agent runs can last days with thousands of tool calls, and every step must be kept
  28: "MULTI\nAGENT"
  26: Each framework passes context in its own way, so trace links get lost between agents
  15: "DATA\nPRIVACY"
  13: Self-hosting fixes privacy but moves storage and upkeep onto the customer
  32: "ROOT\nCAUSE"
  30: Models are not deterministic, so one input can fail once and pass the next time
  19: "SILENT\nFAILURES"
  17: Quality has no single metric, so tools must learn what wrong means for each product
  36: "TEST\nCOVERAGE"
  34: Real users find new paths every day, faster than teams can write new test cases
```

### ed096
```yaml
status: ok
section: Tech and infra
title: When can we realistically expect to solve them?
note: We base these estimates on today's product releases and the pace of the OpenTelemetry GenAI group. They are directional rather than consensus forecasts.
t:
  39: BOTTLENECK
  38: WHY THIS TIMELINE
  41: BOTTLENECK
  40: WHY THIS TIMELINE
  7: "EVAL\nQUALITY"
  5: Judge models improve with each release, but trusted scores still need large human-labeled sets
  24: "OPEN\nSTANDARDS"
  22: The GenAI working group now ships on its own, but a stable release needs vendors to agree
  42: '2028'
  46: '2027'
  11: "TRACE\nSIZE"
  9: Column databases already store billions of spans, and cheaper tiered storage is arriving fast
  28: "MULTI\nAGENT"
  26: Agent protocols are young, so shared trace context across vendors will take a few years
  43: '2027'
  47: '2028'
  15: "DATA\nPRIVACY"
  13: Bring-your-own-cloud and redaction tools exist, but banks need audits first
  32: "ROOT\nCAUSE"
  30: Debugger agents can suggest causes, but proving the true cause still needs an expert
  44: '2027'
  48: '2029'
  19: "SILENT\nFAILURES"
  17: Automatic issue detection is early, and each product defines failure in its own way
  36: "TEST\nCOVERAGE"
  34: Simulations widen coverage, but open-ended agents can always meet a case no one tested
  45: '2029'
  49: '2030'
```

### ed097
```yaml
status: ok
section: Tech and infra
title: Which bold bets could reshape AI agent observability?
note: We grounded the bets in current product directions such as automatic issue detection, simulations before launch, shared trace standards and audit logs.
t:
  9: SELF-HEALING AGENTS
  12: ONE AGENT TRACE
  15: LIVE SIMULATIONS
  18: OUTCOME BILLING
  33: "NEAR-TERM HORIZON\n(0-5 YEARS)"
  7: It is a monitor that spots a failing agent and ships a tested fix to its prompt on its own
  10: It is one shared trace format that follows a task across agents from different vendors and clouds
  13: It is a copy of production traffic that replays every agent change before users see it
  16: It is pricing tied to tasks an agent completes, measured by the observability tool itself
  21: AGENT AUDIT TRAIL
  24: AGENT INSURANCE
  27: AGENTS WATCH AGENTS
  30: ZERO-TOUCH QA
  34: "LONG-TERM HORIZON\n(5-10 YEARS)"
  19: It is a tamper-proof record of every agent action that regulators and insurers accept
  22: It is cover for agent mistakes, priced from the failure rates that monitoring tools measure
  25: It is a fleet of small models that watches other agents and stops them before harm
  28: It is quality checks with no human in the loop, where new tests write themselves from failures
```

### ed098
```yaml
status: ok
section: Tech and infra
title: Which companies are working on groundbreaking tech today?
t:
  8: BRAINTRUST
  6: They join traces and evals in one loop and built their own database for AI logs
  24: COVAL
  22: They run millions of simulated calls to test voice agents for accents and interruptions
  11: RAINDROP
  9: They detect silent agent failures in live traffic with small custom models
  27: LAMINAR
  25: They trace long-running browser agents and replay each step for debugging
  14: LANGFUSE
  12: They offer open-source tracing that thousands of teams host on their own servers
  30: ARIZE
  28: They pair Phoenix, an open-source tracer, with an enterprise agent platform
  17: PATRONUS AI
  15: They build simulated digital worlds that stress-test agents before release
  33: HAMMING
  31: They place thousands of simultaneous phone calls to test voice AI agents
logos:
  - {name: Braintrust, domain: braintrust.dev}
  - {name: Coval, domain: coval.dev}
  - {name: Raindrop, domain: raindrop.ai}
  - {name: Laminar, domain: lmnr.ai}
  - {name: Langfuse, domain: langfuse.com}
  - {name: Arize AI, domain: arize.com}
  - {name: Patronus AI, domain: patronus.ai}
  - {name: Hamming AI, domain: hamming.ai}
sources:
  - claim: "Braintrust built its own database for AI observability"
    url: https://www.braintrust.dev/blog/announcing-series-b
    date: '2026-02-17'
    quote: "even built our own database to manage the complexity that AI observability entails"
  - claim: "Raindrop uses small custom models"
    url: https://dealroom.co/companies/raindrop/
    date: '2025'
    quote: "Raindrop uses small, custom AI models that adapt to each AI product"
  - claim: "Hamming places thousands of phone calls simultaneously"
    url: https://www.businesswire.com/news/home/20241218104943/en
    date: '2024-12-18'
    quote: "Hamming.ai can place thousands of phone calls to client voice agents simultaneously"
  - claim: "Arize Phoenix open source and Arize AX"
    url: https://arize.com/?p=21092
    date: '2025-02-20'
    quote: "Prefer open source? Try Arize Phoenix for self-hosted, open source agent observability."
```

### iv_pipeline
```yaml
status: ok
section: Tech and infra
title: Which agent observability products launched recently?
note: We list eight representative products launched or expanded in the last 12 months because the slide has eight fixed rows. Many more exist.
t:
  38: SCALE
  34: Langfuse, now in ClickHouse, serves Intuit, Twilio and Merck
  37: CLICKHOUSE · TRACING
  27: LAUNCH
  26: Laminar · Debug
  24: Open-source tracing and replay for long-running browser agents
  23: SCALE
  22: COVAL · VOICE QA
  20: Simulated calls and live monitoring for 60+ voice AI teams
  19: SCALE
  18: LANGCHAIN · PLATFORM
  16: LangSmith, used by 7,000+ groups to trace and test agents
  15: BETA
  12: Digital World Models stress-test agents in simulated software
  14: PATRONUS AI · SIMULATION
  11: LAUNCH
  10: AWS · EVALS
  8: AgentCore Evaluations scores agent quality next to CloudWatch traces
  7: BETA
  6: RAINDROP · TESTING
  4: Simulations test agent changes against real traffic before launch
  3: BETA
  2: BRAINTRUST · DEBUG
  0: Patterns and Debugger group failing agent traces by root cause
sources:
  - claim: "Coval works with over 60 organizations including Zoom and Deepgram"
    url: https://www.fiercehealthcare.com/ai-and-machine-learning/coval-raises-28m-series-address-ai-voice-agent-reliability-compliance
    date: '2026-06-25'
    quote: "Coval works with over 60 organizations, including Zoom and Deepgram and Fortune 500 enterprises."
  - claim: "Langfuse enterprise users"
    url: https://clickhouse.com/fr/blog/clickhouse-acquires-langfuse-open-source-llm-observability
    date: '2026-01-16'
    quote: "Enterprise users like Intuit, Twilio, 7-Eleven, Merck, and numerous others"
```

### ed099p
```yaml
status: ok
section: Tech and infra
title: "Which agent observability tool has\nthe most complete tech today?"
companies:
- name: Langfuse
- name: Opik
- name: LangSmith
- name: Braintrust
- name: Datadog
features:
- header: Agent|tracing
  values: [1, 1, 1, 1, 1]
- header: Online|evals
  values: [1, 1, 1, 1, 1]
- header: Offline|experiments
  values: [1, 1, 1, 1, 1]
- header: Open|source
  values: [1, 1, 0, 0, 0]
- header: Self|hosting
  values: [1, 1, 1, 1, 0]
- header: OTel|ingest
  values: [1, 1, 1, 1, 1]
- header: Free|tier
  values: [1, 1, 1, 1, 0]
logos:
  - {name: Langfuse, domain: langfuse.com}
  - {name: Opik, domain: comet.com}
  - {name: LangSmith, domain: langchain.com}
  - {name: Braintrust, domain: braintrust.dev}
  - {name: Datadog, domain: datadoghq.com}
note:
- We checked each tool's docs and pricing page, feature by feature
- Datadog offers a trial, not a free tier, and does not self-host
sources:
  - claim: "Langfuse MIT open source, self-hosting, Core plan $29 and free Hobby tier"
    url: https://langfuse.com/compare
    date: '2026'
    quote: "Langfuse Core $29 · unlimited users"
  - claim: "LangSmith Developer plan free, self-hosting on Enterprise only"
    url: https://pctechmag.com/?p=102238
    date: '2026'
    quote: "Enterprise custom price. This is the only plan with self-hosting."
  - claim: "Braintrust hybrid deployment model"
    url: https://marketplace.microsoft.com/en-us/product/braintrustdev.b591885a-f8cd-49c4-9f66-fb81342dbcec
    date: '2026'
    quote: "offers a hybrid deployment model for customers with certain data requirements"
  - claim: "Datadog LLM Experiments and OTel GenAI support"
    url: https://www.datadoghq.com/blog/llm-otel-semantic-convention/
    date: '2025-12-01'
    quote: "Datadog now natively supports OpenTelemetry GenAI Semantic Conventions (v1.37 and up)"
```
