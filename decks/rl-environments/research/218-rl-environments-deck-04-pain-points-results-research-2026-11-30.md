# RL environments, chapter 04 Pain points (evergreen, written by Claude, 30 Nov 2026)

### ed054
```yaml
status: ok
title: What are the pain points of yesterday vs. today?
note: 'We grouped the market into phases: game worlds, the first agent benchmarks, the coding wave and today''s work worlds. We used papers, lab statements and company news.'
t:
  6: '2016 - 2022

    RL worked in games and robot simulators, but language models learned only from text and had no world to practice in'
  7: '2023 - 2024

    SWE-bench and OSWorld showed that agents failed most real tasks, and there were almost no worlds built for training them'
  8: '2025

    Labs rushed to buy coding and computer-use worlds, but graders broke often and good tasks took experts weeks to write'
  9: 'TODAY

    Labs want worlds for real office and expert work, but copies of software are costly and models keep finding shortcuts'
  10: '?

    Labs will need worlds that write new tasks, check their own graders and prove that practice carries over to real work'
```

### ed055
```yaml
status: ok
title: Which old problems are now behind us?
note: We treat these as problems that new products have removed for many teams. They do not mean that every lab or company now uses these tools.
t:
  5: Every coding world had to be built from scratch by hand by engineers
  7: SWE-Gym and SWE-rebench now turn thousands of real code fixes into training tasks
  8: Environments could not be shared between different teams
  10: Prime Intellect's open hub now holds over 1,000 environments made by 250 creators
  11: Teams had no single place to build, test and train their agents
  13: Prime Intellect Lab now combines worlds, evaluation and training in one product
  14: Copies of software were tied to custom code for each agent
  16: Scale AI open-sourced AgentEnv, the shared code base under every world that it builds
  17: Public benchmarks had almost no real office work tasks
  19: Plato released a large set of tasks drawn from the real daily office work of its own team members
  20: There was no proof that training on work worlds paid off
  22: Ramp reported a 10% gain on new, unseen spreadsheet tasks after hours of training
```

### ed056
```yaml
status: ok
title: What problems do all players face?
page: 1/2
note: We kept the problems that come back in papers, lab statements and vendor reports. We skipped generic startup issues and focused on building RL environments.
t:
  25: 'Models find

    shortcuts'
  23: 'You need hard

    graders'
  8: 'Tasks must feel

    like real work'
  6: 'You need expert

    authors'
  29: 'Copies of apps

    cost a lot'
  27: 'You need shared

    parts'
  12: 'Old tasks get

    too easy'
  10: 'You need fresh

    tasks'
  33: 'Agents run

    real code'
  31: 'You need closed

    systems'
  16: 'Work data is

    private'
  14: 'You need clear

    data rights'
  37: 'Gains may not

    transfer'
  35: 'You need proof

    of results'
  20: 'Answers leak

    into training'
  18: 'You need hidden

    test sets'
```

### ed057
```yaml
status: ok
title: What problems do all players face?
page: 2/2
note: We separated the problems of building worlds from those of selling them. The second set matters once a world works, because buyers, prices, rivals and investors still decide who wins.
t:
  25: 'Few labs buy

    most worlds'
  23: 'You need many

    buyers'
  8: 'Labs build their

    own worlds'
  6: 'You need a clear

    edge'
  29: 'Prices per task

    fall'
  27: 'You need high

    value tasks'
  12: 'Big data firms

    enter'
  10: 'You need a

    niche'
  33: 'Experts are

    hard to hire'
  31: 'You need a

    talent pool'
  16: 'Deals are kept

    secret'
  14: 'You need public

    proof'
  37: 'Buyers merge

    or exit'
  35: 'You need steady

    contracts'
  20: 'Investors want

    revenue'
  18: 'You need paid

    pilots'
```

### ed059
```yaml
status: ok
title: Which problems are startups going after?
t:
  16: 'Reward

    hacks'
  11: 'Task

    realism'
  14: 'Expert

    supply'
  21: 'Pain points change sharply by buyer.


    Broad statements quickly mislead.

    So we split frontier labs, startups, big tech teams, companies with agents and academic labs into five groups first.'
  13: 'Data

    rights'
  12: 'Stale

    tasks'
  15: 'Safe

    runs'
  18: 'Build

    cost'
  19: 'Proof

    of gains'
```

### ed060
```yaml
status: ok
title: How will we proceed?
note: We break the market down before scoring because the same world creates very different value and risk for a frontier lab, a startup or a company training one agent.
t:
  9: '😣

    PAIN POINTS


    We list each group''s main pains and score them to rank them.'
  6: '🎯

    GOAL


    Find the pains that matter most in RL environments, and who feels them most.'
  7: '🏷️

    CATEGORIES


    We split the market by buyer, because who pays and what they need differ.'
  8: '👥

    SEGMENTS


    For each buyer, we list the people who decide, pay, use and check the worlds.'
```

### ed061
```yaml
status: ok
title: Which categories will we use?
note: We split the market into five types of buyer. They differ enough in budget, scale, proof needed and how they buy to score their pain points separately.
t:
  7: 'FRONTIER

    AI LABS'
  9: 'AI

    STARTUPS'
  11: 'BIG TECH

    AI TEAMS'
  13: 'COMPANIES

    WITH AGENTS'
  15: 'ACADEMIC

    LABS'
  6: The few labs that train the most capable models and spend the most on practice worlds
  8: Young companies that train their own agents for one kind of work, such as code or finance
  10: AI teams inside the largest tech groups that train models for their own products and clouds
  12: Firms that tune AI agents on copies of their own software and workflows before going live
  14: University and open source teams that build, share and test worlds and publish the results
  17: ''
  16: ''
holes_ok: true
```

### ed062-s1
```yaml
status: ok
t:
  6: PAIN POINTS
  3: FRONTIER AI LABS
  5: 'The few labs that train the most capable models

    and spend the most on practice worlds'
```

### ed063-s1
```yaml
status: ok
title: Who needs RL environments?
note: We focus on the five groups inside these buyers that choose, pay for, use and check practice worlds.
t:
  27: FRONTIER AI LABS
  5: 'RESEARCH

    LEADS'
  20: 🧠
  7: They need worlds that make the next model better at real work, not only at a public test
  8: 'RL

    ENGINEERS'
  21: 🧑‍💻
  10: They need graders that hold up, so a long training run never rewards a clever shortcut
  11: 'DATA

    TEAMS'
  22: 🗂️
  13: They need a steady flow of new and harder tasks from many outside task suppliers
  14: 'SAFETY

    TEAMS'
  23: 🛡️
  16: They need closed systems where agents can run code without touching any live client data
  17: 'BUYING

    TEAMS'
  24: 💼
  19: They need fair prices per task and proof of quality before they order each new batch
```

### ed064-s1
```yaml
status: ok
title: What are these customers' strongest pain points?
note: We prioritized problems that recur in papers, lab statements, company news and reports on RL environments.
t:
  13: FRONTIER AI LABS
  14: They see models game weak graders during training
  15: They run out of fresh and hard tasks very quickly
  16: They pay a lot for faithful copies of real software
  17: They cannot tell if gains carry over to real work
  18: They depend on a few suppliers for expert tasks
  19: They must keep agents away from all live systems
  20: They find old test answers leaked into training
```

### ed065-s1
```yaml
status: ok
title: Which pains deserve attention first?
subtitle: Frontier AI labs
icons:
- 🧠
- 🧑‍💻
- 🗂️
- 🛡️
- 💼
rows:
- pain: Models learn to game weak graders during long training runs
  s:
  - 3
  - 3
  - 2
  - 2
  - 2
  p: CRITICAL
- pain: Fresh and hard tasks run out as each new model improves
  s:
  - 3
  - 2
  - 3
  - 1
  - 2
  p: CRITICAL
- pain: Faithful copies of real software cost a lot to build and keep
  s:
  - 2
  - 2
  - 2
  - 1
  - 3
  p: MAJOR
- pain: Nobody can tell yet if practice gains carry over to real work
  s:
  - 3
  - 2
  - 1
  - 2
  - 2
  p: MAJOR
- pain: A handful of suppliers write most of the expert-level tasks
  s:
  - 2
  - 1
  - 3
  - 1
  - 3
  p: HIGH
- pain: Agents that run code must be kept away from all live systems
  s:
  - 2
  - 2
  - 1
  - 3
  - 1
  p: HIGH
- pain: Answers to public tests leak into the data used for training
  s:
  - 3
  - 3
  - 2
  - 1
  - 1
  p: MAJOR
note:
- Every stakeholder is different, and this table is a simplified view based on reports and studies
- It gives a starting point, not a checklist, so priorities should be checked with real buyers
```

### ed062-s2
```yaml
status: ok
t:
  6: PAIN POINTS
  3: AI STARTUPS
  5: 'Young companies that train their own agents for

    one kind of work, such as code or finance'
```

### ed063-s2
```yaml
status: ok
title: Who needs RL environments?
note: We focus on the five groups inside these buyers that choose, pay for, use and check practice worlds.
t:
  27: AI STARTUPS
  5: 'STARTUP

    FOUNDERS'
  20: 🚀
  7: They need worlds that make their agent clearly better than one built on a general model
  8: 'ML

    ENGINEERS'
  21: ⚙️
  10: They need an easy way to build, run and score their worlds without hiring a big research team
  11: 'DOMAIN

    EXPERTS'
  22: 👥
  13: They need tools to turn what they know about the job into tasks and fair graders
  14: 'PRODUCT

    LEADS'
  23: 📈
  16: They need proof that training raised success on the tasks their clients care about
  17: 'STARTUP

    INVESTORS'
  24: 💰
  19: They need to see that the agent improves fast enough to win its first paying customers
```

### ed064-s2
```yaml
status: ok
title: What are these customers' strongest pain points?
note: We prioritized problems that recur in papers, lab statements, company news and reports on RL environments.
t:
  13: AI STARTUPS
  14: They cannot afford custom worlds from big suppliers
  15: They lack the engineers to build worlds in house
  16: They struggle to find experts to write tasks
  17: They need to prove gains to win paying clients
  18: They compete with labs that train on more data
  19: They lose time setting up runs and resets by hand
  20: They need worlds for their one narrow kind of work
```

### ed065-s2
```yaml
status: ok
title: Which pains deserve attention first?
subtitle: AI startups training agents
icons:
- 🚀
- ⚙️
- 👥
- 📈
- 💰
rows:
- pain: Custom worlds from the big suppliers cost far too much for startups
  s:
  - 3
  - 2
  - 1
  - 1
  - 3
  p: CRITICAL
- pain: Small teams lack the engineers needed to build worlds in house
  s:
  - 3
  - 3
  - 1
  - 2
  - 2
  p: CRITICAL
- pain: Experts who can write good tasks are hard to find and to keep
  s:
  - 2
  - 2
  - 3
  - 2
  - 1
  p: MAJOR
- pain: Startups must prove clear gains to win their first paying clients
  s:
  - 3
  - 1
  - 1
  - 3
  - 3
  p: MAJOR
- pain: Big labs train on far more worlds and data than any startup can
  s:
  - 3
  - 2
  - 1
  - 2
  - 3
  p: HIGH
- pain: Setting up runs and resets by hand wastes weeks of engineer time
  s:
  - 1
  - 3
  - 1
  - 1
  - 1
  p: HIGH
- pain: Ready-made worlds rarely fit the narrow kind of work they target
  s:
  - 2
  - 2
  - 3
  - 3
  - 1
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
  3: BIG TECH AI TEAMS
  5: 'AI teams inside the largest tech groups that train

    models for their own products and clouds'
```

### ed063-s3
```yaml
status: ok
title: Who needs RL environments?
note: We focus on the five groups inside these buyers that choose, pay for, use and check practice worlds.
t:
  27: BIG TECH AI TEAMS
  5: 'AI

    DIRECTORS'
  20: 🏢
  7: They need worlds that fit their own models, clouds and consumer products at large scale
  8: 'RL

    RESEARCHERS'
  21: 🔬
  10: They need hard tasks that their own models have never seen before during any training
  11: 'CLOUD

    TEAMS'
  22: 🛰️
  13: They need worlds that run in parallel by the thousand on their own data centers
  14: 'SECURITY

    TEAMS'
  23: 🔒
  16: They need every outside world checked before agents run any code inside their systems
  17: 'LEGAL

    TEAMS'
  24: ⚖️
  19: They need clear rights on the data and the software that are copied into each world
```

### ed064-s3
```yaml
status: ok
title: What are these customers' strongest pain points?
note: We prioritized problems that recur in papers, lab statements, company news and reports on RL environments.
t:
  13: BIG TECH AI TEAMS
  14: They must run thousands of worlds at the same time
  15: They need tasks their own models have not seen
  16: They must check every world before it runs code
  17: They need clear rights on all copied software
  18: They train many models for many products at once
  19: They face pressure to show returns on AI spending
  20: They rely on tools from rival labs and suppliers
```

### ed065-s3
```yaml
status: ok
title: Which pains deserve attention first?
subtitle: Big tech AI teams
icons:
- 🏢
- 🔬
- 🛰️
- 🔒
- ⚖️
rows:
- pain: Thousands of worlds must run at the same time on shared computers
  s:
  - 2
  - 2
  - 3
  - 1
  - 1
  p: CRITICAL
- pain: Tasks must be new to models that already read most of the web
  s:
  - 3
  - 3
  - 1
  - 1
  - 1
  p: CRITICAL
- pain: Every outside world must be checked before it is allowed to run code
  s:
  - 1
  - 1
  - 2
  - 3
  - 1
  p: MAJOR
- pain: Rights on the software and data copied into worlds must be clear
  s:
  - 2
  - 1
  - 1
  - 1
  - 3
  p: MAJOR
- pain: Many models for many products must be trained at the same time
  s:
  - 3
  - 2
  - 3
  - 1
  - 1
  p: HIGH
- pain: Leaders want clear returns on the money spent on AI training
  s:
  - 3
  - 1
  - 2
  - 1
  - 1
  p: HIGH
- pain: Teams depend on tools and worlds sold by rival labs and suppliers
  s:
  - 2
  - 2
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
  3: COMPANIES BUILDING AGENTS
  5: 'Firms that tune AI agents on copies of their own

    software and workflows before going live'
```

### ed063-s4
```yaml
status: ok
title: Who needs RL environments?
note: We focus on the five groups inside these buyers that choose, pay for, use and check practice worlds.
t:
  27: COMPANIES BUILDING AGENTS
  5: 'CIOS AND

    CTOS'
  20: 💻
  7: They need agents that finish real work in their own business tools before they go live
  8: 'AUTOMATION

    TEAMS'
  21: 🔄
  10: They need copies of their apps where agents can practice without breaking anything live
  11: 'PROCESS

    OWNERS'
  22: 📋
  13: They need graders that score the work the way their best staff would judge it today
  14: 'RISK

    TEAMS'
  23: 🛡️
  16: They need to see how agents fail in practice before they let them touch any client data
  17: 'FINANCE

    CHIEFS'
  24: 💰
  19: They need the cost of training to pay back in hours saved or in costly errors avoided
```

### ed064-s4
```yaml
status: ok
title: What are these customers' strongest pain points?
note: We prioritized problems that recur in papers, lab statements, company news and reports on RL environments.
t:
  13: COMPANIES BUILDING AGENTS
  14: They cannot test agents safely on live systems
  15: They need copies of their own apps and workflows
  16: They must protect client and staff data in training
  17: They do not know how to judge an agent's work
  18: They lack staff who know how to run RL training
  19: They need proof of savings before a wide rollout
  20: They see agents fail on steps that staff do easily
```

### ed065-s4
```yaml
status: ok
title: Which pains deserve attention first?
subtitle: Companies building agents
icons:
- 💻
- 🔄
- 📋
- 🛡️
- 💰
rows:
- pain: Agents cannot be tested safely on the live systems of the company
  s:
  - 3
  - 3
  - 1
  - 3
  - 1
  p: CRITICAL
- pain: Copies of their own apps and workflows are hard to build in house
  s:
  - 2
  - 3
  - 2
  - 1
  - 2
  p: CRITICAL
- pain: Client and staff data must stay protected during every training run
  s:
  - 2
  - 1
  - 1
  - 3
  - 1
  p: MAJOR
- pain: Teams do not know how to judge whether an agent did the work well
  s:
  - 2
  - 2
  - 3
  - 2
  - 1
  p: MAJOR
- pain: Few staff know how to set up and run reinforcement learning
  s:
  - 3
  - 3
  - 1
  - 1
  - 1
  p: HIGH
- pain: Leaders want proof of savings before rolling agents out widely
  s:
  - 3
  - 1
  - 2
  - 2
  - 3
  p: HIGH
- pain: Agents still fail on simple steps that staff do without thinking
  s:
  - 2
  - 3
  - 3
  - 2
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
  3: ACADEMIC LABS
  5: 'University and open source teams that build,

    share and test worlds and publish the results'
```

### ed063-s5
```yaml
status: ok
title: Who needs RL environments?
note: We focus on the five groups inside these buyers that choose, pay for, use and check practice worlds.
t:
  27: ACADEMIC LABS
  5: 'UNIVERSITY

    PROFESSORS'
  20: 🎓
  7: They need open worlds and fair tests to publish results that other teams can easily repeat
  8: 'PHD

    STUDENTS'
  21: 📚
  10: They need cheap computing and ready-made worlds to run their experiments in a few weeks
  11: 'OPEN SOURCE

    BUILDERS'
  22: 🧩
  13: They need shared hubs and standards so that their worlds are used by many others
  14: 'BENCHMARK

    AUTHORS'
  23: 📏
  16: They need to keep their tests clean as new models train on more and more public data
  17: 'RESEARCH

    FUNDERS'
  24: 💵
  19: They need proof that open worlds advance the whole field and not only the big labs
```

### ed064-s5
```yaml
status: ok
title: What are these customers' strongest pain points?
note: We prioritized problems that recur in papers, lab statements, company news and reports on RL environments.
t:
  13: ACADEMIC LABS
  14: They lack the computing power that labs can afford
  15: They see public benchmarks leak into model training
  16: They need open worlds that others can repeat
  17: They struggle to fund the upkeep of shared worlds
  18: They lose top researchers to well-paid AI labs
  19: They find many published tasks broken or too easy
  20: They need standards so worlds work across tools
```

### ed065-s5
```yaml
status: ok
title: Which pains deserve attention first?
subtitle: Academic labs
icons:
- 🎓
- 📚
- 🧩
- 📏
- 💵
rows:
- pain: Academic teams lack the computing power that big labs can afford
  s:
  - 3
  - 3
  - 1
  - 1
  - 2
  p: CRITICAL
- pain: Public benchmarks leak into training and lose their value for tests
  s:
  - 3
  - 2
  - 1
  - 3
  - 1
  p: CRITICAL
- pain: Open worlds must be easy for other teams to run and to repeat
  s:
  - 2
  - 2
  - 3
  - 2
  - 2
  p: MAJOR
- pain: Shared worlds need upkeep that grants rarely cover for long
  s:
  - 2
  - 1
  - 3
  - 2
  - 3
  p: MAJOR
- pain: Top researchers leave for AI labs that pay far higher salaries
  s:
  - 3
  - 2
  - 1
  - 1
  - 2
  p: HIGH
- pain: Many published tasks turn out to be broken or far too easy
  s:
  - 2
  - 2
  - 2
  - 3
  - 1
  p: HIGH
- pain: Worlds built with one tool rarely work with the tools of others
  s:
  - 1
  - 2
  - 3
  - 2
  - 1
  p: HIGH
note:
- Every stakeholder is different, and this table is a simplified view based on reports and studies
- It gives a starting point, not a checklist, so priorities should be checked with real buyers
```
