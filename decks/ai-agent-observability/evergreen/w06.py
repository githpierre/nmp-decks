import yaml
out=["# AI agent observability, chapter 06 Value creation (evergreen, written by Claude, 2 Dec 2026)\n"]
def add(i,d): out.append(f"### {i}\n```yaml\n"+yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=1000)+"```\n")
L={7:"PROMPT LOGS",9:"TOKEN COUNTS",11:"LATENCY METRICS",13:"BASIC TRACES",15:"JUDGE PROMPTS",17:"PROMPT TESTS",19:"SDK WRAPPERS",21:"CHARTS"}
add("ed101",{"status":"ok","title":"What's commoditized today in the market?",
 "note":"We identified features that are now free or offered by many vendors. They remain necessary, but value is shifting to evals, silent failure detection, long traces and audit records.",
 "t":{**L,6:"Logs of each prompt and answer, now free in most frameworks and clouds",8:"Counts of tokens used per call, shown by every model provider",
 10:"Speed and error rates per model call, tracked by any APM tool",12:"Simple traces of a single model call, offered by dozens of free tools",
 14:"Standard judge prompts that grade answers for tone or relevance",16:"Side-by-side tests of two prompts on a handful of sample questions",
 18:"Code wrappers that send model calls to a tracing tool in one line",20:"Usage and cost charts that every vendor shows on its home page"}})
add("ed102",{"status":"ok","title":"Why has it become commoditized?",
 "note":"We see commoditization where labs and clouds give features away, open source sets the price or standards make tools easy to swap. New value therefore comes from trust, depth and scale.",
 "t":{**L,6:"Because model labs and agent frameworks now log prompts by default",8:"Because OpenAI, Anthropic and Google report tokens in every response",
 10:"Because Datadog and other APM tools already measure every API call",12:"Because Langfuse and Arize Phoenix give single traces away for free",
 14:"Because open-source eval libraries share ready-made judge prompts",16:"Because every tool now ships a playground to compare prompts",
 18:"Because OpenTelemetry made one-line tracing a shared standard",20:"Because cost data comes free from the model providers' own bills"}})
add("ed103",{"status":"ok","title":"Where is value created today?","page":"1/2",
 "note":"We derived these elements from the companies that won funding, customers and acquisitions in 2025 and 2026. The strongest value today sits in evals, live failure detection and long traces.",
 "t":{9:"EVALS\nLOOP",7:"Failures turned into tests that score every change before it reaches users",
 12:"SILENT\nFAILURES",10:"Live detection of wrong answers, loops and drift that never throw any error code",
 17:"LONG AGENT\nRUNS",15:"Traces of agent runs with thousands of steps, stored cheaply and searchable"}})
add("ed104",{"status":"ok","title":"Where is value created today?","page":"2/2",
 "note":"We derived these elements from recent rounds, product launches and regulation. Value is increasingly created by voice testing, audit-grade records and one platform for every team.",
 "t":{9:"VOICE\nTESTS",7:"Thousands of simulated calls that test voice agents before real callers do",
 12:"AUDIT\nRECORDS",10:"Tamper-proof records of what each agent did, kept for auditors and regulators",
 17:"ONE\nPLATFORM",15:"One tool that traces, tests and monitors agents for every team in the company"}})
S=[("TRACING AND REPLAY","Tracing and replay","Tools that record every step of an agent run so teams can replay it",
 [("AGENT\nDEVELOPERS","They are engineers who need to see every prompt, tool call and answer of a run to find why it failed"),
  ("AI PLATFORM\nTEAMS","They are central teams that want one trace format for all the agents built across the company"),
  ("SUPPORT\nTEAMS","They are support staff who need the exact run behind a customer complaint within a few minutes"),
  ("SRE\nTEAMS","They are on-call engineers who replay a failing run to find the step that broke in production"),
  ("SECURITY\nTEAMS","They are teams that review which data and tools an agent touched during each of its runs")],
 "A developer opens the trace of a failed run and sees each prompt, tool call and answer on one screen. She finds the wrong tool call in minutes, replays the run with the fix, and ships it the same afternoon with full confidence.",
 "The developer only has scattered logs from three services. She cannot see which step failed, cannot reproduce the run, and spends two days guessing before a customer reports the same failure again.",
 {9:"🔍\nA team adds a tracing SDK",7:"🧭\nEvery agent step is recorded",6:"📊\nTraces show where runs fail",8:"💳\nThe team pays per trace",13:"🔁\nMore agents send more traces",11:"🤝\nOther teams adopt the tool",10:"📈\nVolume lifts the monthly bill",12:"✅\nBugs are fixed much faster"}),
("PRODUCTION MONITORING","Production monitoring","Tools that watch live agents and flag wrong answers, loops and drift",
 [("SRE\nTEAMS","They are reliability teams on call for live agents who need an alert when answers go wrong, not just servers"),
  ("SUPPORT\nTEAMS","They are support teams that need to know a failure is spreading before many customers complain about it"),
  ("PRODUCT\nTEAMS","They are product owners who watch user frustration and drops in agent quality after each release"),
  ("FINANCE\nTEAMS","They are finance teams that need to know when an agent stuck in a loop starts burning tokens"),
  ("RISK\nTEAMS","They are risk teams that must spot an agent that drifts from its rules before it causes harm")],
 "An alert fires when an agent starts giving wrong refund amounts after a model update. The on-call engineer sees the affected users, rolls back the change within the hour, and only a handful of customers ever saw a wrong answer.",
 "No alert fires because the servers look healthy. The agent gives wrong refund amounts for a week, customers flood support, and the team only learns about it from an angry post that spreads online.",
 {9:"🔍\nLive agent traffic is watched",7:"⚠️\nModels flag silent failures",6:"📊\nTeams see who was affected",8:"💳\nThe client pays by volume",13:"🔁\nEach fix becomes a new check",11:"🤝\nMore agents get monitored",10:"📈\nAlerts get more precise",12:"✅\nFewer users see failures"}),
("EVALS AND TESTING","Evals and testing","Tools that score agent answers against test sets before each release",
 [("ML\nENGINEERS","They are engineers who need to know whether a new prompt or model makes the agent better before release"),
  ("AGENT\nDEVELOPERS","They are developers who turn every failure into a test so the same bug never comes back again"),
  ("DOMAIN\nEXPERTS","They are lawyers, doctors and analysts who grade answers that a machine alone cannot judge"),
  ("AI\nLABS","They are model labs that stress-test agents in simulated worlds before they release new models"),
  ("PRODUCT\nTEAMS","They are product teams that need a clear score to decide whether a change is ready to ship")],
 "The team runs every prompt change against five hundred real cases that once failed. Scores show a clear gain on billing questions and a small loss on refunds, so they fix the refund prompt before release and ship with confidence.",
 "The team tries a new prompt on a few questions and it looks fine. In production it breaks refund answers that nobody tested, the problem shows up a week later, and they must roll back without knowing why.",
 {9:"🔍\nA team builds a test set",7:"🧪\nEvery change is scored",6:"📊\nScores show gains and losses",8:"💳\nThe team pays per score",13:"🔁\nNew failures become tests",11:"🤝\nExperts review hard cases",10:"📈\nTest sets grow every week",12:"✅\nReleases ship with proof"}),
("COST AND USAGE ANALYTICS","Cost and usage analytics","Tools that show the token cost, speed and use of every agent step",
 [("FINANCE\nLEADS","They are finance leads who need the token bill of each agent to stay inside the budget as usage grows"),
  ("PLATFORM\nTEAMS","They are platform teams that split the AI bill between business units and choose cheaper models"),
  ("AGENT\nDEVELOPERS","They are developers who find the steps that burn most tokens and shorten prompts to save money"),
  ("CAPACITY\nPLANNERS","They are planners who watch rate limits and latency so agents keep working at peak hours"),
  ("TECH\nEXECUTIVES","They are executives who need the cost per task of an agent to decide where to roll it out next")],
 "A cost view shows that one research agent spends most of its tokens on a single summary step. The team moves that step to a smaller model, cuts the monthly bill sharply and keeps the same quality on all of its tests.",
 "The monthly AI bill doubles with no explanation. Finance freezes new agent projects, the team spends weeks reading invoices and logs, and the cause turns out to be one agent stuck in a loop since the last release.",
 {9:"🔍\nTokens are tracked per step",7:"💰\nCosts are split by agent",6:"📊\nTeams see the costliest steps",8:"💳\nThe client pays a platform fee",13:"🔁\nSavings fund new agents",11:"🤝\nFinance joins the buyers",10:"📈\nCheaper models are chosen",12:"✅\nBills stay inside budget"}),
("VOICE AND CHAT QA","Voice and chat QA","Tools that test voice and chat agents with thousands of simulated users",
 [("CONTACT\nCENTERS","They are contact centers that replace human agents with voice AI and must keep every call on track"),
  ("VOICE AI\nSTARTUPS","They are startups building voice agents that must test accents, noise and interruptions before launch"),
  ("HEALTH\nPROVIDERS","They are clinics and insurers that use voice agents for bookings and must avoid any wrong advice"),
  ("BANKS AND\nINSURERS","They are banks and insurers whose chat agents must follow strict rules on every single call"),
  ("QA\nTEAMS","They are quality teams that used to listen to calls by hand and now review only the flagged ones")],
 "Before launch, a voice agent takes ten thousand simulated calls with accents, noise and interruptions. Failed calls become tests, the agent is fixed, and once live every real call is scored so that only the doubtful ones reach a human.",
 "Staff test the voice agent with a few calls in a quiet office. On launch day real callers interrupt, speak with accents and call from cars, the agent gets lost, and the company switches back to human staff within a month.",
 {9:"🔍\nA team defines call scenarios",7:"🎙️\nSimulated callers test the agent",6:"📊\nFailed calls are flagged",8:"💳\nThe client pays per test minute",13:"🔁\nLive calls feed new tests",11:"🤝\nQA teams review flagged calls",10:"📈\nCoverage grows with each release",12:"✅\nCallers reach a reliable agent"}),
("LIFECYCLE PLATFORMS","Lifecycle platforms","Platforms that trace, test and monitor agents in one single product",
 [("AI PLATFORM\nTEAMS","They are central teams that want one tool to trace, test and monitor every agent in the company"),
  ("TECH\nEXECUTIVES","They are executives who want one vendor, one contract and one security review for all agent tools"),
  ("AGENT\nDEVELOPERS","They are developers who move from a test in the morning to a live alert without switching tools"),
  ("BUYING\nTEAMS","They are buyers who prefer one platform deal over five small contracts with young vendors"),
  ("SECURITY\nTEAMS","They are security teams that approve one platform and its data rules instead of many tools")],
 "A bank picks one platform for its forty agent teams. Traces, test sets and live alerts sit in one place, the security review is done once, and every team ships changes with the same checks from test to production.",
 "Each team picks its own tool for traces, tests and alerts. The bank pays five vendors, runs five security reviews, cannot compare quality across teams, and loses months when one vendor is bought and changes its plans.",
 {9:"🔍\nA company picks one platform",7:"🧩\nTeams trace, test and monitor",6:"📊\nQuality is compared across teams",8:"💳\nThe company pays seats and usage",13:"🔁\nNew teams join the platform",11:"🤝\nOne yearly contract is signed",10:"📈\nUsage grows with every agent",12:"✅\nAgents ship with shared checks"})]
for k,(cap,name,desc,users,good,bad,flow) in enumerate(S,1):
    add(f"ed106-s{k}",{"status":"ok","t":{6:"VALUE CREATION",3:cap,5:desc}})
    t={21:cap}
    for (lab,txt),kl,kt in zip(users,[5,8,11,14,17],[7,10,13,16,19]): t[kl]=lab; t[kt]=txt
    nm=name[0].lower()+name[1:]
    add(f"ed107-s{k}",{"status":"ok","title":"Who needs it the most?","note":f"We focus on the five groups where this segment creates the clearest value today. These are priority use cases, not a full list of clients.","t":t})
    add(f"ed108-s{k}",{"status":"ok","title":"What does \"maximum customer value\" look like in practice?","t":{5:cap,10:"EXCEPTIONAL CUSTOMER EXPERIENCE",7:good,12:"VS",9:"BAD CUSTOMER EXPERIENCE",6:bad}})
    add(f"ed109-s{k}",{"status":"ok","title":"How does the money flow in this case?","t":{14:cap,**flow}})
open("/home/claude/nmp-decks/decks/ai-agent-observability/research/222-ai-agent-observability-deck-06-value-creation-results-research-2026-12-02.md","w").write("\n".join(out))
