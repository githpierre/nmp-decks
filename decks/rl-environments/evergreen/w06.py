import yaml
out=["# RL environments, chapter 06 Value creation (evergreen, written by Claude, 30 Nov 2026)\n"]
def add(i,d): out.append(f"### {i}\n```yaml\n"+yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=1000)+"```\n")
L={7:"GAME WORLDS",9:"CODE PUZZLES",11:"STATIC TESTS",13:"GYM TOOLKITS",15:"LABELED DATA",17:"MATH ANSWERS",19:"SANDBOXES",21:"BASIC GRADERS"}
add("ed101",{"status":"ok","title":"What's commoditized today in the market?",
 "note":"We identified tools that are now broadly available and offered by many teams. They remain necessary, but value is shifting to worlds of real work, graders that resist shortcuts and proof that practice pays off.",
 "t":{**L,6:"Atari, chess and other game worlds that any team can download for free",8:"Short coding problems with tests, now published by the thousand in open sets",
 10:"Fixed public tests that rank models, often already seen in training",12:"Open libraries like Gymnasium that give every world the same simple interface",
 14:"Examples written and labeled by people, sold by many data firms at falling prices",16:"Math problems with one right answer, now easy to generate and check at scale",
 18:"Closed boxes that run agent code safely, offered by most cloud and AI platforms",20:"Simple checks that compare an answer to the right one, in most tools"}})
add("ed102",{"status":"ok","title":"Why has it become commoditized?",
 "note":"We see commoditization where worlds are easy to copy, shared in open hubs or already used for years. New value therefore comes from realistic work, expert tasks and graders that hold up.",
 "t":{**L,6:"Because researchers have shared game worlds for free since 2016",8:"Because papers like SWE-Gym turned real code fixes into open sets",
 10:"Because public tests leak into the data that new models train on",12:"Because OpenAI made Gym open source and Gymnasium took it over",
 14:"Because Scale AI, Surge AI and dozens of rivals all sell it now",16:"Because models can now write and check new math tasks on their own",
 18:"Because every cloud now offers a safe place to run agent code",20:"Because the logic is simple and every open toolkit includes it"}})
add("ed103",{"status":"ok","title":"Where is value created today?","page":"1/2",
 "note":"We derived these elements from the companies that won lab contracts, funding and deals, and from recent papers. The strongest value today sits in worlds that copy real work and score it honestly.",
 "t":{9:"WORLDS OF\nREAL WORK",7:"Faithful copies of the software that people use at work, where agents practice real tasks",
 12:"GRADERS\nTHAT HOLD",10:"Scoring that checks how the work was done, so agents cannot win by taking a shortcut",
 17:"EXPERT\nTASKS",15:"Hard tasks written by bankers, lawyers or engineers who know what good work looks like"}})
add("ed104",{"status":"ok","title":"Where is value created today?","page":"2/2",
 "note":"We derived these elements from recent funding rounds, deals and papers. Value is increasingly created by proof of results, trust of the big labs and tasks that keep getting harder.",
 "t":{9:"PROOF OF\nGAINS",7:"Evidence that practice in a world made a model better on fresh, unseen tasks",
 12:"TRUST OF\nBIG LABS",10:"Repeat contracts with the few frontier labs that buy most of the worlds today",
 17:"TASKS THAT\nGROW HARDER",15:"A steady flow of new and harder tasks as each model masters the old ones"}})
S=[("CODING TASKS","Coding tasks","Worlds where agents fix real code and tests score each change",
 [("FRONTIER\nLABS","They are the labs that train coding models and need thousands of real bugs with tests that can score each fix"),
  ("CODING\nSTARTUPS","They are startups that sell coding agents and need their agent to beat general models on real projects"),
  ("DEV TOOL\nMAKERS","They are companies behind code editors and review tools that add agents to the products developers use"),
  ("SOFTWARE\nTEAMS","They are large engineering teams that want agents to fix bugs and update old code inside their own systems"),
  ("OPEN SOURCE\nPROJECTS","They are projects whose public code and issues are turned into tasks, and who want fair credit for it")],
 "A lab orders a batch of coding worlds built from real projects. Each task comes with tests that fail before the fix and pass after it, the grader rejects shortcuts, and the next model fixes far more real bugs on code it has never seen.",
 "The lab trains on public coding tests that leaked into its data. The model learns to pass the tests without fixing the bugs, scores rise on paper, and engineers find that the agent still breaks real projects.",
 {9:"🔍\nA lab tests a sample batch of tasks",7:"🧑‍💻\nThe agent practices on real code",6:"📊\nTests score every fix it makes",8:"💳\nThe lab pays per task or per batch",13:"🔁\nNew batches follow each model",11:"🤝\nThe supplier earns a repeat deal",10:"📈\nHarder tasks keep the edge",12:"✅\nThe model fixes more real bugs"}),
("COMPUTER USE","Computer use","Copies of apps and websites where agents learn to click and type",
 [("FRONTIER\nLABS","They are the labs that build agents able to use any website or app, and need many safe copies to practice on"),
  ("BROWSER\nAGENT MAKERS","They are startups whose agents book, buy or fill in forms online and must not fail on a real website"),
  ("SOFTWARE\nVENDORS","They are makers of business apps that want agents to use their product well before clients try them"),
  ("TESTING\nTEAMS","They are teams that check apps before release and want agents that click through screens like a person"),
  ("ACCESS\nGROUPS","They are groups helping people with disabilities who could use agents to work any app on their behalf")],
 "A lab buys copies of hundreds of real websites. Its agent practices booking, buying and filling in forms thousands of times, each world resets in seconds, and the agent learns to finish tasks that it used to abandon halfway.",
 "The agent trains on live websites that change every week. Pages break, runs cannot be repeated, a test purchase goes through for real, and the team cannot tell if the agent got better or the site got easier.",
 {9:"🔍\nA lab asks for copies of key sites",7:"🖥️\nThe supplier builds the copies",6:"📊\nThe agent practices and is scored",8:"💳\nThe lab pays per site or per task",13:"🔁\nSites are updated as they change",11:"🤝\nMore sites join each contract",10:"📈\nResets make runs repeatable",12:"✅\nThe agent finishes more tasks"}),
("WORK TASKS","Work tasks","Copies of office, finance and support work for agents to practice",
 [("FRONTIER\nLABS","They are labs that want their models to do the paid work of bankers, lawyers and analysts, not just chat"),
  ("FINANCE\nFIRMS","They are banks and funds that want agents to read deal files and build models the way their analysts do"),
  ("SUPPORT\nTEAMS","They are large support centers that want agents to solve client problems inside their own ticket tools"),
  ("SOFTWARE\nVENDORS","They are makers of CRM and finance software that want agents trained on copies of their own product"),
  ("DOMAIN\nEXPERTS","They are bankers, lawyers and doctors paid to turn their daily work into tasks and to judge the results")],
 "A lab orders a world that copies a full company deal review. Finance experts write the tasks from real anonymized files, the agent works through hundreds of steps, and a grader checks every number the way a senior banker would.",
 "The agent practices on made-up office tasks with no real context. It writes tidy answers that a grader scores well, then fails at the first real deal file because it never saw the mess of real company documents.",
 {9:"🔍\nA lab picks one kind of expert work",7:"👥\nExperts turn their job into tasks",6:"📊\nGraders score each step of the work",8:"💳\nThe lab pays per task and per review",13:"🔁\nMore jobs and fields are added",11:"🤝\nExperts get paid for what they know",10:"📈\nThe agent learns real expert work",12:"✅\nModels handle paid office work"}),
("SECURITY AND SAFETY","Security and safety","Closed test systems where agents try attacks and learn safe behavior",
 [("FRONTIER\nLABS","They are labs that must show their models do not take harmful actions before releasing them to the public"),
  ("SECURITY\nFIRMS","They are companies that want agents able to find and fix flaws in systems before attackers find them"),
  ("SAFETY\nTEAMS","They are teams inside labs that test how agents behave when a task hides a risk or a temptation to cheat"),
  ("LARGE\nCOMPANIES","They are firms that want proof that an agent will not leak data or break rules before they deploy it"),
  ("STATE\nAGENCIES","They are public agencies that test advanced models for risks to critical systems and national security")],
 "A safety team runs a new agent through closed copies of real company systems. Hidden risks are placed in routine tasks, every unsafe action is logged, and the lab fixes the behavior before the model reaches any client.",
 "The lab tests safety with simple questions and answers. The agent passes, then in a real deployment it deletes files or shares private data on a routine task, because no test ever placed it in that situation.",
 {9:"🔍\nA lab sets the risks it must check",7:"🛡️\nClosed copies of systems are built",6:"📊\nUnsafe actions are logged and scored",8:"💳\nThe lab pays per test suite or run",13:"🔁\nTests repeat for each new model",11:"🏛️\nRegulators accept the evidence",10:"📈\nNew risks become new tests",12:"✅\nSafer models reach clients"}),
("SCIENCE AND SIMULATION","Science and simulation","Math, science, games and physics worlds with clear right answers",
 [("FRONTIER\nLABS","They are labs that train reasoning models on math and science problems whose answers can be checked exactly"),
  ("ROBOTICS\nTEAMS","They are teams that train robots in physics simulators before letting them move in the real world"),
  ("RESEARCH\nLABS","They are university and company labs that want agents able to run experiments and test their own ideas"),
  ("GAME\nSTUDIOS","They are studios whose game worlds give agents rich places to practice planning and teamwork"),
  ("DRUG AND\nMATERIALS","They are pharma and materials groups that want agents to search for molecules inside simulated labs")],
 "A lab trains its model on hard research tasks scored on real progress. The agent runs experiments in a simulated lab, the grader rewards results that hold on new problems, and the model gets better at real research.",
 "The model trains on math problems with answers already online. It learns to recall them instead of reasoning, scores look great, and it fails as soon as it meets a problem that is truly new.",
 {9:"🔍\nA lab picks a field with clear answers",7:"🧪\nThe world checks every result",6:"📊\nScores reward real progress",8:"💳\nThe lab pays per task or license",13:"🔁\nHarder problems are added",11:"🎓\nResearchers reuse the worlds",10:"📈\nThe model learns to reason",12:"✅\nAgents help real research"}),
("PLATFORMS AND HUMAN DATA","Platforms and human data","Hubs and expert networks that build, run and grade environments",
 [("AGENT\nSTARTUPS","They are young companies that cannot build worlds alone and need a platform to make and run them"),
  ("FRONTIER\nLABS","They are labs that buy expert hours and ready-made worlds from networks of thousands of specialists"),
  ("LARGE\nCOMPANIES","They are firms that want to train agents on their own work without hiring a reinforcement learning team"),
  ("WORLD\nBUILDERS","They are independent teams that build worlds and want a place to sell them to many buyers at once"),
  ("DOMAIN\nEXPERTS","They are doctors, lawyers and engineers who earn money by writing tasks and grading agent work online")],
 "A startup picks ready-made worlds on a shared hub, adds its own tasks with help from hired experts, and trains its agent on the platform in hours. It pays only for what it runs and sees the gain on its own test set.",
 "The startup tries to build every world in house. Engineers spend months on resets, servers and graders instead of the product, experts are hard to find, and the first training run starts long after rivals have shipped.",
 {9:"🔍\nA team picks worlds on a shared hub",7:"🧰\nThe platform runs and scores them",6:"👥\nExperts add tasks and reviews",8:"💳\nThe team pays for what it runs",13:"🔁\nBuilders sell more worlds",11:"🤝\nExperts earn from their skills",10:"📈\nMore worlds draw more buyers",12:"✅\nAgents improve in hours"})]
for k,(cap,name,desc,users,good,bad,flow) in enumerate(S,1):
    add(f"ed106-s{k}",{"status":"ok","t":{6:"VALUE CREATION",3:cap,5:desc}})
    t={21:cap}
    for (lab,txt),kl,kt in zip(users,[5,8,11,14,17],[7,10,13,16,19]): t[kl]=lab; t[kt]=txt
    nm=name[0].lower()+name[1:]
    add(f"ed107-s{k}",{"status":"ok","title":"Who needs it the most?","note":f"We focus on five groups where {nm} create the clearest value today. These are priority use cases, not a full list of clients.","t":t})
    add(f"ed108-s{k}",{"status":"ok","title":"What does \"maximum customer value\" look like in practice?","t":{5:cap,10:"EXCEPTIONAL CUSTOMER EXPERIENCE",7:good,12:"VS",9:"BAD CUSTOMER EXPERIENCE",6:bad}})
    add(f"ed109-s{k}",{"status":"ok","title":"How does the money flow in this case?","t":{14:cap,**flow}})
open("/home/claude/nmp-decks/decks/rl-environments/research/218-rl-environments-deck-06-value-creation-results-research-2026-11-30.md","w").write("\n".join(out))
