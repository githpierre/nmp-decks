import yaml, re, glob
D='/home/claude/nmp-decks/decks/agritech/'
P=D+'extras.yaml'
X=[x for x in (yaml.safe_load(open(P)) or []) if x['slide'].get('id')=='pp_s06']
for x in X:
    x['link']='ed104 YEARS OF FIELD DATA and MIXED FLEET FIT, and how each business model gets paid for them'
    x['slide']['title']='How do AgriTech companies\n\nactually make money?'
txt=open(glob.glob(D+'research/*11-signals*')[0]).read()
C={}
for m in re.finditer(r'## (\d+) \|.*?\n```yaml\n(.*?)```',txt,re.S): C[int(m.group(1))]=yaml.safe_load(re.sub(r'^(note|why_it_matters): (.*)$',lambda q:q.group(1)+': '+repr(q.group(2)).replace(chr(92)+chr(39),chr(39)*2) if False else q.group(1)+': "'+q.group(2).replace(chr(34),chr(39))+'"',m.group(2),flags=re.M))
def S(n): return [{k:str(v) for k,v in s.items()} for s in C[n]['sources']]
SIG=dict(pill='SIGNAL',section='Market opportunity')
new=[
 dict(after='ed032',link='ed032, signal 1 of the list',slide=dict(id='xa_halter',type='share_waffle',**SIG,fresh={'period':'total','end':'2026-11'},
  title='One in five New Zealand dairy cows\nnow wears a Halter collar',
  on='Wear a collar',off='No collar',unit='cows',years=[dict(x='NOVEMBER 2026',k=21,n=100,p=21)],big='21%',kicker='WHY IT IS HOT',
  story='Virtual fences are already a mainstream purchase in a major dairy country, a sign of a hot market.\nOne million cows wear the collar, out of a national herd of about 4.7 million.',
  note=['We used the Farmers Weekly report of November 16, 2026, on Halter’s milestone','of one million collared cows. The share is rounded, out of a herd of 4.72 million']),sources=S(1)),
 dict(after='xa_halter',link='ed032, signal 2 of the list',slide=dict(id='xa_india',type='x/sig_key_trend',**SIG,fresh={'period':'total','end':'2026-10'},
  title='India has created 110 million digital\nfarmer IDs in a little over a year',
  t={9:'70',10:'AUG 2025',12:'110',13:'OCT 2026',15:'×1.6',16:'WHY IT IS HOT',17:'Verified farmer IDs make credit, insurance and farm apps far easier to sell, a sign of a hot market for tools built on them.\n\n\nThe bars count farmer IDs in millions. IDs are not paying customers of any app.'},
  vbars=[70.45,110],note='We used the progress releases of India’s Ministry of Agriculture from August 2025 to October 2026, converted from crore'),sources=S(2)),
 dict(after='xa_india',link='ed032, signal 3 of the list',slide=dict(id='xa_brazil',type='x/sig_key_trend',**SIG,fresh={'period':'year','end':'2026-07'},
  title='Microbes now treat 8.9M hectares of\nBrazil’s second corn crop each season',
  t={9:'3.4',10:'2020/21',12:'8.9',13:'2025/26',15:'×2.6',16:'WHY IT IS HOT',17:'Biological inputs have moved from niche crops into one of the largest grain crops in the world, a sign of a hot market.\n\n\nThe bars show hectares treated with a single bacterial inoculant, in millions.'},
  vbars=[3.37,8.91],note='We used the Kynetec FarmTrak series for Azospirillum inoculants on Brazil’s second corn crop, in a study of October 2026'),sources=S(4)),
 dict(after='xa_brazil',link='ed032, signal 4 of the list',slide=dict(id='xa_dji',type='kpis',**SIG,fresh={'period':'total','end':'2025-12'},
  title='DJI has put more than 600,000\nfarm drones to work around the world',
  items=[dict(value='600K+',label='Farm drones deployed by DJI worldwide by the end of 2025, up from 400K'),
         dict(value='3,500',label='Service and repair centers that keep these drones flying in the field'),
         dict(value='100+',label='Countries and regions where DJI farm drones now spray and map crops')],
  why='This is a sign of a hot market because drones grew about 50% in a single year and now come with a repair network that farmers can rely on.',
  note='We used the DJI agriculture industry report of April 2026. These are company figures, not audited sales'),sources=S(6)),
 dict(after='xa_dji',link='ed032, signal 5 of the list',slide=dict(id='xa_genai',type='share_waffle',**SIG,fresh={'period':'half','end':'2026-07'},
  title='17% of farmers already use\ngenerative AI for farm tasks',
  on='Use generative AI',off='Do not use it',unit='farmers',years=[dict(x='2026 SURVEY',k=17,n=100,p=17)],big='17%',kicker='WHY IT IS HOT',
  story='Farmers try AI assistants far faster than they adopt new machines, a sign of a hot market for farm-specific tools.\nUse does not mean they pay, and general chatbots are included.',
  note=['We used the McKinsey Global Farmer Insights survey of 2026, fielded April to July','among 5,500 farmers in ten countries. The share counts use, not paid subscriptions']),sources=S(8)),
 dict(after='xa_genai',link='ed032, signal 6 of the list',slide=dict(id='xa_deals',type='sx_stat_strip',**SIG,fresh={'period':'month','end':'2026-11'},
  title='Farm tech buyers made five buyouts\nfrom March to November 2026',headline='Acquisitions of farm technology firms announced in 2026',
  stats=[dict(v='5',l='Buyouts by BASF, CropX, Source.ag, Deere and StoneX this year'),dict(v='4',l='Of them announced in the last four months, from August to November'),dict(v='2',l='Bought in November alone, Orchard AI by Deere and GrainFox by StoneX')],
  story='Equipment groups and farm platforms now buy data, automation and crop protection startups, a sign of a hot market and of real exit routes for founders.',
  note=['We used the five buyer announcements from March to November 2026. Prices were not','disclosed, and the timeline does not claim that all farm tech deals have increased']),sources=S(9)),
 dict(after='xa_deals',link='ed032, signal 7 of the list',slide=dict(id='xa_source',type='kpis',**SIG,fresh={'period':'total','end':'2026-10'},
  title='Source.ag’s AI now helps run more\nthan 500 commercial greenhouses',
  items=[dict(value='500+',label='Commercial greenhouses using its AI, up from 300+ in March 2025'),
         dict(value='25',label='Countries where growers use it to plan crops and steer the climate'),
         dict(value='13',label='Of the 25 largest high-tech growers in the world are its customers')],
  why='This is a sign of a hot market because large growers now pay for AI that runs their existing greenhouses instead of building new indoor farms.',
  note='We used the Source.ag release of October 2026 on its purchase of Optimal and its March 2025 release'),sources=S(10)),
 dict(after='ed095',link='ed095, farm size and local conditions decide how fast farms adopt new tools',slide=dict(id='xa_europe',type='sx_stat_strip',section='Tech and infra',
  title='French farmers use farm tech at\nmore than twice the rate of Spain',headline='Farmers who use at least one farm technology, 2026',
  stats=[dict(v='65%',l='Of surveyed farmers in France use at least one farm technology'),dict(v='50%',l='Of surveyed farmers in Germany, in the same survey'),dict(v='27%',l='Of surveyed farmers in Spain, less than half the French share')],
  story='Neighbors in Europe adopt farm technology at very different speeds. Sales plans, channels and training must follow each country, not a single European average.',
  note=['We used the 2026 McKinsey Global Farmer Insights survey and its November','analysis of Europe. Adoption means using at least one farm technology']),sources=S(5)),
 dict(after='pp_s06',link='pp_s06, greenhouse produce sales, one of the business models on the money map',slide=dict(id='xa_bounti_gap',type='sx_faceoff',section='Value creation',
  title='Local Bounti still loses $1.07 from\noperations for every $1 of sales',
  cards=[dict(name='2026, 9 months',hl=True,stats=[dict(v='−$1.07',l='operating result per $1 of sales'),dict(v='$39.6M',l='sales over the first nine months')]),
         dict(name='2025, 9 months',stats=[dict(v='−$1.38',l='operating result per $1 of sales'),dict(v='$35.9M',l='sales over the first nine months')])],
  story='Selling produce from indoor farms brings revenue, but not yet profit. Even with higher sales, the costs of buildings, energy and staff still exceed what grocers pay.',
  note=['We divided the loss from operations by sales in the SEC filing of November 2026','These are operating losses, not net losses, and the ratios are our own arithmetic']),sources=S(7)),
 dict(after='pp_s11b',link='pp_s11b, indoor farms whose costs outran what grocers paid',slide=dict(id='xa_bounti_fall',type='sx_faceoff',section='Startup killers',
  title='Local Bounti fell from $138.06 a share\nto $0.75 as indoor farms lost favor',
  cards=[dict(name='Nov 2026',hl=True,stats=[dict(v='$0.75',l='closing price on November 27, 2026'),dict(v='−99.5%',l='fall from its all-time closing high')]),
         dict(name='Nov 2021',stats=[dict(v='$138.06',l='all-time closing high, November 24, 2021'),dict(v='Peak',l='at the height of the indoor farm boom')])],
  story='Public investors erased almost all the value of a listed indoor farm. Growing food indoors did not remove the high cost of buildings, energy and labor.',
  note=['We compared split-adjusted closing prices from Macrotrends and Quiver Quantitative','The 99.5% fall is 1 minus 0.75 divided by 138.06, our own arithmetic on these prices']),sources=S(3)),
]
LV=yaml.safe_load(open(D+'live.yaml'))
K=LV.pop('ed201',None) or yaml.safe_load(open(D+'pp_s11.yaml'))
yaml.safe_dump(K,open(D+'pp_s11.yaml','w'),allow_unicode=True,sort_keys=False,width=1000)
yaml.safe_dump(LV,open(D+'live.yaml','w'),allow_unicode=True,sort_keys=False,width=1000)
K=dict(K); K['id']='pp_s11'; K['section']='Startup killers'
SV=dict(id='pp_s11b',type='pp_survivors',section='Startup killers',title='What separates AgriTech\n\nsurvivors from failures?',
 rows=[dict(failed_company='AppHarvest',ini='A',src='../../assets/logos/appharvest.png',why_it_failed='Crop losses and turnover hurt yields',explanation='Skilled pickers cut waste and raise harvest yields',lesson='Train growers before you expand'),
       dict(failed_company='Bowery Farming',ini='B',src='../../assets/logos/boweryfarming.png',why_it_failed='High farm costs outpaced produce prices',explanation='Shoppers must pay enough to cover indoor costs',lesson='Grow crops worth premium prices'),
       dict(failed_company='Fifth Season',ini='FS',src='../../assets/logos/pp_live/agritech/s11-04.png',why_it_failed='Lead investor quit before the round closed',explanation='Big builds need committed money before work starts',lesson='Lock in funding before building'),
       dict(failed_company='Kalera',ini='K',src='../../assets/logos/kalera--symbol.png',why_it_failed='Operating losses forced asset liquidation',explanation='Power costs keep climbing while farms grow greens',lesson='Budget for indoor lighting costs'),
       dict(failed_company='80 Acres Farms',ini='8',src='../../assets/logos/80-acres-farms.png',why_it_failed='Expansion ended when funding ran out',explanation='Each acquired site adds workers and running costs',lesson='Keep farm mergers within cash limits')],
 note=['We compared AgriTech companies that failed or hit a major setback with the ones that survived','We used company statements and the press, and all our sources are listed at the end of the report'])
new=[dict(after='ed200',link='ed200 COSTLY SCALE and CASH RUNWAY, shown company by company',slide=K),
     dict(after='pp_s11',link='pp_s11, what the survivors did instead of the failures above',slide=SV)]+new
yaml.safe_dump(X+new,open(P,'w'),allow_unicode=True,sort_keys=False,width=1000)
print(len(X+new))
