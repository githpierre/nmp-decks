# Fraud Prevention, chapter 04 Pain points (evergreen, written by Claude, 3 Dec 2026)

### ed054
```yaml
status: ok
title: What are the pain points of yesterday vs. today?
note: 'We grouped the market into phases: card fraud, online shopping, the mobile era and today. We used regulator data, company releases and press reports.'
t:
  6: '1992 - 2009

    Banks caught card fraud with fixed rules and phone calls, and online shops had almost no tools to judge a stranger'
  7: '2010 - 2019

    Online orders grew fast, so stores fought stolen cards and chargebacks while blocking too many good customers'
  8: '2020 - 2023

    The pandemic moved life online, fake accounts and takeovers grew, and banks drowned in alerts that analysts read'
  9: 'TODAY

    Scams trick people into paying, deepfakes fool checks and AI runs attacks at scale, while rules shift the bill'
  10: '?

    Companies will need to tell real agents from fake ones, share data across firms and stop scams before money leaves'
```

### ed055
```yaml
status: ok
title: Which old problems are now behind us?
note: We treat these as problems that new tools, rules or deals have removed for many firms. They do not mean that every company has solved them.
t:
  5: Online stores had to pay for every single fraud they let through
  7: Signifyd, Riskified and Forter now guarantee approved orders and pay the chargeback themselves
  8: Scam victims in the UK were mostly left to pay the loss
  10: Since October 2024, UK banks must refund most victims, and 88% of the money lost is paid back
  11: Euro bank transfers left with no check on the name of the payee
  13: Since October 2025, euro-area banks must check the name matches the account before each transfer
  14: Every bank had to fight fraud alone with only its own data
  16: Shared networks now pool signals, and Incode bought Identiq in 2026 to share them privately
  17: Analysts reviewed each fraud alert by hand for many minutes
  19: Socure bought Fravity in 2026 so AI agents can investigate fraud and compliance cases
  20: A selfie or a call was enough to prove who someone was
  22: Deepfake detectors from Reality Defender and Pindrop now check voices and faces in real time
```

### ed056
```yaml
status: ok
title: What problems do all players face?
page: 1/2
note: We kept the problems that come back in loss reports, regulator papers and company filings. We skipped generic startup issues and focused on fraud.
t:
  25: 'Fraud moves to

    weak spots'
  23: 'You need shared

    signals'
  8: 'Good customers

    get blocked'
  6: 'You need fewer

    false alarms'
  29: 'Scams look like

    real payments'
  27: 'You need to read

    behavior'
  12: 'Deepfakes fool

    checks'
  10: 'You need liveness

    tests'
  33: 'Alerts pile

    up daily'
  31: 'You need AI

    analysts'
  16: 'Data stay in

    silos'
  14: 'You need privacy

    safe sharing'
  37: 'Payments are

    instant now'
  35: 'You need answers

    in a split second'
  20: 'Bots shop like

    people'
  18: 'You need agent

    checks'
```

### ed057
```yaml
status: ok
title: What problems do all players face?
page: 2/2
note: We separated the problems of catching fraud from those of building the company. The second set matters once a tool works, because money, partners and rivals still decide who wins.
t:
  25: 'Banks buy

    slowly'
  23: 'You need patience

    and proof'
  8: 'Card networks

    build their own'
  6: 'You need a clear

    edge'
  29: 'Prices fall as

    tools spread'
  27: 'You need more

    products'
  12: 'Privacy rules

    limit data'
  10: 'You need clean

    data rights'
  33: 'Wrong blocks

    bring lawsuits'
  31: 'You need clear

    reasons'
  16: 'Big rivals

    bundle'
  14: 'You need a

    focused story'
  37: 'Talent is scarce

    and costly'
  35: 'You need top

    experts'
  20: 'Order promises

    carry risk'
  18: 'You need strong

    models'
```

### ed059
```yaml
status: ok
title: Which problems are startups going after?
t:
  16: Scams
  11: 'Deep

    fakes'
  14: 'Fake

    IDs'
  21: 'Pain points change sharply by buyer.


    Broad statements mislead.

    So we split banks, online merchants, payment firms, fintech apps and insurers into five groups first.'
  13: 'Account

    takeover'
  12: 'False

    declines'
  15: 'Charge

    backs'
  18: 'Alert

    overload'
  19: 'Agent

    fraud'
```

### ed060
```yaml
status: ok
title: How will we proceed?
note: We break the market down before scoring because the same fraud costs very different sums to a bank, an online store or an insurer.
t:
  9: '😣

    PAIN POINTS


    We list each group''s main pains and score them to rank them.'
  6: '🎯

    GOAL


    Find the pains that matter most in fraud prevention, and who feels them.'
  7: '🏷️

    CATEGORIES


    We split the market by buyer, because who pays and what they need differ.'
  8: '👥

    SEGMENTS


    For each group, we list the people who decide, pay, use and check the tools.'
```

### ed061
```yaml
status: ok
title: Which categories will we use?
note: We split the market into five groups of buyers. They differ enough in losses, rules, speed and data to score their pain points separately.
t:
  7: BANKS
  9: 'ONLINE

    MERCHANTS'
  11: 'PAYMENT

    FIRMS'
  13: 'FINTECH

    APPS'
  15: INSURANCE FIRMS
  6: Banks and credit unions that guard accounts, cards and transfers every day
  8: Online stores that approve orders and fight stolen cards and chargebacks
  10: Processors, wallets and card networks that see billions of payments a year
  12: Neobanks, lenders and crypto apps that open accounts online in a few minutes
  14: Car, home and health insurers that pay out claims and must spot the fake ones
  17: ''
  16: ''
holes_ok: true
```

### ed062-s1
```yaml
status: ok
t:
  6: PAIN POINTS
  3: BANKS
  5: 'Banks and credit unions that guard

    accounts, cards and transfers every day'
```

### ed063-s1
```yaml
status: ok
title: Who needs fraud prevention?
note: We focus on the five groups inside these buyers that choose, pay for, run and check these tools.
t:
  27: BANKS
  5: 'FRAUD

    TEAMS'
  20: 🛡️
  7: They need alerts they can trust, so analysts spend time on real fraud instead of false alarms
  8: 'DIGITAL

    BANKING'
  21: 📱
  10: They need to stop account takeovers in the app without adding steps that annoy customers
  11: 'PAYMENT

    OPS'
  22: 💸
  13: They need to catch scam transfers in the seconds before an instant payment leaves the bank
  14: 'CARD

    ISSUING'
  23: 💳
  16: They need fewer false declines on cards and fewer customers who dispute real purchases
  17: 'RISK

    LEADERS'
  24: ⚖️
  19: They need to meet new refund rules and show regulators that their scam controls really work
```

### ed064-s1
```yaml
status: ok
title: What are these customers' strongest pain points?
note: We prioritized problems that recur in loss reports, regulator papers, filings and reports on fraud.
t:
  13: BANKS
  14: They must refund scam victims under new UK rules
  15: They drown in alerts that turn out to be false alarms
  16: They see mule accounts open with fake or stolen names
  17: They lose customers to wrongly blocked payments
  18: They face deepfake voices calling the bank to move money
  19: They cannot stop an instant transfer once it is sent
  20: They fight customers who dispute purchases they made
```

### ed065-s1
```yaml
status: ok
title: Which pains deserve attention first?
subtitle: Banks
icons:
- 🛡️
- 📱
- 💸
- 💳
- ⚖️
rows:
- pain: Scam transfers look like normal payments the customer made
  s:
  - 3
  - 2
  - 3
  - 2
  - 3
  p: CRITICAL
- pain: Analysts drown in alerts, most of them false alarms
  s:
  - 3
  - 1
  - 2
  - 2
  - 2
  p: CRITICAL
- pain: Mule accounts open with fake or stolen identities
  s:
  - 3
  - 2
  - 3
  - 1
  - 3
  p: MAJOR
- pain: Instant payments leave no time to stop a fraud
  s:
  - 2
  - 2
  - 3
  - 1
  - 3
  p: MAJOR
- pain: Deepfake voices fool call centers and voice checks
  s:
  - 3
  - 3
  - 1
  - 1
  - 2
  p: HIGH
- pain: Customers dispute real purchases to get money back
  s:
  - 2
  - 1
  - 1
  - 3
  - 1
  p: HIGH
- pain: Refund rules make banks pay for scams they did not cause
  s:
  - 2
  - 1
  - 2
  - 1
  - 3
  p: HIGH
note:
- Every stakeholder is different, and this table is a simplified view based on reports and studies
- It gives a starting point, not a checklist, so priorities should be checked with real buyers
```

### ed062-s2
```yaml
status: ok
t:
  6: PAIN POINTS
  3: ONLINE MERCHANTS
  5: 'Online stores that approve orders and

    fight stolen cards and chargebacks'
```

### ed063-s2
```yaml
status: ok
title: Who needs fraud prevention?
note: We focus on the five groups inside these buyers that choose, pay for, run and check these tools.
t:
  27: ONLINE MERCHANTS
  5: 'FRAUD

    MANAGERS'
  20: 🔍
  7: They need to approve more good orders without letting more stolen cards through at checkout
  8: 'PAYMENT

    LEADS'
  21: 💳
  10: They need higher approval rates from card banks and fewer good orders lost to false declines
  11: 'ECOMMERCE

    HEADS'
  22: 🛒
  13: They need a fast checkout with no extra steps that make real customers leave the cart
  14: 'CUSTOMER

    SERVICE'
  23: 💬
  16: They need to spot refund and return abuse without insulting or losing their loyal customers
  17: 'FINANCE

    TEAMS'
  24: 📊
  19: They need to cut chargeback fees and fraud losses that eat into thin online margins
```

### ed064-s2
```yaml
status: ok
title: What are these customers' strongest pain points?
note: We prioritized problems that recur in loss reports, regulator papers, filings and reports on fraud.
t:
  13: ONLINE MERCHANTS
  14: They lose good orders to false declines at checkout
  15: They pay chargebacks months after the goods have shipped
  16: They see refund and return abuse grow very fast
  17: They face bots that test stolen cards in bulk
  18: They cannot tell a real AI agent from a bad bot
  19: They see loyalty points stolen from real accounts
  20: They lose about $4.61 in all for each $1 of fraud
```

### ed065-s2
```yaml
status: ok
title: Which pains deserve attention first?
subtitle: Online merchants
icons:
- 🔍
- 💳
- 🛒
- 💬
- 📊
rows:
- pain: False declines turn away good customers at checkout
  s:
  - 3
  - 3
  - 2
  - 3
  - 2
  p: CRITICAL
- pain: Chargebacks arrive months after the sale and the goods
  s:
  - 3
  - 2
  - 2
  - 2
  - 3
  p: CRITICAL
- pain: Refund and return abuse grows faster than card fraud
  s:
  - 2
  - 1
  - 2
  - 3
  - 2
  p: MAJOR
- pain: Bots test stolen cards in bulk on the checkout page
  s:
  - 3
  - 3
  - 1
  - 1
  - 1
  p: MAJOR
- pain: AI shopping agents look like bots to fraud tools
  s:
  - 2
  - 3
  - 3
  - 1
  - 1
  p: HIGH
- pain: Criminals steal loyalty points from real accounts
  s:
  - 2
  - 1
  - 1
  - 3
  - 1
  p: HIGH
- pain: Each $1 of fraud costs stores about $4.61 in all
  s:
  - 2
  - 1
  - 1
  - 1
  - 3
  p: HIGH
note:
- Every stakeholder is different, and this table is a simplified view based on reports and studies
- It gives a starting point, not a checklist, so priorities should be checked with real buyers
```

### ed062-s3
```yaml
status: ok
t:
  6: PAIN POINTS
  3: PAYMENT FIRMS
  5: 'Processors, wallets and card networks

    that see billions of payments a year'
```

### ed063-s3
```yaml
status: ok
title: Who needs fraud prevention?
note: We focus on the five groups inside these buyers that choose, pay for, run and check these tools.
t:
  27: PAYMENT FIRMS
  5: 'RISK

    TEAMS'
  20: 🛡️
  7: They need models that score billions of payments in a split second with very few errors
  8: 'MERCHANT

    RISK'
  21: 🏢
  10: They need to spot fake or risky merchants before those merchants process stolen card payments
  11: 'PRODUCT

    TEAMS'
  22: 🧩
  13: They need fraud tools they can sell to banks and stores as a paid extra service
  14: 'NETWORK

    RULES'
  23: 📜
  16: They need clear rules on who pays when an AI agent makes a purchase that goes wrong
  17: 'PARTNER

    TEAMS'
  24: 🤝
  19: They need startups to buy or partner with, as Visa did with Featurespace and BioCatch
```

### ed064-s3
```yaml
status: ok
title: What are these customers' strongest pain points?
note: We prioritized problems that recur in loss reports, regulator papers, filings and reports on fraud.
t:
  13: PAYMENT FIRMS
  14: They must score billions of payments in a split second
  15: They see fake merchants set up to cash stolen cards
  16: They face scams moving to instant payment rails
  17: They lack rules for payments made by AI agents
  18: They compete with startups that sell to their clients
  19: They need fraud data from banks they do not own
  20: They face regulators asking them to share scam losses
```

### ed065-s3
```yaml
status: ok
title: Which pains deserve attention first?
subtitle: Payment firms
icons:
- 🛡️
- 🏢
- 🧩
- 📜
- 🤝
rows:
- pain: Billions of payments must be scored in a split second
  s:
  - 3
  - 2
  - 3
  - 2
  - 2
  p: CRITICAL
- pain: Scams move to instant payments that cannot be reversed
  s:
  - 3
  - 2
  - 2
  - 3
  - 2
  p: CRITICAL
- pain: Fake merchants are set up to cash out stolen cards
  s:
  - 3
  - 3
  - 1
  - 1
  - 1
  p: MAJOR
- pain: No clear rules yet on who pays for an AI agent purchase
  s:
  - 2
  - 2
  - 2
  - 3
  - 1
  p: MAJOR
- pain: Startups sell fraud tools directly to their bank clients
  s:
  - 1
  - 1
  - 3
  - 1
  - 3
  p: HIGH
- pain: They need data from banks and stores they do not own
  s:
  - 3
  - 1
  - 2
  - 1
  - 2
  p: HIGH
- pain: Regulators push them to share the cost of scams
  s:
  - 1
  - 1
  - 1
  - 3
  - 1
  p: HIGH
note:
- Every stakeholder is different, and this table is a simplified view based on reports and studies
- It gives a starting point, not a checklist, so priorities should be checked with real buyers
```

### ed062-s4
```yaml
status: ok
t:
  6: PAIN POINTS
  3: FINTECH APPS
  5: 'Neobanks, lenders and crypto apps that

    open accounts online in a few minutes'
```

### ed063-s4
```yaml
status: ok
title: Who needs fraud prevention?
note: We focus on the five groups inside these buyers that choose, pay for, run and check these tools.
t:
  27: FINTECH APPS
  5: 'ONBOARDING

    LEADS'
  20: 🙋
  7: They need to open real accounts in minutes while stopping fake and synthetic identities
  8: 'FRAUD

    OPS'
  21: 🔍
  10: They need small teams to handle fraud cases at the same speed as their fast user growth
  11: 'COMPLIANCE

    TEAMS'
  22: 📋
  13: They need to show partner banks and regulators that fraud and mule controls are working
  14: 'CREDIT

    TEAMS'
  23: 📉
  16: They need to tell a real borrower from one who will take a loan and vanish without paying
  17: STARTUP FOUNDERS
  24: 🚀
  19: They need fraud costs to stay low enough so growth does not burn the cash they raised
```

### ed064-s4
```yaml
status: ok
title: What are these customers' strongest pain points?
note: We prioritized problems that recur in loss reports, regulator papers, filings and reports on fraud.
t:
  13: FINTECH APPS
  14: They see synthetic identities open many accounts
  15: They lose their partner banks after fraud incidents
  16: They grow faster than their fraud team can hire
  17: They see loans taken by people who never repay
  18: They face crypto scams sent through their own app
  19: They pay for many fraud tools that do not talk
  20: They see fraud rings test each step of onboarding
```

### ed065-s4
```yaml
status: ok
title: Which pains deserve attention first?
subtitle: Fintech apps
icons:
- 🙋
- 🔍
- 📋
- 📉
- 🚀
rows:
- pain: Synthetic identities open many accounts at once
  s:
  - 3
  - 3
  - 2
  - 3
  - 2
  p: CRITICAL
- pain: Partner banks drop fintechs after fraud incidents
  s:
  - 2
  - 1
  - 3
  - 1
  - 3
  p: CRITICAL
- pain: User growth runs faster than the fraud team can hire
  s:
  - 2
  - 3
  - 1
  - 1
  - 3
  p: MAJOR
- pain: Loans are taken by people who never mean to repay
  s:
  - 2
  - 1
  - 1
  - 3
  - 2
  p: MAJOR
- pain: Scam victims send crypto or cash through the app
  s:
  - 2
  - 2
  - 2
  - 1
  - 1
  p: HIGH
- pain: Too many fraud tools that do not share their data
  s:
  - 1
  - 3
  - 2
  - 1
  - 2
  p: HIGH
- pain: Fraud rings test onboarding to find the weakest step
  s:
  - 3
  - 2
  - 1
  - 1
  - 1
  p: HIGH
note:
- Every stakeholder is different, and this table is a simplified view based on reports and studies
- It gives a starting point, not a checklist, so priorities should be checked with real buyers
```

### ed062-s5
```yaml
status: ok
t:
  6: PAIN POINTS
  3: INSURANCE FIRMS
  5: 'Car, home and health insurers that pay

    out claims and must spot the fake ones'
```

### ed063-s5
```yaml
status: ok
title: Who needs fraud prevention?
note: We focus on the five groups inside these buyers that choose, pay for, run and check these tools.
t:
  27: INSURANCE FIRMS
  5: 'CLAIMS

    TEAMS'
  20: 🧾
  7: They need to pay honest claims fast while flagging the staged or inflated ones for review
  8: 'FRAUD

    DETECTIVES'
  21: 🔎
  10: They need strong leads on organized rings so their few investigators work on the right cases
  11: POLICY UNDERWRITERS
  22: 📝
  13: They need to spot fake details when someone buys a policy, before any claim is filed
  14: 'DIGITAL

    TEAMS'
  23: 📱
  16: They need to check photos and documents sent in the app, now that AI can edit them
  17: 'FINANCE

    HEADS'
  24: 📊
  19: They need to cut fraud losses that push up premiums for every honest customer of the insurer
```

### ed064-s5
```yaml
status: ok
title: What are these customers' strongest pain points?
note: We prioritized problems that recur in loss reports, regulator papers, filings and reports on fraud.
t:
  13: INSURANCE FIRMS
  14: They see AI-edited photos of fake car or home damage
  15: They pay out claims staged by organized fraud rings
  16: They have few investigators for too many cases
  17: They get fake documents sent with claims online
  18: They lose time on honest claims flagged wrongly
  19: They see fraud rise when household budgets are tight
  20: They lack fraud data shared with other insurers
```

### ed065-s5
```yaml
status: ok
title: Which pains deserve attention first?
subtitle: Insurance firms
icons:
- 🧾
- 🔎
- 📝
- 📱
- 📊
rows:
- pain: AI tools edit photos and documents sent with claims
  s:
  - 3
  - 1
  - 2
  - 3
  - 2
  p: CRITICAL
- pain: Organized fraud rings stage accidents and claims
  s:
  - 3
  - 3
  - 2
  - 1
  - 2
  p: CRITICAL
- pain: Few investigators face too many flagged claims
  s:
  - 2
  - 3
  - 1
  - 1
  - 2
  p: MAJOR
- pain: Fake details are given when people buy a policy
  s:
  - 1
  - 2
  - 3
  - 1
  - 2
  p: MAJOR
- pain: Honest claims get slowed down for weeks by false fraud flags
  s:
  - 3
  - 1
  - 1
  - 2
  - 2
  p: HIGH
- pain: Fraud rises when household budgets are tight
  s:
  - 2
  - 2
  - 2
  - 1
  - 3
  p: HIGH
- pain: Insurers rarely share fraud data with each other
  s:
  - 2
  - 3
  - 1
  - 1
  - 1
  p: HIGH
note:
- Every stakeholder is different, and this table is a simplified view based on reports and studies
- It gives a starting point, not a checklist, so priorities should be checked with real buyers
```

