import yaml
out=["# AI agent observability, chapter 01 Market definition (evergreen, written by Claude, 2 Dec 2026, facts from the research files)\n"]
def add(i,d): out.append(f"### {i}\n```yaml\n"+yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=1000)+"```\n")
add("ed006",{"status":"ok","title":"What is AI agent observability, in simple terms?",
 "text":"It is software that records what AI agents do step by step, checks whether their answers and actions were right, and warns the team when they fail or cost too much",
 "note":"We use a plain definition here because it makes the boundary with classic monitoring, AI security and agent builders easier to see.","icon_tl":"🔍"})
add("ed008",{"status":"ok","title":"What markets are often confused with AI agent observability?",
 "t":{12:"APM TOOLS",13:"OUR MARKET",14:"AI SECURITY",
 7:"Agent observability differs from both because it reads what an agent thought, called and answered, then scores it",
 10:"APM tools watch servers, speed and errors in normal software, but cannot tell if an AI agent gave a wrong answer",
 11:"AI security tools block attacks and enforce rules, but most keep no record of how well agents do their work"}})
add("ed009",{"status":"ok","title":"What markets does AI agent observability sit between?",
 "t":{8:"AGENT\nBUILDERS",9:"APM\nPLATFORMS",10:"AI\nSECURITY",
 13:"Agent observability sits between three markets: agent builders create the agents it watches, APM platforms sell monitoring to the same buyers, and AI security tools guard the same traffic."}})
add("ed010",{"status":"ok","title":"And what if we break it down in smaller markets?",
 "t":{21:"AI AGENTS",5:"VOICE AND\nCHAT QA",8:"COST AND\nUSAGE",11:"LIVE\nALERTS",14:"EVALS AND\nTESTS",17:"TRACING AND\nREPLAY",
 7:"It is in the market when a tool tests voice or chat agents with simulated users",
 10:"It is in the market when a tool shows the token cost and speed of each agent step",
 13:"It is in the market when a tool flags live agent failures, loops or drift",
 16:"It is in the market when a tool scores agent answers against test sets",
 19:"It is in the market when a tool records each step an agent takes in a run"}})
add("ed011",{"status":"ok","title":"What are some common acronyms I should know?",
 "note":"We prioritized acronyms that appear often in product docs, pricing pages and investor notes rather than deep engineering terms.",
 "t":{6:"LLM",8:"Large\nLanguage Model",4:"It is the AI model, like GPT or Claude, that an agent uses to read and write",
 11:"OTEL",12:"Open\nTelemetry",9:"It is the open standard that many tools use to record and send traces",
 15:"SPAN",16:"One step\nin a trace",13:"It is one step of an agent run, such as a model call or a tool call",
 19:"RAG",20:"Retrieval\nAugmented",17:"It is when an agent looks up documents first and then writes its answer",
 23:"MCP",24:"Model Context\nProtocol",21:"It is a common way for agents to connect to tools and data from other apps",
 27:"PII",28:"Personal\ndata",25:"It is personal data, such as names or card details, that traces must hide"}})
add("ed012",{"status":"no_data","reason":"products and prices change too often to group them reliably without fresh research"})
add("ed013",{"status":"no_data","reason":"most enterprise contract prices are private and rarely published"})
add("ed014",{"status":"ok","title":"When and where is value created in the market?","items":[
 {"e":"🔍","t":"When a trace shows the exact step where an agent went wrong"},
 {"e":"🧪","t":"When a failed run becomes a test for every new release"},
 {"e":"⚠️","t":"When a live alert catches a wrong answer before users see it"},
 {"e":"💰","t":"When a cost view shows which step burns most of the tokens"},
 {"e":"🎙️","t":"When simulated calls test a voice agent before it goes live"},
 {"e":"🔗","t":"When one open trace format works across every agent framework"},
 {"e":"📜","t":"When a record of agent actions answers an auditor's question"},
 {"e":"📈","t":"When usage grows and the bill grows with the number of traces"}]})
N15="We focused on myths that come back often in developer, buyer and investor debates. The counters describe what deals, surveys and products have shown so far."
add("ed015",{"status":"ok","title":"What are some common myths about AI agent observability?","page":"1/2","note":N15,
 "t":{9:"Normal monitoring tools already cover AI agents",7:"Classic tools watch speed and errors, but an agent can fail with no error at all, so Datadog and Dynatrace built separate agent products",
 12:"Logging prompts is the same as observability",10:"Logs show what was said, but agent runs chain thousands of tool calls, and teams need traces, scores and replays to find what broke",
 15:"Only AI startups pay for these kinds of tools",13:"LangSmith counts NVIDIA, Toyota and Salesforce among its 7,000+ users, and Langfuse serves Intuit, Twilio and Merck, all large firms",
 0:"Open source made the paid tools useless",16:"Langfuse stayed free to self-host, yet ClickHouse still bought it, and Braintrust raised $80M at $800M selling a closed platform"}})
add("ed016",{"status":"ok","title":"What are some common myths about AI agent observability?","page":"2/2","note":N15,
 "t":{9:"Model labs will give all of this away free",7:"OpenAI bought Promptfoo and AWS added agent evals, but buyers still pay Braintrust and LangSmith to test agents across all model vendors",
 12:"Evals alone prove that an agent is safe",10:"Only 52% of agent teams run evals at all, and judge models can miss errors, so live monitoring still catches what tests do not see",
 15:"This market is too small to build a big company",13:"LangChain is valued at $3B, and Dynatrace agreed to pay $915M for Arize, so buyers and investors see room for large companies",
 0:"Agents will soon be so good this is not needed",16:"Gartner expects over 40% of agentic projects to be canceled by 2027, often for weak risk controls, so watching agents still matters"}})
add("ed017",{"status":"ok","title":"How mature is AI agent observability as a market?","score":55,
 "text":"The market is real because LangSmith serves 7,000+ organizations, Braintrust sells to Notion and Stripe, and Dynatrace paid $915M for Arize. The score is not higher because big platforms bundle the feature, open-source tools cap prices, and few vendors publish their revenue.",
 "note":["We rate market maturity with an internal score of products on sale, paying clients, big buyers and funding.","We set 55/100 because tools sell widely, while revenue is small and the leaders are being absorbed."]})
add("ed018",{"status":"ok","title":"How can we categorize companies of AI agent observability?","page":"1/3",
 "note":"We use the seven solution groups of our company database, merged into six, from tracing to lifecycle platforms.",
 "t":{25:"Here, we categorize by type of solution"},"categories":[
 {"label":"TRACING AND\nREPLAY","description":"Tools that record every step of an agent run so teams can replay it","e":"🔍"},
 {"label":"PRODUCTION\nMONITORING","description":"Tools that watch live agents and flag wrong answers, loops and drift","e":"⚠️"},
 {"label":"EVALS AND\nTESTING","description":"Tools that score agent answers against test sets before each release","e":"🧪"},
 {"label":"COST AND USAGE\nANALYTICS","description":"Tools that show the token cost, speed and use of every agent step","e":"💰"},
 {"label":"VOICE AND\nCHAT QA","description":"Tools that test voice and chat agents with thousands of simulated users","e":"🎙️"},
 {"label":"LIFECYCLE\nPLATFORMS","description":"Platforms that trace, test and monitor agents in one single product","e":"🧩"}]})
add("ed019",{"status":"ok","title":"How can we categorize companies of AI agent observability?","page":"2/3",
 "note":"We also categorize by buyer because a developer, a platform team and a security team need very different depth, controls and prices.",
 "t":{25:"Here, we categorize by the type of buyer"},"categories":[
 {"label":"AGENT\nDEVELOPERS","description":"Engineers who build agents and need to see why a run went wrong","e":"🧑‍💻"},
 {"label":"AI PLATFORM\nTEAMS","description":"Central teams that run many agents and pick one tool for all of them","e":"🏢"},
 {"label":"ML\nENGINEERS","description":"Engineers who tune models and prompts and check every change they make","e":"🧪"},
 {"label":"SRE\nTEAMS","description":"Reliability teams on call for the agents that run in production","e":"🛠️"},
 {"label":"SECURITY\nTEAMS","description":"Teams that check what data agents touch and keep audit records","e":"🛡️"},
 {"label":"PRODUCT\nTEAMS","description":"Product owners who judge whether agent answers really help customers","e":"📊"}]})
add("ed020",{"status":"ok","title":"How can we categorize companies of AI agent observability?","page":"3/3",
 "note":"A third useful lens is the business model, because a free tool, a seat price and a usage bill earn money very differently.",
 "t":{25:"Here, we categorize by business model"},"categories":[
 {"label":"OPEN\nSOURCE","description":"Free code to self-host, with a paid cloud or support sold on top","e":"🔓"},
 {"label":"PER\nSEAT","description":"A monthly price for each user, such as $39 a seat on LangSmith","e":"👥"},
 {"label":"PER\nTRACE","description":"A bill that grows with the traces, spans or data processed each month","e":"📈"},
 {"label":"TEAM\nPLANS","description":"One monthly price for the whole team, such as $249 on Braintrust","e":"💳"},
 {"label":"ENTERPRISE\nDEALS","description":"Yearly contracts with self-hosting, security reviews and support","e":"🤝"},
 {"label":"PLATFORM\nADD-ONS","description":"Agent monitoring sold inside a wider monitoring or cloud bill","e":"🧩"}]})
add("ed021",{"status":"ok","title":"What do top companies do in this market?",
 "note":"Other companies could also make the top eight. We chose companies with the most funding, users or recent deals to show the range of the market.",
 "t":{8:"LANGCHAIN",7:"It sells LangSmith to trace and test agents, used by 7,000+ organizations",
 10:"BRAINTRUST",9:"It joins evals and tracing, and raised $80M at $800M in February 2026",
 12:"ARIZE AI",11:"It pairs open-source Phoenix with AX, and is being sold for $915M",
 14:"LANGFUSE",13:"It offers open-source tracing and was bought by ClickHouse in 2026",
 16:"DATADOG",15:"It sells agent monitoring inside a platform used by 850+ AI customers",
 18:"RAINDROP",17:"It catches silent failures in live agents and has raised $50M",
 20:"PATRONUS AI",19:"It tests agents in simulated software worlds and raised $50M in 2026",
 22:"COVAL",21:"It tests voice agents with simulated calls and raised $28M in 2026"}})
add("ed022",{"status":"ok","title":"What is rare and that people happily pay for in this market?",
 "note":"We looked at funding rounds, acquisitions, customer lists and shutdowns to find the capabilities that look truly scarce and valuable.",
 "t":{6:"🔍\nTraces of long agent runs stored cheaply and searchable in seconds",
 7:"🧪\nEvals that agree with expert human reviewers on what is right",
 8:"⚠️\nLive alerts that catch wrong agent answers with very few false alarms",
 9:"🤝\nTrust of security teams to hold customer data inside traces",
 10:"🔗\nWorking links with every major agent framework and model vendor",
 11:"📈\nNamed customers like Notion or Stripe that publicly vouch for it",
 12:"🎙️\nRealistic simulated callers that test voice agents at scale",
 13:"💰\nEnough funding to keep shipping while big platforms copy features"}})
add("ed023",{"status":"ok","title":"Which AI agent observability truths have flipped?",
 "note":"These are market shifts we see in recent products, surveys and deals. They are not formal industry rules, but they come back across the evidence.",
 "t":{6:"Teams used to log only single prompts and their answers",8:"Now tools trace whole agent runs with thousands of tool calls each",
 10:"Quality used to be checked by reading a few chats",12:"Now evals score every change before it reaches the users",
 14:"Monitoring used to watch servers, not answers",16:"Now Datadog and Dynatrace trace each step that an agent takes",
 18:"Each framework used to need its own tracing code",20:"Now OpenTelemetry offers one shared format for all agent traces",
 22:"Voice agents used to be tested by people making calls",24:"Now Coval and Hamming run thousands of simulated calls at once",
 26:"Specialists used to grow alone, far from big platforms",28:"Now ClickHouse, Cisco and Dynatrace have bought the leaders"}})
NT=["We kept the milestones that most changed the products, the money and the big players of the market","There is no official timeline, and another analyst could reasonably pick a few different milestones"]
add("ed024",{"status":"ok","title":"What has changed (very) recently?","page":"1/2","items":[
 {"d":"SINCE 2025","t":"Arize raised $70M in February 2025, with Microsoft's M12, Datadog and PagerDuty backing it, to scale evals and monitoring for AI agents in production."},
 {"d":"SINCE 2025","t":"Datadog made AI Agent Monitoring generally available in June 2025, drawing each agent's decision path, tool calls and handoffs as an interactive graph."},
 {"d":"SINCE 2025","t":"AWS made Bedrock AgentCore and agent observability in CloudWatch generally available in October 2025, bringing agent tracing to every AWS customer."},
 {"d":"SINCE 2025","t":"LangChain's survey of 1,300+ practitioners found that 57% run agents in production and 89% use observability, but only 52% test agents with evals."},
 {"d":"SINCE 2026","t":"ClickHouse bought Langfuse in January 2026 while raising $400M, and promised to keep the leading open-source tracer free to self-host."},
 {"d":"SINCE 2026","t":"Braintrust raised $80M at an $800M valuation in February 2026, five times its value at its Series A only 16 months earlier, in 2024."}],"note":NT})
add("ed025",{"status":"ok","title":"What has changed (very) recently?","page":"2/2","items":[
 {"d":"SINCE 2026","t":"ServiceNow bought Traceloop and OpenAI agreed to buy Promptfoo in March 2026, as platforms raced to own the tools that trace and test agents."},
 {"d":"SINCE 2026","t":"Cisco closed its purchase of Galileo in May 2026 and folded its agent evals and guardrails into AI Agent Monitoring in Splunk Observability Cloud."},
 {"d":"SINCE 2026","t":"Patronus AI raised $50M in June 2026 and launched Digital World Models, simulated software worlds that stress-test AI agents before launch."},
 {"d":"SINCE 2026","t":"Dynatrace agreed in August 2026 to buy Arize for $915M in cash and stock, the largest price yet paid for a standalone agent observability firm."},
 {"d":"SINCE 2026","t":"Raindrop raised a CRV-led Series A in September 2026, taking its funding to $50M nine months after its seed, and opened Simulations for agents."},
 {"d":"SINCE 2026","t":"LangChain raised $300M at a $3B valuation in November 2026, led by Alphabet's CapitalG, as LangSmith passed 7,000 organizations using it."}],"note":NT})
open("/home/claude/nmp-decks/decks/ai-agent-observability/research/222-ai-agent-observability-deck-01-market-definition-results-research-2026-12-02.md","w").write("\n".join(out))
