"""Fixes to the smart glasses research files (re-runnable). 30 Nov 2026, merge of the other conversation's return."""
import glob, re
for f in glob.glob('research/*12-startup-killers*.md'):
    s = open(f).read()
    # ed199p: Google is placed outside the market on S01 (it leaves the hardware to partners), so it leaves the warning-signs table (OUTSIDE PLAYER)
    s = re.sub(r"  - name: Google\n    slug: google\n    ini: G\n    domain: google.com\n    cells:\n(      - .*\n){5}", '', s)
    open(f, 'w').write(s)
# layout fixes after the merge build (30 Nov 2026)
REP = [
 ('  10: Ray-Ban Meta glasses start at $299, about a fifth of what Google Glass cost\n', '  10: Ray-Ban Meta glasses start at $299, about a fifth of what Google Glass cost in 2013\n'),
 ('  10: Batteries hidden in the temples must last a day in a frame that weighs a few dozen grams', '  10: Batteries hidden in the temples must last a full day in a very light frame'),
 ('  17: "A sale is not a wearer: in China, 30% to 70% of smart glasses get sent back"', '  17: "A sale is not a wearer: 30% to 70% of glasses are sent back in China"'),
 ('  23: 🧑‍🤝‍🧑', '  23: 👥'), ('- 🧑‍🤝‍🧑', '- 👥'), ('"🧑‍🤝‍🧑\\nSEGMENTS', '"👥\\nSEGMENTS'),
 ('  7: A small, bright screen sits just above your line of sight and shows only what matters, like your pace, a message or the next turn. The frame weighs about 40 grams, lasts all day and pairs with your watch or phone in seconds.',
  '  7: A small, bright screen sits just above your line of sight and shows only what matters, like your pace, a message or the next turn. The frame weighs about 40 grams and lasts a full day.'),
 ('- - They hire mostly hardware engineers from consumer electronics', '- - They hire mostly hardware engineers from electronics'),
 ('  - Ex-Apple engineers founded it with people from Lindberg eyewear', '  - Ex-Apple engineers founded it with Lindberg eyewear people'),
 ('- - They add a camera because every rival chases photos and video', '- - They add a camera because every rival chases video'),
 ('  - They made 240Hz gaming glasses with Asus Republic of Gamers', '  - They made 240Hz gaming glasses with Asus for gamers'),
 ('  - They ranked first in US XR glasses shipments, according to IDC', '  - They ranked first in US XR glasses shipments, per IDC'),
 ('  - Their Luma series has four models, from Luma up to The Beast', '  - Their Luma series has four models, up to The Beast'),
 ('  - They started a joint project with NVIDIA and Stanford Medicine', '  - They started a project with NVIDIA and Stanford Medicine'),
 ("  - Lenovo's Legend Capital and Bertelsmann are among investors", "  - Legend Capital and Bertelsmann are among investors"),
 ('- - They design frames alone and ignore traditional eyewear makers', '- - They design frames alone and ignore eyewear makers'),
 ('- - They stay small in a market led by one US giant\n', '- - They stay small in a market led by one US giant, Meta\n'),
]
for f in glob.glob('research/*.md'):
    s = open(f).read(); s0 = s
    for a, b in REP: s = s.replace(a, b)
    if s != s0: open(f, 'w').write(s)
REP2 = [
 ('  7: A small, bright screen sits just above your line of sight and shows only what matters, like your pace or the next turn. The frame weighs about 40 grams and lasts all day.',
  '  7: A small, bright screen sits just above your line of sight and shows only what matters, like your pace, a message or the next turn. The frame weighs about 40 grams and lasts a full day of normal use.'),
 ('  17: "A sale is not a wearer: 30% to 70% of glasses come back in China"', '  17: "A sale is not a wearer: 30% to 70% of glasses are sent back in China"'),
 ('  - They made 240Hz gaming glasses with Asus ROG', '  - They made 240Hz gaming glasses with Asus for gamers'),
]
for f in glob.glob('research/*.md'):
    s = open(f).read(); s0 = s
    for a, b in REP2: s = s.replace(a, b)
    if s != s0: open(f, 'w').write(s)

REP3 = [('lasts a full day of use.', 'lasts a full day of normal use.'), ('  17: "A sale is not a wearer: 30% to 70% of glasses are sent back in China"', '  17: "A sale is not a wearer: 30% to 70% of all glasses sold in China get returned"'), ('The frame feels flimsy, the AI features are half done, and you stop wearing it after a few runs or meetings.', 'The frame feels flimsy, the AI features are half done, the battery dies before lunch, and you stop wearing it after a few runs or meetings.')]
for f in glob.glob('research/*.md'):
    s = open(f).read(); s0 = s
    for a, b in REP3: s = s.replace(a, b)
    if s != s0: open(f, 'w').write(s)

for f in glob.glob('research/*07-*.md'):
    s = open(f).read(); open(f, 'w').write(s.replace('  23: "A screen in the lens costs weight and battery: Ray-Ban Display is 69 g, 6 hours"', '  23: "Screens cost weight and battery: Ray-Ban Display is 69 g and lasts 6 hours"'))

for f in glob.glob('research/*07-*.md'):
    s = open(f).read(); open(f, 'w').write(s.replace('  23: "Screens cost weight and battery: Ray-Ban Display is 69 g and lasts 6 hours"', '  23: "Screens add weight: Ray-Ban Display weighs 69 g and lasts 6 hours"'))

for f in glob.glob('research/*07-*.md'):
    s = open(f).read(); open(f, 'w').write(s.replace('  23: "Screens add weight: Ray-Ban Display weighs 69 g and lasts 6 hours"', '  23: "Screens add weight: Meta’s Display is 69 g and lasts six hours"'))
