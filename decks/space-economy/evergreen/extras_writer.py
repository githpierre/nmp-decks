import yaml, re, glob
D='/home/claude/nmp-decks/decks/space-economy/'
X=[x for x in (yaml.safe_load(open(D+'extras.yaml')) or []) if x['slide'].get('id') in ('pp_s06','pp_s11')]
for x in X:
    if x['slide']['id']=='pp_s06': x['link']='ed104, shared networks and defense contracts, two of the ways space companies get paid'
t=open(glob.glob(D+'research/*11-signals*')[0]).read()
C={int(m.group(1)):yaml.safe_load(m.group(2)) for m in re.finditer(r'## (\d+)\. .*?\n```yaml\n(.*?)```',t,re.S)}
def S(n): return [{k:str(v) for k,v in s.items()} for s in C[n]['sources']]
SIG=dict(pill='SIGNAL',section='Market opportunity')
new=[
 dict(after='ed032',link='ed032, signal 1 of the list',sources=S(1),slide=dict(id='xs_starlink',type='kpis',**SIG,fresh={'period':'quarter','end':'2026-09'},
  title='Starlink reached 13.6M subscribers and\n$2.4B of operating income in a quarter',
  items=[dict(value='13.6M',label='Starlink subscribers at the end of September 2026, against 7.2M a year earlier'),dict(value='$5.2B',label='Sales of the SpaceX connectivity unit in the quarter, up 69% in a year'),dict(value='$2.4B',label='Operating income of that unit in the same quarter, almost double a year before')],
  why='This is a sign of a hot market because homes and firms now pay billions each quarter for a service delivered from orbit, at a large profit.',
  note='We used the SpaceX quarterly report for the three months to September 30, 2026. Subscribers count service lines, not unique people')),
 dict(after='xs_starlink',link='ed032, signal 2 of the list',sources=S(2),slide=dict(id='xs_backlog',type='x/sig_key_trend',**SIG,fresh={'period':'quarter','end':'2026-09'},
  title='Rocket Lab’s order book nearly doubled\nto $3.6B in nine months',
  t={9:'$1.8B',10:'DEC 2025',12:'$3.6B',13:'SEP 2026',15:'×1.9',16:'WHY IT IS HOT',17:'Clients now commit billions to launches and satellites years ahead, a sign of a hot market.\n\n\nThe order book is signed work still to deliver, not sales, and part of the rise comes from acquisitions.'},
  vbars=[1.8,3.6],note='We used Rocket Lab’s filings for December 31, 2025 and September 30, 2026. Backlog is contracted work, and some contracts can be cancelled')),
 dict(after='xs_backlog',link='ed032, signal 3 of the list',sources=S(6),slide=dict(id='xs_ipos',type='sx_stat_strip',**SIG,fresh={'period':'month','end':'2026-06'},
  title='Five space companies went public\nin a year, led by SpaceX at $75B',headline='Space listings on US exchanges in 2025 and 2026',
  stats=[dict(v='$75B',l='Raised by SpaceX in June 2026, the biggest offering ever made'),dict(v='$868M',l='Raised by Firefly Aerospace when it listed in August 2025'),dict(v='5',l='Listings in a year, with Voyager, York and HawkEye 360 too')],
  story='Public investors now fund new space companies directly, a sign of a hot market. Listings also give founders and early investors a real exit, after years of private rounds.',
  note=['We used each company’s pricing release and prospectus, with base shares times the offer price','SpaceX also sells AI services since it bought xAI, so not all of its $75B funds space work'])),
 dict(after='xs_ipos',link='ed032, signal 4 of the list',sources=S(9),slide=dict(id='xs_blacksky',type='x/sig_key_trend',**SIG,fresh={'period':'quarter','end':'2026-09'},
  title='BlackSky more than doubled its satellite\nintelligence sales in a year',
  t={9:'$15.8M',10:'Q3 2025',12:'$32.7M',13:'Q3 2026',15:'×2.1',16:'WHY IT IS HOT',17:'Buyers now pay more for answers drawn from satellite images, not only for the satellites, a sign of a hot market.\n\n\nThese are the sales of its intelligence and AI services unit, without its other programs.'},
  vbars=[15.8,32.7],note='We used BlackSky’s quarterly filing for the three months to September 30, 2026, for its space intelligence and AI services line')),
 dict(after='xs_blacksky',link='ed032, signal 5 of the list',sources=[],slide=dict(id='xs_funding',type='sx_faceoff',**SIG,fresh={'period':'year','end':'2026-12'},
  title='Space startups raised {db.total_2026}\nin 2026, against {db.total_2024} in 2024',
  cards=[dict(name='2024',stats=[dict(v='{db.total_2024}',l='raised in all, in {db.n_2024} rounds'),dict(v='{db.big_2024}',l='rounds of $100M or more')]),
         dict(name='2026 SO FAR',hl=True,stats=[dict(v='{db.total_2026}',l='raised in all, in {db.n_2026} rounds'),dict(v='{db.big_2026}',l='rounds of $100M or more')])],
  story='Investors now put far more money into rockets, satellite factories and orbital services, a sign of a hot market. {db.big1_name} raised {db.big1_amt} in {db.big1_year}.',
  note=['We added up every equity round raised by space economy startups in our own database, and','we left out IPOs, debt and grants. 2026 runs to mid-November, undisclosed rounds count as zero'])),
 dict(after='xs_funding',link='ed032, signal 6 of the list',sources=S(12),slide=dict(id='xs_firefly',type='kpis',**SIG,fresh={'period':'quarter','end':'2026-09'},
  title='Firefly’s order book reached $1.7B\nas its Moon work grew',
  items=[dict(value='$1.7B',label='Record order book of Firefly at the end of the third quarter'),dict(value='$111M',label='Sales in the quarter to September, against $31M a year earlier'),dict(value='12',label='Landers or orbital vehicles its new cleanroom can build at once')],
  why='This is a sign of a hot market because Moon landings and orbital vehicles now draw large paid orders, not only public grants and test missions.',
  note='We used Firefly’s results for the quarter to September 30, 2026. Part of the sales growth comes from buying SciTec in late 2025')),
 dict(after='xs_firefly',link='ed032, signal 7 of the list',sources=S(10),slide=dict(id='xs_deals',type='sx_stat_strip',**SIG,fresh={'period':'month','end':'2026-11'},
  title='Space companies paid hundreds of millions\nto buy suppliers in 2026',headline='Acquisitions of space suppliers closed in 2026 so far',
  stats=[dict(v='$800M',l='Paid by Intuitive Machines for Lanteris in January 2026'),dict(v='$620M',l='Value of Blue Canyon, bought by MDA, closed in November'),dict(v='5',l='Deals closed from January to November, two by Rocket Lab')],
  story='Larger space firms now buy specialist teams instead of building them, a sign of a hot market. Founders of laser, robotics and satellite firms get real exits.',
  note=['We used the buyers’ releases and filings for five deals closed in January to November 2026','Values follow each stated price, and these five deals are a selection, not a full count'])),
 dict(after='ed136',link='ed136, factories must produce reliable satellites at a repeatable pace',sources=S(3),slide=dict(id='xs_ast',type='share_waffle',section='Market challenges',
  title='AST SpaceMobile had 12 satellites in orbit\nagainst a goal of 45 by the end of 2026',
  on='In orbit',off='Still to deploy',unit='satellites',years=[dict(x='SEPTEMBER 2026',k=12,n=45,p=27)],big='12',kicker='WHAT IT MEANS',
  story='Demand and money are not enough: launches, failed deployments and factory delays push back the start of service. AST has moved its goal of 45 satellites to mid-2027.',
  note=['We compare the March 2026 goal of 45 to 60 satellites with the 12 deployed by September 30, 2026','We used AST SpaceMobile’s releases and quarterly filing, and the test satellite is left out'])),
 dict(after='ed151',link='ed151, large communications fleets create repeat demand for spacecraft and launch',sources=S(15),slide=dict(id='xs_comms',type='share_waffle',section='Growth drivers',
  title='Communications satellites made up 86%\nof the spacecraft launched in a quarter',
  on='Communications',off='Other spacecraft',unit='spacecraft',years=[dict(x='Q2 2026',k=86,n=100,p=86)],big='86%',kicker='WHAT IT MEANS',
  story='Internet and phone fleets drive most of the demand for satellites and launches. Factories and launchers that serve these fleets get the most volume.',
  note=['We used BryceTech’s briefing on orbital launches for April to June 2026, and the rest is the remainder','The share counts spacecraft, not launches or value, and spacecraft launched fell from a year earlier'])),
 dict(after='ed195',link='ed195, setbacks of space startups, including after a listing',sources=S(8),slide=dict(id='xs_york',type='sx_faceoff',section='Startup killers',
  title='York Space Systems lost 90% of its share\nvalue in seven months after listing',
  cards=[dict(name='APRIL 22, 2026',stats=[dict(v='$43.45',l='closing high of its share'),dict(v='JAN 2026',l='month it listed in New York')]),
         dict(name='NOVEMBER 27',hl=True,stats=[dict(v='$4.30',l='closing price of its share'),dict(v='-90%',l='fall from the April high')])],
  story='A listing is not proof that the business or its price will hold. Investors can turn fast on a space company whose growth looks slower than promised.',
  note=['We used daily closing prices adjusted for splits, cross-checked between Macrotrends and Quiver','The fall is 1 minus 4.30 divided by 43.45, and we did not use the highest price within a day']))]
yaml.safe_dump(X+new,open(D+'extras.yaml','w'),allow_unicode=True,sort_keys=False,width=1000)
print(len(X+new), sorted(C))
