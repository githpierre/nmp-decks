import yaml
out=["# AI accounting, chapter 01 Market definition (evergreen, written by Claude, 29 Nov 2026, facts from the research files)\n"]
def add(i,d): out.append(f"### {i}\n```yaml\n"+yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=1000)+"```\n")
add("ed006",{"status":"ok","title":"What is AI accounting, in simple terms?",
 "text":"It is software, and services built on it, that uses AI to record, match, close, check and file a company's books with far less manual work from accountants",
 "note":"We use a plain definition here because it makes the boundary with payments, spend tools and classic accounting software easier to see.","icon_tl":"🧾"})
add("ed008",{"status":"ok","title":"What markets are often confused with AI accounting?",
 "t":{12:"FINTECH",13:"AI ACCOUNTING",14:"CLASSIC SOFTWARE",
 7:"AI accounting differs from both because the AI itself does the accounting work, and an accountant signs off the result",
 10:"Fintech moves, holds or lends money with cards, payments and loans, and it rarely keeps or checks the books",
 11:"Classic accounting software stores the books, but people still type, match and close every entry by hand"}})
add("ed009",{"status":"ok","title":"What markets does AI accounting sit between?",
 "t":{8:"AUDIT\nFIRMS",9:"ACCOUNTING\nSOFTWARE",10:"GENERATIVE\nAI",
 13:"AI accounting sits between three markets: it takes work that firms and auditors did by hand, it adds agents to the ledgers that software vendors sell, and it applies general AI models to rules and evidence."}})
add("ed010",{"status":"ok","title":"And what if we break it down in smaller markets?",
 "t":{21:"AI ACCOUNTING",5:"TAX\nAI",8:"AUDIT AND\nCOMPLIANCE",11:"MONTH-END\nCLOSE",14:"BILLS AND\nINVOICES",17:"AI\nBOOKKEEPING",
 7:"It is in the market when a tax firm uses AI to draft a return linked to its sources",
 10:"It is in the market when an audit firm lets AI check evidence and flag unusual entries",
 13:"It is in the market when a finance team closes its books in days with AI matching",
 16:"It is in the market when AI reads supplier bills and matches incoming cash",
 19:"It is in the market when a small firm gets its books kept by AI and checked by people"}})
add("ed011",{"status":"ok","title":"What are some common acronyms I should know?",
 "note":"We prioritized acronyms that appear often in finance team, accounting firm and vendor materials rather than technical accounting standards.",
 "t":{6:"GL",8:"General\nLedger",4:"It is the main record of a company's books, where every entry ends up",
 11:"SOC 2",12:"System and\nOrganization Controls",9:"It is the security audit that buyers ask a vendor to pass before it touches their books",
 15:"CPA",16:"Certified Public\nAccountant",13:"It is the licensed accountant in the US who signs off audits and many tax returns",
 19:"AP",20:"Accounts\nPayable",17:"It is the money a company owes to its suppliers, recorded from their bills",
 23:"AR",24:"Accounts\nReceivable",21:"It is the money that customers still owe a company, recorded from its invoices",
 27:"OCR",28:"Optical Character\nRecognition",25:"It is the tech that reads scanned documents such as receipts and turns them into data"}})
add("ed012",{"status":"no_data","reason":"products and their names change too often to group them reliably without fresh research"})
add("ed013",{"status":"no_data","reason":"prices depend on the firm, the volume and the contract and are rarely published"})
add("ed014",{"status":"ok","title":"When and where is value created in the market?","items":[
 {"e":"🧾","t":"When AI reads a supplier bill and posts it to the right account with no typing"},
 {"e":"🔗","t":"When bank payments are matched to invoices automatically, not one by one in a spreadsheet"},
 {"e":"📅","t":"When a finance team closes the month in a few days instead of two weeks"},
 {"e":"🔍","t":"When an auditor's AI checks thousands of documents and flags only the odd ones"},
 {"e":"🧮","t":"When a tax return is drafted by AI and every figure links back to its source document"},
 {"e":"🤖","t":"When an agent prepares journal entries that an accountant only has to approve"},
 {"e":"👥","t":"When an accounting firm serves more clients without hiring the same number of new staff"},
 {"e":"⚡","t":"When the books stay current, so owners see real numbers on any day"}]})
N15="We focused on myths that come back often in accountant, investor and founder debates. The counters describe what results, studies and deals have shown so far."
add("ed015",{"status":"ok","title":"What are some common myths about AI accounting?","page":"1/2","note":N15,
 "t":{9:"AI will soon replace accountants entirely",7:"Accountants stay responsible for every result, and UK audit guidance says ultimate responsibility always rests with the human auditor",
 12:"AI bookkeeping is already fully automatic",10:"Bench burned through $135M before it shut down in December 2024, as the human work behind its automated books never scaled as planned",
 15:"General chatbots can already do tax work",13:"A 2025 study found GPT-3.5 and GPT-4 answered common tax questions correctly only 39% to 47% of the time, so specialist tools still matter",
 0:"Only small businesses buy AI accounting",16:"Rillet serves nearly 1,000 customers including listed companies, and Fieldguide is used by half of the top 100 US accounting firms"}})
add("ed016",{"status":"ok","title":"What are some common myths about AI accounting?","page":"2/2","note":N15,
 "t":{9:"Investors have lost interest in accounting",7:"Basis and Rillet both raised $100M at valuations of $1B or more in 2026, and Blue J announced a $176M Series E for tax AI in November",
 12:"Incumbents leave no room for new startups",10:"QuickBooks added its own Accounting Agent in 2025, yet Rillet grew from 100 customers at the end of 2024 to nearly 1,000 in late 2026",
 15:"Accounting firms are too slow to adopt AI",13:"Firms using AI for tax research rose from 33% to 60% of those surveyed in one year, and 68% of surveyed firms use AI in their software weekly",
 0:"AI is only useful for typing in invoices",16:"Basis agents prepare journal entries and tax workbooks, and DataSnipper's Alwin runs multi-step audit work with each output traced to evidence"}})
add("ed017",{"status":"ok","title":"How mature is AI accounting as a market?","score":60,
 "text":"The market is real because firms and finance teams pay for AI tools every month, Blue J is used by more than 6,500 organizations and Rillet by nearly 1,000 firms. The score is not higher because accountants must still check the work, only 18% of surveyed firms have reached mature adoption, and Bench and Botkeeper both shut down.",
 "note":["We rate market maturity with an internal score of products on sale, paying clients, big buyers and funding.","We set 60/100 because firms pay for proven tools, but most still use AI under close human review."]})
add("ed018",{"status":"ok","title":"How can we categorize companies of the AI accounting market?","page":"1/3",
 "note":"We use the eight solution groups of our company database, merged into six, from AI bookkeeping to copilots for accounting firms.",
 "t":{25:"Here, we categorize by type of solution"},"categories":[
 {"label":"AI\nBOOKKEEPING","description":"AI-native ledgers and services that keep a company's books up to date","e":"🧾"},
 {"label":"MONTH-END\nCLOSE","description":"Tools that reconcile accounts and close the books faster each month","e":"📅"},
 {"label":"BILLS AND\nINVOICES","description":"AI that reads supplier bills, chases invoices and matches cash","e":"💵"},
 {"label":"AUDIT AND\nCOMPLIANCE","description":"AI that checks evidence, tests controls and flags errors for auditors","e":"🔍"},
 {"label":"TAX\nAI","description":"Software that prepares returns, researches rules and files sales tax","e":"🧮"},
 {"label":"ACCOUNTING\nCOPILOTS","description":"Agents and workflow tools that help accounting firms do client work","e":"🤖"}]})
add("ed019",{"status":"ok","title":"How can we categorize companies of the AI accounting market?","page":"2/3",
 "note":"We also categorize by buyer because a freelancer, an accounting firm and a public company need very different proof, prices and controls.",
 "t":{25:"Here, we categorize by the type of buyer"},"categories":[
 {"label":"SMALL\nBUSINESSES","description":"Owners and freelancers who want their books kept without an accountant","e":"🏠"},
 {"label":"ACCOUNTING\nFIRMS","description":"Firms that keep books and file taxes for hundreds of client companies","e":"💼"},
 {"label":"MID-MARKET\nTEAMS","description":"Finance teams of growing companies that outgrow their first ledger","e":"📈"},
 {"label":"ENTERPRISE\nFINANCE","description":"Large finance teams that close many entities under audit and controls","e":"🏢"},
 {"label":"AUDIT\nFIRMS","description":"Auditors who test evidence and controls before they sign an opinion","e":"🔍"},
 {"label":"TAX\nPREPARERS","description":"Tax professionals who research rules and prepare returns each season","e":"🧮"}]})
add("ed020",{"status":"ok","title":"How can we categorize companies of the AI accounting market?","page":"3/3",
 "note":"A third useful lens is the business model, because a ledger plan, a done-for-you service and a fee per return earn money very differently.",
 "t":{25:"Here, we categorize by business model"},"categories":[
 {"label":"MONTHLY\nPLANS","description":"Software fees per company or user, paid every month or every year","e":"💳"},
 {"label":"USAGE\nPRICING","description":"Fees per invoice, transaction or entity that the AI processes","e":"📊"},
 {"label":"SERVICE\nBUNDLES","description":"Books done for you by software plus a team that checks the work","e":"🤝"},
 {"label":"FIRM\nLICENSES","description":"Licenses sold to accounting firms per seat, client or engagement","e":"💼"},
 {"label":"PER-RETURN\nFEES","description":"A fee for each tax return or filing that the software prepares","e":"📄"},
 {"label":"EMBEDDED\nREVENUE","description":"Accounting AI sold inside banks, payroll or payment platforms","e":"🔌"}]})
add("ed021",{"status":"ok","title":"What do top companies do in this market?",
 "note":"Other companies could also make the top eight. We chose startups with the most customers, funding or reported growth to show the range of the market.",
 "t":{8:"RILLET",7:"Its AI-native ledger serves nearly 1,000 companies, and it raised $100M at a $1B value",
 10:"FIELDGUIDE",9:"Its AI audit platform is used by half of the top 100 US accounting firms",
 12:"BASIS",11:"Its agents prepare entries for firms, and it raised $100M at over a $1B value",
 14:"NUMERIC",13:"Its close software matches over 90% of cash automatically for clients",
 16:"CAMPFIRE",15:"Its AI ledger replaced older systems, and its revenue grew tenfold in 2025",
 18:"BLUE J",17:"Its tax research AI is used by more than 6,500 organizations",
 20:"FLOQAST",19:"Its close management software reached a $1.6B valuation with a $100M round in 2024",
 22:"NUMERAL",21:"Its AI sales tax software raised a $100M Series C round in 2026"}})
add("ed022",{"status":"ok","title":"What is rare and that people happily pay for in this market?",
 "note":"We looked at funding rounds, customer counts, deals and audit guidance to find the capabilities that look truly scarce and valuable.",
 "t":{6:"🔗\nEvidence links, so every AI entry can be traced back to its source document",
 7:"⚖️\nAuditor acceptance, because books that auditors reject have no value at all",
 8:"🔒\nSecurity reviews passed, such as SOC 2, before any client data is shared",
 9:"🧠\nAccounting judgment built into agents, not just a fast general chatbot",
 10:"🔌\nLinks to every ledger and bank feed, so firms keep the tools they already use",
 11:"👥\nTrust of large firms, whose adoption convinces thousands of smaller ones",
 12:"🧮\nTax rules for many places, kept up to date as laws change each year",
 13:"⏱️\nA fast switch from the old ledger, without months of manual migration work"}})
add("ed023",{"status":"ok","title":"Which AI accounting truths have flipped?",
 "note":"These are market shifts we see in recent studies, deals and company results. They are not formal industry rules, but they come back across the evidence.",
 "t":{6:"Machine learning used to only suggest account codes",8:"Now agents write journal entries inside the ledger for people to approve",
 10:"Auditors used to have no clear rules for using AI",12:"Now the UK regulator has guidance for generative and agentic AI",
 14:"The close used to start only after month end",16:"Now continuous close systems reconcile records as they arrive",
 18:"New ledgers used to sell only to tiny startups",20:"Now Rillet serves listed companies among nearly 1,000 customers",
 22:"AI answers used to come with no proof of source",24:"Now DataSnipper and Filed link each figure to the source document",
 26:"Bookkeeping startups used to hide people behind automation",28:"Now Bench and Botkeeper show that human work must be priced in from day one"}})
NT=["We kept the milestones that most changed the products, the money and the big players of the market","There is no official timeline, and another analyst could reasonably pick a few different milestones here"]
add("ed024",{"status":"ok","title":"What has changed (very) recently?","page":"1/2","items":[
 {"d":"SINCE 2024","t":"DataSnipper raised $100M at a $1B valuation in February 2024 after more than doubling its revenue and customers, proving that AI for audit work can scale."},
 {"d":"SINCE 2024","t":"Bench shut its platform in December 2024, leaving thousands of businesses without access to their books, then was sold to Employer.com days later."},
 {"d":"SINCE 2025","t":"QuickBooks added an Accounting Agent in July 2025 that keeps the books and flags items for approval, putting AI in front of millions of small businesses."},
 {"d":"SINCE 2025","t":"Thomson Reuters bought Additive in September 2025 to read complex tax documents with AI, and launched agents for automated 1040 tax preparation in November."},
 {"d":"SINCE 2026","t":"Basis raised $100M at a valuation above $1B in February 2026 for agents that prepare journal entries, reconciliations and tax workbooks for accounting firms."},
 {"d":"SINCE 2026","t":"Botkeeper announced in February 2026 that it was closing its AI bookkeeping business, after consolidation hit its largest accounting firm clients."}],"note":NT})
add("ed025",{"status":"ok","title":"What has changed (very) recently?","page":"2/2","items":[
 {"d":"SINCE 2026","t":"The UK audit regulator published guidance in March 2026 for audit firms that use generative and agentic AI, keeping final responsibility with the human auditor."},
 {"d":"SINCE 2026","t":"Fonoa raised $110M in May 2026 and bought PwC's indirect tax platform, building an AI tax system for companies that sell in many countries."},
 {"d":"SINCE 2026","t":"Rillet raised $100M at a $1B valuation in August 2026, then reported nearly 1,000 customers in 75 countries as it opened a London office."},
 {"d":"SINCE 2026","t":"Intuit agreed in October 2026 to buy Sequence, adding AI agents for revenue recognition and complex billing to its accounting platform."},
 {"d":"SINCE 2026","t":"Digits released Write MCP in October 2026, letting outside AI agents change the ledger while closed accounting periods stay locked against edits."},
 {"d":"SINCE 2026","t":"Blue J announced a $176M Series E in November 2026, about $80M of it new money, after its recurring revenue grew 165% in 15 months."}],"note":NT})
open("/home/claude/nmp-decks/decks/ai-accounting/research/77-ai-accounting-deck-01-market-definition-results-research-2026-11-29.md","w").write("\n".join(out))
