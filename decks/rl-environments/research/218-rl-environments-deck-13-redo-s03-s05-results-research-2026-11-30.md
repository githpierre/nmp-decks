### ed047p
```yaml
status: ok
section: Market size
title: How is the RL environments market split between its categories?
cats:
- name: Coding tasks
  p: 34
  logos:
  - name: Proximal
    domain: proximal.ai
  - name: Datacurve
    domain: datacurve.ai
- name: Computer use
  p: 17
  logos:
  - name: Plato
    domain: plato.so
  - name: Fleet
    domain: fleet.ai
- name: Work tasks
  p: 19
  logos:
  - name: Halluminate
    domain: halluminate.ai
  - name: Deeptune
    domain: deeptune.com
- name: Security and safety
  p: 6
  logos:
  - name: Gray Swan AI
    domain: grayswan.ai
  - name: Datacurve
    domain: datacurve.ai
- name: Science and simulation
  p: 7
  logos:
  - name: Preference Model
    domain: preferencemodel.com
  - name: General Reasoning
    domain: gr.inc
- name: Platforms and human data
  p: 17
  logos:
  - name: Prime Intellect
    domain: primeintellect.ai
  - name: HUD
    domain: hud.ai
note:
- We estimate sales by segment using supplier revenue, contract prices and the types of tasks vendors sell.
- We use a $1B market base and allocate only environment-related sales, not all training data revenue.
comment: |-
  Model definition: $1B is the report's supplied 2026 sales assumption, not a third-party measured total. This is a bottom-up scenario constrained to that total, not an independently observed market split. Values below are assumed calendar-year sales in millions of dollars, not disclosed company sales. Public run rates are anchors, not full-year receipts. For mixed vendors, only the relevant environment, task, verifier or expert-service revenue is allocated. A contract is counted once at the final external sale, not again at a subcontractor. Coding, computer use, work, security and science are classified by the main task purchased. Generic environment tools and unallocated cross-domain expert task/grade services go in the last segment, never the same task invoice twice. Generic compute and noninteractive data are excluded. No individual lab spending split or segment revenue ledger was public in the sources checked.

  Coding tasks: $340M = $90M Proximal + $100M Datacurve, Mechanize and other coding specialists combined + $150M coding contracts at diversified suppliers (Turing, Scale AI, Snorkel AI, Mercor and peers). Proximal reported a $200M annualized run rate after a rapid ramp, from coding-oriented post-training and data work. The $90M assumption applies both a ramp and an allowance for non-environment data. Datacurve supplies interactive software engineering work. Prime Intellect reports a catalog weighted toward software engineering, which supports maturity but is not a measure of sales. A useful cross-check is $250M of non-Proximal coding sales divided by an assumed $1M annual spend per contract-equivalent = 250 contract-equivalents. This is a modeled volume, not observed orders. Mechanize is included only for qualifying external 2026 sales, if any, before its reported team transaction.

  Computer use: $170M = $50M Plato and Fleet combined + $120M computer-use contracts at Turing, Scale AI, Mercor/Deeptune and other diversified vendors. Epoch AI quotes about $20K for a website replica and about $300K for complex replicas (interviewee estimate, not a transaction record). Plato shows 300 scored worlds on 210 simulated applications, not paid sales. At an assumed $1M per bundled annual contract-equivalent, the segment needs 170 equivalents. The higher bundle value includes tasks, graders and repeat licensing rather than treating every app as an individually sold replica. This category counts general desktop and browser skills, not profession-specific workflows. No specialist revenue was disclosed.

  Work tasks: $190M = $25M Halluminate + $65M Deeptune, Veris AI and other workflow specialists + $100M work-specific contracts at diversified vendors. Halluminate reported a mid-eight-figure run rate and work with four of the five leading closed US labs. $25M is an assumed calendar-year conversion, not reported sales. Mercor confirmed it was already a Deeptune customer before the acquisition. Turing offers enterprise app replicas. Epoch AI identifies enterprise workflows as a major growth area. The residual $165M implies 165 annual contract-equivalents at the same assumed $1M average. Excludes general UI training and expert invoices already allocated to this category.

  Security and safety: $60M = $20M specialist contracts (Gray Swan AI, Andon Labs and other interactive testing vendors) + $40M security-specific environment contracts at Datacurve, Scale AI and other broad suppliers. Gray Swan's adaptive adversarial testing has an action and scoring loop. Scale describes sandbox-based coding-agent misuse tests. Datacurve offers cybersecurity RL environments. The $60M is equivalent to 60 annual contract-equivalents at $1M each, a deliberately smaller modeled cohort. No standalone segment sales or supplier-specific environment-only revenue was disclosed. Excludes runtime protection, conventional penetration tests and static safety data.

  Science and simulation: $70M = $25M Preference Model, General Reasoning and other specialist contracts + $45M scientific and simulated-task contracts at Turing, Snorkel AI and other broad suppliers. Preference Model builds environments for frontier labs. Turing offers frontier STEM environments and General Reasoning operates an environment registry with science and gaming worlds. $70M corresponds to 70 modeled $1M annual contract-equivalents. No domain-specific sales were disclosed. Excludes static science question sets without executable actions or interactive feedback.

  Platforms and human data: $170M = $20M Prime Intellect + $20M HUD, General Reasoning and other platform operators + $130M cross-domain expert task and grader services sold by Mercor, Surge AI, Handshake AI, micro1, Turing, Snorkel AI and peers. Prime Intellect disclosed more than $100M annualized revenue across its entire stack, including compute and inference. The $20M is an assumed environment-related full-year slice. HUD advertises cloud pricing starting at $0.25 per environment-hour, not revenue. Mercor confirms expert-written tasks and verifiers. The $130M expert allocation is equivalent to 130 assumed $1M annual contract-equivalents, not measured contracts. No full gross expert marketplace sales are added.

  Arithmetic: 340 + 170 + 190 + 60 + 70 + 170 = $1B. Dividing each by $1B yields 34%, 17%, 19%, 6%, 7% and 17%, respectively. The assumed $1M annual bundle is conservative relative to Epoch AI's six- to seven-figure quarterly contract observations, allowing for shorter and smaller engagements. The price evidence demonstrates commercial plausibility, not the assumed number of deals. Relative confidence is higher for coding and work tasks, lower for security, science and the expert/platform allocation. The split should be treated as directional, with substantial uncertainty and no implied precision to a single percentage point.
sources:
- claim: Commercial contract size and task price anchors
  url: https://epoch.ai/gradient-updates/state-of-rl-envs
  date: '2026-01-12'
  quote: Contract sizes are often six to seven figures per quarter.
- claim: Computer-use replica price anchors
  url: https://epoch.ai/gradient-updates/state-of-rl-envs
  date: '2026-01-12'
  quote: website replicas (“UI gyms”) cost around $20k each.
- claim: Workflows growth
  url: https://epoch.ai/gradient-updates/state-of-rl-envs
  date: '2026-01-12'
  quote: Enterprise workflows are a major growth area.
- claim: Proximal annualized revenue, not full-year environment sales
  url: https://www.proximal.ai/blog/new-frontiers/
  date: '2026-09-29'
  quote: This enabled us to scale to $200M in annualized revenue
- claim: Proximal ramp and calculation method
  url: https://dealroom.co/news/info-eofc34-general-catalyst-backs-coding-data-startup-proximal-as-it-reaches-revenu/
  date: '2026-09-29'
  quote: 'ARR method: revenue in the quarter so far ×4.'
- claim: Datacurve coding, security and science offering
  url: https://datacurve.ai/products
  date: Undated, checked 2026-11-30
  quote: Domains Software EngineeringData ScienceCyber SecurityMachine LearningResearch
- claim: Datacurve executable verification
  url: https://deepswe.datacurve.ai/
  date: '2026-09-22'
  quote: Verifiers are hand-written to test software behavior rather than implementation details.
- claim: Prime Intellect coding task inventory, not revenue
  url: https://www.primeintellect.ai/blog/scaling-agentic-rl
  date: '2026-07-22'
  quote: ~198,000 software engineering tasks across 20+ languages
- claim: Plato simulation breadth
  url: https://plato.so/research/computer-work-val/
  date: '2026-10-27'
  quote: The environments run on 210 simulated apps, from Gmail and Excel to open-source ERPs, health records and helpdesks.
- claim: Fleet environment focus
  url: https://fleet.ai/
  date: Undated, checked 2026-11-30
  quote: creates simulated worlds and real-world challenges to better understand and shape the behavior of artificial intelligences.
- claim: Halluminate revenue run rate
  url: https://www.halluminate.ai/blog/series-a
  date: '2026-10-01'
  quote: Grown from $0 to a mid-eight-figure revenue run rate while remaining strongly profitable
- claim: Halluminate lab relationships
  url: https://www.halluminate.ai/blog/series-a
  date: '2026-10-01'
  quote: with four of the five leading closed-source U.S. AI labs
- claim: Mercor paid relationship with Deeptune
  url: https://www.mercor.com/blog/mercor-to-acquire-deeptune/
  date: '2026-07-09'
  quote: Mercor is already a Deeptune customer.
- claim: Mercor expert task and verifier layer
  url: https://www.mercor.com/blog/mercor-to-acquire-deeptune/
  date: '2026-07-09'
  quote: creates the tasks and verifiers that translate human judgment into learning signals for frontier models.
- claim: Turing enterprise work offering
  url: https://www.turing.com/frontier-ai/rl-environments
  date: Undated, checked 2026-11-30
  quote: Interactive replicas of enterprise and consumer apps such as Jira, Salesforce, and Zendesk.
- claim: Gray Swan scored adversarial agent testing
  url: https://docs.grayswan.ai/shade/how-shade-works
  date: Undated, checked 2026-11-30
  quote: judge models score every response.
- claim: Andon Labs interactive evaluation
  url: https://andonlabs.com/
  date: Undated, checked 2026-11-30
  quote: our evals Vending-Bench, Blueprint-Bench and Drone-Bench allow us to compare models directly in simulation.
- claim: Scale safety testing
  url: https://scale.com/blog/red-teaming-cyber-misuse
  date: '2026-11-24'
  quote: Give red teamers a sandbox and a coding agent, and save everything the agent does.
- claim: Preference Model frontier lab work
  url: https://jobs.ashbyhq.com/preference-model/22f5bbbc-1459-4915-97c8-cda18046ec31/
  date: Undated, checked 2026-11-30
  quote: Over the past year, we've built RL environments for several frontier labs
- claim: Turing science environments
  url: https://www.turing.com/frontier-ai/rl-environments
  date: Undated, checked 2026-11-30
  quote: Purpose-built for science, physics, engineering, and math.
- claim: General Reasoning science and game environments
  url: https://www.openreward.ai/environments
  date: Undated, checked 2026-11-30
  quote: GeneralReasoning/SolPredict
- claim: Prime Intellect total annualized revenue, not environment-only
  url: https://primeintellect.one/blog/series-a
  date: '2026-07-08'
  quote: In under a year, that demand has scaled to over $100m in annualized revenue.
- claim: HUD cloud price, not sales
  url: https://www.hud.ai/guides/best-agent-eval-frameworks
  date: 2026-06
  quote: Cloud starts at $0.25+/environment-hour (with $10 in free credits).
- claim: Snorkel science environment scope
  url: https://snorkel.ai/data-development/
  date: Undated, checked 2026-11-30
  quote: Research execution and technical reasoning across scientific domains.
- claim: Named diversified suppliers and Mechanize team transaction
  url: https://www.rl-list.com/
  date: Undated, checked 2026-11-30
  quote: Google completes the Mechanize talent deal
- claim: Diversified expert suppliers
  url: https://origindatapartners.com/guides/rl-environment-companies
  date: '2026-11-10'
  quote: Mercor, Surge AI, Scale AI, Handshake AI, Turing, micro1
```

### ed099p
```yaml
status: ok
section: Tech and infra
title: 'Which RL environments maker has


  the most complete tech today?'
companies:
- name: Scale AI
- name: Turing
- name: Snorkel AI
- name: HUD
- name: Prime Intellect
features:
- header: Coding|worlds
  values:
  - 1
  - 1
  - 1
  - 1
  - 1
- header: Computer|use
  values:
  - 1
  - 1
  - 1
  - 1
  - 0
- header: Work|tasks
  values:
  - 1
  - 1
  - 1
  - 1
  - 0
- header: Safety|tests
  values:
  - 1
  - 0
  - 0
  - 0
  - 0
- header: Graders|tooling
  values:
  - 1
  - 1
  - 1
  - 1
  - 1
- header: Open|hub
  values:
  - 0
  - 0
  - 0
  - 1
  - 1
- header: Expert|network
  values:
  - 1
  - 1
  - 1
  - 0
  - 0
note:
- We checked each provider’s product pages, technical guides and research releases.
- A pink mark means we found evidence of the feature. A blank means it was unverified.
comment: |-
  Scoring: 1 means a publicly documented feature, including custom-delivered scored environments and verification tools supplied with a contracted task package. 0 means not verified in the reviewed material, not that the feature cannot exist. Counts are 6, 5, 5, 5 and 3. Tied companies retain the displayed order. This is a breadth comparison, not a performance or commercial ranking. For hub operators, catalog entries alone do not establish a first-party domain offering.

  Scale AI / Open hub = 0. Checked https://scale.com/rlenvironments, https://scale.com/blog/rl-environments and https://scale.com/off-the-shelf-data. Found a licensable catalog, not a public publishing hub for outside creators.
  Turing / Safety tests = 0. Checked https://www.turing.com/frontier-ai/rl-environments, https://agentic.turing.com/, https://www.turing.com/frontier-ai/software-engineering and https://work.turing.com/r/MZhVoI_Nq3. General safety prompt work and security-related terminal tasks are not enough to establish a dedicated interactive red-teaming environment offering.
  Turing / Open hub = 0. Checked https://www.turing.com/frontier-ai/rl-environments, https://agentic.turing.com/ and https://www.turing.com/frontier-ai/software-engineering. Public examples and benchmarks are not an external publishing registry.
  Snorkel AI / Safety tests = 0. Checked https://snorkel.ai/data-development/, https://snorkel.ai/frequently-asked-questions/ and https://snorkel.ai/expert-community/. Found adversarial red teaming and safety reviews, but no sufficiently explicit dedicated interactive safety environment in these pages.
  Snorkel AI / Open hub = 0. Checked https://snorkel.ai/data-development/, https://snorkel.ai/frequently-asked-questions/ and https://docs.snorkel.ai/docs/25.8/user-guide/evaluation/evaluation-workflow-overview. Catalog and benchmark export do not establish a public third-party environment registry.
  HUD / Safety tests = 0. Checked https://www.hud.ai/, https://www.hud.ai/guides and https://www.hud.ai/guides/best-agent-eval-frameworks. Reward-hacking QA checks grader integrity, rather than showing a dedicated agent safety or security task offering.
  HUD / Expert network = 0. Checked https://www.hud.ai/guides, https://www.hud.ai/research/sheetbench-50 and https://www.hud.ai/guides/best-platforms-publishing-rl-environments-model-labs. Expert collaboration and a seller marketplace are documented, but an operated paid expert workforce that authors or checks tasks was not established separately.
  Prime Intellect / Computer use = 0. Checked https://www.primeintellect.ai/blog/scaling-agentic-rl, https://www.primeintellect.ai/blog/lab and https://docs.primeintellect.ai/verifiers/environments. Search tasks and a generic tool harness do not by themselves establish a first-party desktop or browser environment offering.
  Prime Intellect / Work tasks = 0. Checked https://www.primeintellect.ai/blog/lab, https://www.primeintellect.ai/blog/scaling-agentic-rl and https://docs.primeintellect.ai/verifiers/environments. Generic tools and customer training do not establish first-party professional task environments in the reviewed sources.
  Prime Intellect / Safety tests = 0. Checked https://www.primeintellect.ai/blog/scaling-agentic-rl, https://www.primeintellect.ai/changelog and https://docs.primeintellect.ai/verifiers/environments. Scoring integrity and isolated execution are not a dedicated interactive safety suite.
  Prime Intellect / Expert network = 0. Checked https://www.primeintellect.ai/blog/lab, https://www.primeintellect.ai/blog/scaling-agentic-rl and https://datapacts.com/rl-environments/companies/prime-intellect/. Community creators and environment bounties do not establish a managed network of paid domain experts for customer task creation and review.
sources:
- claim: 'Scale AI: Coding worlds, Computer use'
  url: https://scale.com/blog/rl-environments
  date: '2026-02-27'
  quote: across capabilities like tool use, computer use, and coding.
- claim: 'Scale AI: Work tasks'
  url: https://scale.com/rlenvironments
  date: Undated, checked 2026-11-30
  quote: Train and evaluate agents to excel at long-horizon, professional workflows.
- claim: 'Scale AI: Graders tooling'
  url: https://scale.com/rlenvironments
  date: Undated, checked 2026-11-30
  quote: Expert-designed objectives, rubrics, and automated verifiers
- claim: 'Scale AI: Expert network (expert-designed task artifacts)'
  url: https://scale.com/rlenvironments
  date: Undated, checked 2026-11-30
  quote: Expert-Curated Artifacts
- claim: 'Scale AI: Safety tests'
  url: https://scale.com/blog/red-teaming-cyber-misuse
  date: '2026-11-24'
  quote: Give red teamers a sandbox and a coding agent, and save everything the agent does.
- claim: 'Scale AI: Expert network (staffed cyber expert review)'
  url: https://scale.com/blog/red-teaming-cyber-misuse
  date: '2026-11-24'
  quote: Pair generalist red teamers with cyber experts who review every finding.
- claim: 'Turing: Coding worlds'
  url: https://www.turing.com/frontier-ai/software-engineering
  date: Undated, checked 2026-11-30
  quote: MCP tools, computer-use, browser-use, and terminal environments for software engineering.
- claim: 'Turing: Computer use'
  url: https://www.turing.com/frontier-ai/rl-environments
  date: Undated, checked 2026-11-30
  quote: Full desktop access across installed and web applications.
- claim: 'Turing: Work tasks'
  url: https://www.turing.com/frontier-ai/rl-environments
  date: Undated, checked 2026-11-30
  quote: Interactive replicas of enterprise and consumer apps such as Jira, Salesforce, and Zendesk.
- claim: 'Turing: Graders tooling'
  url: https://agentic.turing.com/
  date: Undated, checked 2026-11-30
  quote: Every task ships with its prompt, the delivered task package and a verifier you can read.
- claim: 'Turing: Expert network'
  url: https://agentic.turing.com/
  date: Undated, checked 2026-11-30
  quote: Gates are authored by the task's own expert, cross-checked by a second
- claim: 'Snorkel AI: Coding worlds'
  url: https://snorkel.ai/data-development/
  date: Undated, checked 2026-11-30
  quote: Long-horizon agents in real containerized terminals
- claim: 'Snorkel AI: Computer use'
  url: https://snorkel.ai/data-development/
  date: Undated, checked 2026-11-30
  quote: GUI interaction and desktop workflow execution across real applications.
- claim: 'Snorkel AI: Work tasks'
  url: https://snorkel.ai/data-development/
  date: Undated, checked 2026-11-30
  quote: Multi-turn, tool-rich professional workflows across industries
- claim: 'Snorkel AI: Graders tooling'
  url: https://docs.snorkel.ai/docs/25.8/user-guide/evaluation/evaluation-workflow-overview
  date: Undated, checked 2026-11-30
  quote: Add custom code evaluators that address the criteria you care about.
- claim: 'Snorkel AI: Expert network, paid participation'
  url: https://snorkel.ai/expert-community/
  date: Undated, checked 2026-11-30
  quote: Set up payment
- claim: 'Snorkel AI: Expert network, task review'
  url: https://snorkel.ai/expert-community/
  date: Undated, checked 2026-11-30
  quote: Check data authored by peer domain experts for accuracy and clarity, and recommend fixes or adjustments.
- claim: 'HUD: Coding worlds'
  url: https://www.hud.ai/research/debugging-rl-environment
  date: '2026-01-20'
  quote: a public HUD environment called cross-service-diagnostics
- claim: 'HUD: Computer use'
  url: https://www.hud.ai/guides/best-agent-eval-frameworks
  date: 2026-06
  quote: Built-in computer and grounding tools support browser, desktop, and GUI-based agent tasks.
- claim: 'HUD: Work tasks'
  url: https://www.hud.ai/research/sheetbench-50
  date: '2025-10-01'
  quote: the first public financial-analyst-grade benchmark on spreadsheets.
- claim: 'HUD: Graders tooling'
  url: https://www.hud.ai/
  date: Undated, checked 2026-11-30
  quote: Prompt-grader alignment
- claim: 'HUD: Open hub'
  url: https://www.hud.ai/guides/best-platforms-publishing-rl-environments-model-labs
  date: '2026-04-06'
  quote: publish to the platform when ready
- claim: 'HUD: Open hub, outside sellers'
  url: https://www.hud.ai/guides
  date: '2026-09-25'
  quote: DataVendor is HUD's marketplace for selling code, data, HUD tasksets with their reinforcement learning (RL) environments
    to model labs.
- claim: 'Prime Intellect: Coding worlds'
  url: https://www.primeintellect.ai/blog/scaling-agentic-rl
  date: '2026-07-22'
  quote: ~198,000 software engineering tasks across 20+ languages
- claim: 'Prime Intellect: Graders tooling'
  url: https://docs.primeintellect.ai/verifiers/environments
  date: Undated, checked 2026-11-30
  quote: The reward function scores the result
- claim: 'Prime Intellect: Open hub'
  url: https://www.primeintellect.ai/blog/lab
  date: '2026-02-10'
  quote: a place for anyone to build and share RL environments and evals.
```
