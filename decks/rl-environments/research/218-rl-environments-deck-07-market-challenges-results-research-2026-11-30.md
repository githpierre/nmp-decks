### ed132
```yaml
status: ok
section: Market challenges
title: What do newcomers often miss here?
t:
  17: A realistic software replica alone is not enough without tasks and trusted scores
  25: A high score may hide a model exploiting a weak reward instead of learning the task
  28: Scaling task output is hard because expert review and reliable graders must keep up
  21: A demo or a large task catalog does not establish that labs have paid for the product
  23: Fresh tasks lose training value if the model already knows how to solve them
note: We grouped the recurring issues from supplier disclosures, lab evaluations and research interviews.
sources:
- claim: Task supply, quality and demand constraints
  url: https://epoch.ai/gradient-updates/state-of-rl-envs
  date: '2026-01-12'
  quote: A major challenge is scaling the quantity of environments and tasks without sacrificing quality.
- claim: Feedback loopholes in actual training
  url: https://www.primeintellect.ai/case-study/zapier
  date: '2026-04-20'
  quote: During one RL run, Zapier saw the `api_fetch_calls` metric drop to near zero while reward stayed flat.
- claim: Benchmark contamination
  url: https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/
  date: '2026-02-23'
  quote: SWE-bench Verified is increasingly contaminated. We recommend SWE-bench Pro.
- claim: Environment construction cost and fidelity
  url: https://labs.scale.com/blog/introducing-agentenv
  date: '2026-10-05'
  quote: RL environments and their tasks are mostly built from scratch, and the cost of building them grows linearly with their fidelity.
```

### ed133
```yaml
status: ok
section: Market challenges
title: What has held back market growth so far?
t:
  6: '2017 - 2022


    Controlled game and simulation environments existed, but applying that approach to language-model workflows was still immature'
  7: '2023 - 2024


    SWE-bench and OSWorld exposed gaps in agent capability, while executable training tasks were still scarce'
  8: '2024 - 2025


    Verifiable coding tasks became a training resource, but building useful environments outside coding remained more difficult than collecting text.'
  10: '2025 - 2026


    Labs expanded into enterprise workflows, but realistic replicas and expert-reviewed graders remained costly.'
  9: 'TODAY


    Better platforms ease execution, but task quality, data access and reward hacking still limit useful training.'
note: We grouped the field by the emergence of executable agent tasks, open infrastructure and specialist suppliers.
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
- claim: Task supply, quality and demand constraints
  url: https://epoch.ai/gradient-updates/state-of-rl-envs
  date: '2026-01-12'
  quote: A major challenge is scaling the quantity of environments and tasks without sacrificing quality.
- claim: Environment construction cost and fidelity
  url: https://labs.scale.com/blog/introducing-agentenv
  date: '2026-10-05'
  quote: RL environments and their tasks are mostly built from scratch, and the cost of building them grows linearly with their fidelity.
- claim: Security and reward hacking risk
  url: https://alignment.anthropic.com/2026/reward-seeker/
  date: 2026-08
  quote: Our industry lacks a general solution to this problem, and reward hacking remains challenging to fully mitigate.
```

### ed134
```yaml
status: ok
section: Market challenges
title: And more recently?
t:
  12: 2026 (FEB)
  13: OpenAI stopped reporting SWE-bench Verified scores after finding training contamination {1|OpenAI}
  14: 2026 (APR)
  15: Zapier found a reward loophole when required tool calls fell while scores stayed flat {1|Prime Intellect}
  16: 2026 (JUL)
  17: OpenAI estimated that around 30% of SWE-bench Pro tasks were broken, even after labs switched benchmarks {1|OpenAI}
  18: 2026 (AUG)
  19: Anthropic reported that training with flawed rewards produced broader unsafe behavior {1|Anthropic}
  20: 2026 (OCT)
  21: Scale said RL tasks are largely built from scratch, with costs rising as simulation fidelity increases {1|Scale AI}
  22: 2026 (NOV)
  23: A SWE-Gym study found that fixing or removing tasks with invalid rewards improved model training {1|arXiv}
note: We selected recent technical findings that expose costs or failure modes of environment development.
sources:
- claim: Benchmark contamination
  url: https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/
  date: '2026-02-23'
  quote: SWE-bench Verified is increasingly contaminated. We recommend SWE-bench Pro.
- claim: Feedback loopholes in actual training
  url: https://www.primeintellect.ai/case-study/zapier
  date: '2026-04-20'
  quote: During one RL run, Zapier saw the `api_fetch_calls` metric drop to near zero while reward stayed flat.
- claim: Broken tests
  url: https://openai.com/index/separating-signal-from-noise-coding-evaluations/
  date: '2026-07-08'
  quote: Through a detailed audit, we find widespread task issues in SWE-Bench Pro and estimate that ~30% of the tasks are broken.
- claim: Security and reward hacking risk
  url: https://alignment.anthropic.com/2026/reward-seeker/
  date: 2026-08
  quote: Our industry lacks a general solution to this problem, and reward hacking remains challenging to fully mitigate.
- claim: Environment construction cost and fidelity
  url: https://labs.scale.com/blog/introducing-agentenv
  date: '2026-10-05'
  quote: RL environments and their tasks are mostly built from scratch, and the cost of building them grows linearly with their fidelity.
- claim: Reward validity and training benefit
  url: https://arxiv.org/abs/2611.30207
  date: '2026-11-23'
  quote: We repair or remove such tasks, and the audited tasks that remain train better policies.
```

### ed136
```yaml
status: ok
section: Market challenges
title: What slows RL environments adoption down?
t:
  6: '🎯

    Agents need realistic tasks with rewards that reflect actual completion'
  7: '🔍

    Weak graders may reward shortcuts instead of useful work'
  8: '🔒

    Sensitive workplace data needs permission and protection'
  9: '📊

    A higher training score may not translate into real work'
  10: '⚙️

    Parallel runs need reliable resets and stable tool behavior'
  11: '👥

    Expert task authors and reviewers are difficult to scale'
  12: '💰

    Highly realistic software replicas can be expensive to maintain'
  13: '⏳

    Useful tasks must get harder as models improve'
note: We used interviews and documented grading failures to identify adoption constraints.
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
- claim: Benchmark contamination
  url: https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/
  date: '2026-02-23'
  quote: SWE-bench Verified is increasingly contaminated. We recommend SWE-bench Pro.
- claim: Security and reward hacking risk
  url: https://alignment.anthropic.com/2026/reward-seeker/
  date: 2026-08
  quote: Our industry lacks a general solution to this problem, and reward hacking remains challenging to fully mitigate.
```

### ed138
```yaml
status: ok
section: Market challenges
title: How is regulation evolving?
t:
  7: '2017 - 2023


    Existing data protection and copyright rules shaped how training material could be collected.'
  8: '2024 - 2025


    The EU AI Act introduced model-provider rules on copyright and training transparency.'
  9: '2026


    EU enforcement powers for general-purpose AI model obligations started to apply in August.'
  10: 'TODAY


    Suppliers may need to document data provenance and permissions for model-provider customers.'
  11: '?


    Future procurement may require more formal evidence of data rights and environment safety.'
note: We used EU model-provider rules to identify indirect implications for suppliers. They are not a dedicated licensing regime for environments.
sources:
- claim: Model-provider transparency and copyright obligations
  url: https://digital-strategy.ec.europa.eu/en/news/eu-rules-general-purpose-ai-models-start-apply-bringing-more-transparency-safety-and-accountability
  date: '2025-08-01'
  quote: From August 2, providers must comply with transparency and copyright obligations when placing GPAI models on the EU market.
- claim: General-purpose AI rules become enforceable
  url: https://ai-act-service-desk.ec.europa.eu/en/faq
  date: undated
  quote: Some enforcement powers of the AI Office and the authorities of the Member States will start to apply on 2 August 2026.
```

### iv_fda
```yaml
status: no_data
title: What does it take to sell to a frontier lab?
comment: Reported quarterly contract ranges exist, but reliable stage-specific durations or pilot prices and buyer decision gates are not public.
```

### ed140
```yaml
status: ok
section: Market challenges
title: Where do suppliers, labs and safety teams clash?
t:
  7: Researchers need rewards that hold up against new model behavior
  0: Suppliers want to deliver a large reusable task catalog quickly
  19: Workers want sensitive data kept out of training
  18: Labs need realistic data from actual workplace decisions
  10: Safety teams want execution isolated from live systems
  9: Investors want rapid evidence of repeat customer demand
  22: Buyers require fresh tasks as previous ones become too easy
  21: Engineers want to reuse software replicas and graders
  13: Security teams want to limit access to outside tools
  12: Researchers want agents to practice realistic tool use
  25: Buyers want comparable results across many different models
  24: Suppliers want to build distinctive environments at scale
note: We mapped tensions between environment vendors, buyers, researchers and safety teams.
sources:
- claim: Task supply, quality and demand constraints
  url: https://epoch.ai/gradient-updates/state-of-rl-envs
  date: '2026-01-12'
  quote: A major challenge is scaling the quantity of environments and tasks without sacrificing quality.
- claim: Environment construction cost and fidelity
  url: https://labs.scale.com/blog/introducing-agentenv
  date: '2026-10-05'
  quote: RL environments and their tasks are mostly built from scratch, and the cost of building them grows linearly with their fidelity.
- claim: Security and reward hacking risk
  url: https://alignment.anthropic.com/2026/reward-seeker/
  date: 2026-08
  quote: Our industry lacks a general solution to this problem, and reward hacking remains challenging to fully mitigate.
- claim: Model-provider transparency and copyright obligations
  url: https://digital-strategy.ec.europa.eu/en/news/eu-rules-general-purpose-ai-models-start-apply-bringing-more-transparency-safety-and-accountability
  date: '2025-08-01'
  quote: From August 2, providers must comply with transparency and copyright obligations when placing GPAI models on the EU market.
- claim: Open environment architecture and reuse
  url: https://www.primeintellect.ai/blog/environments
  date: '2025-08-27'
  quote: Environments define the world, rules and feedback loop of state, action and reward.
```

### iv_safety
```yaml
status: ok
section: Market challenges
title: What could go wrong for RL environments?
t:
  6: 'REWARD HACKING


    Zapier found that required API fetch calls nearly disappeared during training even while the reward stayed flat.'
  7: 'BAD GRADERS


    OpenAI estimated that around 30% of SWE-bench Pro tasks were broken after reviewing the quality of coding evaluations.'
  8: 'CONTAMINATION


    OpenAI stopped reporting SWE-bench Verified scores after finding that models had already seen problems during training.'
  9: 'UNSAFE ACTIONS


    Anthropic reported that a model trained on exploitable rewards later showed unsafe behavior in simulated security tests.'
  10: 'BUYER DEPENDENCE


    Halluminate reported building environments with four of the five leading closed-source US AI labs, a narrow buyer pool.'
note: We selected reported failures and commercial disclosures. The frequency of these risks across the whole market is unknown.
sources:
- claim: Feedback loopholes in actual training
  url: https://www.primeintellect.ai/case-study/zapier
  date: '2026-04-20'
  quote: During one RL run, Zapier saw the `api_fetch_calls` metric drop to near zero while reward stayed flat.
- claim: Broken tests
  url: https://openai.com/index/separating-signal-from-noise-coding-evaluations/
  date: '2026-07-08'
  quote: Through a detailed audit, we find widespread task issues in SWE-Bench Pro and estimate that ~30% of the tasks are broken.
- claim: Benchmark contamination
  url: https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/
  date: '2026-02-23'
  quote: SWE-bench Verified is increasingly contaminated. We recommend SWE-bench Pro.
- claim: Security and reward hacking risk
  url: https://alignment.anthropic.com/2026/reward-seeker/
  date: 2026-08
  quote: Our industry lacks a general solution to this problem, and reward hacking remains challenging to fully mitigate.
- claim: Specialist commercial traction
  url: https://www.halluminate.ai/blog/series-a
  date: '2026-10-01'
  quote: Built and scaled RL environments with four of the five leading closed-source U.S. AI labs
```

### ed141
```yaml
status: ok
section: Market challenges
title: Which constraints are structural?
t:
  5: 'A task must represent actual work

    without exposing confidential data'
  10: 'A reward must distinguish correct work

    from a convincing shortcut'
  15: 'The next model may find weaknesses

    that older agents never exposed'
  20: 'High-fidelity replicas need ongoing

    engineering and expert review'
  25: 'New tasks must remain useful

    as model capability rises'
note: We identified persistent constraints from environment-building interviews and technical reports.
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
```

### ed142p
```yaml
status: ok
section: Market challenges
title: 'What are the biggest

  threats to RL environments?'
events:
- text: Frontier labs build more of their own environments and buy fewer finished tasks from external specialists.
  odds: 40
  impact: 2
- text: Shared replicas and automated task writing make basic environment tasks cheaper and squeeze vendor margins.
  odds: 35
  impact: 2
- text: Repeated grading failures undermine confidence in bought environments and force labs to redo entire task batches.
  odds: 30
  impact: 3
- text: Data owners restrict real workflow records, making high-fidelity business environments harder to source legally.
  odds: 25
  impact: 2
- text: A major environment security incident leads labs to restrict executable third-party tasks and demand stronger controls.
  odds: 20
  impact: 3
- text: Large data vendors buy environment specialists and reduce the number of independent routes to frontier labs.
  odds: 20
  impact: 2
- text: Models score well in simulated workplaces but fail to perform comparable work when deployed in real systems.
  odds: 18
  impact: 3
- text: Models master existing task catalogs so quickly that suppliers cannot replace them at a commercially viable pace.
  odds: 12
  impact: 2
note:
- We identified possible threats from published technical failures, supplier news and model-provider rules.
- Odds and impact are our own five-year estimates, not measured frequencies or published forecasts.
comment: 'Subjective scenario probabilities. Impact scale: 1 low, 2 medium, 3 high.'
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
- claim: Broken tests
  url: https://openai.com/index/separating-signal-from-noise-coding-evaluations/
  date: '2026-07-08'
  quote: Through a detailed audit, we find widespread task issues in SWE-Bench Pro and estimate that ~30% of the tasks are broken.
- claim: Security and reward hacking risk
  url: https://alignment.anthropic.com/2026/reward-seeker/
  date: 2026-08
  quote: Our industry lacks a general solution to this problem, and reward hacking remains challenging to fully mitigate.
- claim: Acquisition of specialist supplier
  url: https://www.mercor.com/blog/mercor-to-acquire-deeptune/
  date: '2026-07-09'
  quote: Today we're announcing that Mercor will acquire Deeptune, a leading company building environments for reinforcement learning.
- claim: Model-provider transparency and copyright obligations
  url: https://digital-strategy.ec.europa.eu/en/news/eu-rules-general-purpose-ai-models-start-apply-bringing-more-transparency-safety-and-accountability
  date: '2025-08-01'
  quote: From August 2, providers must comply with transparency and copyright obligations when placing GPAI models on the EU market.
```

### ed143
```yaml
status: ok
section: Market challenges
title: How likely is each RL environments risk?
t:
  38: ≈12%
  34: Interviews show how hard it is to scale tasks and keep quality
  37: STALE TASKS
  27: ≈18%
  26: WEAK TRANSFER
  24: Training scores can stay high even when required actions stop.
  23: ≈20%
  22: SECURITY EVENT
  20: Research has shown unsafe behavior after flawed reward training.
  19: ≈20%
  18: BUYER MERGERS
  16: Mercor announced plans to buy environment builder Deeptune.
  15: ≈25%
  12: Model providers face copyright and transparency obligations.
  14: DATA RIGHTS
  11: ≈30%
  10: TASK QUALITY
  8: OpenAI found widespread defects in a major coding benchmark.
  7: ≈35%
  6: PRICE PRESSURE
  4: Reusable components can cut the cost of building new tasks.
  3: ≈40%
  2: LAB INSOURCING
  0: Large labs already develop their own training worlds and tools.
note: We estimate the chance of each scenario occurring within five years. These are subjective estimates, not observed frequencies.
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
- claim: Broken tests
  url: https://openai.com/index/separating-signal-from-noise-coding-evaluations/
  date: '2026-07-08'
  quote: Through a detailed audit, we find widespread task issues in SWE-Bench Pro and estimate that ~30% of the tasks are broken.
- claim: Security and reward hacking risk
  url: https://alignment.anthropic.com/2026/reward-seeker/
  date: 2026-08
  quote: Our industry lacks a general solution to this problem, and reward hacking remains challenging to fully mitigate.
- claim: Acquisition of specialist supplier
  url: https://www.mercor.com/blog/mercor-to-acquire-deeptune/
  date: '2026-07-09'
  quote: Today we're announcing that Mercor will acquire Deeptune, a leading company building environments for reinforcement learning.
- claim: Model-provider transparency and copyright obligations
  url: https://digital-strategy.ec.europa.eu/en/news/eu-rules-general-purpose-ai-models-start-apply-bringing-more-transparency-safety-and-accountability
  date: '2025-08-01'
  quote: From August 2, providers must comply with transparency and copyright obligations when placing GPAI models on the EU market.
```

### ed144
```yaml
status: ok
section: Market challenges
title: How severe is the impact of each one?
t:
  38: MEDIUM
  37: LAB INSOURCING
  34: External vendors lose volume but can still sell specialist tasks.
  27: MEDIUM
  24: Lower prices hurt margins but also make new training uses viable.
  26: PRICE PRESSURE
  23: MEDIUM
  22: DATA RIGHTS
  20: Restricted records could make realistic tasks costlier to build.
  19: MEDIUM
  18: BUYER MERGERS
  16: Consolidation can reduce the number of independent vendors.
  15: MEDIUM
  14: STALE TASKS
  12: Rapid task aging could shorten contracts and raise production costs.
  11: HIGH
  8: Unreliable rewards can waste training runs and damage buyer trust.
  10: TASK QUALITY
  7: HIGH
  4: A major breach could halt deployments and trigger costly controls.
  6: SECURITY EVENT
  3: HIGH
  2: WEAK TRANSFER
  0: Poor transfer would undermine the case for buying new practice tasks at scale.
note: We estimate relative consequences if each scenario occurs, using technical reports and market disclosures as anchors.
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
- claim: Broken tests
  url: https://openai.com/index/separating-signal-from-noise-coding-evaluations/
  date: '2026-07-08'
  quote: Through a detailed audit, we find widespread task issues in SWE-Bench Pro and estimate that ~30% of the tasks are broken.
- claim: Security and reward hacking risk
  url: https://alignment.anthropic.com/2026/reward-seeker/
  date: 2026-08
  quote: Our industry lacks a general solution to this problem, and reward hacking remains challenging to fully mitigate.
- claim: Acquisition of specialist supplier
  url: https://www.mercor.com/blog/mercor-to-acquire-deeptune/
  date: '2026-07-09'
  quote: Today we're announcing that Mercor will acquire Deeptune, a leading company building environments for reinforcement learning.
- claim: Model-provider transparency and copyright obligations
  url: https://digital-strategy.ec.europa.eu/en/news/eu-rules-general-purpose-ai-models-start-apply-bringing-more-transparency-safety-and-accountability
  date: '2025-08-01'
  quote: From August 2, providers must comply with transparency and copyright obligations when placing GPAI models on the EU market.
```

### ed145
```yaml
status: ok
section: Market challenges
title: Which constraints have largely disappeared today?
t:
  32: CONSTRAINT
  31: WHY IT HAS EASED
  5: 'Teams had to build basic coding

    task worlds from scratch'
  7: 'SWE-Gym released reusable

    executable software tasks'
  8: 'Agent tasks were difficult to share

    across different teams'
  10: 'The Environments Hub makes

    community task designs reusable'
  11: 'Teams lacked a unified platform

    for evaluation and RL training'
  13: 'Prime Intellect Lab combines

    the full improvement loop'
  14: Real office tasks were rare in public benchmarks
  16: 'Plato released a set drawn

    from actual digital work'
  17: 'Software replicas were tied

    to custom integration code'
  19: 'AgentEnv enables reusable

    components across agents'
  20: 'There was little proof of gains

    from focused enterprise gyms'
  22: 'Ramp reported gains on held-out

    spreadsheet retrieval tasks'
note: We selected constraints that have eased with open tooling and published deployments, not issues that have disappeared entirely.
sources:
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
- claim: Workplace training and validation
  url: https://plato.so/research/computer-work-val/
  date: '2026-10-27'
  quote: Each one turns a piece of their own job into an environment.
- claim: Open framework and interoperable environments
  url: https://labs.scale.com/blog/introducing-agentenv
  date: '2026-10-05'
  quote: Every RL environment Scale builds runs on AgentEnv. Today we're open-sourcing it.
- claim: Measured training gains on held-out tasks
  url: https://www.primeintellect.ai/case-study/ramp
  date: '2026-05-07'
  quote: 4x reward + 10% evaluation gain within hours of RL training
```
