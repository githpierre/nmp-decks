import yaml, re, glob
D='/home/claude/nmp-decks/decks/fraud-prevention/'
t=open(glob.glob(D+'research/*11-signals*')[0]).read()
C={int(m.group(1)):yaml.safe_load(m.group(2)) for m in re.finditer(r'### (\d+)\n```yaml\n(.*?)```',t,re.S)}
def S(n): return [{k:str(v) for k,v in s.items()} for s in C[n]['sources']]
SIG=dict(pill='SIGNAL',section='Market opportunity')
# pp_s06: twin of the live S06 (kept as drawn on the product page), placed after ed104.
E0=yaml.safe_load(open(D+'extras.yaml'))
s06=[e for e in E0 if e['slide']['id']=='pp_s06'][0]
s06['link']='ed104, network partners that put a startup’s tool in every payment, and pay it per check or per order'
X=[s06]
new=[
 dict(after='ed032',link='ed032, signal 1 of the list',sources=S(1),slide=dict(id='xs_biocatch',type='sx_faceoff',**SIG,fresh={'period':'year','end':'2026-08'},
  title='Visa is buying BioCatch for $2.4B,\nalmost twice its 2024 value',
  cards=[dict(name='MAY 2024',stats=[dict(v='$1.3B',l='value when Permira bought it'),dict(v='Fund',l='a private equity buyer')]),
         dict(name='AUGUST 2026',hl=True,stats=[dict(v='$2.4B',l='paid in cash by Visa'),dict(v='×1.8',l='the value of two years earlier')])],
  story='A card network now pays a big premium for a fraud tool that works at scale, a sign of a hot market. BioCatch reads how people type and swipe.',
  note=['We used the August 2026 deal reports and Permira’s 2024 purchase at a $1.3B valuation','The deal still needs the usual approvals, and the price is the one Visa announced'])),
 dict(after='xs_biocatch',link='ed032, signal 2 of the list',sources=S(2),slide=dict(id='xs_socure',type='kpis',**SIG,fresh={'period':'year','end':'2026-08'},
  title='Socure raised $156M at a $5.2B value,\nabove its 2021 peak',
  items=[dict(value='$156M',label='Raised in an extension of its Series E round in August 2026'),dict(value='$5.2B',label='Valuation after the round, above the $4.5B of its 2021 peak'),dict(value='$742M',label='Disclosed funding raised in all since the company began in 2012')],
  why='This is a sign of a hot market because investors again pay more than at the 2021 peak for an identity and fraud platform, which also bought Fravity that month.',
  note='We used Reuters and Crunchbase News on the August 2026 round, and Socure’s 2021 Series E for the earlier value')),
 dict(after='xs_socure',link='ed032, signal 3 of the list',sources=S(3),slide=dict(id='xs_riskified',type='x/sig_key_trend',**SIG,fresh={'period':'quarter','end':'2026-06'},
  title='Riskified grew revenue 22% in the\nsecond quarter, its fastest in four years',
  t={9:'$80.9M',10:'Q2 2025',12:'$98.7M',13:'Q2 2026',15:'+22%',16:'WHY IT IS HOT',17:'The listed fraud leader sped up from 7% growth in the first quarter, a sign of a hot market.\n\n\nNew checks on bank transfers and returns now add to its classic chargeback guarantee for online stores.'},
  vbars=[80.9,98.7],note='We used Riskified’s second quarter 2026 results and derived Q2 2025 from its 22% growth rate')),
 dict(after='xs_riskified',link='ed032, signal 4 of the list',sources=S(4),slide=dict(id='xs_ftc',type='x/sig_key_trend',**SIG,fresh={'period':'year','end':'2026-03'},
  title='Americans reported a record $15.9B\nlost to fraud in 2025',
  t={9:'$12.5B',10:'2024',12:'$15.9B',13:'2025',15:'+27%',16:'WHY IT IS HOT',17:'Reported losses keep hitting records, so banks and stores keep raising their fraud budgets, a sign of a hot market.\n\n\nThe FTC count is up nearly 430% since 2020, and many victims never report it at all.'},
  vbars=[12.5,15.9],note='We used the FTC’s March 2026 testimony on its Consumer Sentinel data and its $12.5B count for 2024')),
 dict(after='xs_ftc',link='ed032, signal 5 of the list',sources=S(5),slide=dict(id='xs_ukapp',type='sx_stat_strip',**SIG,fresh={'period':'half','end':'2026-06'},
  title='UK scam transfer losses rose 22%\nin the first half of 2026',headline='Scams keep growing even with refund rules on banks since 2024',
  stats=[dict(v='£316M',l='Lost to scams where victims sent the money, from January to June'),dict(v='+22%',l='Rise from the first half of 2025, in UK Finance figures'),dict(v='88%',l='Of scam losses paid back to victims under PSR refund rules')],
  story='Banks now pay back most scam victims, so stopping scams before the money leaves is worth more to them, a sign of a hot market. Total UK fraud losses reached £660M.',
  note=['We used UK Finance’s half-year fraud report for 2026 and the PSR refund dashboard','The refund share covers the PSR reporting period and not exactly the same months'])),
 dict(after='xs_ukapp',link='ed032, signal 6 of the list',sources=S(6),slide=dict(id='xs_casap',type='kpis',**SIG,fresh={'period':'year','end':'2026-10'},
  title='Casap raised $56M to stop\nfalse card disputes for banks',
  items=[dict(value='$56M',label='Raised in its Series B in October 2026, after a $25M Series A in 2025'),dict(value='51%',label='Cut in first party fraud losses at some of its bank clients'),dict(value='30%',label='Of fraud losses at least, and up to 50%, come from false disputes')],
  why='This is a sign of a hot market because banks now pay for AI that handles false disputes, a fraud that the classic fraud tools were never built for.',
  note='We used Casap’s October 2026 release, Fortune’s coverage and PYMNTS on its 2025 Series A. The 51% is the company’s own best case')),
 dict(after='xs_casap',link='ed032, signal 7 of the list',sources=S(7),slide=dict(id='xs_agents',type='sx_stat_strip',**SIG,fresh={'period':'year','end':'2026-01'},
  title='Forter saw shopping by AI agents\njump over 2,000% in a year',headline='AI agents now shop for people, so fraud tools must sort them out',
  stats=[dict(v='+2,107%',l='Rise in shopping activity by AI agents across Forter’s merchants'),dict(v='+202%',l='Rise in automated fraud attempts over the same period'),dict(v='+25%',l='Rise in bad bot payments seen by Visa over six months')],
  story='Automated fraud attempts tripled at the same time, so stores need tools that tell a real shopper’s agent from a criminal bot, a sign of a hot market.',
  note=['We used Forter’s January 2026 benchmarks from its merchant network and Visa’s data','Forter’s figures come from its own clients, so they are not an industry-wide count'])),
 dict(after='iv_safety',link='iv_safety, deepfake bypass: face checks alone fail against AI fakes',sources=S(8),slide=dict(id='xs_fbi',type='sx_faceoff',section='Market challenges',
  title='The FBI counted $893M lost\nto AI-made fraud in 2025',
  cards=[dict(name='ALL CYBERCRIME',stats=[dict(v='$20.9B',l='lost in 2025'),dict(v='+26%',l='from 2024')]),
         dict(name='AI-MADE FRAUD',hl=True,stats=[dict(v='$893M',l='lost in 2025'),dict(v='22,000',l='complaints in its first count')])],
  story='The first year the FBI tracked AI, it found a new kind of loss, from voice clones to fake videos. Many of today’s tools were not built to catch them.',
  note=['We used the FBI’s 2025 Internet Crime Report, published in April 2026','The AI count covers only complaints where victims saw AI, so it is a floor']))]
# pp_s11: twin of the live S11. All five ends were checked (3 Dec 2026), sources below.
K=dict(yaml.safe_load(open(D+'live_pending.yaml'))['ed201']); K.pop('type',None)
KS=[{'claim':'Fraugster provisional insolvency, January 2023','url':'https://pluta.net/en/press/press-release/pluta-partner-sebastian-laboga-seeks-investor-for-software-start-up-fraugster.html','date':'2023-01','quote':'The Berlin-based company is involved in provisional insolvency proceedings'},
    {'claim':'Harpie shut down, March 2025','url':'https://www.theblock.co/news/business/2025-03-27-coinbase-web3-security-shop-harpie-announces-shutdown-348421','date':'2025-03-27','quote':'Coinbase-backed web3 security shop Harpie announces immediate shutdown due to financial difficulties'},
    {'claim':'goConfirm shut down, October 2025','url':'https://newsletter.failory.com/p/making-strangers-trustworthy','date':'2025-10','quote':'goConfirm, a startup trying to make online stranger-to-stranger transactions safer, has shut down'},
    {'claim':'NS8 CEO charged with fraud, 2020','url':'https://www.swfinstitute.org/news/81538/fraud-prevention-startup-gets-busted-for-fraud','date':'2020-09-18','quote':'Rogas used fraudulent financial data to obtain over US$ 123 million in financing for NS8'}]
new.append(dict(after='ed200',link='ed200, the failures that the live product page shows company by company',sources=KS,slide=dict(id='pp_s11',type='pp_killers',section='Startup killers',**K)))
yaml.safe_dump(X+new,open(D+'extras.yaml','w'),allow_unicode=True,sort_keys=False,width=1000)
print(len(X+new), sorted(C))
