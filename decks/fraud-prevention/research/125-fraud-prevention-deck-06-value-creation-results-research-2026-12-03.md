# Fraud Prevention, chapter 06 Value creation (evergreen, written by Claude, 3 Dec 2026)

### ed101
```yaml
status: ok
title: What's commoditized today in the market?
note: We identified tools and checks that are now cheap, standard or offered by many vendors. They remain useful, but value is shifting to shared data, behavior signals and deepfake detection.
t:
  7: FIXED RULES
  9: IP CHECKS
  11: CARD CHECKS
  13: SMS CODES
  15: ID SCANS
  17: BLOCK LISTS
  19: BOT CAPTCHAS
  21: OCR TOOLS
  6: If-then rules that block payments over a limit or from a risky country
  8: Lookups that place an IP address and flag known proxies and VPNs
  10: Address and card code checks that every processor runs for free
  12: One-time codes sent by text message to confirm a login or a payment
  14: Photo checks of a passport or license, sold by dozens of vendors per scan
  16: Shared lists of stolen cards, bad emails and known fraud phone numbers
  18: Puzzles that ask users to prove they are human before they log in
  20: Software that reads text from documents, now built into every cloud
```

### ed102
```yaml
status: ok
title: Why has it become commoditized?
note: We see commoditization where checks became standard, free inside payment flows or easy to copy. New value therefore comes from shared data, behavior and live deepfake detection.
t:
  7: FIXED RULES
  9: IP CHECKS
  11: CARD CHECKS
  13: SMS CODES
  15: ID SCANS
  17: BLOCK LISTS
  19: BOT CAPTCHAS
  21: OCR TOOLS
  6: Because every vendor offers a rule builder and fraudsters learn the limits
  8: Because IP data is sold by many providers and VPNs hide it easily
  10: Because card networks and processors include them in every payment
  12: Because SIM swaps and phishing kits now steal the codes in seconds
  14: Because scan tools got cheap, and AI makes fake IDs that pass them
  16: Because the same lists are shared across many vendors and banks
  18: Because AI now solves most puzzles faster than people do it
  20: Because cloud providers sell text reading for a fraction of a cent
```

### ed103
```yaml
status: ok
title: Where is value created today?
page: 1/2
note: We derived these elements from the companies that won funding, deals and big clients in 2025 and 2026. The strongest value today sits in shared data, behavior signals and live deepfake detection.
t:
  9: 'SHARED

    DATA'
  7: Signals pooled across many banks and stores, so a fraudster seen once is blocked everywhere
  12: 'BEHAVIOR

    SIGNALS'
  10: How people type, swipe and move, which shows a scam in progress even on a real device
  17: 'DEEPFAKE

    DETECTION'
  15: Live checks that tell a cloned voice or face from a real one during a call or a selfie
```

### ed104
```yaml
status: ok
title: Where is value created today?
page: 2/2
note: We derived these elements from recent rounds, acquisitions and new rules. Value is increasingly created by AI analysts, agent checks and payment network partners.
t:
  9: 'AI

    ANALYSTS'
  7: AI agents that review fraud alerts and write the case reports that analysts once wrote
  12: 'AGENT

    CHECKS'
  10: Tools that tell a shopper's own AI agent from a bot run by criminals at checkout
  17: 'NETWORK

    PARTNERS'
  15: Deals with Visa, Mastercard or big processors that put a startup's tool in every payment
```

### ed106-s1
```yaml
status: ok
t:
  6: VALUE CREATION
  3: FRAUD DECISIONING
  5: Platforms that score each payment or login and decide in real time
```

### ed107-s1
```yaml
status: ok
title: Who needs it the most?
note: We focus on the five groups where this segment creates the clearest value today. These are priority use cases, not a full list of clients.
t:
  21: FRAUD DECISIONING
  5: 'BANK FRAUD

    TEAMS'
  7: They are bank teams that score card and transfer payments and want fewer false alarms to review each day
  8: 'FINTECH

    RISK'
  10: They are risk teams at neobanks and lenders that must decide in milliseconds while their user base grows fast
  11: 'PAYMENT

    PROCESSORS'
  13: They are processors that score payments for thousands of merchants and sell fraud tools as an extra service
  14: 'RISK

    OFFICERS'
  16: They are teams that must show regulators that fraud and scam controls work and are explained clearly
  17: 'DATA

    SCIENCE'
  19: They are data teams that build and tune fraud models and need clean signals and fast feedback on outcomes
```

### ed108-s1
```yaml
status: ok
title: What does "maximum customer value" look like in practice?
t:
  5: FRAUD DECISIONING
  10: EXCEPTIONAL CUSTOMER EXPERIENCE
  7: A bank scores every card and transfer payment in a few milliseconds. Its analysts see far fewer false alarms, real customers are rarely blocked, and the bank shows the regulator exactly why each payment was stopped or approved.
  12: VS
  9: BAD CUSTOMER EXPERIENCE
  6: The bank buys a new fraud platform, but connecting it to old systems takes two years. Alerts pile up, good customers are blocked at the till, and the team goes back to its old rules while still paying the license.
```

### ed109-s1
```yaml
status: ok
title: How does the money flow in this case?
t:
  14: FRAUD DECISIONING
  9: '📊

    The bank sends each payment to the platform'
  7: '🧠

    Models score it in milliseconds'
  6: '⚖️

    Rules approve, block or ask more'
  8: '🔍

    Analysts review the hard cases'
  12: '📉

    Fraud and false alarms both fall'
  10: '💵

    The bank pays a yearly license'
  11: '📈

    The fee grows with more payments'
  13: '🔁

    New products are sold on top'
```

### ed106-s2
```yaml
status: ok
t:
  6: VALUE CREATION
  3: PAYMENT FRAUD
  5: Tools that stop card fraud and chargebacks on online store orders
```

### ed107-s2
```yaml
status: ok
title: Who needs it the most?
note: We focus on the five groups where this segment creates the clearest value today. These are priority use cases, not a full list of clients.
t:
  21: PAYMENT FRAUD
  5: 'ONLINE

    RETAILERS'
  7: They are big online stores that want to approve more good orders while paying fewer chargebacks each month
  8: 'MARKET

    PLACES'
  10: They are marketplaces where buyers and sellers can both be fraudsters, and each dispute costs time and money
  11: 'TRAVEL

    SITES'
  13: They are airlines and travel sites hit by stolen cards, since tickets are easy to resell before the trip
  14: 'DIGITAL

    GOODS'
  16: They are game, gift card and app stores where stolen cards buy goods that can be resold within minutes
  17: 'PAYMENT

    LEADS'
  19: They are payment teams that want higher approval rates from banks and lower fees on every good order
```

### ed108-s2
```yaml
status: ok
title: What does "maximum customer value" look like in practice?
t:
  5: PAYMENT FRAUD
  10: EXCEPTIONAL CUSTOMER EXPERIENCE
  7: A fashion retailer sends every order to a fraud vendor that approves it in a split second and guarantees it. The store ships more orders, pays no chargebacks on approved ones, and real shoppers never face extra checks.
  12: VS
  9: BAD CUSTOMER EXPERIENCE
  6: The store sets strict rules to cut chargebacks and blocks many real buyers at checkout. Sales fall, angry customers leave reviews, and fraudsters still get through with stolen cards that pass the simple checks.
```

### ed109-s2
```yaml
status: ok
title: How does the money flow in this case?
t:
  14: PAYMENT FRAUD
  9: '🛒

    A shopper places an order'
  7: '📡

    The store sends order data'
  6: '🧠

    The vendor scores the order'
  8: '✅

    It approves and guarantees it'
  12: '💳

    The bank charges the card'
  10: '🧾

    A chargeback arrives later'
  11: '🛡️

    The vendor pays the loss'
  13: '💵

    The store pays a fee per order'
```

### ed106-s3
```yaml
status: ok
t:
  6: VALUE CREATION
  3: ACCOUNT AND IDENTITY FRAUD
  5: Device, behavior and identity signals that stop fake or stolen accounts
```

### ed107-s3
```yaml
status: ok
title: Who needs it the most?
note: We focus on the five groups where this segment creates the clearest value today. These are priority use cases, not a full list of clients.
t:
  21: ACCOUNT AND IDENTITY FRAUD
  5: DIGITAL BANKS
  7: They are digital banks that open accounts in minutes and must stop synthetic identities and money mules early
  8: 'CRYPTO

    APPS'
  10: They are exchanges and wallets where criminals open fake accounts to move money from scams and hacks
  11: 'GIG

    PLATFORMS'
  13: They are delivery, ride and freelance apps where fake or shared accounts abuse bonuses and payouts
  14: 'GAMING

    SITES'
  16: They are betting and gaming sites where bonus abuse and stolen accounts cost money every single day
  17: 'BANK

    APPS'
  19: They are mobile banking teams that must spot a stranger taking over a real customer's login and app
```

### ed108-s3
```yaml
status: ok
title: What does "maximum customer value" look like in practice?
t:
  5: ACCOUNT AND IDENTITY FRAUD
  10: EXCEPTIONAL CUSTOMER EXPERIENCE
  7: A neobank checks each new user's device, behavior and identity in a few seconds. Real people open an account with no extra steps, fake and synthetic identities are stopped, and mule accounts are closed before money moves.
  12: VS
  9: BAD CUSTOMER EXPERIENCE
  6: The app adds a selfie check and asks every user for more documents. Real customers give up halfway, while fraud rings use AI-made faces and stolen data to pass, then use the new accounts to cash out scams.
```

### ed109-s3
```yaml
status: ok
title: How does the money flow in this case?
t:
  14: ACCOUNT AND IDENTITY FRAUD
  9: '📱

    A user starts to sign up'
  7: '🧩

    Device and behavior data flow'
  6: '🔍

    Identity data are checked'
  8: '🧠

    A risk score is returned'
  12: '✅

    Good users get in at once'
  10: '🚫

    Fake accounts are stopped'
  11: '💵

    The app pays per check made'
  13: '🔁

    Accounts are watched for life'
```

### ed106-s4
```yaml
status: ok
t:
  6: VALUE CREATION
  3: DEEPFAKE AND DOCUMENT FRAUD
  5: Detectors of fake faces, cloned voices and edited ID documents
```

### ed107-s4
```yaml
status: ok
title: Who needs it the most?
note: We focus on the five groups where this segment creates the clearest value today. These are priority use cases, not a full list of clients.
t:
  21: DEEPFAKE AND DOCUMENT FRAUD
  5: 'CALL

    CENTERS'
  7: They are bank and insurer call centers where cloned voices ask to reset passwords or move money
  8: 'KYC

    TEAMS'
  10: They are onboarding teams that must tell a real selfie or ID from one made or edited with AI tools
  11: ONLINE LENDERS
  13: They are lenders that receive bank statements and pay slips, now easy to fake with AI in minutes
  14: 'HR

    TEAMS'
  16: They are hiring teams that now meet deepfake candidates in video job interviews for remote roles
  17: 'FINANCE

    TEAMS'
  19: They are company finance teams asked on video calls by fake bosses to send urgent large payments
```

### ed108-s4
```yaml
status: ok
title: What does "maximum customer value" look like in practice?
t:
  5: DEEPFAKE AND DOCUMENT FRAUD
  10: EXCEPTIONAL CUSTOMER EXPERIENCE
  7: A bank checks every call and selfie for signs of AI. A cloned voice asking to move money is flagged in seconds, the fraud team calls the real customer back, and the transfer is stopped before any money leaves.
  12: VS
  9: BAD CUSTOMER EXPERIENCE
  6: The bank trusts voice and video because they feel personal. A clerk follows orders from a deepfake of a senior manager on a video call and sends millions abroad, as Arup did in 2024 when it lost $25M.
```

### ed109-s4
```yaml
status: ok
title: How does the money flow in this case?
t:
  14: DEEPFAKE AND DOCUMENT FRAUD
  9: '🎤

    A call or selfie comes in'
  7: '🔍

    The detector checks the media'
  6: '🧠

    AI scores how fake it looks'
  8: '⚠️

    The risky ones are flagged'
  12: '📞

    The bank checks with the client'
  10: '🚫

    The fraud is stopped in time'
  11: '💵

    The bank pays per check'
  13: '📈

    More channels get covered'
```

### ed106-s5
```yaml
status: ok
t:
  6: VALUE CREATION
  3: SCAM AND MULE FRAUD
  5: Tools that catch scams in progress and the accounts that move the money
```

### ed107-s5
```yaml
status: ok
title: Who needs it the most?
note: We focus on the five groups where this segment creates the clearest value today. These are priority use cases, not a full list of clients.
t:
  21: SCAM AND MULE FRAUD
  5: 'UK

    BANKS'
  7: They are UK banks that must refund most scam victims up to £85,000, so every stopped scam saves them money
  8: 'PAYMENT

    APPS'
  10: They are instant payment apps where a scam transfer leaves in seconds and is almost never recovered
  11: TELECOM FIRMS
  13: They are phone networks that carry scam calls and texts and face pressure to block them at the source
  14: ONLINE BRANDS
  16: They are banks and brands whose names are copied on fake sites and ads that trick their own customers
  17: 'OLDER

    CUSTOMERS'
  19: They are older adults, who reported about $3B lost to fraud in 2025, five times more than in 2020
```

### ed108-s5
```yaml
status: ok
title: What does "maximum customer value" look like in practice?
t:
  5: SCAM AND MULE FRAUD
  10: EXCEPTIONAL CUSTOMER EXPERIENCE
  7: A customer on a call with a scammer opens the bank app to send money. The bank sees odd typing and a live call, pauses the payment and calls the customer, who realizes it is a scam and keeps the savings.
  12: VS
  9: BAD CUSTOMER EXPERIENCE
  6: The customer passes every check, since they are real and on their own phone. The money leaves by instant payment to a mule account, is moved on within minutes, and the bank must refund most of it under new rules.
```

### ed109-s5
```yaml
status: ok
title: How does the money flow in this case?
t:
  14: SCAM AND MULE FRAUD
  9: '📞

    A scammer calls the victim'
  7: '📱

    The victim opens the bank app'
  6: '🧠

    Behavior signals look odd'
  8: '⛔

    The bank pauses the payment'
  12: '💬

    It warns and calls the client'
  10: '🏦

    The mule account is closed'
  11: '💵

    The bank pays per user a year'
  13: '📉

    Refunds and losses fall'
```

### ed106-s6
```yaml
status: ok
t:
  6: VALUE CREATION
  3: CLAIMS AND B2B FRAUD
  5: Analytics for fake insurance claims and tampered supplier payments
```

### ed107-s6
```yaml
status: ok
title: Who needs it the most?
note: We focus on the five groups where this segment creates the clearest value today. These are priority use cases, not a full list of clients.
t:
  21: CLAIMS AND B2B FRAUD
  5: 'CAR

    INSURANCE FIRMS'
  7: They are car insurers that face staged crashes and photos of damage edited with AI tools before a claim
  8: 'HEALTH

    INSURANCE FIRMS'
  10: They are health insurers and public programs that pay for care that was never given or was billed twice
  11: 'FINANCE

    TEAMS'
  13: They are company finance teams that pay suppliers and get fake emails asking to change bank details
  14: 'TITLE

    COMPANIES'
  16: They are property closing firms where criminals swap the bank details just before a home sale closes
  17: 'BANK

    TREASURY'
  19: They are banks that send large business payments and must check the payee before the money leaves
```

### ed108-s6
```yaml
status: ok
title: What does "maximum customer value" look like in practice?
t:
  5: CLAIMS AND B2B FRAUD
  10: EXCEPTIONAL CUSTOMER EXPERIENCE
  7: An insurer scores every claim as it arrives. Honest claims are paid in days, staged ones are sent to investigators with the evidence, and a ring of fake garages is found by linking photos, phones and addresses.
  12: VS
  9: BAD CUSTOMER EXPERIENCE
  6: A finance team gets an email from a known supplier asking to update its bank details. It pays the next invoice to the new account, the money is gone within hours, and the real supplier calls a week later to ask why.
```

### ed109-s6
```yaml
status: ok
title: How does the money flow in this case?
t:
  14: CLAIMS AND B2B FRAUD
  9: '🧾

    A claim or invoice comes in'
  7: '🔍

    The tool checks the details'
  6: '🔗

    Links to past cases are found'
  8: '🧠

    A risk score is given to each case'
  12: '✅

    Honest ones are paid fast'
  10: '🔎

    Risky ones go to review'
  11: '💵

    The client pays a yearly fee'
  13: '📈

    Savings grow with each year'
```

