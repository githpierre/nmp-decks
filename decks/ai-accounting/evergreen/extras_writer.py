import yaml, re, glob
D='/home/claude/nmp-decks/decks/ai-accounting/'
P=D+'extras.yaml'
X=[x for x in (yaml.safe_load(open(P)) or []) if x['slide'].get('id')=='pp_s06']
for x in X:
    x['link']='ed104 FAST SWITCHING and TRUST OF BIG FIRMS, and how each business model gets paid for them'
txt=open(glob.glob(D+'research/*11-signals*')[0]).read()
C={}
for m in re.finditer(r'## (\d+)\. .*?\n```yaml\n(.*?)```',txt,re.S):
    C[int(m.group(1))]=yaml.safe_load(re.sub(r'^(note|why_it_matters|title): (.*)$',lambda q:q.group(1)+': "'+q.group(2).strip('"').replace(chr(34),chr(39))+'"',m.group(2),flags=re.M))
def S(n): return [{k:str(v) for k,v in s.items()} for s in C[n]['sources']]
SIG=dict(pill='SIGNAL',section='Market opportunity')
new=[
 dict(after='ed032',link='ed032, signal 1 of the list',slide=dict(id='xa_rillet',type='x/sig_key_trend',**SIG,fresh={'period':'total','end':'2026-11'},
  title='Rillet grew from 100 to nearly 1,000\ncustomers in less than two years',
  t={9:'100',10:'DEC 2024',12:'~1,000',13:'NOV 2026',15:'×10',16:'WHY IT IS HOT',17:'Companies now move their core books onto an AI-native ledger, including listed firms, instead of adding one more AI tool, a sign of a hot market.\n\n\nThe bars count customers reported by Rillet. They are not revenue figures.'},
  vbars=[100,1000],note='We used Rillet’s funding update of August 2026 and its London office release of November 9, 2026, where it reports nearly 1,000 customers'),sources=S(1)),
 dict(after='xa_rillet',link='ed032, signal 2 of the list',slide=dict(id='xa_taxai',type='x/sig_key_trend',**SIG,fresh={'period':'year','end':'2026-03'},
  title='Firms using AI for tax research rose\nfrom 33% to 60% in a single year',
  t={9:'33%',10:'2025',12:'60%',13:'2026',15:'×1.8',16:'WHY IT IS HOT',17:'Tax firms are adopting specialist AI tools almost twice as widely as a year ago, a sign of a hot market.\n\n\nThe bars show the share of surveyed tax professionals whose firm has adopted AI tax research.'},
  vbars=[33,60],note='We used the CPA.com and Blue J survey of 1,000 US tax professionals in March 2026, as reported by the NJCPA. The panel changed between the two years'),sources=S(2)),
 dict(after='xa_taxai',link='ed032, signal 3 of the list',slide=dict(id='xa_bluej',type='kpis',**SIG,fresh={'period':'total','end':'2026-11'},
  title='Blue J’s recurring revenue grew 165%\nin 15 months as tax firms adopt it',
  items=[dict(value='165%',label='Growth of its recurring revenue in the 15 months since its Series D'),
         dict(value='6,500+',label='Organizations that use it, including Big Four and Fortune 100 firms'),
         dict(value='14M+',label='Tax questions answered by its research engine since it launched')],
  why='This is a sign of a hot market because a specialist tax AI turns heavy daily use by accountants into fast growing revenue from large and small firms.',
  note='We used Blue J’s release of November 10, 2026 and its Series E page. These are company figures, not audited results'),sources=S(4)),
 dict(after='xa_bluej',link='ed032, signal 4 of the list',slide=dict(id='xa_funding',type='sx_faceoff',**SIG,fresh={'period':'year','end':'2026-12'},
  title='AI accounting startups closed {db.big_2026} rounds\nof $100M or more in 2026, up from {db.big_2025}',
  cards=[dict(name='2025',stats=[dict(v='{db.big_2025}',l='rounds of $100M or more'),dict(v='{db.total_2025}',l='raised in all, in {db.n_2025} rounds')]),
         dict(name='2026 SO FAR',hl=True,stats=[dict(v='{db.big_2026}',l='rounds of $100M or more'),dict(v='{db.total_2026}',l='raised in all, in {db.n_2026} rounds')])],
  story='Investors now write much bigger checks to the leaders, a sign of a hot market. {db.big1_name} raised {db.big1_amt} in {db.big1_year}, the biggest round since 2024.',
  note=['We added up every equity round raised by AI accounting startups in our own database, and','we left out IPOs, debt and grants. 2026 runs to mid-November, undisclosed rounds count as zero']),sources=[]),
 dict(after='xa_funding',link='ed032, signal 5 of the list',slide=dict(id='xa_deals',type='sx_stat_strip',**SIG,fresh={'period':'month','end':'2026-11'},
  title='Buyers announced six AI accounting\ndeals from June to November 2026',headline='Acquisitions of AI accounting businesses announced in 2026',
  stats=[dict(v='6',l='Deals by MoonPay, Accrual, Inkle, Intuit, AAB and Mercer Advisors'),dict(v='3',l='Of them announced in three weeks, from mid-October to early November'),dict(v='2',l='Bought by accounting and advisory groups, AAB and Mercer Advisors')],
  story='Payment firms, software vendors and accounting groups now buy AI accounting teams instead of building them, a sign of a hot market and of real exit routes for founders.',
  note=['We used the six buyer announcements from June 22 to November 5, 2026. Intuit’s deal is an','agreement, Inkle bought a division, and the list does not claim to count every deal']),sources=S(3)),
 dict(after='xa_deals',link='ed032, signal 6 of the list',slide=dict(id='xa_anz',type='share_waffle',**SIG,fresh={'period':'year','end':'2026-11'},
  title='68% of surveyed firms in Australia and\nNew Zealand use built-in AI every week',
  on='Use it daily or weekly',off='Less often or never',unit='firms',years=[dict(x='2026 SURVEY',k=68,n=100,p=68)],big='68%',kicker='WHY IT IS HOT',
  story='AI inside tax, audit and accounting software is already part of the routine of most firms, a sign of a hot market.\nThis counts use of AI built into their software, not paid add-ons.',
  note=['We used the Wolters Kluwer release of November 2026 on its Future Ready','Accountant report. Australia and New Zealand are pooled, use is self-reported']),sources=S(5)),
 dict(after='xa_anz',link='ed032, signal 7 of the list',slide=dict(id='xa_bdo',type='share_waffle',**SIG,fresh={'period':'year','end':'2026-11'},
  title='99% of surveyed finance leaders use AI\nin figures that their auditors review',
  on='Use AI in reviewed figures',off='Do not',unit='leaders',years=[dict(x='2026 SURVEY',k=99,n=100,p=99)],big='99%',kicker='WHY IT IS HOT',
  story='AI has moved into the numbers that auditors check, such as estimates and tax provisions, a sign of a hot market for tools with clear trails.\nIt means at least one use, not full automation.',
  note=['We used BDO’s third Audit Innovation Survey, published November 4, 2026. The share counts','leaders using AI for at least one estimate or judgment reviewed by an external auditor']),sources=S(6)),
 dict(after='MATURITY_AFTER',link='MATURITY_LINK',slide=dict(id='xa_maturity',type='sx_stat_strip',section='Market challenges',
  title='Only 18% of surveyed accounting firms\nhave reached mature AI adoption',headline='Accounting firm leaders by stage of AI adoption, 2026',
  stats=[dict(v='90%',l='Of firm leaders have at least started to use AI in their work'),dict(v='56%',l='Use AI actively in their daily work, beyond first trials'),dict(v='18%',l='Have reached mature adoption, with AI built into how they work')],
  story='Almost every firm has tried AI, but few run it at scale. Vendors still have to help firms change how they work, not just sell access to a tool.',
  note=['We used the BILL and NewtonX survey of 207 accounting firm leaders, reported by CPA.com','in March 2026. The shares add up the four stages of adoption, so they are cumulative']),sources=S(7)),
 dict(after='pp_s06',link='pp_s06, close software for big teams, one of the business models on the money map',slide=dict(id='xa_blackline',type='sx_faceoff',section='Value creation',
  title='BlackLine went from an operating loss\nto an 8.6% margin in three years',
  cards=[dict(name='Q3 2026',hl=True,stats=[dict(v='8.6%',l='GAAP operating margin'),dict(v='4.3%',l='margin a year earlier, in Q3 2025')]),
         dict(name='Q3 2023',stats=[dict(v='−0.7%',l='GAAP operating margin'),dict(v='5.0%',l='margin a year later, in Q3 2024')])],
  story='Close software sold to large finance teams can turn a solid profit once it reaches scale. The margin covers the whole company, not only its AI products.',
  note=['We compared the same quarter from 2023 to 2026 in BlackLine’s earnings releases and','its 10-Q filing of November 2026. BlackLine is a listed incumbent, not a startup']),sources=S(8)),
]
SV=dict(id='pp_s11b',type='pp_survivors',section='Startup killers',title='What separates AI accounting\n\nsurvivors from the failures?',
 rows=[dict(failed_company='ScaleFactor',ini='S',why_it_failed='Humans performed work sold as automation',explanation='Human work could not support the promised scale',lesson='Make software do the actual bookkeeping'),
       dict(failed_company='Bench',ini='B',src='../../assets/logos/bench.png',why_it_failed='Bad automation delayed client books',explanation='Bad automation delayed books and drove customers away',lesson='Check automated books before tax deadlines'),
       dict(failed_company='Botkeeper',ini='B',src='../../assets/logos/botkeeper.png',why_it_failed='Customer mergers wiped out major revenue',explanation='Large accounting firm mergers removed crucial revenue',lesson='Spread sales across many accounting firms'),
       dict(failed_company='FINNX',ini='F',why_it_failed='Ran out of runway before launch',explanation='Interested firms waited but the product remained unfinished',lesson='Launch before the funding runs out'),
       dict(failed_company='Bench',ini='B',src='../../assets/logos/bench.png',why_it_failed='Shut down days before tax season',explanation='Clients need their records even if you close',lesson='Never leave clients stuck without their books')],
 note=['We tracked the AI accounting startups that shut down, went bankrupt or were sold for little','We used court filings and the press, and all the sources are included at the end of the report'])
import sys
MA,ML=sys.argv[1],sys.argv[2]
for n in new:
    if n['after']=='MATURITY_AFTER': n['after'],n['link']=MA,ML
new=[dict(after='ed200',link='ed200, the failures that the live survivors table names one by one',slide=SV)]+new
yaml.safe_dump(X+new,open(P,'w'),allow_unicode=True,sort_keys=False,width=1000)
print(len(X+new))
