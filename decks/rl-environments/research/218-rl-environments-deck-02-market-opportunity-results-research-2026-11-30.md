### ed027
```yaml
status: ok
section: Market opportunity
title: When did the RL Environments market become real?
t:
  13: '2024'
  12: In late 2024, SWE-Gym turned real coding problems into a dedicated training environment for software agents.
  8: Earlier research offered games and interactive web tests, but the new wave focused on training language-model agents.
note: We use 2024 as the technical turning point for modern language-model environments, not the first commercial sale or the invention of RL.
comment: The market definition refers to the modern agent-focused wave. Commercial demand became visible in 2025.
sources:
- claim: Public Gym beta
  url: https://openai.com/index/openai-gym-beta/
  date: '2016-04-27'
  quote: We’re releasing the public beta of OpenAI Gym, a toolkit for developing and comparing reinforcement learning (RL) algorithms.
- claim: o1 reasoning model trained with RL
  url: https://openai.com/index/learning-to-reason-with-llms/
  date: '2024-09-12'
  quote: We are introducing OpenAI o1, a new large language model trained with reinforcement learning to perform complex reasoning.
- claim: SWE-Gym dedicated training environment
  url: https://arxiv.org/abs/2412.21139
  date: '2024-12-30'
  quote: We present SWE-Gym, the first environment for training real-world software engineering (SWE) agents.
- claim: WebArena realistic interactive web environment
  url: https://arxiv.org/abs/2307.13854
  date: '2023-07-25'
  quote: In this paper, we build an environment for language-guided agents that is highly realistic and reproducible.
```

### ed028
```yaml
status: ok
section: Market opportunity
title: When did it become hot?
t:
  7: '2025'
  6: In 2025, Anthropic reportedly discussed a $1B-plus budget and major data firms began building gyms.
  12: Before that, interactive coding and web tasks were mainly visible as research tools rather than a distinct vendor category.
note: We choose 2025 because procurement discussions and the entry of established data suppliers made commercial demand visible.
sources:
- claim: Anthropic spending discussion, not actual expenditure
  url: https://epoch.ai/gradient-updates/state-of-rl-envs
  date: '2026-01-12'
  quote: Anthropic had discussed spending over $1 billion on RL environments over the following year.
- claim: Major data suppliers enter market
  url: https://techcrunch.com/2025/09/21/silicon-valley-bets-big-on-environments-to-train-ai-agents/
  date: '2025-09-21'
  quote: AI data-labeling companies like Scale AI, Surge, and Mercor are trying to meet the moment and build out RL environments.
- claim: SWE-Gym dedicated training environment
  url: https://arxiv.org/abs/2412.21139
  date: '2024-12-30'
  quote: We present SWE-Gym, the first environment for training real-world software engineering (SWE) agents.
```

### ed029
```yaml
status: ok
section: Market opportunity
title: What happened in-between?
t:
  13: 🎮
  15: 🌐
  16: 💻
  5: '2016'
  7: '2023'
  9: Early 2024
  11: Late 2024
  6: OpenAI released Gym in 2016, giving researchers a shared toolkit for trying and comparing learning algorithms across games and simulated robots.
  8: WebArena introduced realistic websites for agents. SWE-bench asked language models to fix actual issues in existing codebases.
  10: OSWorld brought real desktop applications into a shared test environment so agents could practice and be scored on everyday computer work.
  12: OpenAI introduced o1 in September. In December, SWE-Gym gave developers an executable training ground for agents doing real coding tasks.
note: We trace the research tools that led to the current generation of commercial practice environments.
sources:
- claim: Public Gym beta
  url: https://openai.com/index/openai-gym-beta/
  date: '2016-04-27'
  quote: We’re releasing the public beta of OpenAI Gym, a toolkit for developing and comparing reinforcement learning (RL) algorithms.
- claim: WebArena realistic interactive web environment
  url: https://arxiv.org/abs/2307.13854
  date: '2023-07-25'
  quote: In this paper, we build an environment for language-guided agents that is highly realistic and reproducible.
- claim: SWE-bench code tasks
  url: https://arxiv.org/abs/2310.06770
  date: '2023-10-10'
  quote: Given a codebase along with a description of an issue to be resolved, a language model is tasked with editing the codebase to address the issue.
- claim: OSWorld real computer workflows
  url: https://arxiv.org/abs/2404.07972
  date: '2024-04-11'
  quote: OSWorld can serve as a unified, integrated computer environment for assessing open-ended computer tasks that involve arbitrary applications.
- claim: o1 reasoning model trained with RL
  url: https://openai.com/index/learning-to-reason-with-llms/
  date: '2024-09-12'
  quote: We are introducing OpenAI o1, a new large language model trained with reinforcement learning to perform complex reasoning.
- claim: SWE-Gym dedicated training environment
  url: https://arxiv.org/abs/2412.21139
  date: '2024-12-30'
  quote: We present SWE-Gym, the first environment for training real-world software engineering (SWE) agents.
```

### ed030
```yaml
status: ok
section: Market opportunity
title: And what happened since then?
t:
  16: 📈
  5: Early 2025
  7: '2025'
  9: '2026'
  11: TODAY
  6: The reasoning-model wave made scored tasks a priority. Providers started building environments for agents that needed to do more than solve math.
  8: Prime Intellect launched its public Environments Hub, and Anthropic reportedly discussed spending more than $1B.
  10: Deeptune raised $43M in March. Prime Intellect raised $130M in July, when Mercor announced its acquisition of Deeptune.
  12: Halluminate reports working with four of the five leading closed US labs. Mercor raised $750M to expand its wider AI business.
note: We use public launches, reported procurement discussions and company announcements. Funding is not environment revenue.
sources:
- claim: Modern RL wave started with o1
  url: https://epoch.ai/gradient-updates/state-of-rl-envs
  date: '2026-01-12'
  quote: This wave of RL for capabilities started with OpenAI’s o1, which was trained on math and coding problems with verifiable answers.
- claim: Public environment hub
  url: https://www.primeintellect.ai/blog/environments
  date: '2025-08-27'
  quote: 'We are launching the Environments Hub to change that: an open, community-powered platform that gives environments a true home.'
- claim: Anthropic spending discussion, not actual expenditure
  url: https://epoch.ai/gradient-updates/state-of-rl-envs
  date: '2026-01-12'
  quote: Anthropic had discussed spending over $1 billion on RL environments over the following year.
- claim: Deeptune funding
  url: https://deeptune.com/blog/series-a/
  date: '2026-03-19'
  quote: Announcing Deeptune's $43M Series A led by a16z
- claim: Prime Intellect financing
  url: https://www.primeintellect.ai/blog/series-a
  date: '2026-07-08'
  quote: $130M Series A to Build the Open Superintelligence Stack
- claim: Mercor acquisition announcement
  url: https://www.mercor.com/blog/mercor-to-acquire-deeptune/
  date: '2026-07-09'
  quote: Today we're announcing that Mercor will acquire Deeptune, a leading company building environments for reinforcement learning.
- claim: Four of five leading US closed labs, company-reported
  url: https://www.halluminate.ai/blog/series-a
  date: '2026-10-01'
  quote: Built and scaled RL environments with four of the five leading closed-source U.S. AI labs
- claim: Mercor funding and valuation
  url: https://www.mercor.com/blog/series-d/
  date: '2026-11-10'
  quote: Today, we're announcing our $750 million Series D valuing Mercor at $20 billion.
```

### ed031
```yaml
status: ok
section: Market opportunity
title: Usually, why do people get excited about this market?
t:
  9: '🎯


    Models get feedback on whether a real task worked'
  7: '🏢


    Practice can extend to complex business workflows'
  6: '💻


    Agents can learn by fixing real software problems'
  8: '⚡


    Automated checks help scale training across tasks'
  13: '🔁


    A single environment can support repeated practice'
  11: '📊


    The same worlds can measure gains in agent skills'
  10: '🧩


    Open hubs let teams reuse existing practice worlds'
  12: '💰


    AI labs are paying for custom practice environments'
note: We draw these benefits from research environments and procurement reporting, not projected sales.
sources:
- claim: Environment definition
  url: https://www.primeintellect.ai/blog/environments
  date: '2025-08-27'
  quote: Environments define the world, rules and feedback loop of state, action and reward.
- claim: Enterprise workflow demand
  url: https://epoch.ai/gradient-updates/state-of-rl-envs
  date: '2026-01-12'
  quote: Enterprise workflows are a major growth area.
- claim: SWE-bench code tasks
  url: https://arxiv.org/abs/2310.06770
  date: '2023-10-10'
  quote: Given a codebase along with a description of an issue to be resolved, a language model is tasked with editing the codebase to address the issue.
- claim: Reusable practice environments
  url: https://newsletter.semianalysis.com/p/rl-environments-and-rl-for-science
  date: '2026-01-06'
  quote: These environments are a one time purchase and are reused for future models.
- claim: Public environment hub
  url: https://www.primeintellect.ai/blog/environments
  date: '2025-08-27'
  quote: 'We are launching the Environments Hub to change that: an open, community-powered platform that gives environments a true home.'
- claim: OpenAI purchased hundreds of sites
  url: https://newsletter.semianalysis.com/p/rl-environments-and-rl-for-science
  date: '2026-01-06'
  quote: OpenAI has purchased hundreds of sites for ChatGPT Agent training and development.
- claim: Multiple uses of tasks
  url: https://epoch.ai/gradient-updates/state-of-rl-envs
  date: '2026-01-12'
  quote: for reinforcement learning, for benchmarking, or for supervised fine-tuning on trajectories that solve the task.
```

### ed032
```yaml
status: ok
section: Market opportunity
title: What signals suggest the market is hot right now?
t:
  5: Mercor raised $750M at a $20B valuation
  7: Prime Intellect raised $130M in July
  9: Halluminate works with four of five top US labs
  11: Deeptune raised $43M before joining Mercor
  13: Anthropic discussed over $1B in spending
  15: A finance gym vendor hit an eight-figure sales run rate
  19: OpenAI bought hundreds of site replicas
note: We use reported purchases, planned procurement, financing and supplier disclosures. Mercor and Prime Intellect funding covers their wider businesses.
comment: The model has seven text keys. The optional short indicator keys appear only in the validator, not in the model, so they are not added.
sources:
- claim: Mercor funding and valuation
  url: https://www.mercor.com/blog/series-d/
  date: '2026-11-10'
  quote: Today, we're announcing our $750 million Series D valuing Mercor at $20 billion.
- claim: Prime Intellect financing
  url: https://www.primeintellect.ai/blog/series-a
  date: '2026-07-08'
  quote: $130M Series A to Build the Open Superintelligence Stack
- claim: Four of five leading US closed labs, company-reported
  url: https://www.halluminate.ai/blog/series-a
  date: '2026-10-01'
  quote: Built and scaled RL environments with four of the five leading closed-source U.S. AI labs
- claim: Deeptune funding
  url: https://deeptune.com/blog/series-a/
  date: '2026-03-19'
  quote: Announcing Deeptune's $43M Series A led by a16z
- claim: Mercor acquisition announcement
  url: https://www.mercor.com/blog/mercor-to-acquire-deeptune/
  date: '2026-07-09'
  quote: Today we're announcing that Mercor will acquire Deeptune, a leading company building environments for reinforcement learning.
- claim: Anthropic spending discussion, not actual expenditure
  url: https://epoch.ai/gradient-updates/state-of-rl-envs
  date: '2026-01-12'
  quote: Anthropic had discussed spending over $1 billion on RL environments over the following year.
- claim: Halluminate company-reported revenue run rate
  url: https://www.halluminate.ai/blog/series-a
  date: '2026-10-01'
  quote: Grown from $0 to a mid-eight-figure revenue run rate while remaining strongly profitable
- claim: OpenAI purchased hundreds of sites
  url: https://newsletter.semianalysis.com/p/rl-environments-and-rl-for-science
  date: '2026-01-06'
  quote: OpenAI has purchased hundreds of sites for ChatGPT Agent training and development.
```
