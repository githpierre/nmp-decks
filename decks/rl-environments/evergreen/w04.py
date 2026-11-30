import yaml
out=["# RL environments, chapter 04 Pain points (evergreen, written by Claude, 30 Nov 2026)\n"]
def add(i,d):
    out.append(f"### {i}\n```yaml\n"+yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=1000)+"```\n")

add("ed054",{"status":"ok","title":"What are the pain points of yesterday vs. today?",
 "note":"We grouped the market into phases: game worlds, the first agent benchmarks, the coding wave and today's work worlds. We used papers, lab statements and company news.",
 "t":{6:"2016 - 2022\nRL worked in games and robot simulators, but language models learned only from text and had no world to practice in",
 7:"2023 - 2024\nSWE-bench and OSWorld showed that agents failed most real tasks, and there were almost no worlds built for training them",
 8:"2025\nLabs rushed to buy coding and computer-use worlds, but graders broke often and good tasks took experts weeks to write",
 9:"TODAY\nLabs want worlds for real office and expert work, but copies of software are costly and models keep finding shortcuts",
 10:"?\nLabs will need worlds that write new tasks, check their own graders and prove that practice carries over to real work"}})
add("ed055",{"status":"ok","title":"Which old problems are now behind us?",
 "note":"We treat these as problems that new products have removed for many teams. They do not mean that every lab or company now uses these tools.",
 "t":{5:"Every coding world had to be built from scratch by hand by engineers",7:"SWE-Gym and SWE-rebench now turn thousands of real code fixes into training tasks",
 8:"Environments could not be shared between different teams",10:"Prime Intellect's open hub now holds over 1,000 environments made by 250 creators",
 11:"Teams had no single place to build, test and train their agents",13:"Prime Intellect Lab now combines worlds, evaluation and training in one product",
 14:"Copies of software were tied to custom code for each agent",16:"Scale AI open-sourced AgentEnv, the shared code base under every world that it builds",
 17:"Public benchmarks had almost no real office work tasks",19:"Plato released a large set of tasks drawn from the real daily office work of its own team members",
 20:"There was no proof that training on work worlds paid off",22:"Ramp reported a 10% gain on new, unseen spreadsheet tasks after hours of training"}})
add("ed056",{"status":"ok","title":"What problems do all players face?","page":"1/2",
 "note":"We kept the problems that come back in papers, lab statements and vendor reports. We skipped generic startup issues and focused on building RL environments.",
 "t":{25:"Models find\nshortcuts",23:"You need hard\ngraders",8:"Tasks must feel\nlike real work",6:"You need expert\nauthors",
 29:"Copies of apps\ncost a lot",27:"You need shared\nparts",12:"Old tasks get\ntoo easy",10:"You need fresh\ntasks",
 33:"Agents run\nreal code",31:"You need closed\nsystems",16:"Work data is\nprivate",14:"You need clear\ndata rights",
 37:"Gains may not\ntransfer",35:"You need proof\nof results",20:"Answers leak\ninto training",18:"You need hidden\ntest sets"}})
add("ed057",{"status":"ok","title":"What problems do all players face?","page":"2/2",
 "note":"We separated the problems of building worlds from those of selling them. The second set matters once a world works, because buyers, prices, rivals and investors still decide who wins.",
 "t":{25:"Few labs buy\nmost worlds",23:"You need many\nbuyers",8:"Labs build their\nown worlds",6:"You need a clear\nedge",
 29:"Prices per task\nfall",27:"You need high\nvalue tasks",12:"Big data firms\nenter",10:"You need a\nniche",
 33:"Experts are\nhard to hire",31:"You need a\ntalent pool",16:"Deals are kept\nsecret",14:"You need public\nproof",
 37:"Buyers merge\nor exit",35:"You need steady\ncontracts",20:"Investors want\nrevenue",18:"You need paid\npilots"}})
add("ed059",{"status":"ok","title":"Which problems are startups going after?",
 "t":{16:"Reward\nhacks",11:"Task\nrealism",14:"Expert\nsupply",
 21:"Pain points change sharply by buyer.\n\nBroad statements quickly mislead.\nSo we split frontier labs, startups, big tech teams, companies with agents and academic labs into five groups first.",
 13:"Data\nrights",12:"Stale\ntasks",15:"Safe\nruns",18:"Build\ncost",19:"Proof\nof gains"}})
add("ed060",{"status":"ok","title":"How will we proceed?",
 "note":"We break the market down before scoring because the same world creates very different value and risk for a frontier lab, a startup or a company training one agent.",
 "t":{9:"😣\nPAIN POINTS\n\nWe list each group's main pains and score them to rank them.",
 6:"🎯\nGOAL\n\nFind the pains that matter most in RL environments, and who feels them most.",
 7:"🏷️\nCATEGORIES\n\nWe split the market by buyer, because who pays and what they need differ.",
 8:"👥\nSEGMENTS\n\nFor each buyer, we list the people who decide, pay, use and check the worlds."}})
SEG=[("FRONTIER AI LABS","Frontier AI labs","FRONTIER\nAI LABS","The few labs that train the most capable models and spend the most on practice worlds","The few labs that train the most capable models\nand spend the most on practice worlds"),
("AI STARTUPS","AI startups training agents","AI\nSTARTUPS","Young companies that train their own agents for one kind of work, such as code or finance","Young companies that train their own agents for\none kind of work, such as code or finance"),
("BIG TECH AI TEAMS","Big tech AI teams","BIG TECH\nAI TEAMS","AI teams inside the largest tech groups that train models for their own products and clouds","AI teams inside the largest tech groups that train\nmodels for their own products and clouds"),
("COMPANIES BUILDING AGENTS","Companies building agents","COMPANIES\nWITH AGENTS","Firms that tune AI agents on copies of their own software and workflows before going live","Firms that tune AI agents on copies of their own\nsoftware and workflows before going live"),
("ACADEMIC LABS","Academic labs","ACADEMIC\nLABS","University and open source teams that build, share and test worlds and publish the results","University and open source teams that build,\nshare and test worlds and publish the results")]
add("ed061",{"status":"ok","title":"Which categories will we use?",
 "note":"We split the market into five types of buyer. They differ enough in budget, scale, proof needed and how they buy to score their pain points separately.",
 "t":{7:SEG[0][2],9:SEG[1][2],11:SEG[2][2],13:SEG[3][2],15:SEG[4][2],6:SEG[0][3],8:SEG[1][3],10:SEG[2][3],12:SEG[3][3],14:SEG[4][3],17:"",16:""},"holes_ok":True})
ROLES=[
 [("RESEARCH\nLEADS","🧠","They need worlds that make the next model better at real work, not only at a public test"),
  ("RL\nENGINEERS","🧑‍💻","They need graders that hold up, so a long training run never rewards a clever shortcut"),
  ("DATA\nTEAMS","🗂️","They need a steady flow of new and harder tasks from many outside task suppliers"),
  ("SAFETY\nTEAMS","🛡️","They need closed systems where agents can run code without touching any live client data"),
  ("BUYING\nTEAMS","💼","They need fair prices per task and proof of quality before they order each new batch")],
 [("STARTUP\nFOUNDERS","🚀","They need worlds that make their agent clearly better than one built on a general model"),
  ("ML\nENGINEERS","⚙️","They need an easy way to build, run and score their worlds without hiring a big research team"),
  ("DOMAIN\nEXPERTS","👥","They need tools to turn what they know about the job into tasks and fair graders"),
  ("PRODUCT\nLEADS","📈","They need proof that training raised success on the tasks their clients care about"),
  ("STARTUP\nINVESTORS","💰","They need to see that the agent improves fast enough to win its first paying customers")],
 [("AI\nDIRECTORS","🏢","They need worlds that fit their own models, clouds and consumer products at large scale"),
  ("RL\nRESEARCHERS","🔬","They need hard tasks that their own models have never seen before during any training"),
  ("CLOUD\nTEAMS","🛰️","They need worlds that run in parallel by the thousand on their own data centers"),
  ("SECURITY\nTEAMS","🔒","They need every outside world checked before agents run any code inside their systems"),
  ("LEGAL\nTEAMS","⚖️","They need clear rights on the data and the software that are copied into each world")],
 [("CIOS AND\nCTOS","💻","They need agents that finish real work in their own business tools before they go live"),
  ("AUTOMATION\nTEAMS","🔄","They need copies of their apps where agents can practice without breaking anything live"),
  ("PROCESS\nOWNERS","📋","They need graders that score the work the way their best staff would judge it today"),
  ("RISK\nTEAMS","🛡️","They need to see how agents fail in practice before they let them touch any client data"),
  ("FINANCE\nCHIEFS","💰","They need the cost of training to pay back in hours saved or in costly errors avoided")],
 [("UNIVERSITY\nPROFESSORS","🎓","They need open worlds and fair tests to publish results that other teams can easily repeat"),
  ("PHD\nSTUDENTS","📚","They need cheap computing and ready-made worlds to run their experiments in a few weeks"),
  ("OPEN SOURCE\nBUILDERS","🧩","They need shared hubs and standards so that their worlds are used by many others"),
  ("BENCHMARK\nAUTHORS","📏","They need to keep their tests clean as new models train on more and more public data"),
  ("RESEARCH\nFUNDERS","💵","They need proof that open worlds advance the whole field and not only the big labs")]]
PAINS=[
 ["They see models game weak graders during training","They run out of fresh and hard tasks very quickly","They pay a lot for faithful copies of real software","They cannot tell if gains carry over to real work","They depend on a few suppliers for expert tasks","They must keep agents away from all live systems","They find old test answers leaked into training"],
 ["They cannot afford custom worlds from big suppliers","They lack the engineers to build worlds in house","They struggle to find experts to write tasks","They need to prove gains to win paying clients","They compete with labs that train on more data","They lose time setting up runs and resets by hand","They need worlds for their one narrow kind of work"],
 ["They must run thousands of worlds at the same time","They need tasks their own models have not seen","They must check every world before it runs code","They need clear rights on all copied software","They train many models for many products at once","They face pressure to show returns on AI spending","They rely on tools from rival labs and suppliers"],
 ["They cannot test agents safely on live systems","They need copies of their own apps and workflows","They must protect client and staff data in training","They do not know how to judge an agent's work","They lack staff who know how to run RL training","They need proof of savings before a wide rollout","They see agents fail on steps that staff do easily"],
 ["They lack the computing power that labs can afford","They see public benchmarks leak into model training","They need open worlds that others can repeat","They struggle to fund the upkeep of shared worlds","They lose top researchers to well-paid AI labs","They find many published tasks broken or too easy","They need standards so worlds work across tools"]]
ROWS=[
 [("Models learn to game weak graders during long training runs",[3,3,2,2,2],"CRITICAL"),("Fresh and hard tasks run out as each new model improves",[3,2,3,1,2],"CRITICAL"),("Faithful copies of real software cost a lot to build and keep",[2,2,2,1,3],"MAJOR"),("Nobody can tell yet if practice gains carry over to real work",[3,2,1,2,2],"MAJOR"),("A handful of suppliers write most of the expert-level tasks",[2,1,3,1,3],"HIGH"),("Agents that run code must be kept away from all live systems",[2,2,1,3,1],"HIGH"),("Answers to public tests leak into the data used for training",[3,3,2,1,1],"MAJOR")],
 [("Custom worlds from the big suppliers cost far too much for startups",[3,2,1,1,3],"CRITICAL"),("Small teams lack the engineers needed to build worlds in house",[3,3,1,2,2],"CRITICAL"),("Experts who can write good tasks are hard to find and to keep",[2,2,3,2,1],"MAJOR"),("Startups must prove clear gains to win their first paying clients",[3,1,1,3,3],"MAJOR"),("Big labs train on far more worlds and data than any startup can",[3,2,1,2,3],"HIGH"),("Setting up runs and resets by hand wastes weeks of engineer time",[1,3,1,1,1],"HIGH"),("Ready-made worlds rarely fit the narrow kind of work they target",[2,2,3,3,1],"HIGH")],
 [("Thousands of worlds must run at the same time on shared computers",[2,2,3,1,1],"CRITICAL"),("Tasks must be new to models that already read most of the web",[3,3,1,1,1],"CRITICAL"),("Every outside world must be checked before it is allowed to run code",[1,1,2,3,1],"MAJOR"),("Rights on the software and data copied into worlds must be clear",[2,1,1,1,3],"MAJOR"),("Many models for many products must be trained at the same time",[3,2,3,1,1],"HIGH"),("Leaders want clear returns on the money spent on AI training",[3,1,2,1,1],"HIGH"),("Teams depend on tools and worlds sold by rival labs and suppliers",[2,2,2,2,2],"HIGH")],
 [("Agents cannot be tested safely on the live systems of the company",[3,3,1,3,1],"CRITICAL"),("Copies of their own apps and workflows are hard to build in house",[2,3,2,1,2],"CRITICAL"),("Client and staff data must stay protected during every training run",[2,1,1,3,1],"MAJOR"),("Teams do not know how to judge whether an agent did the work well",[2,2,3,2,1],"MAJOR"),("Few staff know how to set up and run reinforcement learning",[3,3,1,1,1],"HIGH"),("Leaders want proof of savings before rolling agents out widely",[3,1,2,2,3],"HIGH"),("Agents still fail on simple steps that staff do without thinking",[2,3,3,2,1],"HIGH")],
 [("Academic teams lack the computing power that big labs can afford",[3,3,1,1,2],"CRITICAL"),("Public benchmarks leak into training and lose their value for tests",[3,2,1,3,1],"CRITICAL"),("Open worlds must be easy for other teams to run and to repeat",[2,2,3,2,2],"MAJOR"),("Shared worlds need upkeep that grants rarely cover for long",[2,1,3,2,3],"MAJOR"),("Top researchers leave for AI labs that pay far higher salaries",[3,2,1,1,2],"HIGH"),("Many published tasks turn out to be broken or far too easy",[2,2,2,3,1],"HIGH"),("Worlds built with one tool rarely work with the tools of others",[1,2,3,2,1],"HIGH")]]
for k,(cap,name,_,_,intro) in enumerate(SEG,1):
    add(f"ed062-s{k}",{"status":"ok","t":{6:"PAIN POINTS",3:cap,5:intro}})
    R=ROLES[k-1]; t={27:cap}
    for (lab,ic,txt),kl,ki,kt in zip(R,[5,8,11,14,17],[20,21,22,23,24],[7,10,13,16,19]): t[kl]=lab; t[ki]=ic; t[kt]=txt
    add(f"ed063-s{k}",{"status":"ok","title":"Who needs RL environments?","note":"We focus on the five groups inside these buyers that choose, pay for, use and check practice worlds.","t":t})
    t={13:cap}; t.update({14+i:p for i,p in enumerate(PAINS[k-1])})
    add(f"ed064-s{k}",{"status":"ok","title":"What are these customers' strongest pain points?","note":"We prioritized problems that recur in papers, lab statements, company news and reports on RL environments.","t":t})
    add(f"ed065-s{k}",{"status":"ok","title":"Which pains deserve attention first?","subtitle":name,"icons":[r[1] for r in R],
      "rows":[{"pain":p,"s":s,"p":pr} for p,s,pr in ROWS[k-1]],
      "note":["Every stakeholder is different, and this table is a simplified view based on reports and studies","It gives a starting point, not a checklist, so priorities should be checked with real buyers"]})
open("/home/claude/nmp-decks/decks/rl-environments/research/218-rl-environments-deck-04-pain-points-results-research-2026-11-30.md","w").write("\n".join(out))
