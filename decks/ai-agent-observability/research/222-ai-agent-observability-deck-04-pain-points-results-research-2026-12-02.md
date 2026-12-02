# AI agent observability, chapter 04 Pain points (evergreen, written by Claude, 2 Dec 2026)

### ed054
```yaml
status: ok
title: What are the pain points of yesterday vs. today?
note: 'We grouped the market into phases: classic ML monitoring, the first LLM apps, the agent wave and today. We used surveys, product launches and vendor docs.'
t:
  6: '2019 - 2022

    Teams ran classic ML models and watched data drift, while chatbots followed scripts that rarely needed any deep monitoring'
  7: '2023

    LLM apps went live fast, but teams logged prompts in spreadsheets and had no way to check answers or track the token bill'
  8: '2024 - 2025

    Agents began calling tools and other agents, so one task meant dozens of steps that classic monitoring could not follow'
  9: 'TODAY

    Tracing is common, but only half of teams run evals, silent failures slip through and big platforms push their own tools'
  10: '?

    Teams will need evals they trust, alerts for silent failures and audit records that regulators accept for every agent'
```

### ed055
```yaml
status: ok
title: Which old problems are now behind us?
note: We treat these as problems that new products have removed for many teams. They do not mean that every company now uses these tools.
t:
  5: Teams could not see what happened inside an AI app at runtime
  7: Tracing tools now record every prompt, tool call and answer of a run in one view that any engineer can open
  8: Every agent framework needed its own custom logging code
  10: OpenTelemetry GenAI formats now let one trace work across most agent frameworks and backends
  11: Testing a voice agent meant staff calling it again and again by hand
  13: Coval and Hamming now run thousands of simulated calls at once, with accents, noise and interruptions
  14: The cost of each model call was hidden in one monthly cloud bill
  16: Cost views now show the token spend of each step and each agent, so teams see what burns the budget
  17: Free tools meant sending all the data to a vendor's cloud
  19: Langfuse and Arize Phoenix now run free on a company's own servers, so traces never leave its network
  20: Datadog and similar tools could not read model answers
  22: Datadog, Dynatrace and Splunk now trace each step an agent takes, next to the servers they already watch
```

### ed056
```yaml
status: ok
title: What problems do all players face?
page: 1/2
note: We kept the problems that come back in surveys, vendor docs and incident reports. We skipped generic startup issues and focused on running agents in production.
t:
  25: 'Agents fail

    without errors'
  23: 'You need quality

    checks on output'
  8: 'Runs have

    thousands of steps'
  6: 'You need full

    traces'
  29: 'Evals can

    be wrong'
  27: 'You need human

    review too'
  12: 'Models change

    every month'
  10: 'You need tests

    after each update'
  33: 'Traces hold

    customer data'
  31: 'You need data

    redaction'
  16: 'Token bills

    jump fast'
  14: 'You need cost

    alerts'
  37: 'Agents call

    other agents'
  35: 'You need linked

    traces'
  20: 'Bugs are hard

    to reproduce'
  18: 'You need replay

    of each run'
```

### ed057
```yaml
status: ok
title: What problems do all players face?
page: 2/2
note: We separated the problems of running agents from those of selling tools. The second set matters once a product works, because buyers, prices, rivals and investors still decide who wins.
t:
  25: 'Big platforms

    bundle the feature'
  23: 'You need a

    clear edge'
  8: 'Open source

    caps prices'
  6: 'You need a paid

    cloud'
  29: 'Buyers fear

    lock-in'
  27: 'You need open

    standards'
  12: 'Labs ship

    free tools'
  10: 'You need multi

    vendor support'
  33: 'Leaders get

    bought'
  31: 'You need clear

    roadmaps'
  16: 'Few budgets

    are fixed'
  14: 'You need proof

    of savings'
  37: 'Pilots stall

    before launch'
  35: 'You need live

    agents'
  20: 'Security reviews

    are slow'
  18: 'You need self

    hosting'
```

### ed059
```yaml
status: ok
title: Which problems are startups going after?
t:
  16: 'Tracing

    gaps'
  11: 'Silent

    failures'
  14: 'Eval

    quality'
  21: 'Pain points change sharply by buyer.


    Broad statements quickly mislead.

    So we split agent developers, AI platform teams, ML engineers, SRE teams and security teams into five groups first.'
  13: 'Token

    costs'
  12: 'Data

    privacy'
  15: 'Voice

    testing'
  18: 'Root

    cause'
  19: 'Audit

    records'
```

### ed060
```yaml
status: ok
title: How will we proceed?
note: We break the market down before scoring because the same tracing tool creates very different value and risk for a developer, an on-call engineer or a security team.
t:
  9: '😣

    PAIN POINTS


    We list each group''s main pains and score them to rank them.'
  6: '🎯

    GOAL


    Find the pains that matter most in agent observability, and who feels them.'
  7: '🏷️

    CATEGORIES


    We split the market by buyer, because who pays and what they need differ.'
  8: '👥

    SEGMENTS


    For each buyer, we list the people who decide, pay, use and check the tools.'
```

### ed061
```yaml
status: ok
title: Which categories will we use?
note: We split the market into five types of buyer. They differ enough in budget, depth, controls and how they buy to score their pain points separately.
t:
  7: 'AGENT

    DEVELOPERS'
  9: 'AI PLATFORM

    TEAMS'
  11: 'ML

    ENGINEERS'
  13: 'SRE

    TEAMS'
  15: 'SECURITY

    TEAMS'
  6: Engineers who build AI agents and need to see why each run worked or failed
  8: Central teams that run many agents for a company and pick shared tools for all
  10: Engineers who tune models, prompts and evals and check the effect of every change
  12: Reliability teams on call for agents in production, who must catch and fix failures fast
  14: Teams that check what data agents touch, who can see traces and what records are kept
  17: ''
  16: ''
holes_ok: true
```

### ed062-s1
```yaml
status: ok
t:
  6: PAIN POINTS
  3: AGENT DEVELOPERS
  5: 'Engineers who build AI agents and need to see

    why each run worked or failed'
```

### ed063-s1
```yaml
status: ok
title: Who needs AI agent observability?
note: We focus on the five groups inside these buyers that choose, pay for, use and check these tools.
t:
  27: AGENT DEVELOPERS
  5: 'AI

    ENGINEERS'
  20: 🧑‍💻
  7: They need to see every prompt, tool call and answer of a failed run to fix the bug fast
  8: 'TECH

    LEADS'
  21: 🧭
  10: They need to know whether each change makes the agent better or worse before it ships
  11: 'PRODUCT

    MANAGERS'
  22: 📊
  13: They need to see which tasks users give the agent and exactly where it lets them down
  14: 'STARTUP

    FOUNDERS'
  23: 🚀
  16: They need a reliable agent to win their first paying customers without a large ops team
  17: 'FINANCE

    LEADS'
  24: 💰
  19: They need the token bill of each agent to stay inside the budget as usage keeps growing
```

### ed064-s1
```yaml
status: ok
title: What are these customers' strongest pain points?
note: We prioritized problems that recur in filings, contracts, surveys, vendor docs and reports on AI agents.
t:
  13: AGENT DEVELOPERS
  14: They cannot see why an agent took a wrong turn
  15: They cannot reproduce a failure that happened once
  16: They do not know if a prompt change made things worse
  17: They lose time reading thousands of steps by hand
  18: They see token bills jump without knowing why
  19: They must rewrite tracing code when frameworks change
  20: They cannot tell real users' tasks from test traffic
```

### ed065-s1
```yaml
status: ok
title: Which pains deserve attention first?
subtitle: Agent developers
icons:
- 🧑‍💻
- 🧭
- 📊
- 🚀
- 💰
rows:
- pain: Agents take wrong turns that are hard to explain from logs
  s:
  - 3
  - 3
  - 2
  - 2
  - 1
  p: CRITICAL
- pain: A failure that happened once is hard to reproduce and fix
  s:
  - 3
  - 2
  - 1
  - 2
  - 1
  p: CRITICAL
- pain: Prompt changes can make the agent worse with no warning
  s:
  - 3
  - 3
  - 2
  - 2
  - 1
  p: MAJOR
- pain: Reading thousands of steps by hand wastes engineering time
  s:
  - 3
  - 2
  - 1
  - 2
  - 2
  p: MAJOR
- pain: Token bills jump with no clear cause inside the agent
  s:
  - 2
  - 2
  - 1
  - 3
  - 3
  p: HIGH
- pain: Tracing code must be rewritten when frameworks change
  s:
  - 3
  - 2
  - 1
  - 1
  - 1
  p: HIGH
- pain: Real user tasks are mixed with test traffic in the data
  s:
  - 2
  - 1
  - 3
  - 1
  - 1
  p: HIGH
note:
- Every stakeholder is different, and this table is a simplified view based on reports and studies
- It gives a starting point, not a checklist, so priorities should be checked with real buyers
```

### ed062-s2
```yaml
status: ok
t:
  6: PAIN POINTS
  3: AI PLATFORM TEAMS
  5: 'Central teams that run many agents for a company

    and pick shared tools for all'
```

### ed063-s2
```yaml
status: ok
title: Who needs AI agent observability?
note: We focus on the five groups inside these buyers that choose, pay for, use and check these tools.
t:
  27: AI PLATFORM TEAMS
  5: 'PLATFORM

    LEADS'
  20: 🏢
  7: They need one shared tracing standard for the dozens of agent teams across the whole company
  8: 'SOLUTION

    ARCHITECTS'
  21: 🧩
  10: They need tools that work with every agent framework, model vendor and cloud the company uses
  11: 'PROCUREMENT

    TEAMS'
  22: 📋
  13: They need clear pricing and a vendor that will still be independent and supported next year
  14: 'DATA

    TEAMS'
  23: 🗂️
  16: They need traces stored in their own data platform, where other teams can query them
  17: 'TECH

    EXECUTIVES'
  24: ⭐
  19: They need hard proof that agents create value before they approve a wider rollout of them
```

### ed064-s2
```yaml
status: ok
title: What are these customers' strongest pain points?
note: We prioritized problems that recur in filings, contracts, surveys, vendor docs and reports on AI agents.
t:
  13: AI PLATFORM TEAMS
  14: They run dozens of agents with different tools
  15: They cannot compare quality across agent teams
  16: They fear vendors will be bought and change course
  17: They pay twice for APM and separate agent tools
  18: They struggle to store and query huge traces
  19: They need tools that work with every model vendor
  20: They cannot prove agent value to their executives
```

### ed065-s2
```yaml
status: ok
title: Which pains deserve attention first?
subtitle: AI platform teams
icons:
- 🏢
- 🧩
- 📋
- 🗂️
- ⭐
rows:
- pain: Dozens of agents run with different tools and no shared view
  s:
  - 3
  - 3
  - 1
  - 2
  - 2
  p: CRITICAL
- pain: Quality cannot be compared across agent teams and products
  s:
  - 3
  - 2
  - 1
  - 2
  - 3
  p: CRITICAL
- pain: Vendors get bought and may change prices or roadmaps
  s:
  - 2
  - 2
  - 3
  - 1
  - 2
  p: MAJOR
- pain: Paying for APM and a separate agent tool doubles the bill
  s:
  - 2
  - 1
  - 3
  - 1
  - 2
  p: MAJOR
- pain: Huge traces are slow and costly to store and query
  s:
  - 2
  - 3
  - 1
  - 3
  - 1
  p: HIGH
- pain: Tools must support every model vendor the company uses
  s:
  - 2
  - 3
  - 2
  - 1
  - 1
  p: HIGH
- pain: Agent value is hard to prove to executives in dollars
  s:
  - 2
  - 1
  - 2
  - 1
  - 3
  p: HIGH
note:
- Every stakeholder is different, and this table is a simplified view based on reports and studies
- It gives a starting point, not a checklist, so priorities should be checked with real buyers
```

### ed062-s3
```yaml
status: ok
t:
  6: PAIN POINTS
  3: ML ENGINEERS
  5: 'Engineers who tune models, prompts and evals and

    check the effect of every change'
```

### ed063-s3
```yaml
status: ok
title: Who needs AI agent observability?
note: We focus on the five groups inside these buyers that choose, pay for, use and check these tools.
t:
  27: ML ENGINEERS
  5: 'EVAL

    ENGINEERS'
  20: 🧪
  7: They need test sets built from real failures and scores that closely match human judgment
  8: 'PROMPT

    ENGINEERS'
  21: ✍️
  10: They need to compare prompt versions side by side on the same set of real customer cases
  11: 'DATA

    LABELERS'
  22: 🏷️
  13: They need fast review screens to grade agent answers and correct the automatic scores
  14: 'RESEARCH

    LEADS'
  23: 🔬
  16: They need to know how a new model changes agent quality before they switch over to it
  17: 'DOMAIN

    EXPERTS'
  24: 🩺
  19: They need to judge whether agent answers are right in legal, medical or finance work
```

### ed064-s3
```yaml
status: ok
title: What are these customers' strongest pain points?
note: We prioritized problems that recur in filings, contracts, surveys, vendor docs and reports on AI agents.
t:
  13: ML ENGINEERS
  14: They cannot trust judge models to grade agents
  15: They build test sets from scratch, case by case
  16: They need experts to review answers they cannot judge
  17: They cannot tell which model is best for each task
  18: They see scores change when nothing changed
  19: They must re-run all tests after every model update
  20: They lack labels for rare but costly failures
```

### ed065-s3
```yaml
status: ok
title: Which pains deserve attention first?
subtitle: ML engineers
icons:
- 🧪
- ✍️
- 🏷️
- 🔬
- 🩺
rows:
- pain: Judge models that grade agents can be wrong themselves
  s:
  - 3
  - 2
  - 2
  - 3
  - 2
  p: CRITICAL
- pain: Test sets must be built case by case from real failures
  s:
  - 3
  - 3
  - 2
  - 2
  - 1
  p: CRITICAL
- pain: Experts are needed to review answers in their own field
  s:
  - 2
  - 1
  - 3
  - 1
  - 3
  p: MAJOR
- pain: The best model for each task is hard to pick and changes
  s:
  - 2
  - 2
  - 1
  - 3
  - 1
  p: MAJOR
- pain: Scores move between runs even when nothing has changed
  s:
  - 3
  - 2
  - 1
  - 2
  - 1
  p: HIGH
- pain: All tests must run again after every new model update
  s:
  - 3
  - 2
  - 1
  - 2
  - 1
  p: HIGH
- pain: Rare but costly failures have no labels to test against
  s:
  - 3
  - 1
  - 2
  - 2
  - 2
  p: HIGH
note:
- Every stakeholder is different, and this table is a simplified view based on reports and studies
- It gives a starting point, not a checklist, so priorities should be checked with real buyers
```

### ed062-s4
```yaml
status: ok
t:
  6: PAIN POINTS
  3: SRE TEAMS
  5: 'Reliability teams on call for agents in production,

    who must catch and fix failures fast'
```

### ed063-s4
```yaml
status: ok
title: Who needs AI agent observability?
note: We focus on the five groups inside these buyers that choose, pay for, use and check these tools.
t:
  27: SRE TEAMS
  5: 'ON-CALL

    ENGINEERS'
  20: ⏰
  7: They need alerts that fire when an agent gives a wrong answer, not only when a server fails
  8: 'SRE

    LEADS'
  21: 🛠️
  10: They need agent incidents handled in the same tools and on-call flow as all other incidents
  11: 'SUPPORT

    TEAMS'
  22: 💬
  13: They need to find the exact run behind a customer complaint within a few minutes
  14: 'CAPACITY

    PLANNERS'
  23: 📈
  16: They need to see rate limits, latency and token use well before live agents start to slow down
  17: 'RELEASE

    MANAGERS'
  24: 🔁
  19: They need to roll back an agent change fast when its quality drops right after a release
```

### ed064-s4
```yaml
status: ok
title: What are these customers' strongest pain points?
note: We prioritized problems that recur in filings, contracts, surveys, vendor docs and reports on AI agents.
t:
  13: SRE TEAMS
  14: They get no alert when an agent gives wrong answers
  15: They cannot link a complaint to the exact agent run
  16: They hit rate limits that break their agent loops
  17: They must watch agents in a separate tool from APM
  18: They cannot roll back quality drops fast enough
  19: They see agents stuck in loops that burn tokens
  20: They lack runbooks for agent incidents at night
```

### ed065-s4
```yaml
status: ok
title: Which pains deserve attention first?
subtitle: SRE teams
icons:
- ⏰
- 🛠️
- 💬
- 📈
- 🔁
rows:
- pain: No alert fires when an agent gives wrong answers in production
  s:
  - 3
  - 3
  - 2
  - 1
  - 2
  p: CRITICAL
- pain: A customer complaint is hard to link to the exact agent run
  s:
  - 2
  - 2
  - 3
  - 1
  - 1
  p: CRITICAL
- pain: Rate limits break agent loops and cause most call failures
  s:
  - 3
  - 2
  - 1
  - 3
  - 1
  p: MAJOR
- pain: Agents are watched in a separate tool from the rest of APM
  s:
  - 3
  - 3
  - 1
  - 1
  - 1
  p: MAJOR
- pain: Quality drops after a release cannot be rolled back fast
  s:
  - 2
  - 2
  - 1
  - 1
  - 3
  p: HIGH
- pain: Agents stuck in loops burn tokens until someone notices
  s:
  - 3
  - 1
  - 1
  - 3
  - 1
  p: HIGH
- pain: Few teams have runbooks for agent incidents at night
  s:
  - 3
  - 3
  - 1
  - 1
  - 1
  p: HIGH
note:
- Every stakeholder is different, and this table is a simplified view based on reports and studies
- It gives a starting point, not a checklist, so priorities should be checked with real buyers
```

### ed062-s5
```yaml
status: ok
t:
  6: PAIN POINTS
  3: SECURITY TEAMS
  5: 'Teams that check what data agents touch, who can

    see traces and what records are kept'
```

### ed063-s5
```yaml
status: ok
title: Who needs AI agent observability?
note: We focus on the five groups inside these buyers that choose, pay for, use and check these tools.
t:
  27: SECURITY TEAMS
  5: 'SECURITY

    ENGINEERS'
  20: 🔒
  7: They need traces that hide personal data, keys and secrets before they leave the company
  8: 'COMPLIANCE

    OFFICERS'
  21: ⚖️
  10: They need records of what each agent did that will satisfy both auditors and regulators
  11: 'RISK

    MANAGERS'
  22: 🛡️
  13: They need to know which agents can touch money, customer data or production systems
  14: 'PRIVACY

    TEAMS'
  23: 🔐
  16: They need data residency and self-hosting so that traces stay inside approved regions
  17: 'AUDIT

    TEAMS'
  24: 📜
  19: They need tamper-proof logs that show who changed an agent, when they changed it and why
```

### ed064-s5
```yaml
status: ok
title: What are these customers' strongest pain points?
note: We prioritized problems that recur in filings, contracts, surveys, vendor docs and reports on AI agents.
t:
  13: SECURITY TEAMS
  14: They find personal data stored inside agent traces
  15: They cannot let traces leave their approved regions
  16: They lack agent records that auditors will accept
  17: They do not know which tools each agent can call
  18: They must review every new vendor that sees data
  19: They need proof of who changed an agent and when
  20: They fear a breach at a vendor that holds traces
```

### ed065-s5
```yaml
status: ok
title: Which pains deserve attention first?
subtitle: Security teams
icons:
- 🔒
- ⚖️
- 🛡️
- 🔐
- 📜
rows:
- pain: Personal data and secrets end up stored inside traces
  s:
  - 3
  - 2
  - 2
  - 3
  - 2
  p: CRITICAL
- pain: Traces must stay inside approved regions or own servers
  s:
  - 2
  - 2
  - 1
  - 3
  - 1
  p: CRITICAL
- pain: Auditors want records of what each agent actually did
  s:
  - 1
  - 3
  - 2
  - 1
  - 3
  p: MAJOR
- pain: It is unclear which tools and data each agent can reach
  s:
  - 3
  - 2
  - 3
  - 1
  - 1
  p: MAJOR
- pain: Every new vendor that sees agent data needs a full review
  s:
  - 2
  - 2
  - 2
  - 2
  - 1
  p: HIGH
- pain: Proof of who changed an agent, when and why is missing
  s:
  - 1
  - 2
  - 1
  - 1
  - 3
  p: HIGH
- pain: A breach at a tracing vendor would expose many companies
  s:
  - 3
  - 1
  - 3
  - 2
  - 1
  p: HIGH
note:
- Every stakeholder is different, and this table is a simplified view based on reports and studies
- It gives a starting point, not a checklist, so priorities should be checked with real buyers
```
