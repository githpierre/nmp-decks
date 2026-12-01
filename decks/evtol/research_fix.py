"""Fixes to the eVTOL research files, re-run on the originals in research_orig/ (1 Dec 2026)."""
import glob, re, shutil, os
for f in glob.glob('research_orig/*.md'): shutil.copy(f, 'research/' + os.path.basename(f))   # always start from the originals
REP = [
 ('Toyota led a $394M round in Joby in January 2020.', 'Toyota put $394M into Joby in January 2020.'),
 ('and Joby is in final FAA flight testing.', 'and Joby is at the last FAA stage.'),
 ('  31: They sell paid passenger flights in China with a pilotless two-seater', '  31: They may sell rides in China with a pilotless two-seater, still in trial runs'),
 ('  38: LIVE\n  34: Paid passenger flights at two Chinese sites', '  38: CERT\n  34: Cleared to sell rides at two sites, still in trial runs'),
 ("  10: Joby began final FAA flight tests in March. In August,", "  10: Joby reached the last stage of FAA approval. In August,"),
 ('  19: Joby began final FAA flight tests in March 2026', '  19: Joby reached the last stage of FAA approval'),
 ("  17: 'HYBRID AND\n\n    HYDROGEN'", "  17: 'HYBRID\n\n    EVTOL'"),
 ('It is in the market when a fuel cell or an onboard engine powers the electric rotors', 'It is in the market when an onboard fuel engine helps power the electric rotors'),
 ('and Boeing fully owns Wisk, which builds a self-flying air taxi', 'and Boeing is taking a stake in Archer as it sells it Wisk'),
 ('raising about $1B to build its', 'raising $1.2B to build its'),
 ("- We used ARIDGE's releases and reports from the South China Morning Post, CnEVPost and Euronews", "- We used ARIDGE's releases and the South China Morning Post, CnEVPost and Euronews"),
 ('Flying a prototype is the easy part. Certifying it eats most of the cash and years', 'A test flight is the easy part, while approval eats most of the cash and the years'),
   ('When existing heliports and airport roofs become vertiports without buying new land', 'When old heliports and airport roofs become vertiports with no new land'),
 ('description: Electric rotors fed by a battery and a small onboard engine', 'description: Electric rotors fed by a battery and a small onboard fuel engine'),
 ('Now EHang flies paying tourists in China on a fully certified aircraft', 'Now EHang holds every certificate to carry riders in China, a world first'),
 ('Europe used to look like the leading region', 'Europe once looked like the region that would lead'),
 ("China's CAAC certified EHang's two-seat pilotless EH216-S in October 2023", "China's CAAC certified EHang's two-seat pilotless EH216-S in October 2023, a world first"),
 ('The FAA set final rules for powered-lift pilot training and flights in October 2024', 'The FAA set its final rules for powered-lift pilot training and flights in October 2024, the first in decades'),
 ('Travelers pay per seat', 'Travelers pay a fare for each seat'),
 ('Towns get fast links', 'Small towns get fast air links'),
 ('A buyer picks a model', 'A private buyer picks a model'),
 ('A route also needs a landing pad, grid power and a yes from the city', 'A route also needs a landing pad, grid power and a yes from the city council'),
 ("'SAFETY RULES\\n", "'SAFETY RULES\\n"), 
 ("'FAA TEST FLIGHTS\\n\\n\\nFAA pilots fly the final aircraft for credit. Joby, the furthest along, expects it in 2027.'", "'FAA FLIGHTS\\n\\n\\nFAA pilots fly the final aircraft for credit. Joby is the furthest along in this stage.'"),
 ("'TYPE CERTIFICATE\\n", "'TYPE APPROVAL\\n"),
 ("'FACTORY AND ROUTES\\n", "'FIRST ROUTES\\n"),
 ('logo: joby\n', 'logo: joby-aviation\n'),
 ('Toyota agreed to invest $894M and to help with mass production', 'Toyota agreed to invest $894M and help mass production'),
 ('They bought Blade, which flew 44,000+ passengers in one quarter', 'They bought Blade, which flew 44,000+ riders in a quarter'),
 ('They had 17 aircraft in production at the end of September 2026', 'They had 17 aircraft in production by September 2026'),
 ('They held $2.2B in cash and investments at September 30, 2026', 'They held $2.2B of cash and investments in Q3 2026'),
 ('They listed on the New York Stock Exchange in November 2025', 'They listed on the NYSE in November 2025, raising $1.2B'),
 ('They are led by founders who never worked in the aircraft trade', 'They are led by founders from outside the aviation trade'),
 ('Their technical lead once managed aviation systems at the CAAC', 'Their tech lead once ran aviation systems at the CAAC'),
 ('They signed a 600-unit order in the Middle East in October 2025', 'They signed a 600-unit Middle East order in October 2025'),
 ("- We used Volant's funding releases and reports from Aviation Week, AAM International and Bamboo Works", "- We used Volant's releases and reports from Aviation Week, AAM International and Bamboo Works"),
 ('- We treated “a regular eVTOL startup” as a fictional baseline, shown here only for the contrast', '- We treated “a regular eVTOL startup” as a fictional baseline, shown only for the contrast'),
 ('  16: 🔬\n', '  16: 🧭\n'),
]
for f in glob.glob('research/*.md'):
    s = open(f).read(); s0 = s
    s = re.sub(r"(?m)^(\s+)'(\d+)':", r'\1\2:', s)
    for a, b in REP: s = s.replace(a, b)
    if s != s0: open(f, 'w').write(s)
for a, b in REP:
    if a == b: continue
    if not any(b in open(f).read() for f in glob.glob('research/*.md')): print('FIX NOT APPLIED:', a[:70])
