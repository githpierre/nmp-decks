import yaml
out=["# AI accounting, chapter 06 Value creation (evergreen, written by Claude, 29 Nov 2026)\n"]
def add(i,d): out.append(f"### {i}\n```yaml\n"+yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=1000)+"```\n")
L={7:"RECEIPT SCANS",9:"BANK FEEDS",11:"E-INVOICES",13:"CLOUD LEDGERS",15:"EXPENSE APPS",17:"TAX FORMS",19:"RULE MATCHING",21:"CHATBOTS"}
add("ed101",{"status":"ok","title":"What's commoditized today in the market?",
 "note":"We identified tools that are now broadly available and offered by many companies. They remain necessary, but value is shifting to agents that close the books, proof that auditors accept and deep tax rules.",
 "t":{**L,6:"Phone apps that read a receipt photo and pull out its date, amount and seller",8:"Daily links that pull each bank transaction into the books, in most ledgers",
 10:"Invoices in a standard digital format, now required in many countries",12:"Online ledgers for small firms sold by many vendors at low monthly prices",
 14:"Apps that collect card spending and receipts, often free with a company card",16:"Software that fills in standard tax forms, sold by many vendors at low prices",
 18:"Fixed rules that match bank lines to invoices when amounts and dates are the same",20:"General AI chatbots that answer basic accounting questions for free"}})
add("ed102",{"status":"ok","title":"Why has it become commoditized?",
 "note":"We see commoditization where tools are easy to copy, bundled by big ledgers or required by law. New value therefore comes from tools that do the judgment work and leave proof behind.",
 "t":{**L,6:"Because OCR is now a cheap cloud service that any app can plug in",8:"Because Plaid and open banking rules give the same data to every app",
 10:"Because governments set one format that every vendor has to support",12:"Because QuickBooks, Xero and Sage compete hard on monthly price",
 14:"Because Ramp and Brex give these apps away to sell company cards",16:"Because tax forms are public and every vendor fills the same boxes",
 18:"Because the logic is simple and every ledger already includes it",20:"Because big AI firms give their chatbots away to win new users"}})
add("ed103",{"status":"ok","title":"Where is value created today?","page":"1/2",
 "note":"We derived these elements from the companies that won paying firms, funding and deals, and from recent audit guidance. The strongest value today sits in AI that does the work and proves it.",
 "t":{9:"CLOSING\nAGENTS",7:"AI that prepares entries, matches and closes the month, so accountants only review and approve",
 12:"PROOF FOR\nAUDITORS",10:"Every AI figure linked to its source document, so auditors accept books without redoing work",
 17:"DEEP TAX\nRULES",15:"Tax engines that cover thousands of places and update rules as laws change every year"}})
add("ed104",{"status":"ok","title":"Where is value created today?","page":"2/2",
 "note":"We derived these elements from recent funding rounds, results and deals. Value is increasingly created by fast switching, trust from large firms, and data that improves over many closes.",
 "t":{9:"FAST\nSWITCHING",7:"Moving a company off its old ledger in weeks, with history and rules kept intact",
 12:"TRUST OF\nBIG FIRMS",10:"Adoption by top accounting and audit firms, which convinces thousands of smaller ones",
 17:"YEARS OF\nCLOSE DATA",15:"Data from many closes and clients that makes each new suggestion more accurate"}})
S=[("AI BOOKKEEPING","AI bookkeeping","AI-native ledgers and services that keep a company's books up to date",
 [("SMALL\nBUSINESSES","They are owners who want their books kept every week without sorting receipts and bank lines in the evening"),
  ("SOLO\nFREELANCERS","They are self-employed people who need to know what tax to set aside and want invoices sent without effort"),
  ("YOUNG\nSTARTUPS","They are young companies that need clean books from day one to report to investors and prepare for a raise"),
  ("CPA\nFIRMS","They are firms that keep books for many small clients and want to serve more of them with the same staff"),
  ("FINTECH\nLENDERS","They are banks and fintech lenders that need recent and accurate books before they lend to a small firm")],
 "A shop owner links the bank and card accounts once. The AI codes every transaction each day, asks only about the odd ones, and at month end the owner sees the real profit, while the accountant files the taxes in a few hours.",
 "The owner drops a box of receipts at the bookkeeper every quarter. The books are always months late, a tax deadline is missed, the bank refuses a loan for lack of numbers, and the owner never knows the real profit.",
 {9:"🔍\nAn owner links the bank accounts",7:"🤖\nThe AI codes every transaction",6:"📊\nOdd items go to a person to check",8:"💳\nThe owner pays a monthly plan",13:"🔁\nThe books stay current all year",11:"💼\nThe accountant files taxes faster",10:"📈\nThe AI learns each owner's habits",12:"✅\nThe owner sees real profit"}),
("MONTH-END CLOSE","Month-end close","Tools that reconcile accounts and close the books faster each month",
 [("CLOSE\nLEADS","They are controllers who run the close each month and need every account matched before the deadline"),
  ("FINANCE\nHEADS","They are finance chiefs who need clean numbers in days to report to the board, investors or the market"),
  ("SHARED\nSERVICES","They are central finance teams that close dozens of entities in many countries on the same calendar"),
  ("AUDIT\nTEAMS","They are auditors who need each match and entry linked to its evidence so their checks go faster"),
  ("SAAS\nCOMPANIES","They are software firms with many small invoices and complex revenue rules that slow every close")],
 "A controller opens the close dashboard on the first day of the month. The AI has already matched most cash and drafted the accruals, the team reviews the flagged items, and the books are closed in four days instead of twelve.",
 "The team exports data from five systems into spreadsheets. Matches break when one file changes, staff work late every month, a wrong entry is found by the auditor months later, and the board waits for its numbers.",
 {9:"🔍\nA team tests the tool on one entity",7:"🔗\nBanks and ledgers are connected",6:"📊\nThe AI matches and flags items",8:"💳\nThe company pays a yearly license",13:"🔁\nMore entities join each quarter",11:"⚖️\nAuditors rely on the clean trail",10:"📈\nMatching improves with each close",12:"✅\nThe close takes days, not weeks"}),
("BILLS AND INVOICES","Bills and invoices","AI that reads supplier bills, chases invoices and matches cash",
 [("PAYABLES\nTEAMS","They are teams that receive thousands of supplier bills a month and must read, approve and pay each one"),
  ("RECEIVABLES\nTEAMS","They are teams that send invoices and chase late customers to bring cash in before the end of the month"),
  ("PROCUREMENT\nLEADS","They are buyers who need every bill matched to its purchase order and to the goods that were received"),
  ("FINANCE\nCHIEFS","They are finance chiefs who want to pay on time, avoid duplicate payments and collect cash faster"),
  ("KEY\nSUPPLIERS","They are the suppliers of these firms, who want to be paid on time without sending reminders by email")],
 "A supplier emails a bill as a PDF. The AI reads it, matches it to the order and the delivery, sends it to the right manager for one click, and the payment goes out on the due date, while late customers get polite reminders automatically.",
 "Bills arrive in shared inboxes and get typed in by hand. One is paid twice, another sits unapproved for weeks, a key supplier stops shipping, and the team spends its days chasing customers who forgot to pay.",
 {9:"🔍\nA team routes its bills to the AI",7:"🧾\nThe AI reads and codes each bill",6:"📊\nBills are matched to the orders",8:"💳\nThe firm pays per bill or a plan",13:"🔁\nMore bill types and entities join",11:"🤝\nSuppliers get paid on time",10:"📈\nReading improves with more bills",12:"✅\nCustomers pay their bills faster"}),
("AUDIT AND COMPLIANCE","Audit and compliance","AI that checks evidence, tests controls and flags errors for auditors",
 [("AUDIT\nFIRMS","They are accounting firms that sign audit opinions and need to test more evidence in less time each season"),
  ("AUDIT\nSTAFF","They are junior auditors who spend busy season ticking documents and want AI to do the first pass"),
  ("INTERNAL\nAUDIT","They are internal audit teams that test the controls of their own company before the outside auditors arrive"),
  ("CONTROLS\nTEAMS","They are teams that must show each year that the company's financial controls work as they should"),
  ("REGULATED\nFIRMS","They are banks, insurers and listed firms that face strict rules on how their numbers are checked")],
 "An audit team loads the client's ledger and documents at the start of the job. The AI checks every invoice against the books, flags a few odd entries, links each test to its evidence, and the partner signs the opinion two weeks earlier.",
 "The team checks a small sample of invoices by hand in busy season. Staff work every weekend, an error outside the sample is missed, the regulator questions the file, and the firm loses the client at renewal.",
 {9:"🔍\nA firm tests AI on one audit job",7:"📄\nThe AI checks all the documents",6:"📊\nOdd entries are flagged for review",8:"💳\nThe firm pays per seat or per job",13:"🔁\nMore audit jobs use the tool",11:"⚖️\nRegulators accept the method",10:"📈\nChecks improve with more audits",12:"✅\nAudits finish weeks earlier"}),
("TAX AI","Tax AI","Software that prepares returns, researches rules and files sales tax",
 [("TAX\nPREPARERS","They are professionals who prepare hundreds of returns in a few months and want AI to draft each one"),
  ("TAX\nADVISERS","They are advisers who research complex questions for clients and need answers that cite the right rules"),
  ("ONLINE\nSELLERS","They are e-commerce firms that sell into many states and countries and must collect the right sales tax"),
  ("CORPORATE\nTAX TEAMS","They are tax teams of large firms that file in many countries as rules and rates keep changing"),
  ("ACCOUNTING\nFIRMS","They are firms whose tax season brings huge peaks of work and who want to serve more clients each year")],
 "A tax preparer uploads a client's documents. The AI reads each form, drafts the return with every figure linked to its source, answers a tricky question with the right rule cited, and the preparer reviews and files it in an hour.",
 "The preparer types figures from dozens of forms by hand at the peak of the season. A rule change is missed, the return has to be amended, the client pays a penalty, and the firm turns away new clients for lack of time.",
 {9:"🔍\nA firm tests AI in one tax season",7:"🧮\nThe AI drafts returns and answers",6:"📊\nEach figure links to its source",8:"💳\nThe firm pays per return or seat",13:"🔁\nMore preparers use it each season",11:"👥\nClients get their returns faster",10:"📈\nAnswers improve as rules update",12:"✅\nThe firm serves more clients"}),
("ACCOUNTING COPILOTS","Accounting copilots","Agents and workflow tools that help accounting firms do client work",
 [("FIRM\nPARTNERS","They are owners of accounting firms who want to grow the client base without hiring the same number of staff"),
  ("STAFF\nACCOUNTANTS","They are accountants who want agents to prepare entries and workpapers so they can focus on review"),
  ("ADVISORY\nTEAMS","They are teams that give clients advice on cash, tax and growth and need numbers ready in minutes"),
  ("FIRM\nNETWORKS","They are groups of firms bought by private equity that need the same tools and quality across offices"),
  ("CLIENT\nOWNERS","They are the business owners served by these firms, who want quick answers and reports during the month")],
 "A staff accountant asks the copilot to prepare a client's monthly workpapers. The agent pulls the ledger, drafts the entries and notes, flags two items to check, and the accountant reviews everything and sends it to the client the same day.",
 "The accountant copies figures between the ledger, spreadsheets and email for each client. Work piles up at month end, a client waits weeks for a simple answer, and the firm turns down new work because it cannot hire.",
 {9:"🔍\nA firm tests agents on a few clients",7:"🤖\nAgents prepare entries and papers",6:"📊\nAccountants review every result",8:"💳\nThe firm pays per seat or client",13:"🔁\nMore clients move onto the agents",11:"🤝\nClients get answers faster",10:"📈\nAgents learn each firm's methods",12:"✅\nThe firm grows without new hires"})]
for k,(cap,name,desc,users,good,bad,flow) in enumerate(S,1):
    add(f"ed106-s{k}",{"status":"ok","t":{6:"VALUE CREATION",3:cap,5:desc}})
    t={21:cap}
    for (lab,txt),kl,kt in zip(users,[5,8,11,14,17],[7,10,13,16,19]): t[kl]=lab; t[kt]=txt
    nm=name[0].lower()+name[1:] if not name.startswith("AI") else name
    add(f"ed107-s{k}",{"status":"ok","title":"Who needs it the most?","note":f"We focus on five groups where {nm} creates the clearest value today. These are priority use cases, not a full list of clients.","t":t})
    add(f"ed108-s{k}",{"status":"ok","title":"What does \"maximum customer value\" look like in practice?","t":{5:cap,10:"EXCEPTIONAL CUSTOMER EXPERIENCE",7:good,12:"VS",9:"BAD CUSTOMER EXPERIENCE",6:bad}})
    add(f"ed109-s{k}",{"status":"ok","title":"How does the money flow in this case?","t":{14:cap,**flow}})
open("/home/claude/nmp-decks/decks/ai-accounting/research/77-ai-accounting-deck-06-value-creation-results-research-2026-11-29.md","w").write("\n".join(out))
