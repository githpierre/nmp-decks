"""Moves the live S11 twin (ed201, « What broke these startups ») into an extra slide pp_s11 placed after ed200.
The reference deck has no slot for it, so it was left out (« slide not in deck », AgriTech 29 Nov 2026).
usage: python3 tools/pp_s11_extra.py <handle>"""
import sys, yaml
D = f'decks/{sys.argv[1]}/'
LV = yaml.safe_load(open(D + 'live.yaml'))
if 'ed201' not in LV: sys.exit('no ed201 in live.yaml')
K = LV.pop('ed201')
yaml.safe_dump(K, open(D + 'pp_s11.yaml', 'w'), allow_unicode=True, sort_keys=False, width=1000)
yaml.safe_dump(LV, open(D + 'live.yaml', 'w'), allow_unicode=True, sort_keys=False, width=1000)
X = yaml.safe_load(open(D + 'extras.yaml')) or []
K = dict(K); K['id'] = 'pp_s11'; K['section'] = 'Startup killers'
new = dict(after='ed200', link='ed200, the failures that the live product page shows company by company', slide=K)
i = next((j for j, x in enumerate(X) if x.get('after') in ('ed200', 'ed199p', 'pp_s11')), len(X))
X.insert(i, new)
for x in X:   # a survivors slide that followed the failures now follows pp_s11
    if x['slide'].get('type') == 'pp_survivors' and x.get('after') in ('ed199p', 'ed200'): x['after'] = 'pp_s11'
yaml.safe_dump(X, open(D + 'extras.yaml', 'w'), allow_unicode=True, sort_keys=False, width=1000)
print('pp_s11 added to', D + 'extras.yaml')
