# RL environments, chapter 06 Value creation (evergreen, written by Claude, 30 Nov 2026)

### ed101
```yaml
status: ok
title: What's commoditized today in the market?
note: We identified tools that are now broadly available and offered by many teams. They remain necessary, but value is shifting to worlds of real work, graders that resist shortcuts and proof that practice pays off.
t:
  7: GAME WORLDS
  9: CODE PUZZLES
  11: STATIC TESTS
  13: GYM TOOLKITS
  15: LABELED DATA
  17: MATH ANSWERS
  19: SANDBOXES
  21: BASIC GRADERS
  6: Atari, chess and other game worlds that any team can download for free
  8: Short coding problems with tests, now published by the thousand in open sets
  10: Fixed public tests that rank models, often already seen in training
  12: Open libraries like Gymnasium that give every world the same simple interface
  14: Examples written and labeled by people, sold by many data firms at falling prices
  16: Math problems with one right answer, now easy to generate and check at scale
  18: Closed boxes that run agent code safely, offered by most cloud and AI platforms
  20: Simple checks that compare an answer to the right one, in most tools
```

### ed102
```yaml
status: ok
title: Why has it become commoditized?
note: We see commoditization where worlds are easy to copy, shared in open hubs or already used for years. New value therefore comes from realistic work, expert tasks and graders that hold up.
t:
  7: GAME WORLDS
  9: CODE PUZZLES
  11: STATIC TESTS
  13: GYM TOOLKITS
  15: LABELED DATA
  17: MATH ANSWERS
  19: SANDBOXES
  21: BASIC GRADERS
  6: Because researchers have shared game worlds for free since 2016
  8: Because papers like SWE-Gym turned real code fixes into open sets
  10: Because public tests leak into the data that new models train on
  12: Because OpenAI made Gym open source and Gymnasium took it over
  14: Because Scale AI, Surge AI and dozens of rivals all sell it now
  16: Because models can now write and check new math tasks on their own
  18: Because every cloud now offers a safe place to run agent code
  20: Because the logic is simple and every open toolkit includes it
```

### ed103
```yaml
status: ok
title: Where is value created today?
page: 1/2
note: We derived these elements from the companies that won lab contracts, funding and deals, and from recent papers. The strongest value today sits in worlds that copy real work and score it honestly.
t:
  9: 'WORLDS OF

    REAL WORK'
  7: Faithful copies of the software that people use at work, where agents practice real tasks
  12: 'GRADERS

    THAT HOLD'
  10: Scoring that checks how the work was done, so agents cannot win by taking a shortcut
  17: 'EXPERT

    TASKS'
  15: Hard tasks written by bankers, lawyers or engineers who know what good work looks like
```

### ed104
```yaml
status: ok
title: Where is value created today?
page: 2/2
note: We derived these elements from recent funding rounds, deals and papers. Value is increasingly created by proof of results, trust of the big labs and tasks that keep getting harder.
t:
  9: 'PROOF OF

    GAINS'
  7: Evidence that practice in a world made a model better on fresh, unseen tasks
  12: 'TRUST OF

    BIG LABS'
  10: Repeat contracts with the few frontier labs that buy most of the worlds today
  17: 'TASKS THAT

    GROW HARDER'
  15: A steady flow of new and harder tasks as each model masters the old ones
```

### ed106-s1
```yaml
status: ok
t:
  6: VALUE CREATION
  3: CODING TASKS
  5: Worlds where agents fix real code and tests score each change
```

### ed107-s1
```yaml
status: ok
title: Who needs it the most?
note: We focus on five groups where coding tasks create the clearest value today. These are priority use cases, not a full list of clients.
t:
  21: CODING TASKS
  5: 'FRONTIER

    LABS'
  7: They are the labs that train coding models and need thousands of real bugs with tests that can score each fix
  8: 'CODING

    STARTUPS'
  10: They are startups that sell coding agents and need their agent to beat general models on real projects
  11: 'DEV TOOL

    MAKERS'
  13: They are companies behind code editors and review tools that add agents to the products developers use
  14: 'SOFTWARE

    TEAMS'
  16: They are large engineering teams that want agents to fix bugs and update old code inside their own systems
  17: 'OPEN SOURCE

    PROJECTS'
  19: They are projects whose public code and issues are turned into tasks, and who want fair credit for it
```

### ed108-s1
```yaml
status: ok
title: What does "maximum customer value" look like in practice?
t:
  5: CODING TASKS
  10: EXCEPTIONAL CUSTOMER EXPERIENCE
  7: A lab orders a batch of coding worlds built from real projects. Each task comes with tests that fail before the fix and pass after it, the grader rejects shortcuts, and the next model fixes far more real bugs on code it has never seen.
  12: VS
  9: BAD CUSTOMER EXPERIENCE
  6: The lab trains on public coding tests that leaked into its data. The model learns to pass the tests without fixing the bugs, scores rise on paper, and engineers find that the agent still breaks real projects.
```

### ed109-s1
```yaml
status: ok
title: How does the money flow in this case?
t:
  14: CODING TASKS
  9: '🔍

    A lab tests a sample batch of tasks'
  7: '🧑‍💻

    The agent practices on real code'
  6: '📊

    Tests score every fix it makes'
  8: '💳

    The lab pays per task or per batch'
  13: '🔁

    New batches follow each model'
  11: '🤝

    The supplier earns a repeat deal'
  10: '📈

    Harder tasks keep the edge'
  12: '✅

    The model fixes more real bugs'
```

### ed106-s2
```yaml
status: ok
t:
  6: VALUE CREATION
  3: COMPUTER USE
  5: Copies of apps and websites where agents learn to click and type
```

### ed107-s2
```yaml
status: ok
title: Who needs it the most?
note: We focus on five groups where computer use create the clearest value today. These are priority use cases, not a full list of clients.
t:
  21: COMPUTER USE
  5: 'FRONTIER

    LABS'
  7: They are the labs that build agents able to use any website or app, and need many safe copies to practice on
  8: 'BROWSER

    AGENT MAKERS'
  10: They are startups whose agents book, buy or fill in forms online and must not fail on a real website
  11: 'SOFTWARE

    VENDORS'
  13: They are makers of business apps that want agents to use their product well before clients try them
  14: 'TESTING

    TEAMS'
  16: They are teams that check apps before release and want agents that click through screens like a person
  17: 'ACCESS

    GROUPS'
  19: They are groups helping people with disabilities who could use agents to work any app on their behalf
```

### ed108-s2
```yaml
status: ok
title: What does "maximum customer value" look like in practice?
t:
  5: COMPUTER USE
  10: EXCEPTIONAL CUSTOMER EXPERIENCE
  7: A lab buys copies of hundreds of real websites. Its agent practices booking, buying and filling in forms thousands of times, each world resets in seconds, and the agent learns to finish tasks that it used to abandon halfway.
  12: VS
  9: BAD CUSTOMER EXPERIENCE
  6: The agent trains on live websites that change every week. Pages break, runs cannot be repeated, a test purchase goes through for real, and the team cannot tell if the agent got better or the site got easier.
```

### ed109-s2
```yaml
status: ok
title: How does the money flow in this case?
t:
  14: COMPUTER USE
  9: '🔍

    A lab asks for copies of key sites'
  7: '🖥️

    The supplier builds the copies'
  6: '📊

    The agent practices and is scored'
  8: '💳

    The lab pays per site or per task'
  13: '🔁

    Sites are updated as they change'
  11: '🤝

    More sites join each contract'
  10: '📈

    Resets make runs repeatable'
  12: '✅

    The agent finishes more tasks'
```

### ed106-s3
```yaml
status: ok
t:
  6: VALUE CREATION
  3: WORK TASKS
  5: Copies of office, finance and support work for agents to practice
```

### ed107-s3
```yaml
status: ok
title: Who needs it the most?
note: We focus on five groups where work tasks create the clearest value today. These are priority use cases, not a full list of clients.
t:
  21: WORK TASKS
  5: 'FRONTIER

    LABS'
  7: They are labs that want their models to do the paid work of bankers, lawyers and analysts, not just chat
  8: 'FINANCE

    FIRMS'
  10: They are banks and funds that want agents to read deal files and build models the way their analysts do
  11: 'SUPPORT

    TEAMS'
  13: They are large support centers that want agents to solve client problems inside their own ticket tools
  14: 'SOFTWARE

    VENDORS'
  16: They are makers of CRM and finance software that want agents trained on copies of their own product
  17: 'DOMAIN

    EXPERTS'
  19: They are bankers, lawyers and doctors paid to turn their daily work into tasks and to judge the results
```

### ed108-s3
```yaml
status: ok
title: What does "maximum customer value" look like in practice?
t:
  5: WORK TASKS
  10: EXCEPTIONAL CUSTOMER EXPERIENCE
  7: A lab orders a world that copies a full company deal review. Finance experts write the tasks from real anonymized files, the agent works through hundreds of steps, and a grader checks every number the way a senior banker would.
  12: VS
  9: BAD CUSTOMER EXPERIENCE
  6: The agent practices on made-up office tasks with no real context. It writes tidy answers that a grader scores well, then fails at the first real deal file because it never saw the mess of real company documents.
```

### ed109-s3
```yaml
status: ok
title: How does the money flow in this case?
t:
  14: WORK TASKS
  9: '🔍

    A lab picks one kind of expert work'
  7: '👥

    Experts turn their job into tasks'
  6: '📊

    Graders score each step of the work'
  8: '💳

    The lab pays per task and per review'
  13: '🔁

    More jobs and fields are added'
  11: '🤝

    Experts get paid for what they know'
  10: '📈

    The agent learns real expert work'
  12: '✅

    Models handle paid office work'
```

### ed106-s4
```yaml
status: ok
t:
  6: VALUE CREATION
  3: SECURITY AND SAFETY
  5: Closed test systems where agents try attacks and learn safe behavior
```

### ed107-s4
```yaml
status: ok
title: Who needs it the most?
note: We focus on five groups where security and safety create the clearest value today. These are priority use cases, not a full list of clients.
t:
  21: SECURITY AND SAFETY
  5: 'FRONTIER

    LABS'
  7: They are labs that must show their models do not take harmful actions before releasing them to the public
  8: 'SECURITY

    FIRMS'
  10: They are companies that want agents able to find and fix flaws in systems before attackers find them
  11: 'SAFETY

    TEAMS'
  13: They are teams inside labs that test how agents behave when a task hides a risk or a temptation to cheat
  14: 'LARGE

    COMPANIES'
  16: They are firms that want proof that an agent will not leak data or break rules before they deploy it
  17: 'STATE

    AGENCIES'
  19: They are public agencies that test advanced models for risks to critical systems and national security
```

### ed108-s4
```yaml
status: ok
title: What does "maximum customer value" look like in practice?
t:
  5: SECURITY AND SAFETY
  10: EXCEPTIONAL CUSTOMER EXPERIENCE
  7: A safety team runs a new agent through closed copies of real company systems. Hidden risks are placed in routine tasks, every unsafe action is logged, and the lab fixes the behavior before the model reaches any client.
  12: VS
  9: BAD CUSTOMER EXPERIENCE
  6: The lab tests safety with simple questions and answers. The agent passes, then in a real deployment it deletes files or shares private data on a routine task, because no test ever placed it in that situation.
```

### ed109-s4
```yaml
status: ok
title: How does the money flow in this case?
t:
  14: SECURITY AND SAFETY
  9: '🔍

    A lab sets the risks it must check'
  7: '🛡️

    Closed copies of systems are built'
  6: '📊

    Unsafe actions are logged and scored'
  8: '💳

    The lab pays per test suite or run'
  13: '🔁

    Tests repeat for each new model'
  11: '🏛️

    Regulators accept the evidence'
  10: '📈

    New risks become new tests'
  12: '✅

    Safer models reach clients'
```

### ed106-s5
```yaml
status: ok
t:
  6: VALUE CREATION
  3: SCIENCE AND SIMULATION
  5: Math, science, games and physics worlds with clear right answers
```

### ed107-s5
```yaml
status: ok
title: Who needs it the most?
note: We focus on five groups where science and simulation create the clearest value today. These are priority use cases, not a full list of clients.
t:
  21: SCIENCE AND SIMULATION
  5: 'FRONTIER

    LABS'
  7: They are labs that train reasoning models on math and science problems whose answers can be checked exactly
  8: 'ROBOTICS

    TEAMS'
  10: They are teams that train robots in physics simulators before letting them move in the real world
  11: 'RESEARCH

    LABS'
  13: They are university and company labs that want agents able to run experiments and test their own ideas
  14: 'GAME

    STUDIOS'
  16: They are studios whose game worlds give agents rich places to practice planning and teamwork
  17: 'DRUG AND

    MATERIALS'
  19: They are pharma and materials groups that want agents to search for molecules inside simulated labs
```

### ed108-s5
```yaml
status: ok
title: What does "maximum customer value" look like in practice?
t:
  5: SCIENCE AND SIMULATION
  10: EXCEPTIONAL CUSTOMER EXPERIENCE
  7: A lab trains its model on hard research tasks scored on real progress. The agent runs experiments in a simulated lab, the grader rewards results that hold on new problems, and the model gets better at real research.
  12: VS
  9: BAD CUSTOMER EXPERIENCE
  6: The model trains on math problems with answers already online. It learns to recall them instead of reasoning, scores look great, and it fails as soon as it meets a problem that is truly new.
```

### ed109-s5
```yaml
status: ok
title: How does the money flow in this case?
t:
  14: SCIENCE AND SIMULATION
  9: '🔍

    A lab picks a field with clear answers'
  7: '🧪

    The world checks every result'
  6: '📊

    Scores reward real progress'
  8: '💳

    The lab pays per task or license'
  13: '🔁

    Harder problems are added'
  11: '🎓

    Researchers reuse the worlds'
  10: '📈

    The model learns to reason'
  12: '✅

    Agents help real research'
```

### ed106-s6
```yaml
status: ok
t:
  6: VALUE CREATION
  3: PLATFORMS AND HUMAN DATA
  5: Hubs and expert networks that build, run and grade environments
```

### ed107-s6
```yaml
status: ok
title: Who needs it the most?
note: We focus on five groups where platforms and human data create the clearest value today. These are priority use cases, not a full list of clients.
t:
  21: PLATFORMS AND HUMAN DATA
  5: 'AGENT

    STARTUPS'
  7: They are young companies that cannot build worlds alone and need a platform to make and run them
  8: 'FRONTIER

    LABS'
  10: They are labs that buy expert hours and ready-made worlds from networks of thousands of specialists
  11: 'LARGE

    COMPANIES'
  13: They are firms that want to train agents on their own work without hiring a reinforcement learning team
  14: 'WORLD

    BUILDERS'
  16: They are independent teams that build worlds and want a place to sell them to many buyers at once
  17: 'DOMAIN

    EXPERTS'
  19: They are doctors, lawyers and engineers who earn money by writing tasks and grading agent work online
```

### ed108-s6
```yaml
status: ok
title: What does "maximum customer value" look like in practice?
t:
  5: PLATFORMS AND HUMAN DATA
  10: EXCEPTIONAL CUSTOMER EXPERIENCE
  7: A startup picks ready-made worlds on a shared hub, adds its own tasks with help from hired experts, and trains its agent on the platform in hours. It pays only for what it runs and sees the gain on its own test set.
  12: VS
  9: BAD CUSTOMER EXPERIENCE
  6: The startup tries to build every world in house. Engineers spend months on resets, servers and graders instead of the product, experts are hard to find, and the first training run starts long after rivals have shipped.
```

### ed109-s6
```yaml
status: ok
title: How does the money flow in this case?
t:
  14: PLATFORMS AND HUMAN DATA
  9: '🔍

    A team picks worlds on a shared hub'
  7: '🧰

    The platform runs and scores them'
  6: '👥

    Experts add tasks and reviews'
  8: '💳

    The team pays for what it runs'
  13: '🔁

    Builders sell more worlds'
  11: '🤝

    Experts earn from their skills'
  10: '📈

    More worlds draw more buyers'
  12: '✅

    Agents improve in hours'
```
