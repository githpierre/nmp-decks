"""Fixes to the smart glasses research files (re-runnable). 30 Nov 2026, merge of the other conversation's return."""
import glob, re
for f in glob.glob('research/*12-startup-killers*.md'):
    s = open(f).read()
    # ed199p: Google is placed outside the market on S01 (it leaves the hardware to partners), so it leaves the warning-signs table (OUTSIDE PLAYER)
    s = re.sub(r"  - name: Google\n    slug: google\n    ini: G\n    domain: google.com\n    cells:\n(      - .*\n){5}", '', s)
    open(f, 'w').write(s)
