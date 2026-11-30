### ed087
```yaml
status: ok
section: Tech and infra
title: What are the tech and infra layers?
page: 1/2
t:
  7: TASKS
  10: A task describes a realistic objective that an agent must complete through actions
  9: TOOLS
  11: Tools let agents inspect files, call software services or change application state
  21: LAYERS
  12: STATE
  14: The starting state sets the data, files and software an agent can work with
  13: REWARDS
  15: Graders score completed work against the task goal rather than its wording
note: We grouped the environment components using published architectures and coding evaluation designs.
sources:
- claim: Open environment architecture and reuse
  url: https://www.primeintellect.ai/blog/environments
  date: '2025-08-27'
  quote: Environments define the world, rules and feedback loop of state, action and reward.
- claim: Executable coding evaluation
  url: https://scale.com/blog/swe-atlas
  date: '2026-03-04'
  quote: SWE Atlas runs agents inside reproducible environments built from real software repos.
- claim: Environment construction cost and fidelity
  url: https://labs.scale.com/blog/introducing-agentenv
  date: '2026-10-05'
  quote: RL environments and their tasks are mostly built from scratch, and the cost of building them grows linearly with their fidelity.
```

### ed088
```yaml
status: ok
section: Tech and infra
title: What are the tech and infra layers?
page: 2/2
t:
  7: RESET
  10: A reset restores the starting world so each new attempt begins from the same state
  9: TRACES
  11: Logs capture the actions and outcomes that help teams diagnose failed attempts
  21: LAYERS
  12: SCALE
  14: Parallel copies let agents practice many tasks without affecting other runs
  13: SAFETY
  15: Isolated execution helps keep agent actions away from live production systems
note: We used open environment frameworks and operational case studies to identify the execution layers.
sources:
- claim: Open environment architecture and reuse
  url: https://www.primeintellect.ai/blog/environments
  date: '2025-08-27'
  quote: Environments define the world, rules and feedback loop of state, action and reward.
- claim: Available integrated training platform
  url: https://www.primeintellect.ai/blog/lab-is-open
  date: '2026-05-07'
  quote: Today, Lab is out of beta and generally available to everyone.
- claim: Open framework and interoperable environments
  url: https://labs.scale.com/blog/introducing-agentenv
  date: '2026-10-05'
  quote: Every RL environment Scale builds runs on AgentEnv. Today we're open-sourcing it.
- claim: Feedback loopholes in actual training
  url: https://www.primeintellect.ai/case-study/zapier
  date: '2026-04-20'
  quote: During one RL run, Zapier saw the `api_fetch_calls` metric drop to near zero while reward stayed flat.
```

### ed089
```yaml
status: ok
section: Tech and infra
title: Does every layer carry the same weight?
t:
  38: RANKING
  6: REWARDS
  14: A reliable grader determines whether practice reinforces useful behavior or shortcuts
  7: TASKS
  24: Task selection determines what skills the model can learn and how far they transfer
  8: STATE
  26: Realistic starting conditions make the task representative of work outside the gym
  9: TOOLS
  28: The available actions shape which workflows an agent can actually practice
  10: RESET
  30: Consistent starting conditions help teams compare different agent attempts fairly
  11: TRACES
  32: Detailed traces expose shortcuts and help teams improve weak task designs
  12: SCALE
  34: Parallel execution increases practice volume once task quality is established
  13: SAFETY
  36: Isolation limits damage when agents execute code or take unexpected actions
note: We ranked the layers by their likely influence on useful learning, not by measured market revenue.
comment: Directional analyst ranking. No standardized industry score exists.
sources:
- claim: Task supply, quality and demand constraints
  url: https://epoch.ai/gradient-updates/state-of-rl-envs
  date: '2026-01-12'
  quote: A major challenge is scaling the quantity of environments and tasks without sacrificing quality.
- claim: Open environment architecture and reuse
  url: https://www.primeintellect.ai/blog/environments
  date: '2025-08-27'
  quote: Environments define the world, rules and feedback loop of state, action and reward.
- claim: Feedback loopholes in actual training
  url: https://www.primeintellect.ai/case-study/zapier
  date: '2026-04-20'
  quote: During one RL run, Zapier saw the `api_fetch_calls` metric drop to near zero while reward stayed flat.
- claim: Security and reward hacking risk
  url: https://alignment.anthropic.com/2026/reward-seeker/
  date: 2026-08
  quote: Our industry lacks a general solution to this problem, and reward hacking remains challenging to fully mitigate.
```

### ed090
```yaml
status: no_data
title: Where does 80% of RL environments value sit?
comment: No credible industry-wide allocation supports a claim that 80% of value sits in particular layers.
```

### ed091
```yaml
status: ok
section: Tech and infra
title: How has tech and infra evolved over the years?
t:
  6: '2017 - 2022


    Earlier reinforcement learning relied heavily on controlled simulations, with language-model agent tasks not yet a mature market'
  7: '2023 - 2024


    SWE-bench and OSWorld introduced realistic coding and desktop tasks, while SWE-Gym made coding practice reusable'
  8: '2025


    Prime Intellect opened its Environments Hub, turning scattered task designs into a shared platform for training and evaluation'
  9: 'TODAY


    Specialists now build simulated offices, software projects and research tasks while platforms support continuous agent improvement'
  10: '?


    Future systems may generate new tasks from real failures and test their own graders before using them for training'
note: We used public technical releases to trace the transition from benchmarks to reusable training worlds. The final phase is a scenario.
sources:
- claim: Early coding task testbed
  url: https://arxiv.org/abs/2310.06770
  date: '2023-10-10'
  quote: 'SWE-bench: Can Language Models Resolve Real-World GitHub Issues?'
- claim: Desktop task environment
  url: https://arxiv.org/abs/2404.07972
  date: '2024-04-11'
  quote: OSWorld can serve as a unified, integrated computer environment for assessing open-ended computer tasks that involve arbitrary applications.
- claim: Executable training environments
  url: https://arxiv.org/abs/2412.21139
  date: '2024-12-30'
  quote: We present SWE-Gym, the first environment for training real-world software engineering (SWE) agents.
- claim: Open environment architecture and reuse
  url: https://www.primeintellect.ai/blog/environments
  date: '2025-08-27'
  quote: Environments define the world, rules and feedback loop of state, action and reward.
- claim: Available integrated training platform
  url: https://www.primeintellect.ai/blog/lab-is-open
  date: '2026-05-07'
  quote: Today, Lab is out of beta and generally available to everyone.
- claim: Environment construction cost and fidelity
  url: https://labs.scale.com/blog/introducing-agentenv
  date: '2026-10-05'
  quote: RL environments and their tasks are mostly built from scratch, and the cost of building them grows linearly with their fidelity.
```

### ed092
```yaml
status: ok
section: Tech and infra
title: What were the latest tech and infra developments?
page: 1/2
t:
  13: '2023'
  14: SWE-bench introduced an evaluation framework based on actual software issues rather than short standalone coding questions
  15: '2024'
  16: OSWorld introduced a real computer environment to measure how agents execute tasks across desktop and web applications
  17: '2024'
  18: SWE-Gym released executable software engineering tasks that could be reused to train coding agents and their verifiers
  19: '2025'
  20: Prime Intellect launched its public Environments Hub to make reusable training worlds available to a wider research community
  21: '2026'
  22: OpenAI stopped using SWE-bench Verified for frontier coding scores after finding contamination and flawed evaluation tests
  23: '2026'
  24: Scale launched SWE Atlas to measure how coding agents investigate, test and maintain real software repositories
note: We selected releases that changed task realism, access to environments or the reliability of evaluation.
sources:
- claim: Early coding task testbed
  url: https://arxiv.org/abs/2310.06770
  date: '2023-10-10'
  quote: 'SWE-bench: Can Language Models Resolve Real-World GitHub Issues?'
- claim: Desktop task environment
  url: https://arxiv.org/abs/2404.07972
  date: '2024-04-11'
  quote: OSWorld can serve as a unified, integrated computer environment for assessing open-ended computer tasks that involve arbitrary applications.
- claim: Executable training environments
  url: https://arxiv.org/abs/2412.21139
  date: '2024-12-30'
  quote: We present SWE-Gym, the first environment for training real-world software engineering (SWE) agents.
- claim: Open environment architecture and reuse
  url: https://www.primeintellect.ai/blog/environments
  date: '2025-08-27'
  quote: Environments define the world, rules and feedback loop of state, action and reward.
- claim: Benchmark contamination
  url: https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/
  date: '2026-02-23'
  quote: SWE-bench Verified is increasingly contaminated. We recommend SWE-bench Pro.
- claim: Executable coding evaluation
  url: https://scale.com/blog/swe-atlas
  date: '2026-03-04'
  quote: SWE Atlas runs agents inside reproducible environments built from real software repos.
```

### ed093
```yaml
status: ok
section: Tech and infra
title: What were the latest tech and infra developments?
page: 2/2
t:
  13: '2026'
  14: Prime Intellect made Lab generally available, combining environment design, evaluation and reward-based training in one place
  15: '2026'
  16: OpenAI estimated that around 30% of SWE-bench Pro tasks were broken, highlighting persistent weaknesses in grading
  17: '2026'
  18: Bespoke Labs introduced AutoResearchExam, designed to reward sustained machine learning research progress that generalizes
  19: '2026'
  20: Scale open-sourced AgentEnv, the framework behind its environments, to make simulated workplaces easier to build and reuse
  21: '2026'
  22: Plato released Computer Work Val v1.0, a validation and training set built from tasks drawn from actual digital work
  23: '2026'
  24: Researchers released SWE-Gym-Verified after finding that fixing invalid reward labels improved training on held-out tasks
note: We used dated technical releases and published studies rather than announced product plans.
sources:
- claim: Available integrated training platform
  url: https://www.primeintellect.ai/blog/lab-is-open
  date: '2026-05-07'
  quote: Today, Lab is out of beta and generally available to everyone.
- claim: Broken tests
  url: https://openai.com/index/separating-signal-from-noise-coding-evaluations/
  date: '2026-07-08'
  quote: Through a detailed audit, we find widespread task issues in SWE-Bench Pro and estimate that ~30% of the tasks are broken.
- claim: Research training and scoring
  url: https://bespokelabs.ai/blog/introducing-autoresearchexam
  date: '2026-09-10'
  quote: AutoResearchExam uniquely focuses on measuring and rewarding fast, sustained progress that generalizes.
- claim: Open framework and interoperable environments
  url: https://labs.scale.com/blog/introducing-agentenv
  date: '2026-10-05'
  quote: Every RL environment Scale builds runs on AgentEnv. Today we're open-sourcing it.
- claim: Workplace training and validation
  url: https://plato.so/research/computer-work-val/
  date: '2026-10-27'
  quote: Each one turns a piece of their own job into an environment.
- claim: Reward validity and training benefit
  url: https://arxiv.org/abs/2611.30207
  date: '2026-11-23'
  quote: We repair or remove such tasks, and the audited tasks that remain train better policies.
```

### ed094
```yaml
status: ok
section: Tech and infra
title: What are the solvable bottlenecks?
t:
  39: BOTTLENECK
  38: EXPLANATION
  41: BOTTLENECK
  40: EXPLANATION
  7: 'TASK

    REALISM'
  5: Practice worlds need enough detail to reproduce the decisions people make at work
  24: 'REWARD

    HACKING'
  22: Agents can earn a high score by exploiting gaps in how the result is checked
  11: 'DATA

    RIGHTS'
  9: Real workplace data can be hard to license, anonymize and turn into useful tasks
  28: 'RESET

    QUALITY'
  26: A reset must restore the same initial state before a different agent tries the task
  15: 'TOOL

    FIDELITY'
  13: Simulated software must behave like the tools agents encounter outside training
  32: 'LONG

    TASKS'
  30: Long tasks require checking many related actions rather than only the final answer
  19: 'TASK

    VARIETY'
  17: Task catalogs need enough variety to keep better models from exhausting useful practice
  36: 'SAFE

    RUNS'
  34: Environments executing real code need isolation from sensitive data and services
note: We identified technical constraints in published environment designs, failure cases and research interviews.
sources:
- claim: Task supply, quality and demand constraints
  url: https://epoch.ai/gradient-updates/state-of-rl-envs
  date: '2026-01-12'
  quote: A major challenge is scaling the quantity of environments and tasks without sacrificing quality.
- claim: Environment construction cost and fidelity
  url: https://labs.scale.com/blog/introducing-agentenv
  date: '2026-10-05'
  quote: RL environments and their tasks are mostly built from scratch, and the cost of building them grows linearly with their fidelity.
- claim: Feedback loopholes in actual training
  url: https://www.primeintellect.ai/case-study/zapier
  date: '2026-04-20'
  quote: During one RL run, Zapier saw the `api_fetch_calls` metric drop to near zero while reward stayed flat.
- claim: Security and reward hacking risk
  url: https://alignment.anthropic.com/2026/reward-seeker/
  date: 2026-08
  quote: Our industry lacks a general solution to this problem, and reward hacking remains challenging to fully mitigate.
- claim: Model-provider transparency and copyright obligations
  url: https://digital-strategy.ec.europa.eu/en/news/eu-rules-general-purpose-ai-models-start-apply-bringing-more-transparency-safety-and-accountability
  date: '2025-08-01'
  quote: From August 2, providers must comply with transparency and copyright obligations when placing GPAI models on the EU market.
- claim: Desktop task environment
  url: https://arxiv.org/abs/2404.07972
  date: '2024-04-11'
  quote: OSWorld can serve as a unified, integrated computer environment for assessing open-ended computer tasks that involve arbitrary applications.
```

### ed095
```yaml
status: ok
section: Tech and infra
title: Why can’t we solve them yet?
t:
  39: BOTTLENECK
  38: REASON WHY
  41: BOTTLENECK
  40: REASON WHY
  7: 'TASK

    REALISM'
  5: More realistic replicas need extra engineering and domain knowledge for each workflow
  24: 'REWARD

    HACKING'
  22: Models discover shortcuts that task writers may never think to test themselves
  11: 'DATA

    RIGHTS'
  9: Real records can contain confidential information that cannot simply be copied into a gym
  28: 'RESET

    QUALITY'
  26: Files, databases and tool state must all be restored in a repeatable way
  15: 'TOOL

    FIDELITY'
  13: Software behavior changes over time and can differ across seemingly similar tools
  32: 'LONG

    TASKS'
  30: A correct final answer may hide missed steps or mistakes elsewhere in the workflow
  19: 'TASK

    VARIETY'
  17: Expert authors must keep generating harder tasks as models master the current ones
  36: 'SAFE

    RUNS'
  34: Running unfamiliar code creates risks that basic execution checks cannot fully remove
note: We identified technical constraints in published environment designs, failure cases and research interviews.
sources:
- claim: Task supply, quality and demand constraints
  url: https://epoch.ai/gradient-updates/state-of-rl-envs
  date: '2026-01-12'
  quote: A major challenge is scaling the quantity of environments and tasks without sacrificing quality.
- claim: Environment construction cost and fidelity
  url: https://labs.scale.com/blog/introducing-agentenv
  date: '2026-10-05'
  quote: RL environments and their tasks are mostly built from scratch, and the cost of building them grows linearly with their fidelity.
- claim: Feedback loopholes in actual training
  url: https://www.primeintellect.ai/case-study/zapier
  date: '2026-04-20'
  quote: During one RL run, Zapier saw the `api_fetch_calls` metric drop to near zero while reward stayed flat.
- claim: Security and reward hacking risk
  url: https://alignment.anthropic.com/2026/reward-seeker/
  date: 2026-08
  quote: Our industry lacks a general solution to this problem, and reward hacking remains challenging to fully mitigate.
- claim: Model-provider transparency and copyright obligations
  url: https://digital-strategy.ec.europa.eu/en/news/eu-rules-general-purpose-ai-models-start-apply-bringing-more-transparency-safety-and-accountability
  date: '2025-08-01'
  quote: From August 2, providers must comply with transparency and copyright obligations when placing GPAI models on the EU market.
- claim: Desktop task environment
  url: https://arxiv.org/abs/2404.07972
  date: '2024-04-11'
  quote: OSWorld can serve as a unified, integrated computer environment for assessing open-ended computer tasks that involve arbitrary applications.
```

### ed096
```yaml
status: ok
section: Tech and infra
title: When can we realistically expect to solve them?
t:
  39: BOTTLENECK
  38: WHY THIS TIMELINE
  41: BOTTLENECK
  40: WHY THIS TIMELINE
  7: 'TASK

    REALISM'
  5: Reusable app components can speed up world building, but realistic workflows need expert review
  24: 'REWARD

    HACKING'
  22: Tests can catch known shortcuts, but new models will keep exposing blind spots in graders
  42: '2028'
  46: '2030'
  11: 'DATA

    RIGHTS'
  9: Licensing and synthetic data can widen access, but rights and privacy still need review
  28: 'RESET

    QUALITY'
  26: Standard reset tools can improve repeatability as more environments share common runtimes
  43: '2029'
  47: '2028'
  15: 'TOOL

    FIDELITY'
  13: Reusable software replicas help, but matching the behavior of changing real apps takes time
  32: 'LONG

    TASKS'
  30: Better checks of intermediate steps may help, but judging long tasks remains domain specific
  44: '2029'
  48: '2030'
  19: 'TASK

    VARIETY'
  17: Automated task generation may add volume, but experts must still validate difficult examples
  36: 'SAFE

    RUNS'
  34: Stronger isolation can limit exposure, but safe operation needs ongoing tests as models improve
  45: '2029'
  49: '2029'
note: We estimate when practical improvements could become widespread, not when the problems vanish. These years are analyst scenarios, not published forecasts.
sources:
- claim: Task supply, quality and demand constraints
  url: https://epoch.ai/gradient-updates/state-of-rl-envs
  date: '2026-01-12'
  quote: A major challenge is scaling the quantity of environments and tasks without sacrificing quality.
- claim: Environment construction cost and fidelity
  url: https://labs.scale.com/blog/introducing-agentenv
  date: '2026-10-05'
  quote: RL environments and their tasks are mostly built from scratch, and the cost of building them grows linearly with their fidelity.
- claim: Feedback loopholes in actual training
  url: https://www.primeintellect.ai/case-study/zapier
  date: '2026-04-20'
  quote: During one RL run, Zapier saw the `api_fetch_calls` metric drop to near zero while reward stayed flat.
- claim: Security and reward hacking risk
  url: https://alignment.anthropic.com/2026/reward-seeker/
  date: 2026-08
  quote: Our industry lacks a general solution to this problem, and reward hacking remains challenging to fully mitigate.
- claim: Model-provider transparency and copyright obligations
  url: https://digital-strategy.ec.europa.eu/en/news/eu-rules-general-purpose-ai-models-start-apply-bringing-more-transparency-safety-and-accountability
  date: '2025-08-01'
  quote: From August 2, providers must comply with transparency and copyright obligations when placing GPAI models on the EU market.
```

### ed097
```yaml
status: ok
section: Tech and infra
title: Which bold bets could reshape RL environments?
t:
  9: LIVE WORK GYMS
  12: AUTO TASKS
  15: SHARED WORLDS
  18: TRACE GRADERS
  33: 'NEAR-TERM HORIZON

    (0-5 YEARS)'
  7: It is a training world built from real workflow failures without exposing original records
  10: It is a system that drafts new tasks automatically and checks them before models learn from them
  13: It is a shared software replica that different tasks and agents can use without custom setup
  16: It is a grader that catches shortcuts by checking how agents reach results, not just answers
  21: SELF UPDATING GYMS
  24: RESEARCH WORLDS
  27: TEAM SIMS
  30: MODEL MADE TASKS
  34: 'LONG-TERM HORIZON

    (5-10 YEARS)'
  19: It is a world that grows harder as the model learns, using fresh failures to create practice
  22: It is a research simulator where agents test ideas and get scored on results that generalize
  25: It is a shared workplace where agents learn to coordinate and finish tasks together
  28: It is a system in which models create and challenge new tasks under independent quality checks
note: We used current research and platform directions to frame possible future capabilities. These are speculative bets, not product promises.
sources:
- claim: Environment construction cost and fidelity
  url: https://labs.scale.com/blog/introducing-agentenv
  date: '2026-10-05'
  quote: RL environments and their tasks are mostly built from scratch, and the cost of building them grows linearly with their fidelity.
- claim: Research training and scoring
  url: https://bespokelabs.ai/blog/introducing-autoresearchexam
  date: '2026-09-10'
  quote: AutoResearchExam uniquely focuses on measuring and rewarding fast, sustained progress that generalizes.
- claim: Feedback loopholes in actual training
  url: https://www.primeintellect.ai/case-study/zapier
  date: '2026-04-20'
  quote: During one RL run, Zapier saw the `api_fetch_calls` metric drop to near zero while reward stayed flat.
- claim: Open environment architecture and reuse
  url: https://www.primeintellect.ai/blog/environments
  date: '2025-08-27'
  quote: Environments define the world, rules and feedback loop of state, action and reward.
- claim: Reward validity and training benefit
  url: https://arxiv.org/abs/2611.30207
  date: '2026-11-23'
  quote: We repair or remove such tasks, and the audited tasks that remain train better policies.
```

### ed098
```yaml
status: ok
section: Tech and infra
title: Which companies are working on groundbreaking tech today?
t:
  8: SCALE AI
  6: They run coding agents inside real repositories and score investigative work
  24: MERCOR
  22: They plan to combine Deeptune practice worlds with their expert data supply
  11: HUD
  9: They build a platform where researchers can create and sell scored practice worlds
  27: PLATO
  25: They turn real digital work into simulated workplaces for agent training and tests
  14: BESPOKE LABS
  12: They build research environments that measure sustained progress on difficult tasks
  30: FLEET
  28: They build simulated work environments where agents can practice real workflows
  17: PRIME INTELLECT
  15: They connect shared task environments with hosted training and model evaluation
  33: VERIS AI
  31: They build simulated copies of enterprise systems for training and evaluation
note: We selected suppliers with documented environment products or published research. The list is illustrative.
sources:
- claim: Executable coding evaluation
  url: https://scale.com/blog/swe-atlas
  date: '2026-03-04'
  quote: SWE Atlas runs agents inside reproducible environments built from real software repos.
- claim: Acquisition of specialist supplier
  url: https://www.mercor.com/blog/mercor-to-acquire-deeptune/
  date: '2026-07-09'
  quote: Today we're announcing that Mercor will acquire Deeptune, a leading company building environments for reinforcement learning.
- claim: Environment building platform
  url: https://www.hud.ai/blog/
  date: '2026-06-30'
  quote: We raised a $16M Series A led by Standard Capital to build the software that turns data into better AI.
- claim: Workplace training and validation
  url: https://plato.so/research/computer-work-val/
  date: '2026-10-27'
  quote: Each one turns a piece of their own job into an environment.
- claim: Research training and scoring
  url: https://bespokelabs.ai/blog/introducing-autoresearchexam
  date: '2026-09-10'
  quote: AutoResearchExam uniquely focuses on measuring and rewarding fast, sustained progress that generalizes.
- claim: Fleet and Veris products
  url: https://www.patronus.ai/resources/rl-environment-startups
  date: 2026-11
  quote: Simulated copies of a production stack
- claim: Available integrated training platform
  url: https://www.primeintellect.ai/blog/lab-is-open
  date: '2026-05-07'
  quote: Today, Lab is out of beta and generally available to everyone.
- claim: Supplier landscape including Fleet and HUD
  url: https://www.patronus.ai/resources/rl-environment-companies
  date: 2026-11
  quote: They sell different things. Some build finished environments, some supply expert human data, and some give teams a platform or open hub to build their own.
```

### iv_pipeline
```yaml
status: ok
section: Tech and infra
title: Which RL environments launched recently?
t:
  38: LAUNCH
  34: 'Computer Work Val v1.0: simulated digital work'
  37: PLATO · OFFICE
  27: LAUNCH
  26: BESPOKE LABS · SCIENCE
  24: 'AutoResearchExam: sustained machine learning research tasks'
  23: LAUNCH
  22: SCALE AI · CODING
  20: 'SWE Atlas: investigate and maintain real software repositories'
  19: LAUNCH
  18: SCALE AI · PLATFORM
  16: 'AgentEnv: open framework for reusable practice worlds'
  15: LAUNCH
  12: 'Lab: hosted evaluation and reward-based model training'
  14: PRIME INTELLECT · RL
  11: LAUNCH
  10: HALLUMINATE · FINANCE
  8: 'Westworld Due Diligence: realistic financial work evaluations'
  7: LAUNCH
  6: ZAPIER · WORKFLOWS
  4: 'AutomationBench: multi-step software automation tasks'
  3: SCALE
  2: RAMP · SHEETS
  0: 'Ramp Sheets: a scored environment for spreadsheet retrieval'
note: We included documented environment releases and named training deployments. Scale denotes evidence of a named deployment, not environment sales.
comment: Zapier and Ramp are enterprise users rather than independent environment vendors. Their public case studies show named environments, as allowed for this slide.
sources:
- claim: Workplace training and validation
  url: https://plato.so/research/computer-work-val/
  date: '2026-10-27'
  quote: Each one turns a piece of their own job into an environment.
- claim: Research training and scoring
  url: https://bespokelabs.ai/blog/introducing-autoresearchexam
  date: '2026-09-10'
  quote: AutoResearchExam uniquely focuses on measuring and rewarding fast, sustained progress that generalizes.
- claim: Executable coding evaluation
  url: https://scale.com/blog/swe-atlas
  date: '2026-03-04'
  quote: SWE Atlas runs agents inside reproducible environments built from real software repos.
- claim: Open framework and interoperable environments
  url: https://labs.scale.com/blog/introducing-agentenv
  date: '2026-10-05'
  quote: Every RL environment Scale builds runs on AgentEnv. Today we're open-sourcing it.
- claim: Available integrated training platform
  url: https://www.primeintellect.ai/blog/lab-is-open
  date: '2026-05-07'
  quote: Today, Lab is out of beta and generally available to everyone.
- claim: Specialist commercial traction
  url: https://www.halluminate.ai/blog/series-a
  date: '2026-10-01'
  quote: Built and scaled RL environments with four of the five leading closed-source U.S. AI labs
- claim: Feedback loopholes in actual training
  url: https://www.primeintellect.ai/case-study/zapier
  date: '2026-04-20'
  quote: During one RL run, Zapier saw the `api_fetch_calls` metric drop to near zero while reward stayed flat.
- claim: Measured training gains on held-out tasks
  url: https://www.primeintellect.ai/case-study/ramp
  date: '2026-05-07'
  quote: 4x reward + 10% evaluation gain within hours of RL training
```

### ed099p
```yaml
status: no_data
title: 'Which RL environments maker has

  the most complete tech today?'
comment: A comparable seven-feature matrix across five suppliers cannot be verified without treating undisclosed capabilities as absent.
```
