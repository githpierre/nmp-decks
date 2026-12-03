# Fraud Prevention, chapter 12 Startup killers (research 3 Dec 2026)

### ed192
```yaml
status: ok
section: Startup killers
title: Which fraud prevention startups stumbled lately?
note:
- We included layoffs, shutdowns and falling values among fraud prevention companies since 2022
- We kept only events we could verify in company statements, filings or the business press
t:
  12: 2022 (JUN)
  13: Socure trimmed its staff after its 2021 boom, as demand for some identity checks softened {1|Biometric Update}
  14: 2023 (JAN)
  15: Socure cut 104 people, nearly 19% of its peak workforce, citing softer demand in key markets {1|Biometric Update}
  16: 2024 (FEB)
  17: Riskified laid off 6% of its staff, about 40 of 750 people, as its shares stayed far below 2021 {1|Globes}
  18: 2024 (MAR)
  19: Inscribe cut nearly 40% of its staff after missing its revenue goals for over a year, despite a $25M round {1|TechCrunch}
  20: 2025 (FEB)
  21: Riskified, once valued at $3.3B, laid off dozens more staff as its US revenue kept shrinking {1|Calcalist}
  22: 2025 (JUL)
  23: Mozilla shut down Fakespot, the fake review detector it bought in 2023, for lack of a model {1|Mozilla}
sources:
  - claim: "Socure trims staff, June 2022"
    url: https://www.biometricupdate.com/202206/staffing-investments-continue-apace-at-digital-id-firms-but-cuts-also-announced
    date: '2022-06'
    quote: "New hiring at Veridas, Liminal, Miracl and Credas as Socure trims staff"
  - claim: "Socure cut 104 people, nearly 19% of peak"
    url: https://www.biometricupdate.com/202301/socure-slashes-workforce
    date: '2023-01'
    quote: "Socure has reduced its staff by 104 people, cutting nearly 19 percent from its peak workforce"
  - claim: "Riskified 6%, 40 of 750"
    url: https://en.globes.co.il/en/article-israeli-fintech-co-riskified-lays-off-6-of-workforce-1001471055
    date: '2024-02-13'
    quote: "Riskified is laying off 6% of its workforce - about 40 employees out of 750"
  - claim: "Inscribe nearly 40%"
    url: https://techcrunch.com/2024/03/08/ai-fraud-detection-software-maker-inscribe-ai-lays-off-40-of-staff/
    date: '2024-03-08'
    quote: "the current market caused the startup to miss its revenue goals for over a year"
  - claim: "Riskified layoffs February 2025"
    url: https://www.calcalistech.com/ctechnews/article/h1hkriq91l
    date: '2025-02-19'
    quote: "The fraud prevention company, once valued at $3.3 billion, is laying off dozens of employees."
  - claim: "Fakespot shut down July 2025"
    url: https://blog.mozilla.org/en/mozilla/building-whats-next/
    date: '2025-05-22'
    quote: "We acquired Fakespot in 2023 to help people navigate unreliable product reviews using AI and privacy-first tech. While the idea resonated, it didn't fit a model we could sustain."
```

### ed195
```yaml
status: no_data
comment: We could verify only six dated setbacks among fraud prevention startups since 2022, all used on the first page.
```

### ed199p
```yaml
status: no_data
comment: We could not verify five warning signs for six fraud prevention companies in primary sources, so the table is left out.
```

### ed200
```yaml
status: ok
section: Startup killers
title: Why do fraud prevention startups fail?
note: We drew these failure modes from the layoffs, shutdowns and fire sales of 2020 to 2026. It is a high-level view, not a claim that every company faces each one.
t:
  2: "TOO\nNARROW"
  11: "CASH\nRUNS OUT"
  0: They fail when one tool is easy for a big rival to copy
  9: They fail when money ends before bank deals close
  5: "NO\nDATA EDGE"
  3: They fail when their models see too few clients to learn
  8: "FOUNDER\nFRAUD"
  6: They fail when leaders fake results, as at NS8 in 2020
  14: "NETWORK\nBUILDS IT"
  12: They fail when Visa or Stripe offers the same tool for free
  17: "NO\nMODEL"
  15: They fail when users love the tool but no one pays
sources:
  - claim: "NS8 CEO resigned, SEC investigation, layoffs"
    url: https://www.pymnts.com/personnel/2020/saas-firm-ns8-ceo-resigns-layoffs-sec-investigation-follow/
    date: '2020-09-11'
    quote: "the Securities and Exchange Commission (SEC) was investigating the company for alleged fraud"
```

### survivors
```yaml
status: ok
section: Startup killers
title: What separates fraud prevention survivors from failures?
rows:
- lesson: Sell more than one tool
  explanation: Add account, return and dispute tools so each client buys more.
  company: Riskified
  why: Cut staff twice as US chargeback sales shrank
  source: https://www.calcalistech.com/ctechnews/article/h1hkriq91l
- lesson: Hit revenue goals before cash runs out
  explanation: Raise for slow bank sales and keep costs in line with real revenue.
  company: Inscribe
  why: Missed revenue goals and cut 40% of staff
  source: https://techcrunch.com/2024/03/08/ai-fraud-detection-software-maker-inscribe-ai-lays-off-40-of-staff/
- lesson: Find a model someone pays for
  explanation: Sell to the banks and stores that lose money, not only to users.
  company: Fakespot
  why: Popular tool, but Mozilla closed it in 2025
  source: https://blog.mozilla.org/en/mozilla/building-whats-next/
- lesson: Grow staff only with demand
  explanation: Hire in step with signed clients, not with the money just raised.
  company: Socure
  why: Cut 19% of staff after the 2021 hiring boom
  source: https://www.biometricupdate.com/202301/socure-slashes-workforce
- lesson: Report results you can prove
  explanation: Share audited numbers, since buyers and investors check them.
  company: NS8
  why: CEO charged with fraud months after a $123M round
  source: https://www.pymnts.com/personnel/2020/saas-firm-ns8-ceo-resigns-layoffs-sec-investigation-follow/
note: We drew these lessons from the named setbacks. The examples show observed gaps, not proven causes of each failure.
```
