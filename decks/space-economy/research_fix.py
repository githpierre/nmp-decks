"""Fixes to the Space economy research files (re-runnable on the original files). 1 Dec 2026."""
import glob, re, shutil, os
UP = '/mnt/user-data/uploads'
for f in glob.glob(UP + '/*-18-space-economy-deck-*results*.md'):
    shutil.copy(f, 'research/' + os.path.basename(f).split('-', 1)[1])   # always start from the originals
for f in glob.glob('research/*.md'):
    s = open(f).read()
    s = re.sub(r"(?m)^(\s+)'(\d+)':", r'\1\2:', s)          # quoted keys ('12':) break the import
    s = s.replace('Space Economy', 'space economy').replace('the space economy market', 'the space economy')
    open(f, 'w').write(s)
REP = [
 ('    name: ASIA\n', '    name: INDIA\n'),
 ('The regions are illustrative and Asia is not a comprehensive inventory.', 'The regions are illustrative, not a full inventory of each one.'),
 ('  14: "ROCKET\\n\\nLAB"\n', '  14: "ROCKET LAB\\n\\n(US)"\n'),
 ("  6: Novaspace\n", '  6: "Novaspace\\n\\n(Paris)"\n'),
 ('FUND AND DESIGN\\n\\nInvestors', 'DESIGN\\n\\nInvestors'),
 ('FLY AND OPERATE\\n\\nOperators', 'OPERATE\\n\\nOperators'),
 ('BUILD AND TEST\\n\\nEngineers', 'BUILD\\n\\nEngineers'),
 ('BOOK LAUNCH\\n\\nA launch', 'LAUNCH\\n\\nA launch'),
 ('LAUNCH DEPENDENCE\\n', 'ONE LAUNCHER\\n'),
 ('Spacecraft that break in orbit may be hard\\n\\nor impossible to repair', 'Spacecraft that break in orbit\\n\\nare hard or impossible to repair'),
 ('Shared ground networks let operators\\n\\nbuy access as a service', 'Shared networks now sell\\n\\nantenna time as a service'),
 ('They agreed to build 18 satellites for a US government network', 'They will build 18 satellites for a US government network'),
 ('  10: SPACEX\n', '  10: "SPACEX\\n\\n(US)"\n'),
 ('  28: ICEYE\n', '  28: "ICEYE\\n\\n(FINLAND)"\n'),
 ('  32: NORTHWOOD\n', '  32: "NORTHWOOD\\n\\n(US)"\n'),
 ('  40: XONA\n', '  40: "XONA\\n\\n(US)"\n'),
]
REP += [
 ('but building spacecraft and reaching customers still required major up-front spending.', 'but spacecraft and sales still needed very large up-front spending.'),
 ('Commercial satellite networks expanded. Crowded orbits and the need for ground capacity became harder to ignore.', 'Satellite networks grew fast. Crowded orbits and the need for ground capacity got harder to ignore.'),
 ('Launches and spacecraft deployments grew rapidly. Commercial lunar missions showed that reaching the Moon and landing safely were separate challenges.', 'Launches grew fast. Private Moon missions showed that reaching the Moon and landing safely are two different feats.'),
 ('Demand for launches rose faster than proven new rocket capacity, with Neutron customers booking ahead of its debut.', 'Demand for launches rose faster than new rocket capacity, with Neutron booked before its first flight.'),
 ('The market has more capital, but proving repeat flights, keeping orbits safe and delivering paid services remain hard.', 'The market has more capital, but repeat flights, safe orbits and paid services remain hard to deliver.'),
]
for f in glob.glob('research/*.md'):
    s = open(f).read(); s0 = s
    for a, b in REP: s = s.replace(a, b)
    if s != s0: open(f, 'w').write(s)
