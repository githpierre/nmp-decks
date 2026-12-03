import yaml
def blk(k,d): return f"### {k}\n```yaml\n"+yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=1000)+"```\n\n"
out="# Fraud Prevention, chapter 04 Pain points (evergreen, written by Claude, 3 Dec 2026)\n\n"
out+=blk('ed054',{'status':'ok','title':'What are the pain points of yesterday vs. today?','note':'We grouped the market into phases: card fraud, online shopping, the mobile era and today. We used regulator data, company releases and press reports.','t':{
6:'1992 - 2009\nBanks caught card fraud with fixed rules and phone calls, and online shops had almost no tools to judge a stranger',
7:'2010 - 2019\nOnline orders grew fast, so stores fought stolen cards and chargebacks while blocking too many good customers',
8:'2020 - 2023\nThe pandemic moved life online, fake accounts and takeovers grew, and banks drowned in alerts that analysts read',
9:'TODAY\nScams trick people into paying, deepfakes fool checks and AI runs attacks at scale, while rules shift the bill',
10:'?\nCompanies will need to tell real agents from fake ones, share data across firms and stop scams before money leaves'}})
out+=blk('ed055',{'status':'ok','title':'Which old problems are now behind us?','note':'We treat these as problems that new tools, rules or deals have removed for many firms. They do not mean that every company has solved them.','t':{
5:'Online stores had to pay for every single fraud they let through',
7:'Signifyd, Riskified and Forter now guarantee approved orders and pay the chargeback themselves',
8:'Scam victims in the UK were mostly left to pay the loss',
10:'Since October 2024, UK banks must refund most victims, and 88% of the money lost is paid back',
11:'Euro bank transfers left with no check on the name of the payee',
13:'Since October 2025, euro-area banks must check the name matches the account before each transfer',
14:'Every bank had to fight fraud alone with only its own data',
16:'Shared networks now pool signals, and Incode bought Identiq in 2026 to share them privately',
17:'Analysts reviewed each fraud alert by hand for many minutes',
19:'Socure bought Fravity in 2026 so AI agents can investigate fraud and compliance cases',
20:'A selfie or a call was enough to prove who someone was',
22:'Deepfake detectors from Reality Defender and Pindrop now check voices and faces in real time'}})
out+=blk('ed056',{'status':'ok','title':'What problems do all players face?','page':'1/2','note':'We kept the problems that come back in loss reports, regulator papers and company filings. We skipped generic startup issues and focused on fraud.','t':{
25:'Fraud moves to\nweak spots',23:'You need shared\nsignals',
8:'Good customers\nget blocked',6:'You need fewer\nfalse alarms',
29:'Scams look like\nreal payments',27:'You need to read\nbehavior',
12:'Deepfakes fool\nchecks',10:'You need liveness\ntests',
33:'Alerts pile\nup daily',31:'You need AI\nanalysts',
16:'Data stay in\nsilos',14:'You need privacy\nsafe sharing',
37:'Payments are\ninstant now',35:'You need answers\nin a split second',
20:'Bots shop like\npeople',18:'You need agent\nchecks'}})
out+=blk('ed057',{'status':'ok','title':'What problems do all players face?','page':'2/2','note':'We separated the problems of catching fraud from those of building the company. The second set matters once a tool works, because money, partners and rivals still decide who wins.','t':{
25:'Banks buy\nslowly',23:'You need patience\nand proof',
8:'Card networks\nbuild their own',6:'You need a clear\nedge',
29:'Prices fall as\ntools spread',27:'You need more\nproducts',
12:'Privacy rules\nlimit data',10:'You need clean\ndata rights',
33:'Wrong blocks\nbring lawsuits',31:'You need clear\nreasons',
16:'Big rivals\nbundle',14:'You need a\nfocused story',
37:'Talent is scarce\nand costly',35:'You need top\nexperts',
20:'Order promises\ncarry risk',18:'You need strong\nmodels'}})
out+=blk('ed059',{'status':'ok','title':'Which problems are startups going after?','t':{
16:'Scam\npayments',11:'Deep\nfakes',14:'Fake\naccounts',
21:'Pain points change sharply by buyer.\n\nBroad statements mislead.\nSo we split banks, online merchants, payment firms, fintech apps and insurers into five groups first.',
13:'Account\ntakeover',12:'False\ndeclines',15:'Charge\nbacks',18:'Alert\noverload',19:'Agent\nfraud'}})
out+=blk('ed060',{'status':'ok','title':'How will we proceed?','note':'We break the market down before scoring because the same fraud costs very different sums to a bank, an online store or an insurer.','t':{
9:"😣\nPAIN POINTS\n\nWe list each group's main pains and score them to rank them.",
6:'🎯\nGOAL\n\nFind the pains that matter most in fraud prevention, and who feels them.',
7:'🏷️\nCATEGORIES\n\nWe split the market by buyer, because who pays and what they need differ.',
8:'👥\nSEGMENTS\n\nFor each group, we list the people who decide, pay, use and check the tools.'}})
out+=blk('ed061',{'status':'ok','title':'Which categories will we use?','note':'We split the market into five groups of buyers. They differ enough in losses, rules, speed and data to score their pain points separately.','t':{
7:'BANKS',9:'ONLINE\nMERCHANTS',11:'PAYMENT\nFIRMS',13:'FINTECH\nAPPS',15:'INSURERS',
6:'Banks and credit unions that guard accounts, cards and transfers every day',
8:'Online stores that approve orders and fight stolen cards and chargebacks',
10:'Processors, wallets and card networks that see billions of payments a year',
12:'Neobanks, lenders and crypto apps that open accounts online in a few minutes',
14:'Car, home and health insurers that pay out claims and must spot the fake ones',
17:'',16:''},'holes_ok':True})
S=[
('BANKS','Banks and credit unions that guard\naccounts, cards and transfers every day',
 [('FRAUD\nTEAMS','🛡️','They need alerts they can trust, so analysts spend time on real fraud instead of false alarms'),
  ('DIGITAL\nBANKING','📱','They need to stop account takeovers in the app without adding steps that annoy customers'),
  ('PAYMENT\nOPS','💸','They need to catch scam transfers in the seconds before an instant payment leaves the bank'),
  ('CARD\nISSUING','💳','They need fewer false declines on cards and fewer customers who dispute real purchases'),
  ('RISK\nLEADERS','⚖️','They need to meet new refund rules and show regulators that their scam controls really work')],
 ['They must refund scam victims under new UK rules','They drown in alerts that turn out to be false alarms','They see mule accounts open with fake or stolen names','They lose customers to wrongly blocked payments','They face deepfake voices calling the bank to move money','They cannot stop an instant transfer once it is sent','They fight customers who dispute purchases they made'],
 [('Scam transfers look like normal payments the customer made',[3,2,3,2,3],'CRITICAL'),('Analysts drown in alerts, most of them false alarms',[3,1,2,2,2],'CRITICAL'),('Mule accounts open with fake or stolen identities',[3,2,3,1,3],'MAJOR'),('Instant payments leave no time to stop a fraud',[2,2,3,1,3],'MAJOR'),('Deepfake voices fool call centers and voice checks',[3,3,1,1,2],'HIGH'),('Customers dispute real purchases to get money back',[2,1,1,3,1],'HIGH'),('Refund rules make banks pay for scams they did not cause',[2,1,2,1,3],'HIGH')]),
('ONLINE MERCHANTS','Online stores that approve orders and\nfight stolen cards and chargebacks',
 [('FRAUD\nMANAGERS','🔍','They need to approve more good orders without letting more stolen cards through at checkout'),
  ('PAYMENT\nLEADS','💳','They need higher approval rates from card banks and fewer good orders lost to false declines'),
  ('ECOMMERCE\nHEADS','🛒','They need a fast checkout with no extra steps that make real customers leave the cart'),
  ('CUSTOMER\nSERVICE','💬','They need to spot refund and return abuse without insulting or losing their loyal customers'),
  ('FINANCE\nTEAMS','📊','They need to cut chargeback fees and fraud losses that eat into thin online margins')],
 ['They lose good orders to false declines at checkout','They pay chargebacks months after the goods have shipped','They see refund and return abuse grow very fast','They face bots that test stolen cards in bulk','They cannot tell a real AI agent from a bad bot','They see loyalty points stolen from real accounts','They lose about $4.61 in all for each $1 of fraud'],
 [('False declines turn away good customers at checkout',[3,3,2,3,2],'CRITICAL'),('Chargebacks arrive months after the sale and the goods',[3,2,2,2,3],'CRITICAL'),('Refund and return abuse grows faster than card fraud',[2,1,2,3,2],'MAJOR'),('Bots test stolen cards in bulk on the checkout page',[3,3,1,1,1],'MAJOR'),('AI shopping agents look like bots to fraud tools',[2,3,3,1,1],'HIGH'),('Criminals steal loyalty points from real accounts',[2,1,1,3,1],'HIGH'),('Each $1 of fraud costs stores about $4.61 in all',[2,1,1,1,3],'HIGH')]),
('PAYMENT FIRMS','Processors, wallets and card networks\nthat see billions of payments a year',
 [('RISK\nTEAMS','🛡️','They need models that score billions of payments in a split second with very few errors'),
  ('MERCHANT\nRISK','🏢','They need to spot fake or risky merchants before those merchants process stolen card payments'),
  ('PRODUCT\nTEAMS','🧩','They need fraud tools they can sell to banks and stores as a paid extra service'),
  ('NETWORK\nRULES','📜','They need clear rules on who pays when an AI agent makes a purchase that goes wrong'),
  ('PARTNER\nTEAMS','🤝','They need startups to buy or partner with, as Visa did with Featurespace and BioCatch')],
 ['They must score billions of payments in a split second','They see fake merchants set up to cash stolen cards','They face scams moving to instant payment rails','They lack rules for payments made by AI agents','They compete with startups that sell to their clients','They need fraud data from banks they do not own','They face regulators asking them to share scam losses'],
 [('Billions of payments must be scored in a split second',[3,2,3,2,2],'CRITICAL'),('Scams move to instant payments that cannot be reversed',[3,2,2,3,2],'CRITICAL'),('Fake merchants are set up to cash out stolen cards',[3,3,1,1,1],'MAJOR'),('No clear rules yet on who pays for an AI agent purchase',[2,2,2,3,1],'MAJOR'),('Startups sell fraud tools directly to their bank clients',[1,1,3,1,3],'HIGH'),('They need data from banks and stores they do not own',[3,1,2,1,2],'HIGH'),('Regulators push them to share the cost of scams',[1,1,1,3,1],'HIGH')]),
('FINTECH APPS','Neobanks, lenders and crypto apps that\nopen accounts online in a few minutes',
 [('ONBOARDING\nLEADS','🙋','They need to open real accounts in minutes while stopping fake and synthetic identities'),
  ('FRAUD\nOPS','🔍','They need small teams to handle fraud cases at the same speed as their fast user growth'),
  ('COMPLIANCE\nTEAMS','📋','They need to show partner banks and regulators that fraud and mule controls are working'),
  ('CREDIT\nTEAMS','📉','They need to tell a real borrower from one who will take a loan and vanish without paying'),
  ('FOUNDERS','🚀','They need fraud costs to stay low enough so growth does not burn the cash they raised')],
 ['They see synthetic identities open many accounts','They lose their partner banks after fraud incidents','They grow faster than their fraud team can hire','They see loans taken by people who never repay','They face crypto scams sent through their own app','They pay for many fraud tools that do not talk','They see fraud rings test each step of onboarding'],
 [('Synthetic identities open many accounts at once',[3,3,2,3,2],'CRITICAL'),('Partner banks drop fintechs after fraud incidents',[2,1,3,1,3],'CRITICAL'),('User growth runs faster than the fraud team can hire',[2,3,1,1,3],'MAJOR'),('Loans are taken by people who never mean to repay',[2,1,1,3,2],'MAJOR'),('Scam victims send crypto or cash through the app',[2,2,2,1,1],'HIGH'),('Too many fraud tools that do not share their data',[1,3,2,1,2],'HIGH'),('Fraud rings test onboarding to find the weakest step',[3,2,1,1,1],'HIGH')]),
('INSURERS','Car, home and health insurers that pay\nout claims and must spot the fake ones',
 [('CLAIMS\nTEAMS','🧾','They need to pay honest claims fast while flagging the staged or inflated ones for review'),
  ('FRAUD\nDETECTIVES','🔎','They need strong leads on organized rings so their few investigators work on the right cases'),
  ('UNDERWRITERS','📝','They need to spot fake details when someone buys a policy, before any claim is filed'),
  ('DIGITAL\nTEAMS','📱','They need to check photos and documents sent in the app, now that AI can edit them'),
  ('FINANCE\nHEADS','📊','They need to cut fraud losses that push up premiums for every honest customer of the insurer')],
 ['They see AI-edited photos of fake car or home damage','They pay out claims staged by organized fraud rings','They have few investigators for too many cases','They get fake documents sent with claims online','They lose time on honest claims flagged wrongly','They see fraud rise when household budgets are tight','They lack fraud data shared with other insurers'],
 [('AI tools edit photos and documents sent with claims',[3,1,2,3,2],'CRITICAL'),('Organized fraud rings stage accidents and claims',[3,3,2,1,2],'CRITICAL'),('Few investigators face too many flagged claims',[2,3,1,1,2],'MAJOR'),('Fake details are given when people buy a policy',[1,2,3,1,2],'MAJOR'),('Honest claims get slowed down by false flags',[3,1,1,2,2],'HIGH'),('Fraud rises when household budgets are tight',[2,2,2,1,3],'HIGH'),('Insurers rarely share fraud data with each other',[2,3,1,1,1],'HIGH')]),
]
for i,(seg,desc,people,pains14,rows) in enumerate(S,1):
    out+=blk(f'ed062-s{i}',{'status':'ok','t':{6:'PAIN POINTS',3:seg,5:desc}})
    t={27:seg}
    for j,(lab,ic,txt) in enumerate(people):
        t[5+3*j]=lab; t[20+j]=ic; t[7+3*j]=txt
    out+=blk(f'ed063-s{i}',{'status':'ok','title':'Who needs fraud prevention?','note':'We focus on the five groups inside these buyers that choose, pay for, run and check these tools.','t':t})
    t={13:seg}
    for j,p in enumerate(pains14): t[14+j]=p
    out+=blk(f'ed064-s{i}',{'status':'ok','title':"What are these customers' strongest pain points?",'note':'We prioritized problems that recur in loss reports, regulator papers, filings and reports on fraud.','t':t})
    out+=blk(f'ed065-s{i}',{'status':'ok','title':'Which pains deserve attention first?','subtitle':seg.capitalize(),'icons':[p[1] for p in people],'rows':[{'pain':a,'s':b,'p':c} for a,b,c in rows],'note':['Every stakeholder is different, and this table is a simplified view based on reports and studies','It gives a starting point, not a checklist, so priorities should be checked with real buyers']})
open('/home/claude/nmp-decks/decks/fraud-prevention/research/125-fraud-prevention-deck-04-pain-points-results-research-2026-12-03.md','w').write(out)
