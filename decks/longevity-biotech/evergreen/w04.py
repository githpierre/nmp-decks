import yaml
def blk(k,d): return f"### {k}\n```yaml\n"+yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=1000)+"```\n\n"
out="# Longevity Biotech, chapter 04 Pain points (evergreen, written by Claude, 3 Dec 2026)\n\n"
out+=blk('ed054',{'status':'ok','title':'What are the pain points of yesterday vs. today?','note':'We grouped the market into phases: the gene discoveries, the first startups, the money wave and today. We used trial records, company releases and press reports.','t':{
6:'1993 - 2012\nScientists found genes that double worm lifespan and drugs that extend mouse life, but no company could test them in people',
7:'2013 - 2020\nCalico and Unity raised large sums, but regulators did not accept aging as a disease and the first senolytic failed in knees',
8:'2021 - 2024\nAltos launched with $3B and reprogramming boomed in mice, yet funding fell back and few programs reached people at all',
9:'TODAY\nFirst human trials of reprogramming and autophagy drugs are running, but tumor risk, delivery and long trials still slow them',
10:'?\nCompanies will need an aging marker regulators accept, safe delivery to many organs and pharma partners for big trials'}})
out+=blk('ed055',{'status':'ok','title':'Which old problems are now behind us?','note':'We treat these as problems that new science, money or policy has removed for many teams. They do not mean that every company has solved them.','t':{
5:'No partial reprogramming drug had ever been dosed in a person',
7:'Life Bio dosed the first glaucoma patient with ER-100 in June 2026, after FDA clearance in January',
8:'Investors would not fund trials aimed at aging biology',
10:'NewLimit raised $435M in June 2026 and Retro reached a $1.8B valuation, so big trials are funded',
11:'No public money paid for big human trials aimed at slowing aging',
13:'ARPA-H committed up to $144M in 2026 to seven teams running the first healthspan trials in people',
14:'The FDA had never accepted that a drug can extend lifespan',
16:'Loyal won FDA acceptance of the efficacy and safety sections of a dog lifespan drug by January 2026',
17:'Finding new aging targets took years of slow lab screens',
19:'Insilico, Gero and NewLimit now use AI on human data to pick targets, and Insilico reached phase 3',
20:'Big pharma would not say the word aging in any public talk',
22:'Lilly and Novo presented aging clock data on their GLP-1 drugs at the ARDD meeting in October 2026'}})
out+=blk('ed056',{'status':'ok','title':'What problems do all players face?','page':'1/2','note':'We kept the problems that come back in trial records, regulator talks and company reports. We skipped generic startup issues and focused on aging drugs.','t':{
25:'Aging is not\nan indication',23:'You need a first\ndisease',
8:'Mouse results\noften fail',6:'You need human\ndata early',
29:'Reset cells may\nturn cancerous',27:'You need strong\nsafety data',
12:'Genes reach one\norgan at a time',10:'You need better\ndelivery',
33:'Aging trials\ntake years',31:'You need fast\nmarkers',
16:'Aging clocks\nare not proven',14:'You need a\nvalidated marker',
37:'Old patients\ntake many drugs',35:'You need careful\ntrial design',
20:'Dose and timing\nare unknown',18:'You need dose\nfinding trials'}})
out+=blk('ed057',{'status':'ok','title':'What problems do all players face?','page':'2/2','note':'We separated the problems of proving the science from those of building the company. The second set matters once a drug works, because money, partners and rivals still decide who wins.','t':{
25:'Trials cost\nhundreds of millions',23:'You need deep\npockets',
8:'Few pharma deals\nbefore phase 2',6:'You need early\nproof',
29:'GLP-1 drugs\ntake the spotlight',27:'You need a clear\nedge',
12:'Cheap generics\nlike rapamycin',10:'You need patent\nprotection',
33:'Hype hurts\ntrust',31:'You need sober\nclaims',
16:'Funding goes to\na few giants',14:'You need a\nfocused story',
37:'Talent is scarce\nand costly',35:'You need top\nexperts',
20:'Payers do not pay\nto prevent',18:'You need a\nclear disease'}})
out+=blk('ed059',{'status':'ok','title':'Which problems are startups going after?','t':{
16:'Tumor\nrisk',11:'Gene\ndelivery',14:'Aging\nmarkers',
21:'Pain points change sharply by buyer.\n\nBroad statements mislead.\nSo we split big pharma, older patients, biotech investors, specialist doctors and drug regulators into five groups first.',
13:'Trial\nlength',12:'First\ndisease',15:'Mouse to\nhuman',18:'Target\ndiscovery',19:'Trial\ncosts'}})
out+=blk('ed060',{'status':'ok','title':'How will we proceed?','note':'We break the market down before scoring because the same aging drug brings very different value and risk to a pharma group, a patient or a regulator.','t':{
9:"😣\nPAIN POINTS\n\nWe list each group's main pains and score them to rank them.",
6:'🎯\nGOAL\n\nFind the pains that matter most in longevity biotech, and who feels them.',
7:'🏷️\nCATEGORIES\n\nWe split the market by buyer, because who pays and what they need differ.',
8:'👥\nSEGMENTS\n\nFor each group, we list the people who decide, pay, use and check the drugs.'}})
out+=blk('ed061',{'status':'ok','title':'Which categories will we use?','note':'We split the market into five groups of decision makers. They differ enough in money, proof, risk and timing to score their pain points separately.','t':{
7:'BIG\nPHARMA',9:'OLDER\nPATIENTS',11:'BIOTECH\nINVESTORS',13:'SPECIALIST\nDOCTORS',15:'DRUG\nREGULATORS',
6:'Drug groups that license aging programs and pay for late trials and launches',
8:'People with age-related disease who join trials and would later take the drugs',
10:'Funds and founders who pay for years of research long before any revenue',
12:'Eye, heart, brain and liver doctors who run the trials and would prescribe the drugs',
14:'FDA and EMA teams that decide which trial results prove that a drug works and is safe',
17:'',16:''},'holes_ok':True})
S=[
('BIG PHARMA','Drug groups that license aging programs and\npay for late trials and launches',
 [('BD\nLEADS','🤝','They need aging programs with human data that fit their disease areas before they pay big upfronts'),
  ('R&D\nHEADS','🔬','They need proof that an aging target works in people before they move it into their own pipeline'),
  ('CLINICAL\nTEAMS','🧪','They need trial designs that show a benefit within a few years in a disease regulators accept'),
  ('MARKET\nACCESS','🏷️','They need a clear patient group and a price that payers will cover once the drug is approved'),
  ('CORPORATE\nVC','💼','They need an early seat in leading startups like NewLimit or Juvena without buying the company')],
 ['They see mouse results that fail in human trials','They cannot find a disease that shows benefit fast','They fear tumor risk from cell reprogramming','They pay a lot for programs that are still early','They lack an aging marker regulators accept','They must prove value against cheap GLP-1 drugs','They cannot price prevention for healthy people'],
 [('Mouse results often fail to carry over into human trials',[3,3,2,1,2],'CRITICAL'),('Few diseases show the benefit of an aging drug fast enough',[3,2,3,2,1],'CRITICAL'),('Cell reprogramming could raise tumor risk in patients',[2,3,3,1,1],'MAJOR'),('Early programs cost a lot before any human data exist',[3,2,1,1,3],'MAJOR'),('No aging marker is accepted by regulators as a trial goal',[2,3,3,1,1],'HIGH'),('Cheap GLP-1 drugs already show signs of slower aging',[2,2,1,3,2],'HIGH'),('Payers do not pay for treating aging in healthy people',[2,1,1,3,1],'HIGH')]),
('OLDER PATIENTS','People with age-related disease who join\ntrials and would later take the drugs',
 [('PATIENTS\nIN TRIALS','🧑','They need treatments that may slow their disease and a safe trial with clear information on risks'),
  ('FAMILY\nCAREGIVERS','🫧','They need simple dosing and fewer hospital visits for the older relatives they look after'),
  ('PATIENT\nGROUPS','📣','They need companies to test drugs in their disease and share results with the people who joined'),
  ('HEALTHY\nAGERS','🏃','They need proof that a drug adds healthy years before they take it for many years in a row'),
  ('EARLY\nADOPTERS','💊','They need safe access to drugs like rapamycin without guessing doses from online forums')],
 ['They wait years for drugs that may never arrive','They take off-label pills with no proven doses','They fear the side effects of new gene therapies','They cannot join trials far from their home','They get no clear answer on what slows aging','They pay out of their own pocket for tests and pills','They take many drugs that may interact badly'],
 [('Drugs for aging take many years to reach patients',[3,3,3,2,2],'CRITICAL'),('Off-label pills are used with no proven dose or safety',[2,2,2,3,3],'CRITICAL'),('Gene and cell therapies may have unknown side effects',[3,3,2,2,1],'MAJOR'),('Trials sit in a few big cities, far from most patients',[3,3,2,1,1],'MAJOR'),('People get mixed messages on what really slows aging',[2,2,2,3,3],'HIGH'),('Tests and pills for aging are paid out of pocket',[1,2,1,3,3],'HIGH'),('Older patients take many drugs that may interact',[3,3,1,1,1],'HIGH')]),
('BIOTECH INVESTORS','Funds and founders who pay for years of\nresearch long before any revenue',
 [('VENTURE\nFUNDS','💰','They need clear human data milestones that justify the next round at a higher valuation'),
  ('TECH\nFOUNDERS','🚀','They need ways to turn their own money into trials that answer the big aging questions fast'),
  ('CROSSOVER\nFUNDS','📈','They need a path to an IPO or a pharma deal within five to seven years of their investment'),
  ('FAMILY\nOFFICES','🏦','They need a few strong bets they can follow, rather than many small startups with no data'),
  ('CHARITY\nFUNDS','🎗️','They need their grants to fund trials that change how regulators see aging, like PROSPR')],
 ['They wait ten years or more for any drug revenue','They cannot judge mouse data across many diseases','They see a few giants take most of the money','They lack exits since public markets are shut','They fear one failed trial hurts the whole field','They cannot value platforms with no lead drug','They see hype make prices rise ahead of data'],
 [('Revenue from aging drugs may take ten years or more',[3,2,3,2,2],'CRITICAL'),('Mouse data across many diseases are hard to judge',[3,2,2,3,2],'CRITICAL'),('A few giants like Altos and NewLimit take most money',[2,1,2,3,2],'MAJOR'),('Few IPOs or buyouts give investors a way to exit',[3,2,3,2,1],'MAJOR'),('One failed trial can hurt the whole aging field for years',[3,3,2,2,3],'HIGH'),('Platforms with no lead drug are hard for investors to value',[3,1,3,2,1],'HIGH'),('Hype lifts valuations well ahead of any human data',[3,2,2,2,1],'HIGH')]),
('SPECIALIST DOCTORS','Eye, heart, brain and liver doctors who run\nthe trials and would prescribe the drugs',
 [('TRIAL\nDOCTORS','🩺','They need clear protocols, safety rules and enough patients to run first-in-human aging trials'),
  ('EYE\nDOCTORS','👁️','They need safe injections and visual tests that show change in glaucoma and optic nerve damage'),
  ('HEART\nDOCTORS','📈','They need drugs that cut inflammation and heart risk on top of statins and GLP-1 drugs'),
  ('BRAIN\nDOCTORS','🧠','They need drugs that slow memory loss in Alzheimer\'s with fewer side effects than antibodies'),
  ('AGING\nDOCTORS','🏥','They need treatments for frailty and muscle loss that work in patients who take many drugs')],
 ['They lack proven tests of biological age for daily use','They see patients ask for unproven longevity pills','They must explain risks of brand new gene therapies','They cannot treat frailty with any approved drug','They run trials with high costs and slow enrollment','They lack data on new drugs in patients over 75','They worry about off-label rapamycin use at home'],
 [('No proven test of biological age exists for daily practice',[3,2,2,2,3],'CRITICAL'),('Patients ask for unproven pills they saw online',[2,2,2,2,3],'CRITICAL'),('New gene therapies bring risks that are hard to explain',[3,3,1,1,1],'MAJOR'),('No approved drug treats frailty or age-related muscle loss',[2,1,1,1,3],'MAJOR'),('Trials cost a lot and enroll older patients slowly',[3,2,2,2,2],'HIGH'),('Few trials include patients over 75, who need the drugs most',[2,1,2,2,3],'HIGH'),('Off-label rapamycin use runs ahead of the evidence',[2,1,1,1,3],'HIGH')]),
('DRUG REGULATORS','FDA and EMA teams that decide which trial\nresults prove that a drug works and is safe',
 [('FDA\nREVIEWERS','🏛️','They need trial endpoints they trust before any drug can claim that it slows aging in people'),
  ('GENE THERAPY\nOFFICE','🧬','They need long safety follow-up for reprogramming and gene therapies, often fifteen years'),
  ('VET\nREGULATORS','📋','They need proof that a lifespan drug for dogs is safe and works, as with Loyal\'s LOY-002'),
  ('EU\nREGULATORS','🌍','They need clear rules on which aging markers can support approval across the European Union'),
  ('HEALTH\nAGENCIES','🏥','They need data on whether aging drugs would cut long-term care costs for public budgets')],
 ['They have no accepted endpoint for aging itself','They must watch gene therapies for many long years','They see untested longevity claims spread online','They lack data on long use in healthy people','They face pressure to approve faster from founders','They must judge new aging clocks with few studies','They have few precedents for lifespan drugs'],
 [('No endpoint for aging itself is accepted in trials yet',[3,3,2,3,2],'CRITICAL'),('Gene therapies need years of follow-up for safety',[3,3,1,2,1],'CRITICAL'),('Untested longevity claims spread fast online and on social media',[2,1,1,2,3],'MAJOR'),('There are no data on long use of drugs in healthy people',[3,2,2,3,3],'MAJOR'),('Founders push hard for faster approval of aging drugs',[2,2,1,2,1],'HIGH'),('New aging clocks have few studies behind them',[3,2,2,3,2],'HIGH'),('There are few precedents for approving lifespan drugs',[3,2,3,2,1],'HIGH')]),
]
for i,(seg,desc,people,pains14,rows) in enumerate(S,1):
    out+=blk(f'ed062-s{i}',{'status':'ok','t':{6:'PAIN POINTS',3:seg,5:desc}})
    t={27:seg}
    for j,(lab,ic,txt) in enumerate(people):
        t[5+3*j]=lab; t[20+j]=ic; t[7+3*j]=txt
    out+=blk(f'ed063-s{i}',{'status':'ok','title':'Who needs longevity biotech?','note':'We focus on the five groups inside these buyers that choose, pay for, run and check these drugs.','t':t})
    t={13:seg}
    for j,p in enumerate(pains14): t[14+j]=p
    out+=blk(f'ed064-s{i}',{'status':'ok','title':"What are these customers' strongest pain points?",'note':'We prioritized problems that recur in filings, trial records, regulator talks and reports on aging drugs.','t':t})
    out+=blk(f'ed065-s{i}',{'status':'ok','title':'Which pains deserve attention first?','subtitle':seg.capitalize(),'icons':[p[1] for p in people],'rows':[{'pain':a,'s':b,'p':c} for a,b,c in rows],'note':['Every stakeholder is different, and this table is a simplified view based on reports and studies','It gives a starting point, not a checklist, so priorities should be checked with real buyers']})
open('/home/claude/nmp-decks/decks/longevity-biotech/research/59-longevity-biotech-deck-04-pain-points-results-research-2026-12-03.md','w').write(out)
