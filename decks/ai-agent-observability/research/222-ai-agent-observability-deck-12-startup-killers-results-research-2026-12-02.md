# AI Agent Observability, chapter 12 Startup killers (research 2 Dec 2026)

### ed192
```yaml
status: ok
section: Startup killers
title: Which agent observability startups stumbled lately?
page: 1/2
note:
- We included shutdowns, cheap sales and lost independence among LLM and agent monitoring startups
- We kept only events we could verify in company notices, code repositories or specialist tech press
t:
  12: 2024 (DEC)
  13: Coralogix bought Aporia, an Israeli AI monitoring and guardrail startup, ending its independence {1|CB Insights}
  14: 2025 (JAN)
  15: Apple quietly bought WhyLabs, then ended its hosted AI monitoring and released the code as open source {1|GeekWire}
  16: 2025 (MAR)
  17: WhyLabs customers lost the hosted platform on March 9, forcing every team to move its monitoring {1|WhyLabs}
  18: 2025 (JUL)
  19: Humanloop told clients it would shut its platform after agreeing to be acquired, and stopped billing July 30 {1|Humanloop}
  20: 2025 (SEP)
  21: Humanloop went offline on September 8, after Anthropic hired its founders but none of its assets {1|Humanloop}
  22: 2025 (DEC)
  23: Gentrace, which had raised $14M for LLM evals, shut down and archived its code as read-only {1|GitHub}
sources:
  - claim: "Aporia acquired by Coralogix in December 2024"
    url: https://www.cbinsights.com/compare/aporia-vs-deepchecks
    date: '2026'
    quote: "In December 2024, Aporia was acquired by Coralogix."
  - claim: "WhyLabs hosted SaaS ended 9 March 2025"
    url: https://aicoolies.com/tools/whylabs
    date: '2025'
    quote: "hosted SaaS access for existing customers remained available only until March 9, 2025"
  - claim: "Humanloop billing stopped 30 July 2025"
    url: https://humanloop.com/docs/changelog
    date: '2025-08-13'
    quote: "All billing has stopped since July 30th, 2025"
  - claim: "Anthropic did not buy Humanloop's assets"
    url: https://ai.engineer/orgs/humanloop
    date: '2026'
    quote: "the arrangement did not transfer Humanloop's assets or intellectual property"
  - claim: "Gentrace shut down"
    url: https://github.com/gentrace/gentrace
    date: '2025-12-09'
    quote: "Notice: Gentrace has shut down. This repository is now read-only"
  - claim: "Gentrace total funding $14M"
    url: https://www.cbinsights.com/investor/pragli
    date: '2024-12'
    quote: "The funding round, bringing Gentrace's total funding to $14 million"
```

### ed195
```yaml
status: ok
section: Startup killers
title: Which agent observability startups stumbled lately?
page: 2/2
note:
- We treated sales that ended independence or froze a product as setbacks, even when founders were paid
- We excluded rumors and left out warning signs that we could not confirm in a primary source
t:
  13: 2026 (MAR)
  14: Mintlify bought Helicone, used by 16,000 organizations, and put the LLM tracing tool in maintenance mode {1|HackerNoon}
  15: 2026 (MAR)
  16: Traceloop's team shrank 83% in a year before it sold to ServiceNow for $60M to $80M {1|Dealroom}
  17: 2026 (MAY)
  18: Deepchecks, which raised about $14M since 2019, sold its team and IP to Check Point for about $10M to $20M {1|Dealroom}
  19: 2026 (MAY)
  20: Galileo, which had raised $68M, lost its independence as Cisco folded it into Splunk's agent monitoring product {1|Cisco}
  21: 2026 (JUN)
  22: TensorZero archived its open-source LLMOps code and wound down, returning unspent seed money to investors {1|AI TLDR}
  23: 2026 (AUG)
  24: Arize, the oldest independent leader with $131M raised, gave up independence in a $915M sale to Dynatrace {1|Dynatrace}
sources:
  - claim: "Traceloop team declined 83.3% over the past year"
    url: https://dealroom.co/companies/traceloop/
    date: '2026'
    quote: "Traceloop's team declined 83.3% over the past year."
  - claim: "Deepchecks sold for est. $10M-$20M"
    url: https://dealroom.co/news/131316-check-point-snaps-up-israeli-ai-startup-deepchecks-for-up-to-20m/
    date: '2026-05-19'
    quote: "Check Point, the cybersecurity giant, has acquired the team and intellectual property of Israeli AI startup Deepchecks in a deal estimated at $10 to $20 million"
  - claim: "TensorZero archived and returned capital"
    url: https://byteiota.com/tensorzero-shuts-down-what-oss-llmops-cant-survive/
    date: '2026-06'
    quote: "The founders returned unused capital to investors and called it."
```

### ed199p
```yaml
status: ok
section: Startup killers
title: "Which agent observability companies\nhave shown warning signs?"
signs:
- Shut|down
- Lost|independence
- Clients|stranded
- Sold|cheaply
- Code|archived
rows:
- name: Humanloop
  slug: humanloop
  domain: humanloop.com
  ini: H
  cells:
  - Offline|Sep 2025
  - Team went|to Anthropic
  - Weeks to|migrate
  - No assets|sold
  - ''
- name: Gentrace
  slug: gentrace
  domain: gentrace.ai
  ini: G
  cells:
  - Shut down|Dec 2025
  - ''
  - Service|ended
  - ''
  - Read-only|repo
- name: TensorZero
  slug: tensorzero
  domain: tensorzero.com
  ini: T
  cells:
  - Wound down|Jun 2026
  - ''
  - Not|maintained
  - ''
  - Repo|archived
- name: WhyLabs
  slug: whylabs
  domain: whylabs.ai
  ini: W
  cells:
  - SaaS ended|Mar 2025
  - Bought by|Apple
  - Hosted|service cut
  - ''
  - ''
- name: Helicone
  slug: helicone
  domain: helicone.ai
  ini: H
  cells:
  - ''
  - Bought by|Mintlify
  - Maintenance|mode
  - ''
  - ''
- name: Deepchecks
  slug: deepchecks
  domain: deepchecks.com
  ini: D
  cells:
  - ''
  - Bought by|Check Point
  - ''
  - Est. $10M|to $20M
  - ''
note:
- We looked for warning signs among known LLM and agent monitoring startups, from shutdowns to cheap sales
- We used company notices, code repositories and the press, with all the sources at the end of the report
```

### ed200
```yaml
status: ok
section: Startup killers
title: Why do agent observability startups fail?
note: We drew these failure modes from the shutdowns and cheap sales of 2025 and 2026. It is a high-level view, not a claim that every company faces each one.
t:
  2: "OPEN\nSOURCE"
  11: "TALENT\nRAIDS"
  0: They fail when free users never turn into paying ones
  9: They fail when a lab hires the team away
  5: "PLATFORM\nBUNDLING"
  3: They fail when Datadog or the clouds add the same feature
  14: "THIN\nFEATURES"
  12: They fail when a single feature is all they sell
  8: "MODEL\nLABS"
  6: They fail when labs build evals into their own consoles
  17: "SMALL\nBUDGETS"
  15: They fail when agent pilots never reach production
```

### survivors
```yaml
status: ok
section: Startup killers
title: What separates agent observability survivors from failures?
rows:
- lesson: Sell the eval loop, not logs
  explanation: Turn traces into tests and scores that decide each release.
  company: Helicone
  why: Proxy logging tool ended in maintenance mode
  source: https://hackernoon.com/two-acquisitions-deep-two-still-standing-whats-really-happening-to-open-source-llm-observability
- lesson: Build a paid product early
  explanation: Grow a paid cloud next to the free open-source project.
  company: TensorZero
  why: Free platform never became a paying business
  source: https://future-stack-reviews.com/tensorzero-shut-down/
- lesson: Stay independent through talent raids
  explanation: Raise enough to avoid a team-only exit to a model lab.
  company: Humanloop
  why: Founders joined Anthropic, platform went offline
  source: https://techcrunch.com/2025/08/13/anthropic-nabs-humanloop-team-as-competition-for-enterprise-ai-talent-heats-up
- lesson: Stand out from big platforms
  explanation: Offer something the large eval platforms do not.
  company: Gentrace
  why: Eval startup shut down after raising $14M
  source: https://github.com/gentrace/gentrace
- lesson: Win buyers before bundles arrive
  explanation: Sign large customers before platforms ship the feature.
  company: Deepchecks
  why: Sold for an estimated $10M to $20M
  source: https://dealroom.co/news/131316-check-point-snaps-up-israeli-ai-startup-deepchecks-for-up-to-20m/
note: We drew these lessons from the named setbacks. The examples show observed gaps, not proven causes of each failure.
sources:
  - claim: "TensorZero open-source layer had adoption but commercial layer did not carry the company"
    url: https://future-stack-reviews.com/tensorzero-shut-down/
    date: '2026-06-23'
    quote: "the open-source project earned real adoption while the commercial layer around it did not become a business"
```
