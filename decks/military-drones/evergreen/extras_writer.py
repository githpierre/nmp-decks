"""Extra slides of the military drones deck: the 7 SIGNAL slides after ed032, plus pp_s06 (1 Dec 2026)."""
import yaml, re, glob
D = '/home/claude/nmp-decks/decks/military-drones/'
X = [x for x in (yaml.safe_load(open(D + 'extras.yaml')) or []) if x['slide'].get('id') == 'pp_s06']
for x in X: x['link'] = 'ed104, a distinction between awards and options, and how each business model gets paid'
t = open(glob.glob(D + 'research/*11-signals*')[0]).read()
C = {int(m.group(1)): yaml.safe_load(m.group(2)) for m in re.finditer(r'## (\d+)\n```yaml\n(.*?)```', t, re.S)}
def S(n): return [{k: str(v) for k, v in s.items()} for s in C[n]['sources']]
SIG = dict(pill='SIGNAL', section='Market opportunity')
new = [
 dict(after='ed032', link='ed032, signal 1 of the list', sources=S(1), slide=dict(id='xr_ukraine', type='x/sig_key_trend', **SIG, fresh={'period': 'half', 'end': '2026-06'},
  title='Ukraine signed twice as much drone money\nin early 2026 as a year before',
  t={9: 'UAH 167B', 10: 'H1 2025', 12: 'UAH 334B', 13: 'H1 2026', 15: '×2', 16: 'WHY IT IS HOT',
     17: 'The biggest drone buyer in the world doubled its contracts in one year, a sign of a hot market, and its FPV deliveries rose almost 3.7 times in 2026.\n\n\nUAH 334B is about $8B. The 2025 figure is half of it, since the ministry says 2026 doubled.'},
  vbars=[166.8, 333.6], note='We used Ukraine’s defence ministry release of July 17, 2026 on contracts signed from January to June. The 2025 figure is our estimate from its “twice” statement')),
 dict(after='xr_ukraine', link='ed032, signal 2 of the list', sources=S(4), slide=dict(id='xr_dawg', type='x/sig_key_trend', **SIG, fresh={'period': 'year', 'end': '2026-11'},
  title='The Senate bill lifts the Pentagon’s drone\ngroup from $226M to $3B in one year',
  t={9: '$226M', 10: 'FY2026', 12: '$3B', 13: 'FY2027', 15: '×13', 16: 'WHY IT IS HOT',
     17: 'Even after Congress trims the Pentagon’s request of nearly $55B, money for its autonomous warfare group jumps more than tenfold, a sign of a hot market.\n\n\nThe final FY2027 budget is not voted yet, and the House bill gives $1B.'},
  vbars=[0.226, 3.0], note='We used DefenseScoop of April 21, 2026 for the FY2026 level and the request, and The Defense Post of November 17, 2026 for the Senate bill')),
 dict(after='xr_dawg', link='ed032, signal 3 of the list', sources=S(5), slide=dict(id='xr_orders', type='sx_stat_strip', **SIG, fresh={'period': 'month', 'end': '2026-09'},
  title='Armies placed large production orders\nfor drones in 2026, not only trials',
  headline='Government drone orders announced from February to April 2026',
  stats=[dict(v='€540M', l='First German package for Helsing and STARK, approved in February'),
         dict(v='30,000', l='Small drones in the first Drone Dominance orders of the Pentagon'),
         dict(v='€300M', l='First Bundeswehr call-off to Rheinmetall under a larger framework')],
  story='Armies in Germany and the US now sign production orders worth hundreds of millions, a sign of a hot market. Startups such as Helsing and STARK win them next to big groups.',
  note=['We used government and company releases on these orders, from February to April 2026', 'The German figures are first tranches inside larger frameworks, not full contract values'])),
 dict(after='xr_orders', link='ed032, signal 4 of the list', sources=S(7), slide=dict(id='xr_taiwan', type='kpis', **SIG, fresh={'period': 'year', 'end': '2026-08'},
  title='Taiwan’s drone plan grew from 48,750\nto about 210,000 aircraft in a year',
  items=[dict(value='48,750', label='Locally made drones Taiwan planned to buy by 2027, in its July 2025 plan'),
         dict(value='209,646', label='Attack and scout drones in the special budget proposed in June 2026'),
         dict(value='NT$240B', label='Cap of the special budget passed in August 2026, with local drones put first')],
  why='This is a sign of a hot market because a new large buyer quadrupled its planned drone fleet in under a year and passed the money to pay for it.',
  note='We used The Defense Post of July 2025, USNI News of June 2026 and Focus Taiwan of August 2026. The passed bill sets a cap but no drone count')),
 dict(after='xr_taiwan', link='ed032, signal 5 of the list', sources=[], slide=dict(id='xr_funding', type='sx_faceoff', **SIG, fresh={'period': 'year', 'end': '2026-12'},
  title='Military drone startups raised {db.total_2026}\nin 2026, against {db.total_2024} in 2024',
  cards=[dict(name='2024', stats=[dict(v='{db.total_2024}', l='raised in all, in {db.n_2024} rounds'), dict(v='{db.big_2024}', l='rounds of $100M or more')]),
         dict(name='2026 SO FAR', hl=True, stats=[dict(v='{db.total_2026}', l='raised in all, in {db.n_2026} rounds'), dict(v='{db.big_2026}', l='rounds of $100M or more')])],
  story='Investors now put far more money into drone makers and their software, a sign of a hot market. {db.big1_name} raised {db.big1_amt} in {db.big1_year}, the biggest round we track.',
  note=['We added up every equity round raised by military drone startups in our own database, and', 'we left out IPOs, debt and grants. 2026 runs to mid-November, undisclosed rounds count as zero'])),
 dict(after='xr_funding', link='ed032, signal 6 of the list', sources=S(6), slide=dict(id='xr_shield', type='sx_faceoff', **SIG, fresh={'period': 'total', 'end': '2026-11'},
  title='Private Shield AI, at $29B, is now worth\nover four times listed AeroVironment',
  cards=[dict(name='AV, LISTED', stats=[dict(v='$12B', l='market value at the end of 2025'), dict(v='$6.4B', l='market value on October 13, 2026')]),
         dict(name='SHIELD AI', hl=True, stats=[dict(v='$5.3B', l='valuation after its March 2025 round'), dict(v='$29B', l='valuation after its November 2026 round')])],
  story='Investors now value a private drone and autonomy maker above the best-known listed US drone maker, a sign of a hot market for the new players.',
  note=['We used Shield AI’s round releases of March 2025 and November 2026, and StockAnalysis', 'for AeroVironment. A private round value and a stock market value are not measured the same way'])),
 dict(after='xr_shield', link='ed032, signal 7 of the list', sources=S(9), slide=dict(id='xr_avav', type='kpis', **SIG, fresh={'period': 'quarter', 'end': '2026-08'},
  title='AeroVironment’s funded backlog hit a\nrecord $1.5B, up 37% in a year',
  items=[dict(value='$1.5B', label='Record funded backlog at the end of its quarter to August 1, 2026'),
         dict(value='1.4', label='Orders booked for each dollar of sales in that same quarter'),
         dict(value='$2.2B', label='Top of its sales guidance for the fiscal year to April 2027')],
  why='This is a sign of a hot market because orders at the main listed US maker of small drones and loitering munitions now arrive faster than it can ship them.',
  note='We used AeroVironment’s filing for its first quarter of fiscal 2027, published September 9, 2026. Backlog counts funded orders only')),
]
yaml.safe_dump(X + new, open(D + 'extras.yaml', 'w'), allow_unicode=True, sort_keys=False, width=1000)
print(len(X + new))
