import yaml, re, glob
D='/home/claude/nmp-decks/decks/longevity-biotech/'
L='../../assets/logos/pp_live/longevity-biotech/'
A='../../assets/logos/'
t=open(glob.glob(D+'research/*11-signals*')[0]).read()
C={int(m.group(1)):yaml.safe_load(m.group(2)) for m in re.finditer(r'### (\d+)\n```yaml\n(.*?)```',t,re.S)}
def S(n): return [{k:str(v) for k,v in s.items()} for s in C[n]['sources']]
SIG=dict(pill='SIGNAL',section='Market opportunity')
# pp_s06: twin of the live S06, corrected (Pierre's rule: a live slide that shows companies the S01 radar puts outside is corrected).
# The live slide placed supplement and biomarker-test sellers (Timeline, Function, TruDiagnostic) in longevity biotech, which the definition excludes.
X=[dict(after='ed104',link='ed104, pharma partners that fund late trials and launch the drugs',slide=dict(id='pp_s06',type='pp_value',section='Value creation',
  title='How do longevity biotechs\nactually make money?',axes=['Owners and patients pay','Investors and pharma pay','AI and','platforms','New','drugs'],
  groups=[dict(name='Dog lifespan drugs',x=0.18,y=0.84,logos=[dict(src=L+'s06-00.png')]),
          dict(name='Funded long shot research',x=0.62,y=0.86,logos=[dict(src=L+'s06-01.png'),dict(src=L+'s06-02.png'),dict(src=L+'s06-03.png')]),
          dict(name='Drug deals with pharma',x=0.84,y=0.5,logos=[dict(src=A+'juvena-therapeutics.png'),dict(src=L+'s06-05.png')]),
          dict(name='AI platform fees',x=0.8,y=0.16,logos=[dict(src=L+'s06-04.png'),dict(src=A+'gero--symbol.png')]),
          dict(name='Public market money',x=0.46,y=0.5,logos=[dict(src=A+'bioage-labs--symbol.png')])],
  note=['We placed each company by how its business model works, from filings and company releases','Positions are our reading, and you will find all the sources we used at the end of the report']))]
new=[
 dict(after='ed032',link='ed032, signal 1 of the list',sources=S(1),slide=dict(id='xs_newlimit',type='kpis',**SIG,fresh={'period':'year','end':'2026-06'},
  title='NewLimit raised $435M at a $3.1B value\nto take cell resets into people',
  items=[dict(value='$435M',label='Raised in its Series C in June 2026, a round led by Founders Fund'),dict(value='$3.1B',label='Valuation after the round, almost four times its May 2025 value'),dict(value='$610M',label='Raised in all over 13 months since May 2025, Lilly included')],
  why='This is a sign of a hot market because investors now fund epigenetic reprogramming all the way to a first human trial, set for 2027 in the liver.',
  note='We used NewLimit’s June 2026 announcement and STAT’s coverage of its 2025 rounds. The valuation is a private-round price, not a market value')),
 dict(after='xs_newlimit',link='ed032, signal 2 of the list',sources=S(2),slide=dict(id='xs_retro',type='x/sig_key_trend',**SIG,fresh={'period':'total','end':'2026-05'},
  title='Retro went from a $180M seed\nto a $1.8B valuation in four years',
  t={9:'$180M',10:'APR 2022',12:'$1.8B',13:'MAY 2026',15:'×10',16:'WHY IT IS HOT',17:'Investors now value a four-year-old aging company at ten times its first funding, a sign of a hot market.\n\n\nIts autophagy pill RTR242 is in its first human trial in Adelaide, in people with Alzheimer’s disease.'},
  vbars=[180,1800],note='We compare the $180M seed from Sam Altman with the pre-money value of the round announced in May 2026')),
 dict(after='xs_retro',link='ed032, signal 3 of the list',sources=S(3),slide=dict(id='xs_lifebio',type='sx_faceoff',**SIG,fresh={'period':'year','end':'2026-10'},
  title='Life Bio took cell reprogramming\nfrom FDA clearance to human data',
  cards=[dict(name='JANUARY 2026',stats=[dict(v='First',l='reset trial cleared by the FDA'),dict(v='0',l='patients dosed so far')]),
         dict(name='OCTOBER 2026',hl=True,stats=[dict(v='3',l='glaucoma patients dosed'),dict(v='2 of 3',l='with visual field gains')])],
  story='The first human test of partial reprogramming reached data in ten months, a sign of a hot market. The safety board then backed a higher dose.',
  note=['We used Life Biosciences’ releases on its FDA clearance, first dose and first data','Two patients improved at many visual field points, but efficacy is not yet proven'])),
 dict(after='xs_lifebio',link='ed032, signal 4 of the list',sources=S(4),slide=dict(id='xs_funding',type='x/sig_key_trend',**SIG,fresh={'period':'year','end':'2026-03'},
  title='Longevity biotech raised $3.7B in Q1 2026,\n56% more than a year earlier',
  t={9:'$2.4B',10:'Q1 2025',12:'$3.7B',13:'Q1 2026',15:'+56%',16:'WHY IT IS HOT',17:'Money came back into aging biology at the fastest pace on record, a sign of a hot market.\n\n\nLongevity.Technology expects $8B to $9B for the full year, though one public deal inflates the first quarter.'},
  vbars=[2.4,3.7],note='We used Longevity.Technology’s count of 49 deals in Q1 2026 and derived Q1 2025 from its 56% growth rate')),
 dict(after='xs_funding',link='ed032, signal 5 of the list',sources=S(5),slide=dict(id='xs_arpah',type='sx_stat_strip',**SIG,fresh={'period':'year','end':'2026-02'},
  title='ARPA-H put up to $144M into\nthe first trials on aging itself',headline='The first US public program for human trials aimed at aging',
  stats=[dict(v='$144M',l='Committed by ARPA-H over five years from February 2026'),dict(v='7',l='Research teams funded, from UT San Antonio to Cambrian'),dict(v='$38M',l='Largest award, for the VITAL-H trial in San Antonio')],
  story='The US government now pays for trials aimed at aging rather than one disease, a sign of a hot market. It also funds an aging marker for regulators.',
  note=['We used ARPA-H’s PROSPR announcement of February 24, 2026 and the winners’ releases','All amounts are ceilings, paid against milestones over the five years of the program'])),
 dict(after='xs_arpah',link='ed032, signal 6 of the list',sources=S(6),slide=dict(id='xs_loyal',type='kpis',**SIG,fresh={'period':'year','end':'2026-02'},
  title='Loyal raised $100M as its dog\nlifespan pill nears FDA approval',
  items=[dict(value='$100M',label='Raised in its Series C in February 2026, led by the fund age1'),dict(value='1,300',label='Senior dogs enrolled in STAY, its large study of the LOY-002 pill'),dict(value='2 of 3',label='Of the FDA sections accepted, efficacy in 2025 and safety in 2026')],
  why='This is a sign of a hot market because the first lifespan drug for any species could reach vets soon, and investors paid to finish the last step.',
  note='We used Loyal’s releases of January and February 2026. Approval is not guaranteed, and the manufacturing section is still under review')),
 dict(after='xs_loyal',link='ed032, signal 7 of the list',sources=S(7),slide=dict(id='xs_glp1',type='sx_stat_strip',**SIG,fresh={'period':'quarter','end':'2026-10'},
  title='Lilly and Novo say GLP-1 users\nage two to four years slower',headline='Aging clock data shown at the ARDD meeting in October 2026',
  stats=[dict(v='2 to 4',l='Years younger on molecular aging clocks in trial sub-studies'),dict(v='2',l='Largest drug makers now measuring aging in their own trials'),dict(v='0',l='Of these results peer reviewed so far, as of October 2026')],
  story='Big pharma now measures aging in its own trials, a sign of a hot market. It brings money and attention, but also a strong rival for aging startups.',
  note=['We used MIT Technology Review and RTTNews on the data Lilly and Novo showed at ARDD in 2026','The data come from people with obesity or diabetes in large drug trials, not from healthy adults'])),
 dict(after='iv_safety',link='iv_safety, trial failures: Unity’s senolytic failed and the company wound down',sources=S(9),slide=dict(id='xs_rubedo',type='sx_faceoff',section='Market challenges',
  title='A senolytic cream cut skin lesions\nby 46% in four weeks after Unity',
  cards=[dict(name='UNTREATED',stats=[dict(v='11%',l='drop in lesions'),dict(v='4 wks',l='of follow-up')]),
         dict(name='RLS-1496 CREAM',hl=True,stats=[dict(v='46%',l='drop in lesions'),dict(v='18',l='patients so far')])],
  story='After Unity, a senolytic finally shows a clear effect in people, in skin where results come fast. Rubedo starts a phase 2b study in late 2026.',
  note=['We used Rubedo’s interim phase 1b/2a data in actinic keratosis, presented in May 2026','The data cover the first 18 of 24 patients and are not yet published in a journal']))]
# pp_s11: twin of the live S11 (killers), corrected: Modern Age is a longevity clinic, outside the definition, so Arena BioWorks
# (shut down in November 2025, STAT) takes its row. Its source is already in ch12 (ed199p).
K=dict(yaml.safe_load(open(D+'live_pending.yaml'))['ed201']); K.pop('type',None)
for i,r in enumerate(K['rows']):
    if r['name']=='Modern Age':
        K['rows'][i]=dict(name='Arena BioWorks',ending='Shut down',start='2024',end='2025',causes=[0,0,1,1],ini='A',slug='arena-bioworks',domain='arenabioworks.com',src=A+'fav/arena-bioworks.png')
new.append(dict(after='ed200',link='ed200, the failures that the live product page shows company by company',slide=dict(id='pp_s11',type='pp_killers',section='Startup killers',**K)))
yaml.safe_dump(X+new,open(D+'extras.yaml','w'),allow_unicode=True,sort_keys=False,width=1000)
print(len(X+new), sorted(C))
