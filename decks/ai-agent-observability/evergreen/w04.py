import yaml
out=["# AI agent observability, chapter 04 Pain points (evergreen, written by Claude, 2 Dec 2026)\n"]
def add(i,d):
    out.append(f"### {i}\n```yaml\n"+yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=1000)+"```\n")
add("ed054",{"status":"ok","title":"What are the pain points of yesterday vs. today?",
 "note":"We grouped the market into phases: classic ML monitoring, the first LLM apps, the agent wave and today. We used surveys, product launches and vendor docs.",
 "t":{6:"2019 - 2022\nTeams ran classic ML models and watched data drift, while chatbots followed scripts that rarely needed any deep monitoring",
 7:"2023\nLLM apps went live fast, but teams logged prompts in spreadsheets and had no way to check answers or track the token bill",
 8:"2024 - 2025\nAgents began calling tools and other agents, so one task meant dozens of steps that classic monitoring could not follow",
 9:"TODAY\nTracing is common, but only half of teams run evals, silent failures slip through and big platforms push their own tools",
 10:"?\nTeams will need evals they trust, alerts for silent failures and audit records that regulators accept for every agent"}})
add("ed055",{"status":"ok","title":"Which old problems are now behind us?",
 "note":"We treat these as problems that new products have removed for many teams. They do not mean that every company now uses these tools.",
 "t":{5:"Teams could not see what happened inside an AI app at runtime",7:"Tracing tools now record every prompt, tool call and answer of a run in one view that any engineer can open",
 8:"Every agent framework needed its own custom logging code",10:"OpenTelemetry GenAI formats now let one trace work across most agent frameworks and backends",
 11:"Testing a voice agent meant staff calling it again and again by hand",13:"Coval and Hamming now run thousands of simulated calls at once, with accents, noise and interruptions",
 14:"The cost of each model call was hidden in one monthly cloud bill",16:"Cost views now show the token spend of each step and each agent, so teams see what burns the budget",
 17:"Free tools meant sending all the data to a vendor's cloud",19:"Langfuse and Arize Phoenix now run free on a company's own servers, so traces never leave its network",
 20:"Datadog and similar tools could not read model answers",22:"Datadog, Dynatrace and Splunk now trace each step an agent takes, next to the servers they already watch"}})
add("ed056",{"status":"ok","title":"What problems do all players face?","page":"1/2",
 "note":"We kept the problems that come back in surveys, vendor docs and incident reports. We skipped generic startup issues and focused on running agents in production.",
 "t":{25:"Agents fail\nwithout errors",23:"You need quality\nchecks on output",8:"Runs have\nthousands of steps",6:"You need full\ntraces",
 29:"Evals can\nbe wrong",27:"You need human\nreview too",12:"Models change\nevery month",10:"You need tests\nafter each update",
 33:"Traces hold\ncustomer data",31:"You need data\nredaction",16:"Token bills\njump fast",14:"You need cost\nalerts",
 37:"Agents call\nother agents",35:"You need linked\ntraces",20:"Bugs are hard\nto reproduce",18:"You need replay\nof each run"}})
add("ed057",{"status":"ok","title":"What problems do all players face?","page":"2/2",
 "note":"We separated the problems of running agents from those of selling tools. The second set matters once a product works, because buyers, prices, rivals and investors still decide who wins.",
 "t":{25:"Big platforms\nbundle the feature",23:"You need a\nclear edge",8:"Open source\ncaps prices",6:"You need a paid\ncloud",
 29:"Buyers fear\nlock-in",27:"You need open\nstandards",12:"Labs ship\nfree tools",10:"You need multi\nvendor support",
 33:"Leaders get\nbought",31:"You need clear\nroadmaps",16:"Few budgets\nare fixed",14:"You need proof\nof savings",
 37:"Pilots stall\nbefore launch",35:"You need live\nagents",20:"Security reviews\nare slow",18:"You need self\nhosting"}})
add("ed059",{"status":"ok","title":"Which problems are startups going after?",
 "t":{16:"Tracing\ngaps",11:"Silent\nfailures",14:"Eval\nquality",
 21:"Pain points change sharply by buyer.\n\nBroad statements quickly mislead.\nSo we split agent developers, AI platform teams, ML engineers, SRE teams and security teams into five groups first.",
 13:"Token\ncosts",12:"Data\nprivacy",15:"Voice\ntesting",18:"Root\ncause",19:"Audit\nrecords"}})
add("ed060",{"status":"ok","title":"How will we proceed?",
 "note":"We break the market down before scoring because the same tracing tool creates very different value and risk for a developer, an on-call engineer or a security team.",
 "t":{9:"😣\nPAIN POINTS\n\nWe list each group's main pains and score them to rank them.",
 6:"🎯\nGOAL\n\nFind the pains that matter most in agent observability, and who feels them.",
 7:"🏷️\nCATEGORIES\n\nWe split the market by buyer, because who pays and what they need differ.",
 8:"👥\nSEGMENTS\n\nFor each buyer, we list the people who decide, pay, use and check the tools."}})
SEG=[("AGENT DEVELOPERS","Agent developers","AGENT\nDEVELOPERS","Engineers who build AI agents and need to see why each run worked or failed","Engineers who build AI agents and need to see\nwhy each run worked or failed"),
("AI PLATFORM TEAMS","AI platform teams","AI PLATFORM\nTEAMS","Central teams that run many agents for a company and pick shared tools for all","Central teams that run many agents for a company\nand pick shared tools for all"),
("ML ENGINEERS","ML engineers","ML\nENGINEERS","Engineers who tune models, prompts and evals and check the effect of every change","Engineers who tune models, prompts and evals and\ncheck the effect of every change"),
("SRE TEAMS","SRE teams","SRE\nTEAMS","Reliability teams on call for agents in production, who must catch and fix failures fast","Reliability teams on call for agents in production,\nwho must catch and fix failures fast"),
("SECURITY TEAMS","Security teams","SECURITY\nTEAMS","Teams that check what data agents touch, who can see traces and what records are kept","Teams that check what data agents touch, who can\nsee traces and what records are kept")]
add("ed061",{"status":"ok","title":"Which categories will we use?",
 "note":"We split the market into five types of buyer. They differ enough in budget, depth, controls and how they buy to score their pain points separately.",
 "t":{7:SEG[0][2],9:SEG[1][2],11:SEG[2][2],13:SEG[3][2],15:SEG[4][2],6:SEG[0][3],8:SEG[1][3],10:SEG[2][3],12:SEG[3][3],14:SEG[4][3],17:"",16:""},"holes_ok":True})
ROLES=[
 [("AI\nENGINEERS","🧑‍💻","They need to see every prompt, tool call and answer of a failed run to fix the bug fast"),
  ("TECH\nLEADS","🧭","They need to know whether each change makes the agent better or worse before it ships"),
  ("PRODUCT\nMANAGERS","📊","They need to see which tasks users give the agent and exactly where it lets them down"),
  ("STARTUP\nFOUNDERS","🚀","They need a reliable agent to win their first paying customers without a large ops team"),
  ("FINANCE\nLEADS","💰","They need the token bill of each agent to stay inside the budget as usage keeps growing")],
 [("PLATFORM\nLEADS","🏢","They need one shared tracing standard for the dozens of agent teams across the whole company"),
  ("SOLUTION\nARCHITECTS","🧩","They need tools that work with every agent framework, model vendor and cloud the company uses"),
  ("PROCUREMENT\nTEAMS","📋","They need clear pricing and a vendor that will still be independent and supported next year"),
  ("DATA\nTEAMS","🗂️","They need traces stored in their own data platform, where other teams can query them"),
  ("TECH\nEXECUTIVES","⭐","They need hard proof that agents create value before they approve a wider rollout of them")],
 [("EVAL\nENGINEERS","🧪","They need test sets built from real failures and scores that closely match human judgment"),
  ("PROMPT\nENGINEERS","✍️","They need to compare prompt versions side by side on the same set of real customer cases"),
  ("DATA\nLABELERS","🏷️","They need fast review screens to grade agent answers and correct the automatic scores"),
  ("RESEARCH\nLEADS","🔬","They need to know how a new model changes agent quality before they switch over to it"),
  ("DOMAIN\nEXPERTS","🩺","They need to judge whether agent answers are right in legal, medical or finance work")],
 [("ON-CALL\nENGINEERS","⏰","They need alerts that fire when an agent gives a wrong answer, not only when a server fails"),
  ("SRE\nLEADS","🛠️","They need agent incidents handled in the same tools and on-call flow as all other incidents"),
  ("SUPPORT\nTEAMS","💬","They need to find the exact run behind a customer complaint within a few minutes"),
  ("CAPACITY\nPLANNERS","📈","They need to see rate limits, latency and token use well before live agents start to slow down"),
  ("RELEASE\nMANAGERS","🔁","They need to roll back an agent change fast when its quality drops right after a release")],
 [("SECURITY\nENGINEERS","🔒","They need traces that hide personal data, keys and secrets before they leave the company"),
  ("COMPLIANCE\nOFFICERS","⚖️","They need records of what each agent did that will satisfy both auditors and regulators"),
  ("RISK\nMANAGERS","🛡️","They need to know which agents can touch money, customer data or production systems"),
  ("PRIVACY\nTEAMS","🔐","They need data residency and self-hosting so that traces stay inside approved regions"),
  ("AUDIT\nTEAMS","📜","They need tamper-proof logs that show who changed an agent, when they changed it and why")]]
PAINS=[
 ["They cannot see why an agent took a wrong turn","They cannot reproduce a failure that happened once","They do not know if a prompt change made things worse","They lose time reading thousands of steps by hand","They see token bills jump without knowing why","They must rewrite tracing code when frameworks change","They cannot tell real users' tasks from test traffic"],
 ["They run dozens of agents with different tools","They cannot compare quality across agent teams","They fear vendors will be bought and change course","They pay twice for APM and separate agent tools","They struggle to store and query huge traces","They need tools that work with every model vendor","They cannot prove agent value to their executives"],
 ["They cannot trust judge models to grade agents","They build test sets from scratch, case by case","They need experts to review answers they cannot judge","They cannot tell which model is best for each task","They see scores change when nothing changed","They must re-run all tests after every model update","They lack labels for rare but costly failures"],
 ["They get no alert when an agent gives wrong answers","They cannot link a complaint to the exact agent run","They hit rate limits that break their agent loops","They must watch agents in a separate tool from APM","They cannot roll back quality drops fast enough","They see agents stuck in loops that burn tokens","They lack runbooks for agent incidents at night"],
 ["They find personal data stored inside agent traces","They cannot let traces leave their approved regions","They lack agent records that auditors will accept","They do not know which tools each agent can call","They must review every new vendor that sees data","They need proof of who changed an agent and when","They fear a breach at a vendor that holds traces"]]
ROWS=[
 [("Agents take wrong turns that are hard to explain from logs",[3,3,2,2,1],"CRITICAL"),("A failure that happened once is hard to reproduce and fix",[3,2,1,2,1],"CRITICAL"),("Prompt changes can make the agent worse with no warning",[3,3,2,2,1],"MAJOR"),("Reading thousands of steps by hand wastes engineering time",[3,2,1,2,2],"MAJOR"),("Token bills jump with no clear cause inside the agent",[2,2,1,3,3],"HIGH"),("Tracing code must be rewritten when frameworks change",[3,2,1,1,1],"HIGH"),("Real user tasks are mixed with test traffic in the data",[2,1,3,1,1],"HIGH")],
 [("Dozens of agents run with different tools and no shared view",[3,3,1,2,2],"CRITICAL"),("Quality cannot be compared across agent teams and products",[3,2,1,2,3],"CRITICAL"),("Vendors get bought and may change prices or roadmaps",[2,2,3,1,2],"MAJOR"),("Paying for APM and a separate agent tool doubles the bill",[2,1,3,1,2],"MAJOR"),("Huge traces are slow and costly to store and query",[2,3,1,3,1],"HIGH"),("Tools must support every model vendor the company uses",[2,3,2,1,1],"HIGH"),("Agent value is hard to prove to executives in dollars",[2,1,2,1,3],"HIGH")],
 [("Judge models that grade agents can be wrong themselves",[3,2,2,3,2],"CRITICAL"),("Test sets must be built case by case from real failures",[3,3,2,2,1],"CRITICAL"),("Experts are needed to review answers in their own field",[2,1,3,1,3],"MAJOR"),("The best model for each task is hard to pick and changes",[2,2,1,3,1],"MAJOR"),("Scores move between runs even when nothing has changed",[3,2,1,2,1],"HIGH"),("All tests must run again after every new model update",[3,2,1,2,1],"HIGH"),("Rare but costly failures have no labels to test against",[3,1,2,2,2],"HIGH")],
 [("No alert fires when an agent gives wrong answers in production",[3,3,2,1,2],"CRITICAL"),("A customer complaint is hard to link to the exact agent run",[2,2,3,1,1],"CRITICAL"),("Rate limits break agent loops and cause most call failures",[3,2,1,3,1],"MAJOR"),("Agents are watched in a separate tool from the rest of APM",[3,3,1,1,1],"MAJOR"),("Quality drops after a release cannot be rolled back fast",[2,2,1,1,3],"HIGH"),("Agents stuck in loops burn tokens until someone notices",[3,1,1,3,1],"HIGH"),("Few teams have runbooks for agent incidents at night",[3,3,1,1,1],"HIGH")],
 [("Personal data and secrets end up stored inside traces",[3,2,2,3,2],"CRITICAL"),("Traces must stay inside approved regions or own servers",[2,2,1,3,1],"CRITICAL"),("Auditors want records of what each agent actually did",[1,3,2,1,3],"MAJOR"),("It is unclear which tools and data each agent can reach",[3,2,3,1,1],"MAJOR"),("Every new vendor that sees agent data needs a full review",[2,2,2,2,1],"HIGH"),("Proof of who changed an agent, when and why is missing",[1,2,1,1,3],"HIGH"),("A breach at a tracing vendor would expose many companies",[3,1,3,2,1],"HIGH")]]
for k,(cap,name,_,_,intro) in enumerate(SEG,1):
    add(f"ed062-s{k}",{"status":"ok","t":{6:"PAIN POINTS",3:cap,5:intro}})
    R=ROLES[k-1]; t={27:cap}
    for (lab,ic,txt),kl,ki,kt in zip(R,[5,8,11,14,17],[20,21,22,23,24],[7,10,13,16,19]): t[kl]=lab; t[ki]=ic; t[kt]=txt
    add(f"ed063-s{k}",{"status":"ok","title":"Who needs AI agent observability?","note":"We focus on the five groups inside these buyers that choose, pay for, use and check these tools.","t":t})
    t={13:cap}; t.update({14+i:p for i,p in enumerate(PAINS[k-1])})
    add(f"ed064-s{k}",{"status":"ok","title":"What are these customers' strongest pain points?","note":"We prioritized problems that recur in filings, contracts, surveys, vendor docs and reports on AI agents.","t":t})
    add(f"ed065-s{k}",{"status":"ok","title":"Which pains deserve attention first?","subtitle":name,"icons":[r[1] for r in R],
      "rows":[{"pain":p,"s":s,"p":pr} for p,s,pr in ROWS[k-1]],
      "note":["Every stakeholder is different, and this table is a simplified view based on reports and studies","It gives a starting point, not a checklist, so priorities should be checked with real buyers"]})
open("/home/claude/nmp-decks/decks/ai-agent-observability/research/222-ai-agent-observability-deck-04-pain-points-results-research-2026-12-02.md","w").write("\n".join(out))
