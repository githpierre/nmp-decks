import yaml
def blk(k,d): return f"### {k}\n```yaml\n"+yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=1000)+"```\n\n"
out="# Fraud Prevention, chapter 06 Value creation (evergreen, written by Claude, 3 Dec 2026)\n\n"
C=['FIXED RULES','IP CHECKS','CARD CHECKS','SMS CODES','ID SCANS','BLOCK LISTS','BOT CAPTCHAS','OCR TOOLS']
out+=blk('ed101',{'status':'ok','title':"What's commoditized today in the market?",'note':'We identified tools and checks that are now cheap, standard or offered by many vendors. They remain useful, but value is shifting to shared data, behavior signals and deepfake detection.','t':{
7:C[0],9:C[1],11:C[2],13:C[3],15:C[4],17:C[5],19:C[6],21:C[7],
6:'If-then rules that block payments over a limit or from a risky country',
8:'Lookups that place an IP address and flag known proxies and VPNs',
10:'Address and card code checks that every processor runs for free',
12:'One-time codes sent by text message to confirm a login or a payment',
14:'Photo checks of a passport or license, sold by dozens of vendors per scan',
16:'Shared lists of stolen cards, bad emails and known fraud phone numbers',
18:'Puzzles that ask users to prove they are human before they log in',
20:'Software that reads text from documents, now built into every cloud'}})
out+=blk('ed102',{'status':'ok','title':'Why has it become commoditized?','note':'We see commoditization where checks became standard, free inside payment flows or easy to copy. New value therefore comes from shared data, behavior and live deepfake detection.','t':{
7:C[0],9:C[1],11:C[2],13:C[3],15:C[4],17:C[5],19:C[6],21:C[7],
6:'Because every vendor offers a rule builder and fraudsters learn the limits',
8:'Because IP data is sold by many providers and VPNs hide it easily',
10:'Because card networks and processors include them in every payment',
12:'Because SIM swaps and phishing kits now steal the codes in seconds',
14:'Because scan tools got cheap, and AI makes fake IDs that pass them',
16:'Because the same lists are shared across many vendors and banks',
18:'Because AI now solves most puzzles faster than people do it',
20:'Because cloud providers sell text reading for a fraction of a cent'}})
out+=blk('ed103',{'status':'ok','title':'Where is value created today?','page':'1/2','note':'We derived these elements from the companies that won funding, deals and big clients in 2025 and 2026. The strongest value today sits in shared data, behavior signals and live deepfake detection.','t':{
9:'SHARED\nDATA',7:'Signals pooled across many banks and stores, so a fraudster seen once is blocked everywhere',
12:'BEHAVIOR\nSIGNALS',10:'How people type, swipe and move, which shows a scam in progress even on a real device',
17:'DEEPFAKE\nDETECTION',15:'Live checks that tell a cloned voice or face from a real one during a call or a selfie'}})
out+=blk('ed104',{'status':'ok','title':'Where is value created today?','page':'2/2','note':'We derived these elements from recent rounds, acquisitions and new rules. Value is increasingly created by AI analysts, agent checks and payment network partners.','t':{
9:'AI\nANALYSTS',7:'AI agents that review fraud alerts and write the case reports that analysts once wrote',
12:'AGENT\nCHECKS',10:'Tools that tell a shopper\'s own AI agent from a bot run by criminals at checkout',
17:'NETWORK\nPARTNERS',15:'Deals with Visa, Mastercard or big processors that put a startup\'s tool in every payment'}})
S=[
('FRAUD DECISIONING','Platforms that score each payment or login and decide in real time',
 [('BANK FRAUD\nTEAMS','They are bank teams that score card and transfer payments and want fewer false alarms to review each day'),
  ('FINTECH\nRISK','They are risk teams at neobanks and lenders that must decide in milliseconds while their user base grows fast'),
  ('PAYMENT\nPROCESSORS','They are processors that score payments for thousands of merchants and sell fraud tools as an extra service'),
  ('RISK\nOFFICERS','They are teams that must show regulators that fraud and scam controls work and are explained clearly'),
  ('DATA\nSCIENCE','They are data teams that build and tune fraud models and need clean signals and fast feedback on outcomes')],
 'A bank scores every card and transfer payment in a few milliseconds. Its analysts see far fewer false alarms, real customers are rarely blocked, and the bank shows the regulator exactly why each payment was stopped or approved.',
 'The bank buys a new fraud platform, but connecting it to old systems takes two years. Alerts pile up, good customers are blocked at the till, and the team goes back to its old rules while still paying the license.',
 ['📊\nThe bank sends each payment to the platform','🧠\nModels score it in milliseconds','⚖️\nRules approve, block or ask more','🔍\nAnalysts review the hard cases','📉\nFraud and false alarms both fall','💵\nThe bank pays a yearly license','📈\nThe fee grows with more payments','🔁\nNew products are sold on top']),
('PAYMENT FRAUD','Tools that stop card fraud and chargebacks on online orders',
 [('ONLINE\nRETAILERS','They are big online stores that want to approve more good orders while paying fewer chargebacks each month'),
  ('MARKET\nPLACES','They are marketplaces where buyers and sellers can both be fraudsters, and each dispute costs time and money'),
  ('TRAVEL\nSITES','They are airlines and travel sites hit by stolen cards, since tickets are easy to resell before the trip'),
  ('DIGITAL\nGOODS','They are game, gift card and app stores where stolen cards buy goods that can be resold within minutes'),
  ('PAYMENT\nLEADS','They are payment teams that want higher approval rates from banks and lower fees on every good order')],
 'A fashion retailer sends every order to a fraud vendor that approves it in a split second and guarantees it. The store ships more orders, pays no chargebacks on approved ones, and real shoppers never face extra checks.',
 'The store sets strict rules to cut chargebacks and blocks many real buyers at checkout. Sales fall, angry customers leave reviews, and fraudsters still get through with stolen cards that pass the simple checks.',
 ['🛒\nA shopper places an order','📡\nThe store sends order data','🧠\nThe vendor scores the order','✅\nIt approves and guarantees it','💳\nThe bank charges the card','🧾\nA chargeback arrives later','🛡️\nThe vendor pays the loss','💵\nThe store pays a fee per order']),
('ACCOUNT AND IDENTITY FRAUD','Device, behavior and identity signals that stop fake or stolen accounts',
 [('NEOBANKS','They are digital banks that open accounts in minutes and must stop synthetic identities and money mules early'),
  ('CRYPTO\nAPPS','They are exchanges and wallets where criminals open fake accounts to move money from scams and hacks'),
  ('GIG\nPLATFORMS','They are delivery, ride and freelance apps where fake or shared accounts abuse bonuses and payouts'),
  ('GAMING\nSITES','They are betting and gaming sites where bonus abuse and stolen accounts cost money every single day'),
  ('BANK\nAPPS','They are mobile banking teams that must spot a stranger taking over a real customer\'s login and app')],
 'A neobank checks each new user\'s device, behavior and identity in a few seconds. Real people open an account with no extra steps, fake and synthetic identities are stopped, and mule accounts are closed before money moves.',
 'The app adds a selfie check and asks every user for more documents. Real customers give up halfway, while fraud rings use AI-made faces and stolen data to pass, then use the new accounts to cash out scams.',
 ['📱\nA user starts to sign up','🧩\nDevice and behavior data flow','🔍\nIdentity data are checked','🧠\nA risk score is returned','✅\nGood users get in at once','🚫\nFake accounts are stopped','💵\nThe app pays per check made','🔁\nAccounts are watched for life']),
('DEEPFAKE AND DOCUMENT FRAUD','Detectors of fake faces, cloned voices and edited documents',
 [('CALL\nCENTERS','They are bank and insurer call centers where cloned voices ask to reset passwords or move money'),
  ('KYC\nTEAMS','They are onboarding teams that must tell a real selfie or ID from one made or edited with AI tools'),
  ('LENDERS','They are lenders that receive bank statements and pay slips, now easy to fake with AI in minutes'),
  ('HR\nTEAMS','They are hiring teams that now meet deepfake candidates in video job interviews for remote roles'),
  ('FINANCE\nTEAMS','They are company finance teams asked on video calls by fake bosses to send urgent large payments')],
 'A bank checks every call and selfie for signs of AI. A cloned voice asking to move money is flagged in seconds, the fraud team calls the real customer back, and the transfer is stopped before any money leaves.',
 'The bank trusts voice and video because they feel personal. A clerk follows orders from a deepfake of a senior manager on a video call and sends millions abroad, as Arup did in 2024 when it lost $25M.',
 ['🎤\nA call or selfie comes in','🔍\nThe detector checks the media','🧠\nAI scores how fake it looks','⚠️\nThe risky ones are flagged','📞\nThe bank checks with the client','🚫\nThe fraud is stopped in time','💵\nThe bank pays per check','📈\nMore channels get covered']),
('SCAM AND MULE FRAUD','Tools that catch scams in progress and the accounts that move the money',
 [('UK\nBANKS','They are UK banks that must refund most scam victims up to £85,000, so every stopped scam saves them money'),
  ('PAYMENT\nAPPS','They are instant payment apps where a scam transfer leaves in seconds and is almost never recovered'),
  ('TELECOMS','They are phone networks that carry scam calls and texts and face pressure to block them at the source'),
  ('BRANDS','They are banks and brands whose names are copied on fake sites and ads that trick their own customers'),
  ('OLDER\nCUSTOMERS','They are older adults, who reported about $3B lost to fraud in 2025, five times more than in 2020')],
 'A customer on a call with a scammer opens the bank app to send money. The bank sees odd typing and a live call, pauses the payment and calls the customer, who realizes it is a scam and keeps the savings.',
 'The customer passes every check, since they are real and on their own phone. The money leaves by instant payment to a mule account, is moved on within minutes, and the bank must refund most of it under new rules.',
 ['📞\nA scammer calls the victim','📱\nThe victim opens the bank app','🧠\nBehavior signals look odd','⛔\nThe bank pauses the payment','💬\nIt warns and calls the client','🏦\nThe mule account is closed','💵\nThe bank pays per user a year','📉\nRefunds and losses fall']),
('CLAIMS AND B2B FRAUD','Analytics for fake insurance claims and tampered supplier payments',
 [('CAR\nINSURERS','They are car insurers that face staged crashes and photos of damage edited with AI tools before a claim'),
  ('HEALTH\nINSURERS','They are health insurers and public programs that pay for care that was never given or was billed twice'),
  ('FINANCE\nTEAMS','They are company finance teams that pay suppliers and get fake emails asking to change bank details'),
  ('TITLE\nCOMPANIES','They are property closing firms where criminals swap the bank details just before a home sale closes'),
  ('BANK\nTREASURY','They are banks that send large business payments and must check the payee before the money leaves')],
 'An insurer scores every claim as it arrives. Honest claims are paid in days, staged ones are sent to investigators with the evidence, and a ring of fake garages is found by linking photos, phones and addresses.',
 'A finance team gets an email from a known supplier asking to update its bank details. It pays the next invoice to the new account, the money is gone within hours, and the real supplier calls a week later to ask why.',
 ['🧾\nA claim or invoice comes in','🔍\nThe tool checks the details','🔗\nLinks to past cases are found','🧠\nA risk score is given','✅\nHonest ones are paid fast','🔎\nRisky ones go to review','💵\nThe client pays a yearly fee','📈\nSavings grow with each year'])]
for i,(seg,desc,people,good,bad,flow) in enumerate(S,1):
    out+=blk(f'ed106-s{i}',{'status':'ok','t':{6:'VALUE CREATION',3:seg,5:desc}})
    t={21:seg}
    for j,(lab,txt) in enumerate(people): t[5+3*j]=lab; t[7+3*j]=txt
    out+=blk(f'ed107-s{i}',{'status':'ok','title':'Who needs it the most?','note':'We focus on the five groups where this segment creates the clearest value today. These are priority use cases, not a full list of clients.','t':t})
    out+=blk(f'ed108-s{i}',{'status':'ok','title':'What does "maximum customer value" look like in practice?','t':{5:seg,10:'EXCEPTIONAL CUSTOMER EXPERIENCE',7:good,12:'VS',9:'BAD CUSTOMER EXPERIENCE',6:bad}})
    keys=[9,7,6,8,12,10,11,13]
    out+=blk(f'ed109-s{i}',{'status':'ok','title':'How does the money flow in this case?','t':dict([(14,seg)]+list(zip(keys,flow)))})
open('/home/claude/nmp-decks/decks/fraud-prevention/research/125-fraud-prevention-deck-06-value-creation-results-research-2026-12-03.md','w').write(out)
