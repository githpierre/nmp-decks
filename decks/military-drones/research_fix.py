"""Fixes to the military drones research files (re-runnable: always starts from Pierre's originals). 1 Dec 2026."""
import glob, re, shutil, os, yaml
os.chdir(os.path.dirname(os.path.abspath(__file__)))
UP = '/mnt/user-data/uploads'
for f in glob.glob(UP + '/*-55-military-drones-deck-*.md'):
    shutil.copy(f, 'research/' + os.path.basename(f).split('-', 1)[1])   # always start from the originals

def blocks(s):
    return {m.group(1): m for m in re.finditer(r'### ([\w-]+)\n```yaml\n(.*?)```\n?', s, re.S)}

def patch(chapter, sid, fn):
    f = glob.glob(f'research/*-deck-{chapter}-*.md')[0]
    s = open(f).read(); m = blocks(s)[sid]
    d = yaml.safe_load(m.group(2)); fn(d)
    new = f'### {sid}\n```yaml\n' + yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=200) + '```\n'
    open(f, 'w').write(s[:m.start()] + new + s[m.end():])

def cats(rows, line):
    def fn(d):
        d['categories'] = [dict(label=l, description=t, emoji=e) for l, t, e in rows]
        d['t'] = {25: line}
        d.pop('comment', None)
    return fn

# the three categorize pages are one series of 6 rows (SERIES MIXED), descriptions 60-72 characters, segment names as in the deck
patch('01', 'ed018', cats([
    ('ISR\nDRONES', 'Makers of military drones that watch and scout the battlefield', '👁️'),
    ('STRIKE\nDRONES', 'Makers of uncrewed aircraft that armies buy for strike missions', '🎯'),
    ('LOITERING\nMUNITIONS', 'Makers of munitions that are themselves aircraft, sold by the unit', '⏳'),
    ('AIR DEFENSE\nDRONES', 'Makers of interceptor drones that protect sites from hostile drones', '🛡️'),
    ('AUTONOMY\nSOFTWARE', 'Makers of software that flies, tasks or coordinates military drones', '💻'),
    ('CARGO\nDRONES', 'Makers of uncrewed aircraft that carry supplies for armed forces', '🚚'),
], 'Here, we categorize by type of solution'))
patch('01', 'ed019', cats([
    ('INFANTRY\nSQUADS', 'Suppliers of small drones carried by ground units to look ahead', '👥'),
    ('ARTILLERY\nUNITS', 'Suppliers of observation drones that report to artillery units', '📍'),
    ('SPECIAL\nFORCES', 'Suppliers of light, portable drones for small special forces teams', '🧭'),
    ('BORDER\nGUARDS', 'Suppliers of long-flight drones that watch borders and coastlines', '🌍'),
    ('NAVY\nCREWS', 'Suppliers of drones that take off from ships to patrol at sea', '📡'),
    ('AIR\nFORCES', 'Suppliers of larger drones and software for air force programs', '🛰️'),
], 'Here, we categorize by the type of military buyer'))
def ed020(d):
    cats([
        ('REUSABLE\nAIRCRAFT', 'Sale of drones flown many times, with spare parts and repairs', '🔁'),
        ('EXPENDABLE\nAIRCRAFT', 'Sale of low-cost drones used once, priced and ordered in volume', '📦'),
        ('SOFTWARE\nLICENSES', 'Licenses for autonomy software, paid per aircraft or per year', '💻'),
        ('DRONE\nSERVICES', 'Contracts where the maker flies its own drones and sells the data', '📡'),
        ('TRAINING AND\nSUPPORT', 'Fees for operator courses, maintenance and fleet upkeep over years', '🎓'),
        ('LOCAL\nPRODUCTION', 'Joint ventures or licenses so a partner builds the drones at home', '🏭'),
    ], 'Here, we categorize by product and revenue model')(d)
    d['title'] = 'How can we categorize companies of the Military Drones market?'
    d['section'] = 'Market definition'
patch('01', 'ed020', ed020)

# ed109: one icon per step, never twice (ICON TWICE): the audit step gets its own icon
def ed109(d):
    d['t'][12] = d['t'][12].replace('\U0001F50D', '\U0001F3DB️', 1)
for k in range(1, 7):
    patch('06', f'ed109-s{k}', ed109)

REP = [
 ('Twentyfour Industries disclosed an $11.8M round in 2026', 'Twentyfour Industries disclosed an $11.8M seed round in 2026'),
]
for f in glob.glob('research/*.md'):
    s = open(f).read(); s0 = s
    for a, b in REP: s = s.replace(a, b)
    if s != s0: open(f, 'w').write(s)
