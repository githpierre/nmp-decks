# Fraud Prevention, chapter 01 Market definition (evergreen, written by Claude, 3 Dec 2026, facts from the research files)

### ed006
```yaml
status: ok
title: What is fraud prevention, in simple terms?
text: It is software that checks payments, logins, new accounts and claims in real time, and stops the ones made by criminals before money or data leaves
note: We use a plain definition here because it makes the boundary with cybersecurity, identity checks and payment processing easier to see.
icon_tl: 🛡️
```

### ed008
```yaml
status: ok
title: What markets are often confused with fraud prevention?
t:
  12: CYBER SECURITY
  13: OUR MARKET
  14: ID CHECKS
  7: Fraud prevention differs from both because it judges each payment, login or claim and blocks the money a criminal tries to take
  10: Cybersecurity protects networks and devices from hackers, but it does not decide whether one payment is a fraud
  11: ID verification checks that a document and a face match, but it rarely watches what the account does next
```

### ed009
```yaml
status: ok
title: What markets does fraud prevention sit between?
t:
  8: 'CYBER

    SECURITY'
  9: 'PAYMENT

    PROCESSING'
  10: 'IDENTITY

    CHECKS'
  13: 'Fraud prevention sits between three markets: payment processing sends it every transaction, identity checks share its data on people, and cybersecurity fights the same criminal gangs.'
```

### ed010
```yaml
status: ok
title: And what if we break it down in smaller markets?
t:
  21: WHERE FRAUD HITS
  5: 'ONLINE

    CHECKOUT'
  8: 'BANK

    ACCOUNTS'
  11: 'NEW

    ACCOUNTS'
  14: 'SCAM

    PAYMENTS'
  17: 'INSURANCE

    CLAIMS'
  7: It is in the market when software scores an online order before the card is charged
  10: It is in the market when a tool spots a stranger taking over a customer's bank login
  13: It is in the market when it stops fake or stolen identities from opening accounts
  16: It is in the market when a bank catches a customer being tricked into a transfer
  19: It is in the market when a model flags a car or health claim that looks staged
```

### ed011
```yaml
status: ok
title: What are some common acronyms I should know?
note: We prioritized acronyms that appear often in bank, merchant and regulator documents rather than deep technical terms.
t:
  6: ATO
  8: 'Account

    takeover'
  4: It is when a criminal logs into a real customer's account with stolen details
  11: APP
  12: 'Authorized push

    payment'
  9: It is a scam where the victims send the money themselves, often to a fake adviser
  15: 3DS
  16: 'Card check at

    checkout'
  13: It is the extra step, like a code or an app prompt, that confirms an online card payment
  19: KYC
  20: 'Know your

    customer'
  17: It is the identity check a bank must run before it opens an account for someone
  23: VoP
  24: 'Payee name

    check'
  21: It checks that a name matches an account number before a bank transfer leaves
  27: CNP
  28: 'Card not

    present'
  25: It is any card payment made online or by phone, where most card fraud now happens
```

### ed014
```yaml
status: ok
title: When and where is value created in the market?
items:
- e: 💳
  t: When a merchant approves more good orders without letting more fraud through
- e: 🔐
  t: When a bank stops an account takeover before the money leaves
- e: 🤝
  t: When banks, merchants and telcos share their signals on the very same fraudsters
- e: 🧾
  t: When a vendor guarantees orders and pays the chargeback itself
- e: 🏛️
  t: When a new rule makes banks refund scam victims and pay for tools
- e: 🤖
  t: When AI agents clear fraud alerts that analysts once reviewed by hand
- e: 🔍
  t: When a fake face, voice or document is caught before an account opens
- e: 💰
  t: When a card network buys a startup to add its signals to every payment
```

### ed015
```yaml
status: ok
title: What are some common myths about fraud prevention?
page: 1/2
note: We focused on myths that come back often in bank, merchant and press debates. The counters describe what reported losses, rules and deals have shown so far.
t:
  9: Fraud is a small cost that is part of doing business
  7: Americans reported a record $16B lost to fraud in 2025 to the FTC, up from $12.5B in 2024, and US merchants lose about $4.61 for every $1 of fraud
  12: Blocking more payments always means less fraud
  10: Strict rules decline good customers too, so leaders like Forter and Riskified sell higher approval rates as much as lower fraud and fewer chargebacks
  15: Banks always pay back the victims of every fraud
  13: Victims who sent the money themselves were often left alone, until the UK made refunds mandatory in October 2024, with 88% of losses now reimbursed
  0: Fraud is a problem for banks and their cards only
  16: Online stores, insurers, marketplaces and companies paying suppliers are all targets, and most US card fraud now happens online, not in shops
```

### ed016
```yaml
status: ok
title: What are some common myths about fraud prevention?
page: 2/2
note: We focused on myths that come back often in bank, merchant and press debates. The counters describe what reported losses, rules and deals have shown so far.
t:
  9: A face or a voice on a call is proof enough
  7: An Arup employee in Hong Kong sent $25M in 2024 after a video call with deepfakes of his own managers, so a face on screen proves nothing anymore
  12: Card networks will make fraud startups pointless
  10: Visa and Mastercard do build tools, but they buy startups to do it, like Visa with Featurespace in 2024 and its $2.4B deal for BioCatch in 2026
  15: AI tools will soon put an end to online fraud
  13: Criminals use AI too, and the FBI counted over 22,000 complaints with an AI element in 2025, with $893M lost, the first year it tracked them
  0: Only small and careless companies get scammed
  16: Big firms are hit too, and UK banks still lost £576M to scam payments in 2025, up 19%, despite years of spending on fraud teams and tools
```

### ed017
```yaml
status: ok
title: How mature is fraud prevention as a market?
score: 70
text: The market is mature because every bank and large merchant buys fraud tools, Riskified is listed and profitable, and Visa is paying $2.4B for BioCatch. The score is not higher because scams, deepfakes and AI agents keep opening new gaps that today's tools were not built for.
note:
- We rate market maturity with an internal score of paying customers, public companies, deals and open problems.
- We set 70/100 because buyers and revenue are proven, while scams and agent fraud are still new ground.
```

### ed018
```yaml
status: ok
title: How can we categorize companies of fraud prevention?
page: 1/3
note: We use the eight solution groups of our company database, merged into six, from fraud decisioning to claims and B2B fraud.
t:
  25: Here, we categorize by type of solution
categories:
- label: 'FRAUD

    DECISIONING'
  description: Platforms that score each payment or login and decide in real time
  e: ⚖️
- label: 'PAYMENT

    FRAUD'
  description: Tools that stop card fraud and chargebacks on online store orders
  e: 💳
- label: 'ACCOUNT AND

    IDENTITY FRAUD'
  description: Device, behavior and identity signals that stop fake or stolen accounts
  e: 🔐
- label: 'DEEPFAKE AND

    DOCUMENT FRAUD'
  description: Detectors of fake faces, cloned voices and edited ID documents
  e: 🎭
- label: 'SCAM AND

    MULE FRAUD'
  description: Tools that catch scams in progress and the accounts that move the money
  e: 📞
- label: 'CLAIMS AND

    B2B FRAUD'
  description: Analytics for fake insurance claims and tampered supplier payments
  e: 🧾
```

### ed019
```yaml
status: ok
title: How can we categorize companies of fraud prevention?
page: 2/3
note: We also categorize by the type of buyer, because banks, merchants, payment firms and insurers each lose money to fraud in a different way.
t:
  25: Here, we categorize by the type of buyer
categories:
- label: 'BANKS'
  description: Banks and credit unions that guard accounts, cards and transfers
  e: 🏦
- label: 'ONLINE

    MERCHANTS'
  description: Online stores that approve orders and fight chargebacks every day
  e: 🛒
- label: 'PAYMENT

    FIRMS'
  description: Processors, wallets and card networks that see billions of payments
  e: 💳
- label: 'FINTECH

    APPS'
  description: Neobanks, lenders and crypto apps that open accounts in minutes online
  e: 📱
- label: "INSURANCE\nFIRMS"
  description: Car, home and health insurers that pay out claims and must spot fakes
  e: 🛡️
- label: 'ONLINE

    PLATFORMS'
  description: Marketplaces, gaming and gig apps where fake users and bots abuse offers
  e: 🎮
```

### ed020
```yaml
status: ok
title: How can we categorize companies of fraud prevention?
page: 3/3
note: A third useful lens is the business model, because a software license, a fee per check and a guarantee bring money in very different ways.
t:
  25: Here, we categorize by business model
categories:
- label: 'SOFTWARE

    LICENSES'
  description: Yearly plans that grow with the number of payments or users checked
  e: 💻
- label: 'FEE PER

    CHECK'
  description: A small fee each time an API call scores a login or a payment
  e: 🔁
- label: 'CHARGEBACK

    GUARANTEE'
  description: A share of each order in exchange for paying the merchant's fraud losses
  e: 🧾
- label: 'SHARED

    NETWORKS'
  description: Data pooled across clients, so a fraud seen once is blocked everywhere
  e: 🔗
- label: 'MANAGED

    SERVICES'
  description: Analysts and AI agents that review alerts and cases for the client
  e: 🤖
- label: 'BUILT INTO

    PAYMENTS'
  description: Fraud tools sold inside a processor or card network as an added service
  e: 💸
```

### ed021
```yaml
status: ok
title: What do top companies do in this market?
note: Other companies could also make the top eight. We chose companies with the most funding, customers or recent deals to show the range of the market.
t:
  8: FORTER
  7: It screens online orders for big retailers and processes over $200B in sales a year
  10: SIGNIFYD
  9: It guarantees approved orders for online stores and pays the chargeback if it is wrong
  12: SOCURE
  11: It scores identity fraud for banks and was valued at $5.2B in August 2026
  14: PERSONA
  13: It checks identities and catches deepfakes, valued at $2B after a $200M round
  16: SARDINE
  15: It watches device and behavior signals for fintechs and raised a $70M Series C
  18: SEON
  17: It sells fraud and AML tools with 900+ signals and raised $80M in 2025
  20: FEEDZAI
  19: It scores card and transfer fraud for large banks and bought Demyst in March 2026
  22: BIOCATCH
  21: It reads how people type and swipe to spot scams, and Visa is buying it for $2.4B
```

### ed022
```yaml
status: ok
title: What is rare and that people happily pay for in this market?
note: We looked at funding rounds, acquisitions, bank rules and reported losses to find the capabilities that look truly scarce and valuable.
t:
  6: '🔗

    Fraud data shared by many banks and merchants on the same criminals'
  7: '🧠

    Signals of how a real person types, swipes and moves on a phone'
  8: '🎭

    A detector that tells a cloned voice or face from a real one in seconds'
  9: '🧾

    A guarantee that pays the merchant back when an approved order is a fraud'
  10: '⏱️

    Decisions in a fraction of a second, so good customers never wait'
  11: '🤖

    Agents that clear the queue of fraud alerts without adding analysts'
  12: '🏦

    A track record with large banks, which take a year or more to sign'
  13: '💳

    A way to tell a shopper''s own AI agent from a bot run by criminals'
```

### ed023
```yaml
status: ok
title: Which fraud prevention truths have flipped?
note: These are market shifts we see in recent losses, rules and deals. They are not formal industry rules, but they come back across the evidence.
t:
  6: Fraud used to mean stolen cards used by total strangers
  8: Now scams that trick people into paying cause the biggest US losses
  10: A face or a voice used to be good proof of identity
  12: Now deepfakes fool video calls and selfie checks at scale
  14: Banks used to bear little of the blame for scams
  16: Now UK banks must refund most scam victims, up to £85,000 each
  18: Card networks used to leave fraud tools to others
  20: Now Visa buys BioCatch for $2.4B, after Featurespace in 2024
  22: Every company used to fight fraud all on its own
  24: Now banks and merchants share fraud signals in shared networks
  26: Every online shopper used to be a real human being
  28: Now AI agents shop and pay, and fraudsters build fake agents
```

### ed024
```yaml
status: ok
title: What has changed (very) recently?
page: 1/2
items:
- d: SINCE 2024
  t: The UK made banks refund most victims of scam transfers from 7 October 2024, up to £85,000 a claim, shifting the cost of scams onto the banks themselves.
- d: SINCE 2024
  t: Visa closed its purchase of Featurespace in December 2024, bringing a Cambridge startup's real-time transaction scoring into its own risk products.
- d: SINCE 2025
  t: Quantexa raised $175M at a $2.6B valuation in March 2025, and Persona raised $200M at a $2B valuation in April 2025, as AI-made fraud kept rising.
- d: SINCE 2025
  t: Euro-area banks had to check that the name matches the account before every transfer from 9 October 2025, under the EU's Instant Payments Regulation.
- d: SINCE 2026
  t: The FTC said in March 2026 that Americans reported a record $16B lost to fraud in 2025, about 25% more than the over $12B reported in 2024.
- d: SINCE 2026
  t: The FBI's 2025 report counted over one million internet crime complaints for the first time, with $21B lost, and added its first section on AI.
note:
- We kept the milestones that most changed the losses, the rules and the money of the market
- There is no official timeline, and another analyst could reasonably pick a few different milestones
```

### ed025
```yaml
status: ok
title: What has changed (very) recently?
page: 2/2
items:
- d: SINCE 2026
  t: UK Finance reported in 2026 that scam transfer losses rose 19% to £576M in 2025, even as total UK payment fraud grew only 4% to £1.28B.
- d: SINCE 2026
  t: Incode bought Identiq in June 2026 to share fraud signals without exposing data, and said agent-driven attempts reached 40% of its fraud cases.
- d: SINCE 2026
  t: Visa agreed in August 2026 to buy BioCatch for $2.4B in cash, one of the largest purchases of a pure fraud prevention company ever made.
- d: SINCE 2026
  t: Socure raised $156M at a $5.2B valuation in August 2026 and bought Fravity, whose AI agents investigate fraud and compliance cases.
- d: SINCE 2026
  t: Riskified grew revenue 22% in the second quarter of 2026, its fastest growth in over four years, helped by bank transfer fraud checks.
- d: SINCE 2026
  t: Casap raised $56M in October 2026 to help banks fight customers who dispute real purchases, a fraud that now drives a large share of card losses.
note:
- We kept the milestones that most changed the losses, the rules and the money of the market
- There is no official timeline, and another analyst could reasonably pick a few different milestones
```
