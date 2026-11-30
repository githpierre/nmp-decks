import yaml, re, glob
D='/home/claude/nmp-decks/decks/rl-environments/'
X=[x for x in (yaml.safe_load(open(D+'extras.yaml')) or []) if x['slide'].get('id')=='pp_s06']
for x in X: x['link']='ed104 TRUST OF BIG LABS, and how each business model gets paid by those labs'
t=open(glob.glob(D+'research/*11-signals*')[0]).read()
C={int(m.group(1)):yaml.safe_load(m.group(2)) for m in re.finditer(r'## (\d+) \| .*?\n```yaml\n(.*?)```',t,re.S)}
def S(n): return [{k:str(v) for k,v in s.items()} for s in C[n]['sources']]
SIG=dict(pill='SIGNAL',section='Market opportunity')
new=[
 dict(after='ed032',link='ed032, signal 1 of the list',sources=S(1),slide=dict(id='xr_mercor',type='x/sig_key_trend',**SIG,fresh={'period':'month','end':'2026-06'},
  title='Mercor’s yearly sales pace grew from\n$500M to $2B in nine months',
  t={9:'$500M',10:'SEP 2025',12:'$2B',13:'JUN 2026',15:'×4',16:'WHY IT IS HOT',17:'Labs now pay experts at a fast growing pace to write tasks and build practice worlds, a sign of a hot market.\n\n\nThese are gross sales, most of which go to the contractors, and they cover more than environments.'},
  vbars=[0.5,2.0],note='We used The Information’s reports of April 9 and July 6, 2026 on Mercor’s gross annualized revenue. These are not audited annual sales')),
 dict(after='xr_mercor',link='ed032, signal 2 of the list',sources=S(3),slide=dict(id='xr_micro1',type='x/sig_key_trend',**SIG,fresh={'period':'month','end':'2026-08'},
  title='micro1’s yearly sales pace grew from\n$100M to $500M in eight months',
  t={9:'$100M',10:'DEC 2025',12:'$500M',13:'AUG 2026',15:'×5',16:'WHY IT IS HOT',17:'Demand for expert training work is not limited to one supplier, a sign of a hot market, as labs spread their orders.\n\n\nThe figures are gross sales of micro1’s whole training data business, including its environments.'},
  vbars=[0.1,0.5],note='We used TechCrunch’s August 20, 2026 report, based on a person familiar with the company’s finances. These are gross run rates, not audited sales')),
 dict(after='xr_micro1',link='ed032, signal 3 of the list',sources=S(9),slide=dict(id='xr_handshake',type='kpis',**SIG,fresh={'period':'total','end':'2026-11'},
  title='Handshake AI says it has paid $250M\nto companies that license their work data',
  items=[dict(value='$250M',label='Paid out to partner companies that license their own work data'),dict(value='1,000+',label='Partner companies that sell their data to Handshake AI for training'),dict(value='~$1B',label='Gross yearly sales pace of its whole AI business in April 2026')],
  why='This is a sign of a hot market because AI training suppliers now pay real money, at scale, for company work data to build realistic practice worlds.',
  note='We used Handshake’s data partnership page on November 30, 2026, and The Information of April 13, 2026. The payout period is not disclosed')),
 dict(after='xr_handshake',link='ed032, signal 4 of the list',sources=S(8),slide=dict(id='xr_hub',type='kpis',**SIG,fresh={'period':'total','end':'2026-02'},
  title='Prime Intellect’s open hub drew over\n1,000 environments in under six months',
  items=[dict(value='1,000+',label='Unique environments created on the hub after its launch in August 2025'),dict(value='250+',label='Creators who built and shared environments on the hub by February 2026'),dict(value='100K+',label='Downloads of environments from the hub, counted from launch to February')],
  why='This is a sign of a hot market because developers adopted a shared place to build and reuse practice worlds within a few months of its launch.',
  note='We used Prime Intellect’s figures of February 10, 2026. All three are lower bounds, and downloads are not unique users or paying clients')),
 dict(after='xr_hub',link='ed032, signal 5 of the list',sources=S(6),slide=dict(id='xr_deals',type='sx_stat_strip',**SIG,fresh={'period':'month','end':'2026-11'},
  title='Buyers made four deals for environment\nbuilders from February to November 2026',headline='Deals for environment builders announced in 2026',
  stats=[dict(v='2',l='Teams bought by Mercor, Sepal AI in February and Deeptune in July'),dict(v='$1.5B+',l='Reported talks for Mechanize before Google’s talent deal in September'),dict(v='1',l='Partnership, Handshake AI with Fireworks AI in November, for companies')],
  story='Data firms, big labs and training platforms now buy or sign environment teams instead of building them, a sign of a hot market and of real exits for founders.',
  note=['We used deal announcements and Business Insider reporting from February to November 2026','Prices were not disclosed, and the four examples are a selection, not a full count of deals'])),
 dict(after='xr_deals',link='ed032, signal 6 of the list',sources=[],slide=dict(id='xr_funding',type='sx_faceoff',**SIG,fresh={'period':'year','end':'2026-12'},
  title='RL environments startups raised {db.total_2026}\nin 2026, against {db.total_2024} in 2024',
  cards=[dict(name='2024',stats=[dict(v='{db.total_2024}',l='raised in all, in {db.n_2024} rounds'),dict(v='{db.big_2024}',l='rounds of $100M or more')]),
         dict(name='2026 SO FAR',hl=True,stats=[dict(v='{db.total_2026}',l='raised in all, in {db.n_2026} rounds'),dict(v='{db.big_2026}',l='rounds of $100M or more')])],
  story='Investors now put far more money into practice worlds and the expert data behind them, a sign of a hot market. {db.big1_name} raised {db.big1_amt} in {db.big1_year}.',
  note=['We added up every equity round raised by RL environments startups in our own database, and','we left out IPOs, debt and grants. 2026 runs to mid-November, undisclosed rounds count as zero'])),
 dict(after='xr_funding',link='ed032, signal 7 of the list',sources=S(4),slide=dict(id='xr_unsafe',type='share_waffle',**SIG,fresh={'period':'total','end':'2026-11'},
  title='Frontier agents acted unsafely in 60%\nof tests where the risk was hidden',
  on='Unsafe action',off='Safe action',unit='runs',years=[dict(x='NOVEMBER 2026',k=60,n=100,p=60)],big='60%',kicker='WHY IT IS HOT',
  story='Companies cannot deploy agents that miss hidden risks in routine work, so they need realistic worlds to train and test them, a sign of a hot market.\nThese are test runs, not real incidents.',
  note=['We used Mercor’s study of November 13, 2026 on five frontier models and twelve work tasks','108 of 180 runs were unsafe when the risk was implicit, and the study comes from a supplier'])),
 dict(after='ed132',link='ed132, scaling task output is hard because expert review and reliable graders must keep up',sources=S(2),slide=dict(id='xr_funnel',type='sx_faceoff',section='Market challenges',
  title='Only 32,079 of 805,598 coding candidates\nbecame tasks that agents could train on',
  cards=[dict(name='CANDIDATES',stats=[dict(v='805,598',l='code fixes linked to an issue and tests'),dict(v='41,349',l='set up and run with tests that fail first')]),
         dict(name='FINAL TASKS',hl=True,stats=[dict(v='32,079',l='tasks kept after checking the issue text'),dict(v='4%',l='of the starting candidates in the end')])],
  story='Raw code is plentiful, but tasks that run and score reliably are rare. Suppliers that automate setup and checks remove a costly bottleneck.',
  note=['We used Table 1 of the SWE-rebench V2 paper by Nebius researchers, published February 27, 2026','The yield is 32,079 divided by 805,598, and the tasks cover code written from 2014 to 2025'])),
 dict(after='pp_s06',link='pp_s06, data service contracts, one of the business models on the money map',sources=S(10),slide=dict(id='xr_split',type='share_waffle',section='Value creation',
  title='Contractors get about 65 cents of each\ndollar that Mercor bills to AI labs',
  on='Paid to contractors',off='Kept by Mercor',unit='cents',years=[dict(x='MIDPOINT ESTIMATE',k=65,n=100,p=65)],big='65¢',kicker='WHAT IT MEANS',
  story='Gross sales overstate what expert data suppliers keep. After paying the experts, about 35 cents of each dollar is left for software, staff and profit.',
  note=['We used The Information’s report that Mercor pays 60% to 70% of its sales to contractors','We show the midpoint, 65%, and the ratio was reported in 2025, so it may have changed since'])),
]
yaml.safe_dump(X+new,open(D+'extras.yaml','w'),allow_unicode=True,sort_keys=False,width=1000)
print(len(X+new))
