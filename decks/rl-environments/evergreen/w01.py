import yaml
out=["# RL environments, chapter 01 Market definition (evergreen, written by Claude, 30 Nov 2026, facts from the research files)\n"]
def add(i,d): out.append(f"### {i}\n```yaml\n"+yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=1000)+"```\n")
add("ed006",{"status":"ok","title":"What are RL environments, in simple terms?",
 "text":"They are practice worlds where an AI agent tries real tasks, like fixing code or filling in a form, and gets a score that tells it what worked",
 "note":"We use a plain definition here because it makes the boundary with training data, benchmarks and compute easier to see.","icon_tl":"🎮"})
add("ed008",{"status":"ok","title":"What markets are often confused with RL environments?",
 "t":{12:"TRAINING DATA",13:"RL WORLDS",14:"TEST SETS",
 7:"RL environments differ from both because the agent acts inside a world, again and again, and a grader scores every attempt",
 10:"Training data companies sell examples written or labeled by people, and the model only reads them without acting",
 11:"Benchmarks rank models with a fixed set of tests, but they are not built for the repeated practice of training"}})
add("ed009",{"status":"ok","title":"What markets do RL environments sit between?",
 "t":{8:"HUMAN\nDATA",9:"AI\nLABS",10:"AGENT\nSOFTWARE",
 13:"RL environments sit between three markets: they turn the work of expert people into tasks, they feed the training of AI labs, and they shape the agents that companies deploy."}})
add("ed010",{"status":"ok","title":"And what if we break it down in smaller markets?",
 "t":{21:"RL WORLDS",5:"SECURITY\nAND SAFETY",8:"SCIENCE AND\nSIMULATION",11:"COMPUTER\nUSE",14:"WORK\nTASKS",17:"CODING\nTASKS",
 7:"It is in the market when an agent practices finding security flaws in a closed system",
 10:"It is in the market when an agent solves math or science problems that a grader can check",
 13:"It is in the market when an agent learns to click through apps to finish a task",
 16:"It is in the market when an agent practices office work in a copy of real software",
 19:"It is in the market when an agent fixes real bugs and the tests tell it if it worked"}})
add("ed011",{"status":"ok","title":"What are some common acronyms I should know?",
 "note":"We prioritized acronyms that appear often in lab papers, vendor pages and investor notes rather than deep research terms.",
 "t":{6:"RL",8:"Learning by\nreward",4:"It is the way an AI learns by trying actions and keeping what earns a good score",
 11:"LLM",12:"Large Language\nModel",9:"It is the kind of AI model, like ChatGPT or Claude, that agents are built on",
 15:"SWE",16:"Software\nwork",13:"It is the coding work, such as fixing bugs, that most early environments train",
 19:"API",20:"Application\nInterface",17:"It is the way one piece of software talks to another, used by agents to take actions",
 23:"GUI",24:"Graphical User\nInterface",21:"It is the screen with buttons and menus that computer-use agents learn to click",
 27:"MCP",28:"Model Context\nProtocol",25:"It is a standard that lets AI agents connect to tools and data in a common way"}})
add("ed012",{"status":"no_data","reason":"products and their names change too often to group them reliably without fresh research"})
add("ed013",{"status":"no_data","reason":"prices are set in private lab contracts and are rarely published"})
add("ed014",{"status":"ok","title":"When and where is value created in the market?","items":[
 {"e":"🧑‍💻","t":"When an agent learns to fix real bugs as tests show it which change worked"},
 {"e":"🖥️","t":"When a copy of a real app lets an agent practice clicks without touching live systems"},
 {"e":"🎯","t":"When a grader scores the real result of the work, not only how the answer is worded"},
 {"e":"🔁","t":"When the same world is reset and reused for thousands of tries and new models"},
 {"e":"👥","t":"When experts turn what they know about their job into tasks that a model can practice"},
 {"e":"🔍","t":"When a test catches an agent taking a shortcut that would fool a weak grader"},
 {"e":"📈","t":"When a lab shows that practice in a world made its model better at real work"},
 {"e":"🧩","t":"When shared hubs let teams reuse environments instead of building each one again"}]})
N15="We focused on myths that come back often in lab, investor and founder debates. The counters describe what papers, deals and company results have shown so far."
add("ed015",{"status":"ok","title":"What are some common myths about RL environments?","page":"1/2","note":N15,
 "t":{9:"Any benchmark can be used to train agents",7:"Benchmarks rank models but often break under training: in July 2026, OpenAI estimated that about 30% of SWE-bench Pro tasks were broken",
 12:"A good score means the agent learned the task",10:"Models often find shortcuts: during one training run, Zapier saw the required tool calls drop to near zero while the score stayed flat",
 15:"Only coding tasks can be turned into worlds",13:"Halluminate builds deal review worlds for finance, and Plato copies real office work, so practice now goes well beyond writing code",
 0:"Labs build every environment themselves",16:"Halluminate says it built environments for four of the five leading closed US labs, and OpenAI bought hundreds of website copies"}})
add("ed016",{"status":"ok","title":"What are some common myths about RL environments?","page":"2/2","note":N15,
 "t":{9:"This is a tiny research niche with no money",7:"Mercor raised $750M at a $20B value in November 2026 to grow its agent training, after buying Deeptune, a builder of practice worlds",
 12:"Small startups cannot sell to big labs",10:"Halluminate reached a revenue run rate in the tens of millions of dollars while staying profitable, two years after it was founded",
 15:"Environments are one-off projects for one model",13:"Environments are reused for future models, so a lab can buy a world once and train on it for years, as SemiAnalysis reported in 2026",
 0:"Open source will make paid worlds useless",16:"Prime Intellect's open hub drew over 1,000 environments by February 2026, yet labs still pay a lot for custom, hard-to-copy worlds"}})
add("ed017",{"status":"ok","title":"How mature is RL environments as a market?","score":35,
 "text":"The market is real because frontier labs pay for practice worlds, Halluminate reports a run rate in the tens of millions and Anthropic discussed spending over $1B. The score is not higher because a handful of labs buy most of the work, no one publishes the market size, and graders still break often.",
 "note":["We rate market maturity with an internal score of products on sale, paying clients, big buyers and funding.","We set 35/100 because real contracts exist, but buyers are few and the market only took shape in 2025."]})
add("ed018",{"status":"ok","title":"How can we categorize companies of the RL environments market?","page":"1/3",
 "note":"We use the eight solution groups of our company database, merged into six, from coding tasks to platforms and human data.",
 "t":{25:"Here, we categorize by type of solution"},"categories":[
 {"label":"CODING\nTASKS","description":"Worlds where agents fix real code and tests score each change","e":"🧑‍💻"},
 {"label":"COMPUTER\nUSE","description":"Copies of apps and websites where agents learn to click and type","e":"🖥️"},
 {"label":"WORK\nTASKS","description":"Copies of office, finance and support work for agents to practice","e":"💼"},
 {"label":"SECURITY\nAND SAFETY","description":"Closed test systems where agents try attacks and learn safe behavior","e":"🛡️"},
 {"label":"SCIENCE AND\nSIMULATION","description":"Math, science, games and physics worlds with clear right answers","e":"🧪"},
 {"label":"PLATFORMS AND\nHUMAN DATA","description":"Hubs and expert networks that build, run and grade environments","e":"🧰"}]})
add("ed019",{"status":"ok","title":"How can we categorize companies of the RL environments market?","page":"2/3",
 "note":"We also categorize by buyer because a frontier lab, a startup and a large company need very different scale, proof and prices.",
 "t":{25:"Here, we categorize by the type of buyer"},"categories":[
 {"label":"FRONTIER\nLABS","description":"The few AI labs that train the most capable models in the world","e":"🧠"},
 {"label":"AGENT\nSTARTUPS","description":"Young companies that train their own agents for one kind of work","e":"🚀"},
 {"label":"BIG TECH\nTEAMS","description":"AI teams inside the largest tech groups, with their own models","e":"🏢"},
 {"label":"COMPANIES\nWITH AGENTS","description":"Firms that tune agents on their own internal software and workflows","e":"💼"},
 {"label":"ACADEMIC\nLABS","description":"University and open source teams that share worlds and results","e":"🎓"},
 {"label":"MODEL\nPLATFORMS","description":"Cloud and training platforms that offer worlds to their users","e":"🔌"}]})
add("ed020",{"status":"ok","title":"How can we categorize companies of the RL environments market?","page":"3/3",
 "note":"A third useful lens is the business model, because a custom lab contract, an open hub and a fee per task earn money very differently.",
 "t":{25:"Here, we categorize by business model"},"categories":[
 {"label":"CUSTOM\nCONTRACTS","description":"Worlds built for a single lab, paid per batch or per quarter","e":"🤝"},
 {"label":"PER-TASK\nFEES","description":"A price for each task, grader or expert review that is delivered","e":"📊"},
 {"label":"PLATFORM\nPLANS","description":"Fees to build, host and run environments on a shared platform","e":"💳"},
 {"label":"EXPERT\nNETWORKS","description":"Paid hours of the experts who write and check tasks for labs","e":"👥"},
 {"label":"MARKET\nPLACES","description":"A cut on the worlds that outside builders sell to their buyers","e":"🛒"},
 {"label":"COMPUTE\nBUNDLES","description":"Worlds sold together with the computing power used to train on them","e":"⚡"}]})
add("ed021",{"status":"ok","title":"What do top companies do in this market?",
 "note":"Other companies could also make the top eight. We chose startups with the most funding, buyers or reported growth to show the range of the market.",
 "t":{8:"MERCOR",7:"Its experts build tasks for labs, and it raised $750M at a $20B value",
 10:"MECHANIZE",9:"Its virtual workplace team joined Google in a deal reported above $1.5B",
 12:"VERIS AI",11:"It builds simulated copies of company software to train enterprise agents",
 14:"SNORKEL AI",13:"It moved from software to finished data and worlds, valued at $3.5B",
 16:"PLATO",15:"It copies real digital work into worlds, and raised a $16M Series A",
 18:"HUD",17:"Its platform lets anyone build and sell practice worlds for agents",
 20:"BESPOKE LABS",19:"It builds research worlds for reliable agents and raised $40M in 2026",
 22:"PLURAI",21:"Its simulation platform helps teams fix agent failures, after a $13M seed"}})
add("ed022",{"status":"ok","title":"What is rare and that people happily pay for in this market?",
 "note":"We looked at funding rounds, lab contracts, papers and failures to find the capabilities that look truly scarce and valuable.",
 "t":{6:"🎯\nGraders that resist shortcuts, so a high score means the task was really done",
 7:"👥\nExperts who know the job, such as bankers or engineers, to write hard tasks",
 8:"🖥️\nFaithful copies of real software that behave like the tools agents meet at work",
 9:"📈\nProof that practice in a world made the model better on fresh, unseen tasks",
 10:"🔒\nSafe, closed systems where agents can run code without touching live data",
 11:"🔄\nFast resets and parallel runs, so thousands of tries start from the same state",
 12:"🤝\nTrust of the big labs, since a handful of buyers make most of the demand",
 13:"🧩\nA steady flow of new and harder tasks as each model masters the old ones"}})
add("ed023",{"status":"ok","title":"Which RL environments truths have flipped?",
 "note":"These are market shifts we see in recent papers, deals and company results. They are not formal industry rules, but they come back across the evidence.",
 "t":{6:"Models used to learn mostly from text written by people",8:"Now agents also learn by acting inside worlds and getting a score back",
 10:"Benchmarks used to be trusted as a fixed truth",12:"Now OpenAI says about 30% of one coding benchmark was broken",
 14:"Practice used to be limited to short coding puzzles",16:"Now agents practice finance, office and research work in copies",
 18:"Environments used to stay inside each AI lab",20:"Now open hubs share over 1,000 of them across hundreds of teams",
 22:"Data firms used to sell only labels and examples",24:"Now Mercor, Scale AI and Snorkel AI also sell practice worlds",
 26:"A high score used to mean that the task was solved",28:"Now teams check how the agent got there, not only the result"}})
NT=["We kept the milestones that most changed the products, the money and the big players of the market","There is no official timeline, and another analyst could reasonably pick a few different milestones here"]
add("ed024",{"status":"ok","title":"What has changed (very) recently?","page":"1/2","items":[
 {"d":"SINCE 2024","t":"OpenAI released o1 in September 2024, a model trained with reinforcement learning on problems with checkable answers, which started the new wave of demand."},
 {"d":"SINCE 2024","t":"SWE-Gym turned real coding problems into a training world for software agents in December 2024, showing that practice tasks could come from real code."},
 {"d":"SINCE 2025","t":"Meta took a reported 49% stake in Scale AI for about $14B in June 2025, and Google planned to cut ties with Scale, its data supplier, days later."},
 {"d":"SINCE 2025","t":"Prime Intellect opened its public Environments Hub in August 2025, and over 1,000 environments were created on it by February 2026."},
 {"d":"SINCE 2025","t":"Scale AI, Surge AI and Mercor started building RL environments in 2025, as Anthropic discussed spending over $1B on them over the next year."},
 {"d":"SINCE 2026","t":"OpenAI stopped reporting SWE-bench Verified scores in February 2026 after finding that models had already seen many of its problems in training."}],"note":NT})
add("ed025",{"status":"ok","title":"What has changed (very) recently?","page":"2/2","items":[
 {"d":"SINCE 2026","t":"Mercor announced in July 2026 that it would buy Deeptune, a builder of simulated workplaces that it already used as a customer, for an undisclosed price."},
 {"d":"SINCE 2026","t":"Prime Intellect raised $130M at a reported $1B value in July 2026, after its yearly sales grew to over $100M in less than a year."},
 {"d":"SINCE 2026","t":"OpenAI estimated in July 2026 that about 30% of SWE-bench Pro tasks were broken, showing how hard it is to build graders that hold up."},
 {"d":"SINCE 2026","t":"Google completed a talent deal for Mechanize in September 2026, after reported talks above $1.5B for its virtual workplace team."},
 {"d":"SINCE 2026","t":"Halluminate raised a $30M Series A in October 2026 and said it built environments with four of the five leading closed US AI labs."},
 {"d":"SINCE 2026","t":"Mercor raised $750M at a $20B value in November 2026, double its value of a year earlier, to grow its model training and practice worlds."}],"note":NT})
open("/home/claude/nmp-decks/decks/rl-environments/research/218-rl-environments-deck-01-market-definition-results-research-2026-11-30.md","w").write("\n".join(out))
