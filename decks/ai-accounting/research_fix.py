import re,glob
R='/home/claude/nmp-decks/decks/ai-accounting/research/'
# round 1 (29 Nov 2026)
# ed173 came back transposed (companies in the header keys): rebuilt with 6 companies in rows, 5 two-word features.
ED173='''### ed173
```yaml
status: ok
section: Top players
title: Who owns what?
note: We compare six platforms by their primary product focus. NO means the job is not their main focus, not that a feature is unavailable.
t:
  10: 'CORE\n\n\n    LEDGER'
  14: 'CLOSE\n\n\n    WORK'
  28: 'FIRM\n\n\n    AGENTS'
  32: 'AUDIT\n\n\n    WORK'
  40: 'SALES\n\n\n    TAX'
  6: RILLET
  9: 'YES'
  13: 'NO'
  27: 'NO'
  31: 'NO'
  39: 'NO'
  7: NUMERIC
  11: 'NO'
  15: 'YES'
  29: 'NO'
  33: 'NO'
  41: 'NO'
  8: BASIS
  12: 'NO'
  16: 'NO'
  30: 'YES'
  34: 'NO'
  42: 'NO'
  19: FIELDGUIDE
  21: 'NO'
  23: 'NO'
  35: 'NO'
  37: 'YES'
  43: 'NO'
  20: CLARK
  22: 'NO'
  24: 'NO'
  36: 'YES'
  38: 'YES'
  44: 'NO'
  46: NUMERAL
  47: 'NO'
  48: 'NO'
  49: 'NO'
  50: 'NO'
  51: 'YES'
sources:
- claim: Rillet ledger agents
  url: https://www.rillet.com/news/rillet-raises-100m-series-c-at-1b-valuation-to-build-accounting-superintelligence
  date: '2026-08-17'
  quote: AI agents doing finance work inside a real-time general ledger, with human approval and a full audit trail.
- claim: Numeric close and reconciliation
  url: https://techcrunch.com/2024/10/10/numeric-grabs-28m-series-a-for-automating-accounting-with-ai/
  date: '2024-10-10'
  quote: The company’s product achieves this by aggregating and reconciling data from various accounting systems and Excel spreadsheets.
- claim: Basis agents for firms
  url: https://www.getbasis.ai/blogs/basis-raises-100m-series-b-led-by-accel-and-google-ventures
  date: '2026-02-24'
  quote: Every day accountants use Basis to create complex journal entries, debug difficult reconciliations, prepare technical accounting memos, and much more.
- claim: Fieldguide audit
  url: https://am.gs.com/en-fi/advisors/news/press-release/2026/fieldguide-growth-equity
  date: '2026-02-02'
  quote: Fieldguide Raises $75M Series C from Goldman Sachs to Help Audit and Advisory Firms Grow with Agentic AI
- claim: Clark AI workers for audit firms
  url: https://www.prnewswire.com/news-releases/clark-launches-autonomous-ai-employees-for-audit-and-raises-11m-seed-round-bringing-total-funding-to-16m-302925250.html
  date: '2026-11-02'
  quote: Clark Launches Autonomous AI Employees for Audit and Raises $11M Seed Round, Bringing Total Funding to $16M
- claim: Numeral sales tax
  url: https://www.numeral.com/blog/series-c?trk=article-ssr-frontend-pulse_little-text-block
  date: '2026-09-23'
  quote: Numeral, the AI-powered sales tax compliance platform, today announced a $100 million Series C led by Insight Partners
```
'''.replace('\\n','\n')
REP=[
 # one spelling of the market everywhere, as on the live product page
 ('AI Accounting','AI accounting'),
 # Blue J: $176M includes about $100M of secondary share sales (odd data signalled to Pierre)
 ('Blue J raised $176M in Series E funding after reporting 165% growth in annual recurring revenue over 15 months','Blue J announced a $176M Series E, about $80M of it new money, after 165% growth in recurring revenue over 15 months'),
 # Xendoo bought Botkeeper Infinite: reported 28 Feb 2026 (CPA Practice Advisor), same date as ed195
 ('  21: 2026 (MAR)\n  23: 2025 (SEP)','  21: 2026 (FEB)\n  23: 2025 (SEP)'),
 # CAGR: only Compare runs to 2036 (22%), shorter forecasts 40-51% on wider scopes: base 25%, 20% to 35%
 ('  15: BEST CASE ≈ 40%','  15: BEST CASE ≈ 35%'),
 ("  17: '≈ 30%","  17: '≈ 25%"),
 ('Published forecasts range from 22% to 50.6%, but their scope is often wider than ours. We use 30% as a base case, with slower and faster adoption scenarios.','Published forecasts range from 22% to 50.6%, but only the 22% one runs to 2036 and most cover wider scopes. We use 25% as a base case over ten years.'),
 ('We choose a 30% annual growth scenario, between the cautious and higher published forecasts. The 20% and 40% cases are assumptions, not third-party predictions.','We choose a 25% annual growth scenario, above the only ten-year forecast and below the short ones. The 20% and 35% cases are assumptions, not third-party predictions.'),
 # round 2 (29 Nov 2026), layout audit of the first build
 ('Europe has Denmark’s Sumary and Spain’s Kabilio, both automating accounting firm workflows across client records.','Europe has Denmark’s Sumary and Spain’s Kabilio, which automate accounting firm work, and Kabilio is now adding AI agents.'),
 ('Each recorded correction can improve future accounting suggestions','Each recorded correction improves future suggestions'),
 # NZ is not a place the map knows: pin its dot on New Zealand
 ("    name: NZ\n    text: New Zealand","    name: NZ\n    at: [713, 535]\n    text: New Zealand"),
 ("  6: 'WRONG TAX ANSWERS\n","  6: 'WRONG ANSWERS\n"),
 ("  7: 'UNAPPROVED TOOLS\n","  7: 'SHADOW AI\n"),
 ("  9: 'INCUMBENT PRESSURE\n","  9: 'BIG RIVALS\n"),
 ('  17: It removes manual entry but creates a new need to check data and exceptions','  17: It removes typing but creates a new need to check data and exceptions'),
 ('  23: Ledger access is a real risk because agents can change official records','  23: Ledger access is risky, as agents can edit the official records'),
 ("  11: 'Accountants had to wait until month end\n\n    to begin closing books'","  11: 'Accountants had to wait\n\n    until month end to start closing'"),
 ('  12: One tool for each small task','  12: One separate tool for each small task in the firm'),
 ('  18: Software that only points out errors','  18: Software that only points out errors to fix'),
 ('Each reviewed transaction can teach a system more about how a client keeps books','Each reviewed entry teaches the system how a client keeps books'),
 ('Each ledger connection can support more workflows at the same firm','Each ledger link supports more workflows at the same firm'),
 ('- - They build a tool that sits outside the core books','- - They build an add-on tool that sits outside the core books'),
 ('  - They reported over 600 customers at their Series C','  - They reported nearly 1,000 customers in November 2026'),
 ('comment: Their license and pricing model covers accounting software and services but also includes expense management and fraud detection.','comment: Their scope covers accounting software and services, but also expense management and fraud detection.'),
 ('comment: Their 2026 model includes fraud and risk management. We treat this as a broad comparison rather than a measure of accounting-only sales.','comment: Their 2026 model includes fraud and risk management. We treat it as a broad comparison, not accounting-only sales.'),
]
for f in glob.glob(R+'*.md'):
    t=open(f).read(); o=t
    t=re.sub(r'### ed173\n```yaml\n.*?```\n',ED173,t,flags=re.S)
    for a,b in REP: t=t.replace(a,b)
    if t!=o: open(f,'w').write(t)
