"""Fixes to the RL environments research files (re-runnable on the original files). 30 Nov 2026."""
import glob, re, shutil, os
UP = '/mnt/user-data/uploads'
for f in glob.glob(UP + '/*-218-rl-environments-deck-*.md'):
    shutil.copy(f, 'research/' + os.path.basename(f).split('-', 1)[1])   # always start from the originals
for f in glob.glob('research/*.md'):
    s = open(f).read()
    s = re.sub(r"(?m)^(\s+)'(\d+)':", r'\1\2:', s)          # quoted keys ('12':) break the import
    s = s.replace('RL Environments', 'RL environments')
    open(f, 'w').write(s)
# ed047p and ed099p came back no_data in files 03 and 05: the redo file 13 answers them (30 Nov 2026), so their empty blocks go
for f in glob.glob('research/*deck-03-*.md') + glob.glob('research/*deck-05-*.md'):
    s = open(f).read()
    s = re.sub(r'### (ed047p|ed099p)\n```yaml\nstatus: no_data.*?```\n', '', s, flags=re.S)
    open(f, 'w').write(s)
REP = [
 ('They cover tasks from games and code to interactive dialogue', 'They cover tasks from games and code to dialogue'),
 ('  12: Static tests that only rank models\n', '  12: Static tests that only rank models, with no training\n'),
 ("  7: 'BAD GRADERS\n", "  7: 'FAULTY GRADERS\n"),
 ("  8: 'CONTAMINATION\n", "  8: 'LEAKED TEST DATA\n"),
 ("  10: 'BUYER DEPENDENCE\n", "  10: 'BUYER RELIANCE\n"),
 ('Halluminate reported building environments with four of the five leading closed-source US AI labs, a narrow buyer pool.', 'Halluminate said it works with four of the five leading closed US AI labs, a narrow buyer pool.'),
 ('  24: It raised $16M to help anyone build and sell practice worlds', '  24: Standard Capital backed its platform where anyone can sell worlds'),
]
for f in glob.glob('research/*.md'):
    s = open(f).read(); s0 = s
    for a, b in REP: s = s.replace(a, b)
    if s != s0: open(f, 'w').write(s)
