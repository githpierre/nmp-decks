import yaml, re, glob
D='/home/claude/nmp-decks/decks/ai-agent-observability/'
L='../../assets/logos/pp_live/ai-agent-observability/'
t=open(glob.glob(D+'research/*11-signals*')[0]).read()
C={int(m.group(1)):yaml.safe_load(m.group(2)) for m in re.finditer(r'### (\d+)\n```yaml\n(.*?)```',t,re.S)}
def S(n): return [{k:str(v) for k,v in s.items()} for s in C[n]['sources']]
SIG=dict(pill='SIGNAL',section='Market opportunity')
X=[dict(after='ed104',link='ed104, one platform for every team, which changes how vendors charge',slide=dict(id='pp_s06',type='pp_value',section='Value creation',
  title='What business models work\nin AI agent observability?',axes=['Developers','Large enterprises','Per','trace','Flat','fee'],
  groups=[dict(name='Usage-based traces',x=0.22,y=0.25,logos=[dict(src=L+'s06-03.png'),dict(src=L+'s06-04.png')]),
          dict(name='Seats plus usage',x=0.45,y=0.5,logos=[dict(src=L+'s06-02.png')]),
          dict(name='Enterprise contract',x=0.68,y=0.78,logos=[dict(src=L+'s06-00.png'),dict(src=L+'s06-01.png')])],
  note=['We placed each company by how its business model works, from pricing pages and filings','Positions are our reading, and you will find all the sources we used at the end of the report']))]
new=[
 dict(after='ed032',link='ed032, signal 1 of the list',sources=S(1),slide=dict(id='xs_arize',type='sx_stat_strip',**SIG,fresh={'period':'month','end':'2026-08'},
  title='Dynatrace agreed to pay $915M for Arize,\nabout seven times the money it raised',headline='The largest price yet for an agent observability company',
  stats=[dict(v='$915M',l='Cash and stock agreed by Dynatrace in August 2026'),dict(v='$131M',l='Money Arize had raised since its founding in 2020'),dict(v='7x',l='Price paid against the funding the company raised')],
  story='A listed monitoring group paid a large premium for agent evals and tracing, a sign of a hot market. Buyers now see watching AI agents as core infrastructure.',
  note=['We used the Dynatrace release of August 13, 2026 and Arize funding records','The 7x is $915M divided by $131M, and the deal mixes cash with replacement shares'])),
 dict(after='xs_arize',link='ed032, signal 2 of the list',sources=S(3),slide=dict(id='xs_langchain',type='kpis',**SIG,fresh={'period':'month','end':'2026-11'},
  title='LangChain raised $300M at a $3B value\nas 7,000+ groups use LangSmith',
  items=[dict(value='$300M',label='Raised in its Series C in November 2026, led by Alphabet’s CapitalG'),dict(value='$3B',label='Valuation after the round, 2.4 times its value of October 2025'),dict(value='7,000+',label='Organizations that use LangSmith, its paid platform for agents')],
  why='This is a sign of a hot market because investors more than doubled the value of the best-known agent platform in about a year, led by Alphabet.',
  note='We used LangChain’s November 2026 announcement and coverage by Sacra. The count of organizations is not a count of paying customers')),
 dict(after='xs_langchain',link='ed032, signal 3 of the list',sources=S(1),slide=dict(id='xs_deals',type='sx_stat_strip',**SIG,fresh={'period':'month','end':'2026-08'},
  title='Six agent observability specialists\nwere bought by bigger groups in 2026',headline='Acquisitions announced from January to August 2026',
  stats=[dict(v='6',l='Specialists bought from January to August 2026'),dict(v='$915M',l='Largest price, paid by Dynatrace for Arize'),dict(v='$80M',l='Top of the reported price range for Traceloop')],
  story='Platforms now pay to own the layer that watches AI agents, a sign of a hot market. Buyers include ClickHouse, ServiceNow, OpenAI, Cisco and Dynatrace.',
  note=['We used the buyers’ releases and the press for six deals announced in 2026','Most prices were not disclosed, so we show only the two that were made public'])),
 dict(after='xs_deals',link='ed032, signal 4 of the list',sources=S(2),slide=dict(id='xs_braintrust',type='x/sig_key_trend',**SIG,fresh={'period':'total','end':'2026-02'},
  title='Braintrust’s valuation rose from $150M\nto $800M in 16 months',
  t={9:'$150M',10:'OCT 2024',12:'$800M',13:'FEB 2026',15:'×5.3',16:'WHY IT IS HOT',17:'Investors paid five times more for the same company in under a year and a half, a sign of a hot market.\n\n\nNotion, Stripe, Replit and Ramp use it to test and trace their AI agents before and after each release.'},
  vbars=[150,800],note='We used the post-money values reported for the Series A of October 2024 and the Series B of February 2026')),
 dict(after='xs_braintrust',link='ed032, signal 5 of the list',sources=S(5),slide=dict(id='xs_raindrop',type='x/sig_key_trend',**SIG,fresh={'period':'month','end':'2026-09'},
  title='Raindrop went from $15M to $50M\nof funding in nine months',
  t={9:'$15M',10:'DEC 2025',12:'$50M',13:'SEP 2026',15:'×3.3',16:'WHY IT IS HOT',17:'Investors came back within a year to fund live monitoring of AI agents, a sign of a hot market.\n\n\nVercel, Clay and Framer run Raindrop on the live traffic of their own agents to catch silent failures.'},
  vbars=[15,50],note='We used Raindrop’s seed announcement of December 2025 and its Series A of September 2026, total funding')),
 dict(after='xs_raindrop',link='ed032, signal 6 of the list',sources=S(6),slide=dict(id='xs_datadog',type='kpis',**SIG,fresh={'period':'quarter','end':'2026-09'},
  title='Datadog now counts more than\n850 AI customers',
  items=[dict(value='850+',label='AI customers in late September, against about 750 in late June'),dict(value='39',label='AI customers that each spend more than $1M a year on Datadog'),dict(value='1/3',label='Share of all its customers using at least one of its AI products')],
  why='This is a sign of a hot market because the largest monitoring company adds AI customers every quarter, and they pay to watch AI in production.',
  note='We used Datadog’s results and earnings call for the third quarter of 2026, published in November 2026')),
 dict(after='xs_datadog',link='ed032, signal 7 of the list',sources=S(7),slide=dict(id='xs_patronus',type='sx_faceoff',**SIG,fresh={'period':'total','end':'2026-06'},
  title='Patronus AI says its revenue grew\nmore than 15 times in a year',
  cards=[dict(name='FEBRUARY 2025',stats=[dict(v='$20M',l='raised in all so far'),dict(v='2023',l='year it was founded')]),
         dict(name='JUNE 2026',hl=True,stats=[dict(v='$70M',l='raised in all after its Series B'),dict(v='15x',l='revenue growth in a year')])],
  story='Agent testing went from a research topic to a fast-growing budget line, a sign of a hot market. Datadog and Samsung joined its latest round.',
  note=['We used TechCrunch for February 2025 and the June 2026 Patronus AI announcement','The 15x revenue growth is a company claim, not an audited figure for the year'])),
 dict(after='ed136',link='ed136, only about half of agent teams run any evals yet',sources=S(8),slide=dict(id='xs_evals',type='share_waffle',section='Market challenges',
  title='Only 52% of organizations test their agents\nwith evals, against 89% that trace them',
  on='Run evals',off='No evals yet',unit='organizations',years=[dict(x='LATE 2025',k=52,n=100,p=52)],big='52%',kicker='WHAT IT MEANS',
  story='Most teams can see what their agents did, but far fewer check whether it was right. That gap slows adoption and is the opening that evals vendors sell into.',
  note=['We used LangChain’s survey of more than 1,300 practitioners, run in November and December 2025','The survey reaches people close to LangChain, so the shares may be higher than in the whole market'])),
 dict(after='ed206',link='ed206, strategic exit: they win when a big platform buys them at a premium',sources=S(10),slide=dict(id='xs_traceloop',type='sx_faceoff',section='Startup strategies',
  title='Traceloop sold for up to $80M\nafter raising only $6.1M',
  cards=[dict(name='MONEY RAISED',stats=[dict(v='$6.1M',l='raised before the sale'),dict(v='2022',l='year it was founded')]),
         dict(name='MARCH 2026',hl=True,stats=[dict(v='$80M',l='top of the reported price'),dict(v='13x',l='price against money raised')])],
  story='A tiny team built an open-source standard that a large buyer wanted. Owning a standard can be worth more than a large sales team or big funding.',
  note=['We used Traceloop’s disclosed funding and the price range reported by Calcalist','The 13x uses the top of the $60M to $80M range, the low end gives about 10x']))]
yaml.safe_dump(X+new,open(D+'extras.yaml','w'),allow_unicode=True,sort_keys=False,width=1000)
print(len(X+new), sorted(C))
