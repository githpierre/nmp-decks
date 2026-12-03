import yaml
def blk(k,d): return f"### {k}\n```yaml\n"+yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=1000)+"```\n\n"
out="# Longevity Biotech, chapter 06 Value creation (evergreen, written by Claude, 3 Dec 2026)\n\n"
C=['RAPAMYCIN','METFORMIN','NAD BOOSTERS','MOUSE STUDIES','AGING CLOCKS','DASATINIB','PILLS','CELL SCREENS']
out+=blk('ed101',{'status':'ok','title':"What's commoditized today in the market?",'note':'We identified tools and molecules that are now cheap, generic or offered by many labs. They remain useful, but value is shifting to human data, safe delivery and accepted aging markers.','t':{
7:C[0],9:C[1],11:C[2],13:C[3],15:C[4],17:C[5],19:C[6],21:C[7],
6:'An mTOR blocker that extends mouse life, now a cheap generic tablet',
8:'A diabetes pill used off label for aging, sold for cents a day',
10:'NMN and NR pills that raise NAD, sold by dozens of supplement brands',
12:'Lifespan studies in mice, now run by many contract labs at set prices',
14:'Methylation tests of biological age, sold to consumers for a few hundred dollars',
16:'A cancer drug used with quercetin as the first senolytic in small trials',
18:'Spermidine, resveratrol and other pills sold online with little proof',
20:'Screens of compounds on aged cells, offered by many academic cores'}})
out+=blk('ed102',{'status':'ok','title':'Why has it become commoditized?','note':'We see commoditization where patents expired, tests got cheap or labs share methods. New value therefore comes from new molecules, human data and safe delivery.','t':{
7:C[0],9:C[1],11:C[2],13:C[3],15:C[4],17:C[5],19:C[6],21:C[7],
6:'Because its patents expired years ago and generics are widely sold',
8:'Because it has been generic for decades and doctors know it well',
10:'Because NMN and NR can be made cheaply and sold as food supplements',
12:'Because the methods are public and the NIA runs its own test program',
14:'Because labs like TruDiagnostic publish clocks and costs keep falling',
16:'Because both drugs are already approved or sold, with no new patent',
18:'Because supplements need no trial and anyone can sell them online',
20:'Because robots and shared cell lines made the screens cheap to run'}})
out+=blk('ed103',{'status':'ok','title':'Where is value created today?','page':'1/2','note':'We derived these elements from the companies that won funding, deals and trial clearances in 2025 and 2026. The strongest value today sits in human data, safe reprogramming and targeted delivery.','t':{
9:'HUMAN\nDATA',7:'First trials in people on an aging mechanism, like Life Bio ER-100 in glaucoma',
12:'SAFE\nRESETS',10:'Methods that make old cells act younger without any risk of turning into tumors',
17:'TARGETED\nDELIVERY',15:'Carriers that bring genes or RNA to the right organ, starting with the eye or liver'}})
out+=blk('ed104',{'status':'ok','title':'Where is value created today?','page':'2/2','note':'We derived these elements from recent rounds, pharma deals and public programs. Value is increasingly created by accepted aging markers, AI target discovery and pharma partners.','t':{
9:'AGING\nMARKERS',7:'Blood tests of biological age that regulators could accept as trial endpoints',
12:'AI\nTARGETS',10:'AI models trained on human data that pick the genes most linked to aging in a tissue',
17:'PHARMA\nPARTNERS',15:'Deals with Lilly, AbbVie or Novo that fund late trials and launch the drugs worldwide'}})
S=[
('SENOLYTICS','Drugs that clear or calm worn-out cells that harm the tissue around them',
 [('EYE\nDOCTORS','They are retina doctors who want a drug that keeps vision in macular disease with fewer injections'),
  ('SKIN\nDOCTORS','They are dermatologists who want creams that remove old skin cells, as Rubedo tests in phase 1'),
  ('LUNG\nDOCTORS','They are lung doctors who want drugs that slow scarring in fibrosis linked to senescent cells'),
  ('JOINT\nDOCTORS','They are doctors who treat knee arthritis, where Unity\'s first senolytic failed in 2020'),
  ('PHARMA\nPARTNERS','They are drug groups that buy late programs once phase 2 data show a clear benefit')],
 'A patient with diabetic eye disease gets one injection of a senolytic every few months. Vision stays stable, the swelling falls, and she needs far fewer injections than with the usual drug, so her doctor keeps her on it.',
 'The senolytic works in mice but only matches the usual eye drug in a phase 2 trial. It misses its first goal, the stock falls, and the company lays off its staff before any partner signs, as Unity did in 2025.',
 ['🧫\nA lab finds a senescent cell target','🧪\nOld mice live longer and healthier','💊\nA first eye disease is picked','🧑\nPatients join a phase 2 trial','📈\nData match or beat the usual drug','🤝\nPharma licenses the drug for cash','💵\nUpfront and milestones are paid','🔁\nRoyalties fund the next programs']),
('CELL REPROGRAMMING','Gene and RNA medicines that reset the age marks of cells so they act younger',
 [('GLAUCOMA\nPATIENTS','They are patients losing sight from optic nerve damage, the first target of Life Bio\'s ER-100 trial'),
  ('LIVER\nPATIENTS','They are people with fatty liver disease, the first target of NewLimit\'s planned trial in 2027'),
  ('RETINA\nDOCTORS','They are eye doctors who inject the gene therapy and track vision changes month after month'),
  ('BIG\nPHARMA','They are groups like Lilly that invest early in reprogramming startups such as NewLimit'),
  ('TECH\nFOUNDERS','They are founders like Brian Armstrong who fund reprogramming with very large rounds')],
 'A glaucoma patient gets one gene injection in the eye and takes a pill for eight weeks to switch the genes on. Her optic nerve cells act younger, her visual field improves, and no tumor shows up in years of follow-up.',
 'The genes stay on too long and some cells lose their identity. A safety signal halts the trial, regulators ask for years of extra animal data, and investors pull back from the whole reprogramming field at once.',
 ['🧬\nAge-reset genes are picked','🐒\nMonkey safety tests are passed','🏛️\nThe FDA clears a first trial','👁️\nOne eye gets the gene injection','📊\nVision tests show a clear change','💰\nA big round funds the phase 2','🤝\nPharma licenses the platform','📈\nNew organs open new markets']),
('REGENERATIVE THERAPIES','Proteins, stem cells and thymus therapies that rebuild aged tissue and immunity',
 [('MUSCLE\nPATIENTS','They are people with muscle wasting diseases, the first target of Juvena\'s JUV-161 now in phase 1'),
  ('IMMUNE\nPATIENTS','They are patients with weak immunity from a failing thymus, the first target of Tolerance Bio'),
  ('AGING\nDOCTORS','They are doctors who treat frailty and want a drug that rebuilds muscle in older patients'),
  ('BIG\nPHARMA','They are groups like Lilly, which signed a Juvena deal worth over $650M in milestones'),
  ('BLOOD\nDOCTORS','They are doctors who treat aged blood stem cells and the immune decline that follows them')],
 'An older patient with muscle disease gets a biologic that wakes up her own muscle stem cells. She climbs stairs again after a few months, her doctor tracks strength gains, and the drug is covered as a muscle treatment.',
 'The protein helps mice but has no effect on muscle strength in people at safe doses. The trial is stopped after phase 1, the partner hands rights back, and the startup must raise again with no human proof.',
 ['🔬\nYoung tissue signals are found','🧪\nA protein drug is designed','🦴\nOld mice regain lost muscle','🧑\nA phase 1 trial starts in people','🤝\nPharma signs a large option','💵\nMilestones pay for the trials','📈\nStrength gains are shown in people','🏥\nThe drug is sold for frailty']),
('METABOLIC THERAPIES','Pills that act on mTOR, AMPK, autophagy or mitochondria to slow aging',
 [('HEART\nPATIENTS','They are people with high inflammation and heart risk, the target of BioAge\'s BGE-102 in phase 2'),
  ('OBESE\nADULTS','They are adults with obesity who need more than weight loss, like Cambrian\'s ATX-304 study'),
  ('ALZHEIMER\nPATIENTS','They are patients with Alzheimer\'s, where Retro tests its autophagy pill RTR242 now'),
  ('DOG\nOWNERS','They are owners of senior dogs who would buy Loyal\'s daily pill once the FDA approves it'),
  ('PRIMARY\nDOCTORS','They are family doctors who would prescribe a daily pill to patients at risk of many diseases')],
 'A patient at high heart risk takes one pill a day on top of his statin. His inflammation markers fall by more than 80%, his heart events drop in a large trial, and the pill is approved and paid for by insurers.',
 'The pill lowers a blood marker but shows no fall in heart attacks in a long trial. Insurers refuse to pay, cheaper GLP-1 drugs win the market, and the company cuts staff to save cash for a second disease.',
 ['💊\nA metabolic pathway is targeted','🧪\nPhase 1 shows marker drops','🩺\nA first disease is chosen','🧑\nPatients join a phase 2 trial','📊\nInflammation falls in the trial','💰\nPublic investors fund phase 3','🏥\nThe pill is approved and paid','🔁\nMore diseases are added later']),
('GENE THERAPIES','One-time gene treatments that add or switch genes linked to longer life',
 [('HEART\nPATIENTS','They are people with heart or kidney disease that gene therapies like Rejuvenate Bio\'s now target'),
  ('DOG\nOWNERS','They are owners of dogs with heart disease, a first market for some aging gene therapy firms'),
  ('RARE\nDISEASES','They are patients with rare early aging diseases, used as a first approved indication'),
  ('GENE\nDOCTORS','They are doctors trained to give gene therapies and follow patients for many years after'),
  ('BIG\nPHARMA','They are groups that already sell gene therapies and could license aging programs')],
 'A patient with heart failure gets one gene therapy that adds a protective gene in heart cells. His heart pumps better a year later, the effect lasts for years, and one dose replaces a lifetime of daily pills.',
 'The gene therapy causes an immune reaction in some patients. The FDA puts the trial on hold, the company spends its cash on extra safety studies, and the program is sold for little to a larger gene therapy group.',
 ['🧬\nA longevity gene is chosen','🐒\nAnimal tests show it is safe','🏛️\nThe FDA clears a first trial','💉\nOne single dose is given','📊\nPatients are followed for years','🤝\nA partner licenses the therapy','💵\nA one-time high price is paid','📈\nMore organs are targeted next']),
('DISCOVERY PLATFORMS','AI and lab platforms that find aging targets and build drug pipelines',
 [('BIG\nPHARMA','They are drug groups that pay platforms for aging targets, as Chugai did in its Gero partnership'),
  ('AI\nTEAMS','They are data scientists who train models on human aging data to rank the best drug targets'),
  ('NEW\nSPINOUTS','They are new companies built around one platform target, like Cambrian\'s subsidiaries'),
  ('PUBLIC\nINVESTORS','They are fund managers who bought into Insilico when it listed in Hong Kong in December 2025'),
  ('PUBLIC\nFUNDERS','They are funders like Hevolution and ARPA-H that pay for early tests of new targets')],
 'An AI platform picks a new target linked to aging in human data. A partner pays an upfront fee, the drug enters phase 1 in two years, and the platform earns milestones and royalties on every disease it reaches.',
 'The platform finds many targets but none reaches a human trial. Partners stop paying after the first research term, the team burns cash on its own pipeline, and investors value it as just another biotech.',
 ['🔬\nHuman aging data are gathered','🤖\nAI ranks the best drug targets','🧪\nLab tests confirm a target','🤝\nA partner pays an upfront fee','💊\nA drug enters phase 1 trials','💵\nMilestones are paid on progress','📈\nThe pipeline keeps growing','🔁\nRoyalties fund new targets']),
]
for i,(seg,desc,people,good,bad,flow) in enumerate(S,1):
    out+=blk(f'ed106-s{i}',{'status':'ok','t':{6:'VALUE CREATION',3:seg,5:desc}})
    t={21:seg}
    for j,(lab,txt) in enumerate(people): t[5+3*j]=lab; t[7+3*j]=txt
    out+=blk(f'ed107-s{i}',{'status':'ok','title':'Who needs it the most?','note':'We focus on the five groups where this segment creates the clearest value today. These are priority use cases, not a full list of clients.','t':t})
    out+=blk(f'ed108-s{i}',{'status':'ok','title':'What does "maximum customer value" look like in practice?','t':{5:seg,10:'EXCEPTIONAL CUSTOMER EXPERIENCE',7:good,12:'VS',9:'BAD CUSTOMER EXPERIENCE',6:bad}})
    keys=[9,7,6,8,12,10,11,13]
    out+=blk(f'ed109-s{i}',{'status':'ok','title':'How does the money flow in this case?','t':dict([(14,seg)]+list(zip(keys,flow)))})
open('/home/claude/nmp-decks/decks/longevity-biotech/research/59-longevity-biotech-deck-06-value-creation-results-research-2026-12-03.md','w').write(out)
