import yaml
out=["# AI accounting, chapter 04 Pain points (evergreen, written by Claude, 29 Nov 2026)\n"]
def add(i,d):
    out.append(f"### {i}\n```yaml\n"+yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=1000)+"```\n")

add("ed054",{"status":"ok","title":"What are the pain points of yesterday vs. today?",
 "note":"We grouped the market into phases: desktop ledgers, the move to the cloud, the first AI bookkeeping wave and today's agents. We used firm surveys, filings and company news.",
 "t":{6:"2000 - 2014\nBooks lived in desktop software and spreadsheets, and accountants typed every bill, receipt and bank line by hand",
 7:"2015 - 2021\nCloud ledgers and bank feeds spread, but matching, coding and the month-end close still needed long hours of manual work",
 8:"2022 - 2024\nAccountants grew scarce, early AI bookkeeping startups struggled to scale, and Bench shut down after burning $135M",
 9:"TODAY\nAgents now prepare entries, matches and returns, but firms still need proof that every AI figure is right and traceable",
 10:"?\nFirms and finance teams will need agents that close the books on their own and leave a clean trail that auditors accept"}})
add("ed055",{"status":"ok","title":"Which old problems are now behind us?",
 "note":"We treat these as problems that new products have removed for many firms and finance teams. They do not mean that every company has adopted these tools yet.",
 "t":{5:"Every supplier bill had to be typed into the books line by line",7:"AI now reads bills and receipts and posts them to the right account for people to approve",
 8:"Bank lines had to be matched to invoices one by one each month",10:"Numeric clients now match more than 90% of their cash transactions automatically",
 11:"Tax research meant long hours in rulebooks and paid databases",13:"Blue J now answers tax questions for more than 6,500 organizations in seconds",
 14:"Auditors had to check samples because they had no time for all",16:"Fieldguide and DataSnipper now let auditors test far more documents with AI",
 17:"Moving to a new ledger took months of manual data migration",19:"Rillet and Campfire now move companies off older systems in a matter of weeks",
 20:"Sales tax rules in thousands of places were tracked by hand",22:"Numeral and Fonoa now calculate and file sales tax across many places automatically"}})
add("ed056",{"status":"ok","title":"What problems do all players face?","page":"1/2",
 "note":"We kept the problems that come back in firm surveys, audit guidance and vendor reviews. We skipped generic startup issues and focused on building accounting AI.",
 "t":{25:"AI can make\nwrong entries",23:"You need human\nreview",8:"Books must match\nthe evidence",6:"You need source\nlinks",
 29:"Tax rules change\nevery year",27:"You need fresh\nrule data",12:"Ledgers use many\nformats",10:"You need open\nlinks",
 33:"Client data is\nhighly private",31:"You need strong\nsecurity",16:"Each firm works\nits own way",14:"You need flexible\nsetups",
 37:"Auditors must\naccept results",35:"You need clear\ntrails",20:"Errors carry\nlegal risk",18:"You need tested\ncontrols"}})
add("ed057",{"status":"ok","title":"What problems do all players face?","page":"2/2",
 "note":"We separated the problems of building tools from those of selling them. The second set matters once a tool works, because trust, switching costs, incumbents and investors still decide who wins.",
 "t":{25:"Firms are slow\nto switch",23:"You need easy\nmigration",8:"Incumbents add\ntheir own AI",6:"You need a clear\nedge",
 29:"Buyers ask for\nsecurity audits",27:"You need SOC 2\nearly",12:"Busy season\nblocks pilots",10:"You need fast\nonboarding",
 33:"Human work hides\nin the margin",31:"You need honest\npricing",16:"Investors want\nprofits",14:"You need steady\nrevenue",
 37:"Firms merge\nand churn",35:"You need many\nclients",20:"Big players buy\nthe leaders",18:"You need strong\npartners"}})
add("ed059",{"status":"ok","title":"Which problems are startups going after?",
 "t":{16:"Manual\nentry",11:"Staff\nshortage",14:"Slow\nclose",
 21:"Pain points change sharply by buyer.\n\nBroad statements quickly mislead.\nSo we split small firms, accounting firms, mid-market teams, enterprise teams and audit firms into five groups first.",
 13:"Tax\nrules",12:"Audit\nrisk",15:"Data\nprivacy",18:"Tool\nsprawl",19:"Busy\nseason"}})
add("ed060",{"status":"ok","title":"How will we proceed?",
 "note":"We break the market down before scoring because the same tool creates very different value and risk for a freelancer, an accounting firm or a public company.",
 "t":{9:"😣\nPAIN POINTS\n\nWe list each group's main pains and score them to rank them.",
 6:"🎯\nGOAL\n\nFind the pains that matter most in AI accounting, and who feels them most.",
 7:"🏷️\nCATEGORIES\n\nWe split the market by buyer, because who pays and what they need differ.",
 8:"👥\nSEGMENTS\n\nFor each buyer, we list the people who decide, pay, use and check the tools."}})
SEG=[("SMALL BUSINESSES","Small businesses","SMALL\nBUSINESSES","Owners and freelancers who keep their own books or pay a bookkeeper a few hours a month","Owners and freelancers who keep their own books\nor pay a bookkeeper a few hours a month"),
("ACCOUNTING AND TAX FIRMS","Accounting and tax firms","ACCOUNTING AND\nTAX FIRMS","Firms that keep the books, close the months and file the taxes of many client companies","Firms that keep the books, close the months and\nfile the taxes of many client companies"),
("MID-MARKET FINANCE TEAMS","Mid-market finance teams","MID-MARKET\nFINANCE TEAMS","Small finance teams in startups and growing firms that close the books and report to investors","Small finance teams in startups and growing firms\nthat close the books and report to investors"),
("ENTERPRISE FINANCE TEAMS","Enterprise finance teams","ENTERPRISE\nFINANCE TEAMS","Large finance teams that close many entities each month under strict audit and controls","Large finance teams that close many entities each\nmonth under strict audit and controls"),
("AUDIT FIRMS","Audit firms","AUDIT\nFIRMS","Audit firms and teams that test evidence and controls before they sign an audit opinion","Audit firms and teams that test evidence and\ncontrols before they sign an audit opinion")]
add("ed061",{"status":"ok","title":"Which categories will we use?",
 "note":"We split the market into five types of buyer. They differ enough in who pays, what proof they need and how they buy to score their pain points separately.",
 "t":{7:SEG[0][2],9:SEG[1][2],11:SEG[2][2],13:SEG[3][2],15:SEG[4][2],6:SEG[0][3],8:SEG[1][3],10:SEG[2][3],12:SEG[3][3],14:SEG[4][3],17:"",16:""},"holes_ok":True})
ROLES=[
 [("BUSINESS\nOWNERS","💰","They need their books kept up to date without spending evenings on receipts and bank lines"),
  ("SOLO\nFREELANCERS","💻","They need to set aside the right amount of tax and send invoices without hiring anyone"),
  ("HIRED\nBOOKKEEPERS","🧾","They need to serve more small clients a month without typing every bill and receipt"),
  ("OUTSIDE\nACCOUNTANTS","💼","They need clean books from the client at year end so the tax return is fast to prepare"),
  ("BANKS AND\nLENDERS","🏦","They need accurate and recent numbers before they lend to a small business or extend credit")],
 [("FIRM\nPARTNERS","💼","They need to serve more clients with the same staff as accountants become harder to hire"),
  ("STAFF\nACCOUNTANTS","🧮","They need to stop typing and matching by hand so they can spend time on review and advice"),
  ("TAX\nPREPARERS","📄","They need returns drafted fast in busy season, with every figure linked to its source"),
  ("FIRM IT\nLEADS","🔒","They need tools that pass security reviews and keep each client's data private and separate"),
  ("CLIENT\nOWNERS","🤝","They need answers and reports from the firm quickly, not weeks after the month has ended")],
 [("FINANCE\nHEADS","📊","They need the books closed in days so they can report clean numbers to the board and investors"),
  ("CLOSE\nCONTROLLERS","📅","They need every account matched and checked before the close without long nights each month"),
  ("PAYABLES\nLEADS","💵","They need supplier bills read, approved and paid on time without chasing people by email"),
  ("STARTUP\nFOUNDERS","🚀","They need to see cash and burn any day of the month, not only after the books are closed"),
  ("OUTSIDE\nAUDITORS","🔍","They need books with clean evidence so the first audit before a raise goes smoothly")],
 [("FINANCE\nCHIEFS","🏢","They need a faster close and lower costs while they keep full control over the numbers"),
  ("CLOSE\nTEAMS","📅","They need to match millions of records across many entities, banks and systems each month"),
  ("TAX\nTEAMS","🧮","They need to track and file taxes in many countries as rules and rates keep changing"),
  ("CONTROLS\nTEAMS","🛡️","They need every AI step logged and approved so the controls pass the audit each year"),
  ("FINANCE IT\nTEAMS","⚙️","They need AI that links to the old ledgers and systems already in place without a rebuild")],
 [("AUDIT\nPARTNERS","⚖️","They need to sign each opinion with confidence while staying responsible for any AI work"),
  ("AUDIT\nSTAFF","🔍","They need to check thousands of documents in busy season without late nights and errors"),
  ("QUALITY\nTEAMS","✅","They need proof that each AI check followed the rules and can be repeated on request"),
  ("AUDIT\nREGULATORS","📋","They need audit firms to show how they use AI and who stays responsible for the result"),
  ("AUDIT\nCLIENTS","🏢","They need a faster audit with fewer requests for documents and fewer rounds of questions")]]
PAINS=[
 ["They spend evenings sorting receipts and bank lines","They cannot afford to hire a full-time accountant","They miss tax deadlines and pay late fees for it","They do not know their real profit each month","They mix personal and business spending in one account","They fear that AI makes mistakes in their books","They lost access to their books when Bench shut down"],
 ["They cannot hire enough trained accountants anymore","They lose hours typing and matching client data","They face huge peaks of work every tax season","They must keep up with tax rules every year","They must keep client data safe and separate","They see clients push back on fees billed by the hour","They must check every AI result before it ships"],
 ["They take two weeks or more to close each month","They match cash and invoices in big spreadsheets","They outgrow their first ledger as they scale","They chase approvals for supplier bills by email","They need clean books before a funding round","They track revenue rules on complex contracts","They run too many tools that do not link well"],
 ["They close many entities on old ledger systems","They match millions of records across systems monthly","They must log every close step for the auditors","They file taxes in many countries each year","They face cost cuts while the work keeps growing","They must prove that AI follows internal controls","They wait months for IT to connect new tools"],
 ["They check thousands of client documents by hand","They test only small samples for lack of staff time","They face deep staff shortages in busy season","They stay responsible for any AI mistake made","They must document how they use each AI tool","They face pressure on audit fees from clients","They need to read client data from many ledgers"]]
ROWS=[
 [("Owners spend evenings sorting receipts and bank lines",[3,3,2,1,1],"CRITICAL"),("A full-time accountant costs too much for a small firm",[3,2,1,1,1],"CRITICAL"),("Missed tax deadlines lead to late fees and penalties",[3,3,1,3,1],"MAJOR"),("Owners do not know their real profit at each month end",[3,2,1,1,3],"MAJOR"),("Personal and business spending get mixed in the books",[2,3,3,3,2],"HIGH"),("Owners fear that AI puts hidden mistakes in their books",[3,2,2,3,2],"HIGH"),("Bookkeeping services can shut down and lock the books",[3,2,2,2,1],"MAJOR")],
 [("Firms cannot hire enough trained accountants anymore",[3,1,1,1,1],"CRITICAL"),("Staff lose long hours typing and matching client data",[3,3,2,1,2],"CRITICAL"),("Tax season brings huge peaks of work every single year",[3,3,3,1,2],"MAJOR"),("Tax rules change and must be tracked again every year",[2,3,3,1,1],"HIGH"),("Client data must stay private and kept fully separate",[3,2,1,3,3],"MAJOR"),("Clients push back more and more on fees billed by the hour",[3,1,1,1,3],"HIGH"),("Every AI result must be checked before it goes to clients",[3,3,3,2,1],"MAJOR")],
 [("Each month still takes two weeks or more to close the books",[3,3,1,2,2],"CRITICAL"),("Cash and invoices are still matched in big spreadsheets",[2,3,2,1,2],"CRITICAL"),("Teams outgrow their first ledger as the company scales up",[3,3,1,2,1],"MAJOR"),("Approvals of supplier bills get stuck in long email chains",[1,2,3,2,1],"HIGH"),("Books must be clean and checked before each funding round",[3,2,1,3,3],"MAJOR"),("Revenue rules on complex contracts are hard to track",[3,3,1,1,3],"HIGH"),("Too many finance tools do not link well with each other",[2,3,3,2,1],"HIGH")],
 [("Many entities still close their books on old ledger systems",[3,3,2,1,3],"CRITICAL"),("Millions of records must be matched across systems monthly",[2,3,1,1,2],"CRITICAL"),("Every close step must be logged and kept for the auditors",[2,3,2,3,1],"MAJOR"),("Taxes must be filed in many countries with different rules",[3,1,3,2,1],"MAJOR"),("Finance budgets are cut while the work keeps on growing",[3,3,3,1,3],"HIGH"),("Every AI step must be shown to follow internal controls",[3,2,2,3,3],"MAJOR"),("IT takes months to connect any new finance tool to the ledger",[2,2,1,1,3],"HIGH")],
 [("Staff still check thousands of client documents by hand",[2,3,2,1,2],"CRITICAL"),("Lack of staff time forces tests on small samples only",[3,3,3,2,1],"MAJOR"),("Staff shortages hit hardest in the busy audit season",[3,3,1,1,2],"CRITICAL"),("Partners stay legally responsible for any AI mistake",[3,2,3,3,1],"MAJOR"),("Firms must document how and where they use each AI tool",[2,2,3,3,1],"HIGH"),("Clients push audit fees down further year after year",[3,1,1,1,3],"HIGH"),("Client data must be read from many different ledgers",[2,3,2,1,2],"HIGH")]]
for k,(cap,name,_,_,intro) in enumerate(SEG,1):
    add(f"ed062-s{k}",{"status":"ok","t":{6:"PAIN POINTS",3:cap,5:intro}})
    R=ROLES[k-1]; t={27:cap}
    for (lab,ic,txt),kl,ki,kt in zip(R,[5,8,11,14,17],[20,21,22,23,24],[7,10,13,16,19]): t[kl]=lab; t[ki]=ic; t[kt]=txt
    add(f"ed063-s{k}",{"status":"ok","title":"Who needs AI accounting?","note":"We focus on the five groups inside these buyers that choose, pay for, use and check accounting tools.","t":t})
    t={13:cap}; t.update({14+i:p for i,p in enumerate(PAINS[k-1])})
    add(f"ed064-s{k}",{"status":"ok","title":"What are these customers' strongest pain points?","note":"We prioritized problems that recur in firm surveys, audit guidance, company results and reviews of accounting tools.","t":t})
    add(f"ed065-s{k}",{"status":"ok","title":"Which pains deserve attention first?","subtitle":name,"icons":[r[1] for r in R],
      "rows":[{"pain":p,"s":s,"p":pr} for p,s,pr in ROWS[k-1]],
      "note":["Every stakeholder is different, and this table is a simplified view based on reports and studies","It gives a starting point, not a checklist, so priorities should be checked with real buyers"]})
open("/home/claude/nmp-decks/decks/ai-accounting/research/77-ai-accounting-deck-04-pain-points-results-research-2026-11-29.md","w").write("\n".join(out))
