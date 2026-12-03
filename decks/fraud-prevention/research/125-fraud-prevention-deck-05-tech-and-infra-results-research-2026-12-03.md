# Fraud Prevention, chapter 05 Tech and infra (research 3 Dec 2026)

### ed087
```yaml
status: ok
section: Tech and infra
title: What are the tech and infra layers?
page: 1/2
t:
  7: SIGNALS
  10: Device, location, typing and payment data describe each login or purchase
  9: MODELS
  11: Machine learning scores each event and says how likely it is to be a fraud
  21: LAYERS
  12: NETWORKS
  14: Shared data across banks and stores flag a fraudster seen once anywhere
  13: RULES
  15: "Business rules turn each score into an action: approve, block or ask for more"
```

### ed088
```yaml
status: ok
section: Tech and infra
title: What are the tech and infra layers?
page: 2/2
t:
  7: PEOPLE
  10: Document, selfie and liveness checks confirm a person is real and present
  9: CASES
  11: Case tools and AI agents help analysts review alerts and file the reports
  21: LAYERS
  12: DISPUTES
  14: Chargeback tools fight false claims and send evidence back to the card bank
  13: FEEDBACK
  15: Confirmed fraud and good orders flow back so that the models learn each day
sources:
  - claim: "Socure bought Fravity to automate fraud investigations with AI agents"
    url: https://news.crunchbase.com/venture/socure-raises-acquires-agentic-ai-startup-fravity/
    date: '2026-08-27'
    quote: "Socure Secures $156M at $5.2B Valuation, Acquires AI Fraud Investigation Startup Fravity"
```

### ed089
```yaml
status: ok
section: Tech and infra
title: Does every layer carry the same weight?
note: We ranked these layers directionally from what the leaders sell, what buyers pay for and where recent deals went, not from a standard industry score.
t:
  38: RANKING
  6: NETWORKS
  14: Decides how fast a new fraud is caught, since shared data beat any one company's view
  7: SIGNALS
  24: Behavior and device data are what Visa paid $2.4B for when it agreed to buy BioCatch
  8: MODELS
  26: Turn signals into a score in milliseconds, but most vendors now have good models
  9: IDENTITY
  28: Matters more each year, as deepfakes and synthetic people fool the simple checks
  10: CASES
  30: Costs the most in people today, which is why AI agents for analysts draw funding
  11: RULES
  32: Lets each client tune risk to its business, but rules alone miss new attacks
  12: DISPUTES
  34: Saves money after the fact, and first-party fraud makes it a growing line of work
  13: FEEDBACK
  36: Keeps the models sharp, but only works when clients report outcomes back quickly
sources:
  - claim: "Visa to buy BioCatch for 2.4 billion dollars, behavioral and device intelligence"
    url: https://securityweek.com/visa-to-acquire-fraud-intelligence-firm-biocatch-for-2-4-billion
    date: '2026-08-03'
    quote: "The acquisition will add BioCatch's behavioral and device intelligence to Visa's existing portfolio"
```

### ed090
```yaml
status: ok
section: Tech and infra
title: Where does 80% of fraud prevention value sit?
note: We treated shared data joined to behavior signals as the main value pool because the biggest deals of 2026 bought networks and behavior data, not models.
t:
  9: "💰 💰 💰 💰 💰 💰 💰 💰 💰\n💰 💰 💰 💰 💰 💰 💰 💰 💰\n💰 💰 💰 💰 💰 💰 💰 💰 💰\n💰 💰 💰 💰 💰 💰 💰 💰 💰\n💰 💰 💰 💰 💰 💰 💰 💰 💰\n💰 💰 💰 💰 💰 💰 💰 💰 💰\n💰 💰 💰 💰 💰 💰 💰 💰 💰\n💰 💰 💰 💰 💰 💰 💰 💰 💰\n\n💰 💰 💰 💰 💰 💰 💰 💰 💰\n💰 💰 💰 💰 💰 💰 💰 💰 💰"
  8: "Most value today sits in shared networks joined to behavior signals, because a fraud seen once at one bank can then be blocked at all of them.\n\n\nIdentity checks come next, as deepfakes and synthetic people now fool the simple selfie and document tests.\n\n\nWinners will join data, behavior and identity, and sell them inside the payment flow, where Visa and Mastercard now buy."
```

### ed091
```yaml
status: ok
section: Tech and infra
title: How has tech and infra evolved over the years?
note: We used product launches and landmark deals because they show when each technique moved from an idea to something banks and stores could buy.
t:
  6: "1992 - 2009\n\n\nFalcon scored card payments with AI in 1992, 3D Secure added a check at online checkout, and device IDs spotted repeat fraudsters"
  7: "2010 - 2019\n\n\nMachine learning judged each online order, startups began to guarantee orders, and Stripe built Radar into its payment flow"
  8: "2020 - 2023\n\n\nBehavior signals read how people type and swipe, shared networks grew across banks, and selfie checks spread to every app"
  9: "TODAY\n\n\nDeepfake detectors test voices and faces live, AI agents review fraud cases, and banks check the payee before each transfer leaves"
  10: "?\n\n\nNext tools may tell a shopper's own AI agent from a bot, and stop a scam while the victim is still on the phone with the criminal"
sources:
  - claim: "Falcon introduced in 1992"
    url: https://www.fico.com/en/blogs/analytics-optimization/explainable-ai-fraud-detection
    date: '2018'
    quote: "In 1992, Falcon Fraud Manager was introduced"
```

### ed092
```yaml
status: ok
section: Tech and infra
title: What were the latest tech and infra developments?
page: 1/2
note: We kept milestones with a direct effect on how companies spot, check and stop fraud, using company releases and regulator documents.
t:
  13: '2025'
  14: Resistant AI raised $25M to build models that catch forged documents and help AI agents resist manipulation by fraudsters
  15: '2025'
  16: Euro-area banks began checking that the payee's name matches the account before every credit transfer, from 9 October
  17: '2025'
  18: Visa reported a 25% rise in malicious bot-driven transactions over six months as AI shopping agents began to spread
  19: '2025'
  20: Mastercard launched Agent Pay so that payments made by AI agents carry a token that banks and stores can trust
  21: '2025'
  22: NoFraud bought Yofi AI to stop return fraud and policy abuse, pushing fraud tools beyond card fraud into store refunds
  23: '2025'
  24: Persona raised $200M to verify the humans behind AI agents and to stop deepfake candidates in job interviews
sources:
  - claim: "Resistant AI 25 million dollars Series B"
    url: https://tech.eu/2025/10/13/resistant-ai-raises-25m-series-b-to-fortify-fintechs-and-ai-agents-against-financial-crime/
    date: '2025-10-13'
    quote: "Resistant AI produces document fraud detection and transaction monitoring models"
  - claim: "EU verification of payee from 9 October 2025"
    url: https://www.ecb.europa.eu/paym/retail/instant_payments/html/instant_payments_regulation.ff.html
    date: '2025'
    quote: "A verification of payee (VoP) service informs payers of any discrepancies"
  - claim: "Visa 25% increase in malicious bot-initiated transactions"
    url: https://corporate.visa.com/en/sites/visa-perspectives/security-trust/the-threats-landscape-of-agentic-commerce.html
    date: '2025-11-20'
    quote: "Visa saw a 25% increase in malicious bot-initiated transactions over the past 6 months"
  - claim: "Mastercard Agent Pay"
    url: https://www.mastercard.com/eu-language-masters/en_gb/news-and-trends/stories/2026/agentic-commerce-standards.html
    date: '2026-01-07'
    quote: "Last year, we introduced Mastercard Agent Pay"
  - claim: "NoFraud acquired Yofi AI"
    url: https://www.retaildive.com/press-release/20251006-nofraud-acquires-yofi-ai-to-tackle-100b-a-year-return-fraud-and-abuse
    date: '2025-10-06'
    quote: "NoFraud, a leader in ecommerce fraud prevention, today announced the acquisition of Yofi AI"
  - claim: "Persona 200 million dollars"
    url: https://withpersona.com/blog/series-d
    date: '2025-04-30'
    quote: "verifying the human behind an AI agent, stopping a deepfake job interview"
```

### ed093
```yaml
status: ok
section: Tech and infra
title: What were the latest tech and infra developments?
page: 2/2
note: We used company releases and regulator reports to capture the 2026 milestones that most changed how fraud is detected and stopped.
t:
  13: '2026'
  14: Forter launched Prism, an AI copilot for fraud teams, and said agent-driven activity on its network rose over 2,000%
  15: '2026'
  16: The FBI added its first section on AI to its yearly crime report, counting 22,000 complaints and $893M in losses
  17: '2026'
  18: Incode bought Identiq in June to let firms share fraud signals without exposing customer data, part of a $100M push
  19: '2026'
  20: Socure bought Fravity, whose AI agents investigate fraud and compliance cases across ten billion yearly decisions
  21: '2026'
  22: Visa agreed to buy BioCatch for $2.4B to add behavior signals that judge who is really using an online banking session
  23: '2026'
  24: Forter opened early access to fraud and dispute tools that work inside ChatGPT and Claude for agent-led shopping
sources:
  - claim: "Forter Prism and agentic activity +2,107%"
    url: https://securitybrief.co.uk/tag/forter
    date: '2026'
    quote: "Forter launches Prism AI copilot and fresh benchmarks as agentic activity soars 2,107%"
  - claim: "FBI first AI section, 22,000 complaints, 893 million dollars"
    url: https://helpnetsecurity.com/2026/04/07/online-crime-financial-losses-fbi-report
    date: '2026-04-07'
    quote: "linking more than 22,000 complaints to nearly $893 million in losses"
  - claim: "Incode acquired Identiq"
    url: https://securitybrief.co.uk/story/incode-buys-identiq-in-usd-100-million-fraud-push
    date: '2026-06-26'
    quote: "Identiq develops cryptographic tools that let organisations share fraud signals without exposing underlying customer data."
  - claim: "Socure Fravity, ten billion decisions"
    url: https://thepaypers.com/fraud-and-fincrime/news/socure-secures-a-growth-investment-and-acquires-fravity
    date: '2026-08-27'
    quote: "RiskOS_Agents will learn from the roughly ten billion decisions processed annually across the Socure network"
  - claim: "Visa BioCatch 2.4 billion dollars"
    url: https://www.unite.ai/?p=447710
    date: '2026-08-03'
    quote: "buying a fraud-detection company whose models judge who is at the keyboard during an online banking session"
  - claim: "Forter tools inside ChatGPT and Claude"
    url: https://securitybrief.co.uk/tag/forter
    date: '2026'
    quote: "Forter opens early access to tools that work inside ChatGPT and Claude"
```

### ed094
```yaml
status: ok
section: Tech and infra
title: What are the solvable bottlenecks?
note: We selected bottlenecks that banks, merchants and regulators repeatedly describe in 2026 as fixable but not yet solved.
t:
  39: BOTTLENECK
  38: EXPLANATION
  41: BOTTLENECK
  40: EXPLANATION
  7: "DATA\nSHARING"
  5: Banks see only their own side of a scam, so the account that receives it looks normal
  24: "AGENT\nCHECKS"
  22: Stores cannot yet tell a shopper's AI agent from a bot sent by a fraud ring
  11: "FALSE\nALARMS"
  9: Most fraud alerts are false, so analysts spend their days on honest customers
  28: "DEEPFAKE\nTESTS"
  26: Selfie and voice checks were built for photos and recordings, not live fakes
  15: "SCAM\nSIGNALS"
  13: A scam payment is made by the real customer, on a real device, with real login
  32: "INSTANT\nPAYMENTS"
  30: Money sent by instant payment leaves in seconds and is almost never recovered
  19: "FIRST PARTY\nFRAUD"
  17: Customers who dispute real purchases look exactly like true fraud victims
  36: "MODEL\nDRIFT"
  34: Fraud patterns change every week, so a model trained last year misses new attacks
```

### ed095
```yaml
status: ok
section: Tech and infra
title: Why can't we solve them yet?
note: We tied each reason to how payments, privacy rules and fraud rings actually work rather than assuming one tool can solve the full problem.
t:
  39: BOTTLENECK
  38: REASON WHY
  41: BOTTLENECK
  40: REASON WHY
  7: "DATA\nSHARING"
  5: Privacy laws and rivalry stop banks from sharing customer data, even on fraudsters
  24: "AGENT\nCHECKS"
  22: Visa, Mastercard and others each launched agent rules, and no single standard exists
  11: "FALSE\nALARMS"
  9: Banks set strict rules to avoid fines, and each new rule adds more alerts to review
  28: "DEEPFAKE\nTESTS"
  26: Each new AI model makes better fakes, so detectors must retrain every few months
  15: "SCAM\nSIGNALS"
  13: The tricked customer passes every check, so only behavior can show the stress
  32: "INSTANT\nPAYMENTS"
  30: Payment rails promise speed, and stopping a payment for a check slows every user
  19: "FIRST PARTY\nFRAUD"
  17: Card rules give buyers the benefit of the doubt, so stores must prove each case
  36: "MODEL\nDRIFT"
  34: Confirmed fraud is labeled weeks later, so models learn from old attacks
sources:
  - claim: "Visa, Mastercard and Amex launched agentic frameworks, liability undecided"
    url: https://worldpay.com/insights/articles/agentic-commerce-liability-is-still-being-written
    date: '2026'
    quote: "Visa, Mastercard and American Express have all launched frameworks for agent transactions, but who bears the loss in a dispute remains largely undecided."
```

### ed096
```yaml
status: ok
section: Tech and infra
title: When can we realistically expect to solve them?
note: We base these estimates on today's rules, pilots and product launches. They are directional rather than consensus forecasts.
t:
  39: BOTTLENECK
  38: WHY THIS TIMELINE
  41: BOTTLENECK
  40: WHY THIS TIMELINE
  7: "DATA\nSHARING"
  5: Tools that share signals without exposing data are being bought, like Identiq by Incode
  24: "AGENT\nCHECKS"
  22: Card networks and EMVCo work on agent standards, and rules on who pays still need years
  42: '2028'
  46: '2029'
  11: "FALSE\nALARMS"
  9: AI agents already clear alerts at Socure and Feedzai clients, and costs fall each year
  28: "DEEPFAKE\nTESTS"
  26: Detectors improve fast, but every new image and voice model forces a new round of tests
  43: '2027'
  47: '2030'
  15: "SCAM\nSIGNALS"
  13: Behavior data from BioCatch inside Visa could reach many banks within a few years
  32: "INSTANT\nPAYMENTS"
  30: Payee checks are live in the UK and the euro area, and the rest of the EU joins in 2027
  44: '2028'
  48: '2027'
  19: "FIRST PARTY\nFRAUD"
  17: Dispute startups like Casap help banks, but card network rules change slowly
  36: "MODEL\nDRIFT"
  34: Models that learn every day from shared networks already exist and keep spreading
  45: '2029'
  49: '2027'
sources:
  - claim: "VoP for non-euro EU member states 9 July 2027"
    url: https://www.ecb.europa.eu/paym/retail/instant_payments/html/instant_payments_regulation.ff.html
    date: '2025'
    quote: "Non-euro area Member States 9 July 2027"
  - claim: "EMVCo task force on agentic payments"
    url: https://worldpay.com/insights/articles/agentic-commerce-liability-is-still-being-written
    date: '2026'
    quote: "EMVCo is now working on how its global specifications can support agentic payments through a dedicated task force"
```

### ed097
```yaml
status: ok
section: Tech and infra
title: Which bold bets could reshape fraud prevention?
note: We grounded the bets in current programs such as agent payment tokens, shared fraud networks, behavior signals and payee checks.
t:
  9: AGENT PASSPORTS
  12: SCAM PAUSES
  15: ONE SHARED NETWORK
  18: AI FRAUD ANALYSTS
  33: "NEAR-TERM HORIZON\n(0-5 YEARS)"
  7: It is a trusted ID for each shopping agent, so stores know the person and bank behind it
  10: It is a bank app that pauses a payment and calls the customer when behavior shows a scam call
  13: It is one network where banks, telcos and platforms share fraud signals live and privately
  16: It is AI agents that investigate each alert and file reports, so humans take the hard cases
  21: TELCO DUTIES
  24: LIVE PROOF
  27: PAYEE LIABILITY
  30: FRAUD INSURANCE
  34: "LONG-TERM HORIZON\n(5-10 YEARS)"
  19: It is a rule that makes phone and social media firms pay part of the scams that start there
  22: It is a proof, signed by a device, that a real person is present on a call or in a video
  25: It is a rule that makes receiving banks everywhere share each scam refund, as in the UK
  28: It is a policy that pays a merchant or a bank back for fraud losses when its tools miss them
```

### ed098
```yaml
status: ok
section: Tech and infra
title: Which companies are working on groundbreaking tech today?
t:
  8: PINDROP
  6: They spot cloned voices in calls to banks and call centers, after 5.3B calls studied
  24: REALITY DEFENDER
  22: They detect deepfake voices, faces and documents in real time for banks and governments
  11: BIOCATCH
  9: They read how people type and swipe to spot scams in progress, and Visa is buying them
  27: SOCURE
  25: They bought Fravity so AI agents can investigate fraud cases across ten billion decisions
  14: DOPPEL
  12: They find fake websites and accounts that impersonate brands and take them down fast
  30: CASAP
  28: They help banks fight customers who dispute real purchases, with a 96% win rate cited
  17: RESISTANT AI
  15: They catch forged documents and help AI agents resist manipulation by fraudsters
  33: SARDINE
  31: They join device, behavior and payment data to score fraud for fintechs and banks
logos:
  - {name: Pindrop, domain: pindrop.com}
  - {name: Reality Defender, domain: realitydefender.com}
  - {name: BioCatch, domain: biocatch.com}
  - {name: Socure, domain: socure.com}
  - {name: Doppel, domain: doppel.com}
  - {name: Casap, domain: casap.co}
  - {name: Resistant AI, domain: resistant.ai}
  - {name: Sardine, domain: sardine.ai}
sources:
  - claim: "Pindrop analyzed 5.3 billion calls"
    url: https://www.pymnts.com/?p=2012477
    date: '2024-07-17'
    quote: "Pindrop said it has analyzed 5.3 billion calls"
  - claim: "Casap chargeback win rate 96%"
    url: https://fortune.com/2026/10/28/dd/
    date: '2026-10-28'
    quote: "boosted their chargeback win rate to 96% compared to the 60% industry average"
```

### iv_pipeline
```yaml
status: no_data
comment: The pipeline layout lists clinical programs by trial phase, which has no equivalent in fraud prevention software.
```

### ed099p
```yaml
status: no_data
comment: taken from the live product page (live.yaml)
```
