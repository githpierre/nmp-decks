# AI agent observability, chapter 06 Value creation (evergreen, written by Claude, 2 Dec 2026)

### ed101
```yaml
status: ok
title: What's commoditized today in the market?
note: We identified features that are now free or offered by many vendors. They remain necessary, but value is shifting to evals, silent failure detection, long traces and audit records.
t:
  7: PROMPT LOGS
  9: TOKEN COUNTS
  11: LATENCY METRICS
  13: BASIC TRACES
  15: JUDGE PROMPTS
  17: PROMPT TESTS
  19: SDK WRAPPERS
  21: CHARTS
  6: Logs of each prompt and answer, now free in most frameworks and clouds
  8: Counts of tokens used per call, shown by every model provider
  10: Speed and error rates per model call, tracked by any APM tool
  12: Simple traces of a single model call, offered by dozens of free tools
  14: Standard judge prompts that grade answers for tone or relevance
  16: Side-by-side tests of two prompts on a handful of sample questions
  18: Code wrappers that send model calls to a tracing tool in one line
  20: Usage and cost charts that every vendor shows on its home page
```

### ed102
```yaml
status: ok
title: Why has it become commoditized?
note: We see commoditization where labs and clouds give features away, open source sets the price or standards make tools easy to swap. New value therefore comes from trust, depth and scale.
t:
  7: PROMPT LOGS
  9: TOKEN COUNTS
  11: LATENCY METRICS
  13: BASIC TRACES
  15: JUDGE PROMPTS
  17: PROMPT TESTS
  19: SDK WRAPPERS
  21: CHARTS
  6: Because model labs and agent frameworks now log prompts by default
  8: Because OpenAI, Anthropic and Google report tokens in every response
  10: Because Datadog and other APM tools already measure every API call
  12: Because Langfuse and Arize Phoenix give single traces away for free
  14: Because open-source eval libraries share ready-made judge prompts
  16: Because every tool now ships a playground to compare prompts
  18: Because OpenTelemetry made one-line tracing a shared standard
  20: Because cost data comes free from the model providers' own bills
```

### ed103
```yaml
status: ok
title: Where is value created today?
page: 1/2
note: We derived these elements from the companies that won funding, customers and acquisitions in 2025 and 2026. The strongest value today sits in evals, live failure detection and long traces.
t:
  9: 'EVALS

    LOOP'
  7: Failures turned into tests that score every change before it reaches users
  12: 'SILENT

    FAILURES'
  10: Live detection of wrong answers, loops and drift that never throw any error code
  17: 'LONG AGENT

    RUNS'
  15: Traces of agent runs with thousands of steps, stored cheaply and searchable
```

### ed104
```yaml
status: ok
title: Where is value created today?
page: 2/2
note: We derived these elements from recent rounds, product launches and regulation. Value is increasingly created by voice testing, audit-grade records and one platform for every team.
t:
  9: 'VOICE

    TESTS'
  7: Thousands of simulated calls that test voice agents before real callers do
  12: 'AUDIT

    RECORDS'
  10: Tamper-proof records of what each agent did, kept for auditors and regulators
  17: 'ONE

    PLATFORM'
  15: One tool that traces, tests and monitors agents for every team in the company
```

### ed106-s1
```yaml
status: ok
t:
  6: VALUE CREATION
  3: TRACING AND REPLAY
  5: Tools that record every step of an agent run so teams can replay it
```

### ed107-s1
```yaml
status: ok
title: Who needs it the most?
note: We focus on the five groups where this segment creates the clearest value today. These are priority use cases, not a full list of clients.
t:
  21: TRACING AND REPLAY
  5: 'AGENT

    DEVELOPERS'
  7: They are engineers who need to see every prompt, tool call and answer of a run to find why it failed
  8: 'AI PLATFORM

    TEAMS'
  10: They are central teams that want one trace format for all the agents built across the company
  11: 'SUPPORT

    TEAMS'
  13: They are support staff who need the exact run behind a customer complaint within a few minutes
  14: 'SRE

    TEAMS'
  16: They are on-call engineers who replay a failing run to find the step that broke in production
  17: 'SECURITY

    TEAMS'
  19: They are teams that review which data and tools an agent touched during each of its runs
```

### ed108-s1
```yaml
status: ok
title: What does "maximum customer value" look like in practice?
t:
  5: TRACING AND REPLAY
  10: EXCEPTIONAL CUSTOMER EXPERIENCE
  7: A developer opens the trace of a failed run and sees each prompt, tool call and answer on one screen. She finds the wrong tool call in minutes, replays the run with the fix, and ships it the same afternoon with full confidence.
  12: VS
  9: BAD CUSTOMER EXPERIENCE
  6: The developer only has scattered logs from three services. She cannot see which step failed, cannot reproduce the run, and spends two days guessing before a customer reports the same failure again.
```

### ed109-s1
```yaml
status: ok
title: How does the money flow in this case?
t:
  14: TRACING AND REPLAY
  9: '🔍

    A team adds a tracing SDK'
  7: '🧭

    Every agent step is recorded'
  6: '📊

    Traces show where runs fail'
  8: '💳

    The team pays per trace'
  13: '🔁

    More agents send more traces'
  11: '🤝

    Other teams adopt the tool'
  10: '📈

    Volume lifts the monthly bill'
  12: '✅

    Bugs are fixed much faster'
```

### ed106-s2
```yaml
status: ok
t:
  6: VALUE CREATION
  3: PRODUCTION MONITORING
  5: Tools that watch live agents and flag wrong answers, loops and drift
```

### ed107-s2
```yaml
status: ok
title: Who needs it the most?
note: We focus on the five groups where this segment creates the clearest value today. These are priority use cases, not a full list of clients.
t:
  21: PRODUCTION MONITORING
  5: 'SRE

    TEAMS'
  7: They are reliability teams on call for live agents who need an alert when answers go wrong, not just servers
  8: 'SUPPORT

    TEAMS'
  10: They are support teams that need to know a failure is spreading before many customers complain about it
  11: 'PRODUCT

    TEAMS'
  13: They are product owners who watch user frustration and drops in agent quality after each release
  14: 'FINANCE

    TEAMS'
  16: They are finance teams that need to know when an agent stuck in a loop starts burning tokens
  17: 'RISK

    TEAMS'
  19: They are risk teams that must spot an agent that drifts from its rules before it causes harm
```

### ed108-s2
```yaml
status: ok
title: What does "maximum customer value" look like in practice?
t:
  5: PRODUCTION MONITORING
  10: EXCEPTIONAL CUSTOMER EXPERIENCE
  7: An alert fires when an agent starts giving wrong refund amounts after a model update. The on-call engineer sees the affected users, rolls back the change within the hour, and only a handful of customers ever saw a wrong answer.
  12: VS
  9: BAD CUSTOMER EXPERIENCE
  6: No alert fires because the servers look healthy. The agent gives wrong refund amounts for a week, customers flood support, and the team only learns about it from an angry post that spreads online.
```

### ed109-s2
```yaml
status: ok
title: How does the money flow in this case?
t:
  14: PRODUCTION MONITORING
  9: '🔍

    Live agent traffic is watched'
  7: '⚠️

    Models flag silent failures'
  6: '📊

    Teams see who was affected'
  8: '💳

    The client pays by volume'
  13: '🔁

    Each fix becomes a new check'
  11: '🤝

    More agents get monitored'
  10: '📈

    Alerts get more precise'
  12: '✅

    Fewer users see failures'
```

### ed106-s3
```yaml
status: ok
t:
  6: VALUE CREATION
  3: EVALS AND TESTING
  5: Tools that score agent answers against test sets before each release
```

### ed107-s3
```yaml
status: ok
title: Who needs it the most?
note: We focus on the five groups where this segment creates the clearest value today. These are priority use cases, not a full list of clients.
t:
  21: EVALS AND TESTING
  5: 'ML

    ENGINEERS'
  7: They are engineers who need to know whether a new prompt or model makes the agent better before release
  8: 'AGENT

    DEVELOPERS'
  10: They are developers who turn every failure into a test so the same bug never comes back again
  11: 'DOMAIN

    EXPERTS'
  13: They are lawyers, doctors and analysts who grade answers that a machine alone cannot judge
  14: 'AI

    LABS'
  16: They are model labs that stress-test agents in simulated worlds before they release new models
  17: 'PRODUCT

    TEAMS'
  19: They are product teams that need a clear score to decide whether a change is ready to ship
```

### ed108-s3
```yaml
status: ok
title: What does "maximum customer value" look like in practice?
t:
  5: EVALS AND TESTING
  10: EXCEPTIONAL CUSTOMER EXPERIENCE
  7: The team runs every prompt change against five hundred real cases that once failed. Scores show a clear gain on billing questions and a small loss on refunds, so they fix the refund prompt before release and ship with confidence.
  12: VS
  9: BAD CUSTOMER EXPERIENCE
  6: The team tries a new prompt on a few questions and it looks fine. In production it breaks refund answers that nobody tested, the problem shows up a week later, and they must roll back without knowing why.
```

### ed109-s3
```yaml
status: ok
title: How does the money flow in this case?
t:
  14: EVALS AND TESTING
  9: '🔍

    A team builds a test set'
  7: '🧪

    Every change is scored'
  6: '📊

    Scores show gains and losses'
  8: '💳

    The team pays per score'
  13: '🔁

    New failures become tests'
  11: '🤝

    Experts review hard cases'
  10: '📈

    Test sets grow every week'
  12: '✅

    Releases ship with proof'
```

### ed106-s4
```yaml
status: ok
t:
  6: VALUE CREATION
  3: COST AND USAGE ANALYTICS
  5: Tools that show the token cost, speed and use of every agent step
```

### ed107-s4
```yaml
status: ok
title: Who needs it the most?
note: We focus on the five groups where this segment creates the clearest value today. These are priority use cases, not a full list of clients.
t:
  21: COST AND USAGE ANALYTICS
  5: 'FINANCE

    LEADS'
  7: They are finance leads who need the token bill of each agent to stay inside the budget as usage grows
  8: 'PLATFORM

    TEAMS'
  10: They are platform teams that split the AI bill between business units and choose cheaper models
  11: 'AGENT

    DEVELOPERS'
  13: They are developers who find the steps that burn most tokens and shorten prompts to save money
  14: 'CAPACITY

    PLANNERS'
  16: They are planners who watch rate limits and latency so agents keep working at peak hours
  17: 'TECH

    EXECUTIVES'
  19: They are executives who need the cost per task of an agent to decide where to roll it out next
```

### ed108-s4
```yaml
status: ok
title: What does "maximum customer value" look like in practice?
t:
  5: COST AND USAGE ANALYTICS
  10: EXCEPTIONAL CUSTOMER EXPERIENCE
  7: A cost view shows that one research agent spends most of its tokens on a single summary step. The team moves that step to a smaller model, cuts the monthly bill sharply and keeps the same quality on all of its tests.
  12: VS
  9: BAD CUSTOMER EXPERIENCE
  6: The monthly AI bill doubles with no explanation. Finance freezes new agent projects, the team spends weeks reading invoices and logs, and the cause turns out to be one agent stuck in a loop since the last release.
```

### ed109-s4
```yaml
status: ok
title: How does the money flow in this case?
t:
  14: COST AND USAGE ANALYTICS
  9: '🔍

    Tokens are tracked per step'
  7: '💰

    Costs are split by agent'
  6: '📊

    Teams see the costliest steps'
  8: '💳

    The client pays a platform fee'
  13: '🔁

    Savings fund new agents'
  11: '🤝

    Finance joins the buyers'
  10: '📈

    Cheaper models are chosen'
  12: '✅

    Bills stay inside budget'
```

### ed106-s5
```yaml
status: ok
t:
  6: VALUE CREATION
  3: VOICE AND CHAT QA
  5: Tools that test voice and chat agents with thousands of simulated users
```

### ed107-s5
```yaml
status: ok
title: Who needs it the most?
note: We focus on the five groups where this segment creates the clearest value today. These are priority use cases, not a full list of clients.
t:
  21: VOICE AND CHAT QA
  5: 'CONTACT

    CENTERS'
  7: They are contact centers that replace human agents with voice AI and must keep every call on track
  8: 'VOICE AI

    STARTUPS'
  10: They are startups building voice agents that must test accents, noise and interruptions before launch
  11: 'HEALTH

    PROVIDERS'
  13: They are clinics and insurers that use voice agents for bookings and must avoid any wrong advice
  14: 'BANKS AND

    INSURERS'
  16: They are banks and insurers whose chat agents must follow strict rules on every single call
  17: 'QA

    TEAMS'
  19: They are quality teams that used to listen to calls by hand and now review only the flagged ones
```

### ed108-s5
```yaml
status: ok
title: What does "maximum customer value" look like in practice?
t:
  5: VOICE AND CHAT QA
  10: EXCEPTIONAL CUSTOMER EXPERIENCE
  7: Before launch, a voice agent takes ten thousand simulated calls with accents, noise and interruptions. Failed calls become tests, the agent is fixed, and once live every real call is scored so that only the doubtful ones reach a human.
  12: VS
  9: BAD CUSTOMER EXPERIENCE
  6: Staff test the voice agent with a few calls in a quiet office. On launch day real callers interrupt, speak with accents and call from cars, the agent gets lost, and the company switches back to human staff within a month.
```

### ed109-s5
```yaml
status: ok
title: How does the money flow in this case?
t:
  14: VOICE AND CHAT QA
  9: '🔍

    A team defines call scenarios'
  7: '🎙️

    Simulated callers test the agent'
  6: '📊

    Failed calls are flagged'
  8: '💳

    The client pays per test minute'
  13: '🔁

    Live calls feed new tests'
  11: '🤝

    QA teams review flagged calls'
  10: '📈

    Coverage grows with each release'
  12: '✅

    Callers reach a reliable agent'
```

### ed106-s6
```yaml
status: ok
t:
  6: VALUE CREATION
  3: LIFECYCLE PLATFORMS
  5: Platforms that trace, test and monitor agents in one single product
```

### ed107-s6
```yaml
status: ok
title: Who needs it the most?
note: We focus on the five groups where this segment creates the clearest value today. These are priority use cases, not a full list of clients.
t:
  21: LIFECYCLE PLATFORMS
  5: 'AI PLATFORM

    TEAMS'
  7: They are central teams that want one tool to trace, test and monitor every agent in the company
  8: 'TECH

    EXECUTIVES'
  10: They are executives who want one vendor, one contract and one security review for all agent tools
  11: 'AGENT

    DEVELOPERS'
  13: They are developers who move from a test in the morning to a live alert without switching tools
  14: 'BUYING

    TEAMS'
  16: They are buyers who prefer one platform deal over five small contracts with young vendors
  17: 'SECURITY

    TEAMS'
  19: They are security teams that approve one platform and its data rules instead of many tools
```

### ed108-s6
```yaml
status: ok
title: What does "maximum customer value" look like in practice?
t:
  5: LIFECYCLE PLATFORMS
  10: EXCEPTIONAL CUSTOMER EXPERIENCE
  7: A bank picks one platform for its forty agent teams. Traces, test sets and live alerts sit in one place, the security review is done once, and every team ships changes with the same checks from test to production.
  12: VS
  9: BAD CUSTOMER EXPERIENCE
  6: Each team picks its own tool for traces, tests and alerts. The bank pays five vendors, runs five security reviews, cannot compare quality across teams, and loses months when one vendor is bought and changes its plans.
```

### ed109-s6
```yaml
status: ok
title: How does the money flow in this case?
t:
  14: LIFECYCLE PLATFORMS
  9: '🔍

    A company picks one platform'
  7: '🧩

    Teams trace, test and monitor'
  6: '📊

    Quality is compared across teams'
  8: '💳

    The company pays seats and usage'
  13: '🔁

    New teams join the platform'
  11: '🤝

    One yearly contract is signed'
  10: '📈

    Usage grows with every agent'
  12: '✅

    Agents ship with shared checks'
```
