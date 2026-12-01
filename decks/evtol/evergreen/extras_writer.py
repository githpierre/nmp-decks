import yaml, re, glob
D='/home/claude/nmp-decks/decks/evtol/'
X=[x for x in (yaml.safe_load(open(D+'extras.yaml')) or []) if x['slide'].get('id') in ('pp_s06','pp_s0203')]
for x in X:
    if x['slide']['id']=='pp_s0203': x['after']='xe_funding'; x['link']='ed032, signal 7 of the list'; x['slide']['note']=['Joby press releases and quarterly calls are the main sources we used for this slide','The 2027 point is the date Joby gave in its November 2026 call, sources at the end']; continue
    x['link']='ed104 ROUTES AND PADS, real routes from day one, and how each business model gets paid for them'
t=open(glob.glob(D+'research/*11-signals*')[0]).read()
C={int(m.group(1)):yaml.safe_load(m.group(2)) for m in re.finditer(r'## (\d+)\n```yaml\n(.*?)```',t,re.S)}
def S(n): return [{k:str(v) for k,v in s.items()} for s in C[n]['sources']]
L='../../assets/logos/'
SIG=dict(pill='SIGNAL',section='Market opportunity')
cash_src=[dict(claim='Joby held $2.2B in cash and short-term investments at September 30, 2026',url='https://www.jobyaviation.com/news/joby-reports-third-quarter-2026-financial-results',date='2026-11-04',quote='$2.2 billion in cash, cash equivalents and short-term investments'),
 dict(claim='Archer held $1,353.6M in cash and short-term investments at September 30, 2026',url='https://www.sec.gov/Archives/edgar/data/0001824502/000182450226000087/archerq326earningspressr.htm',date='2026-11-09',quote='cash, cash equivalents and short-term investments'),
 dict(claim='Beta held $1,343.1M in cash at September 30, 2026',url='https://www.sec.gov/Archives/edgar/data/0001784570/000162828026069120/q32026earningsrelease.htm',date='2026-11-03',quote='cash and cash equivalents')]
new=[
 dict(after='ed032',link='ed032, signal 1 of the list',sources=S(4),slide=dict(id='xe_beta',type='x/sig_key_trend',**SIG,fresh={'period':'quarter','end':'2026-09'},
  title='Beta’s quarterly sales doubled\nto $17.7M in a single year',
  t={9:'$8.9M',10:'Q3 2025',12:'$17.7M',13:'Q3 2026',15:'×2',16:'WHY IT IS HOT',17:'An electric aircraft maker now grows real sales, not only orders, a sign of a hot market. Beta also raised its 2026 guidance.\n\n\nThe sales come from its airplanes, chargers and defense work, not from air taxi rides yet.'},
  vbars=[8.9,17.7],note='We used Beta’s third quarter 2026 results filed with the SEC on November 3, 2026. Growth was 98% year over year')),
 dict(after='xe_beta',link='ed032, signal 2 of the list',sources=S(1),slide=dict(id='xe_deals',type='sx_league',**SIG,fresh={'period':'month','end':'2026-08'},
  big='5',h0='BUYER AND TARGET',h1='NO.',h2='WHEN',kicker='WHY IT IS HOT',
  title='Five deals in a year turned eVTOL\nmakers into buyers of whole networks',
  rows=[dict(n=1,name='Joby + Blade passenger flights',src=L+'joby-aviation.png',v='Aug 2025',what='Routes and riders, up to $125M'),
        dict(n=2,name='Archer + Lilium patents',src=L+'archer-aviation.png',v='Oct 2025',what='About 300 patents, €18M'),
        dict(n=3,name='Beta on the NYSE',src=L+'beta-technologies.png',v='Nov 2025',what='IPO that raised $1.2B'),
        dict(n=4,name='Archer + Hawthorne Airport',src=L+'archer-aviation.png',v='Nov 2025',what='Los Angeles airport, $126M'),
        dict(n=5,name='Archer + Wisk, Insitu, SkyGrid',src=L+'wisk.png',v='Aug 2026',what='Paid in Archer shares to Boeing')],
  story='Leaders now buy operators, patents, airports and rivals instead of only raising cash, a sign of a hot market. The Boeing deal was still to close.',
  note=['We listed five deals from August 2025 to August 2026, from company releases and the press','The Beta amount comes from our database, and Boeing is paid in Archer shares, not cash'])),
 dict(after='xe_deals',link='ed032, signal 3 of the list',sources=S(3),slide=dict(id='xe_boeing',type='kpis',**SIG,fresh={'period':'total','end':'2026-11'},
  title='Boeing will own about 16.5% of Archer\nafter selling it Wisk and two other units',
  items=[dict(value='~16.5%',label='Share of Archer that Boeing should hold once the Wisk deal closes'),dict(value='19.75%',label='New Archer shares for Boeing, counted just before the closing'),dict(value='3',label='Boeing units sold to Archer: Wisk air taxis, Insitu drones and SkyGrid')],
  why='This is a sign of a hot market because the biggest US aircraft maker chose to own part of an eVTOL maker rather than go alone. Archer said the deal was nearing close in November.',
  note='We used Archer’s release of August 10, 2026, TechCrunch and Archer’s third quarter 2026 results. The stake is an estimate before closing')),
 dict(after='xe_boeing',link='ed032, signal 4 of the list',sources=S(11),slide=dict(id='xe_eipp',type='share_waffle',**SIG,fresh={'period':'total','end':'2026-11'},
  title='The US eVTOL pilot program now\nspans 26 of the 50 states',
  on='States with a project',off='Other states',unit='states',years=[dict(x='MARCH 2026',k=26,n=50,p=52)],big='26',kicker='WHY IT IS HOT',
  story='Washington opened real airspace to eVTOLs before full approval, a sign of a hot market. The FAA picked eight projects from over 30 proposals.\nSeven test flights had taken place by November 2026.',
  note=['We used the FAA announcement of March 9, 2026 and the FAA update of November 2, 2026','A state counts when one of the eight eVTOL pilot projects covers a part of its land'])),
 dict(after='xe_eipp',link='ed032, signal 5 of the list',sources=S(8),slide=dict(id='xe_joby',type='kpis',**SIG,fresh={'period':'quarter','end':'2026-09'},
  title='Joby’s quarterly sales jumped 144% to\n$55M with 17 aircraft in production',
  items=[dict(value='$55M',label='Sales in the third quarter of 2026, up 144% in a year, mostly from Blade'),dict(value='17',label='Aircraft in production at the end of September 2026, for service and tests'),dict(value='44,000+',label='Riders flown by Blade in the quarter, before Joby’s own aircraft join')],
  why='This is a sign of a hot market because the leader now runs a real passenger network while it builds its own aircraft. Most sales still come from helicopters and seaplanes.',
  note='We used Joby’s third quarter 2026 results of November 4, 2026, and Zacks for the growth rate')),
 dict(after='xe_joby',link='ed032, signal 6 of the list',sources=[],slide=dict(id='xe_funding',type='sx_faceoff',**SIG,fresh={'period':'year','end':'2026-12'},
  title='eVTOL startups raised {db.total_2026} in 2026\nso far, close to {db.total_2025} in all of 2025',
  cards=[dict(name='2025',stats=[dict(v='{db.total_2025}',l='raised in all, in {db.n_2025} rounds'),dict(v='{db.big_2025}',l='rounds of $100M or more')]),
         dict(name='2026 SO FAR',hl=True,stats=[dict(v='{db.total_2026}',l='raised in all, in {db.n_2026} rounds'),dict(v='{db.big_2026}',l='rounds of $100M or more')])],
  story='Investors put as much into eVTOL startups in ten and a half months as in all of 2025, with more big checks, a sign of a hot market. Volant and ARIDGE took the largest rounds.',
  note=['We added up every equity round raised by eVTOL startups in our own database, and','we left out IPOs, debt and grants. 2026 runs to mid-November, undisclosed rounds count as zero'])),
 dict(after='iv_safety',link='iv_safety, MISSED DATES: Joby and Archer once aimed at 2025 and now point to 2027',sources=S(2),slide=dict(id='xe_slip',type='sx_faceoff',section='Market challenges',
  title='Joby’s first passenger date slipped\nfrom 2024 to 2027 in five years',
  cards=[dict(name='FEB 2021',stats=[dict(v='2024',l='passenger service, said at the SPAC deal'),dict(v='2025',l='Dubai service, said in August 2024')]),
         dict(name='NOV 2026',hl=True,stats=[dict(v='2027',l='early commercial passenger flights'),dict(v='3',l='times the date has moved since 2021')])],
  story='Each slip means another year of spending before air taxi revenue. The new date depends on FAA test pilots starting the final flight tests.',
  note=['We used Joby’s SPAC news of 2021, Gulf News, AIAA and AIN’s report of November 10, 2026','Dates are Joby’s own public targets for the first flights with paying riders on board'])),
 dict(after='ed132',link='ed132, orders and letters of intent are not sales',sources=S(7),slide=dict(id='xe_eve',type='sx_stat_strip',section='Market challenges',
  title='Eve holds about 2,500 pre-orders\nand has delivered no aircraft yet',headline='Eve’s aircraft order book at the end of September 2026',
  stats=[dict(v='2,500',l='Aircraft in its pre-order book, down from about 2,700'),dict(v='0',l='Aircraft delivered, since none can fly riders before approval'),dict(v='2028',l='Year Eve now targets for its entry into service')],
  story='Big order books are letters of intent, not sales, and they can shrink, as Eve’s fell by about 200 aircraft. Buyers pay little until an aircraft is certified and delivered.',
  note=['We used Eve’s third quarter 2026 results, as reported on November 5, 2026','The pre-order book is valued at about $12.6B, a list price figure, not revenue'])),
 dict(after='ed212',link='ed212, EHang holds every certificate in China, and what happened to its sales since',sources=S(9),slide=dict(id='xe_ehang',type='x/sig_key_trend',section='Startup strategies',
  title='EHang’s first-half deliveries fell\nfrom 63 to 39 aircraft in a year',
  t={9:'63',10:'H1 2025',12:'39',13:'H1 2026',15:'−38%',16:'WHAT IT MEANS',17:'Even with every certificate in hand, sales depend on how fast China approves new sites and flights, which slowed after a light aircraft crash in June 2026.\n\n\nEHang then withdrew its 2026 sales guidance of RMB600M.'},
  vbars=[63,39],note='We added EHang’s quarterly deliveries from its first and second quarter 2026 results, which give the year-earlier quarters')),
 dict(after='pp_s06',link='pp_s06, how each business model gets paid, and what it still costs today',sources=S(6),slide=dict(id='xe_loss',type='sx_league',section='Value creation',
  big='$56.7',h0='COMPANY',h1='NO.',h2='PER $1',kicker='WHAT IT MEANS',
  title='Archer lost $56.7 on operations for\nevery $1 of sales in its third quarter',
  rows=[dict(n=1,name='Archer',src=L+'archer-aviation.png',v='$56.7',what='$289.2M lost on $5.1M of sales'),
        dict(n=2,name='Beta',src=L+'beta-technologies.png',v='$7.2',what='$127.8M lost on $17.7M of sales'),
        dict(n=3,name='Joby',src=L+'joby-aviation.png',v='$5.1',what='$278.1M lost on $55M of sales')],
  story='Even the listed leaders still spend many times what they earn. The sales that exist come mostly from helicopters, airplanes or chargers, not eVTOL rides.',
  note=['We divided the loss from operations by sales for the quarter to September 30, 2026','We used the SEC filings of Archer and Beta, and Zacks for the figures of Joby'])),
]
ALL=[x for x in X if x['slide']['id']!='pp_s0203']+new+[x for x in X if x['slide']['id']=='pp_s0203']
yaml.safe_dump(ALL,open(D+'extras.yaml','w'),allow_unicode=True,sort_keys=False,width=1000)
print(len(ALL))
