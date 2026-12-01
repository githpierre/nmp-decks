# eVTOL deck, chapter 05, tech and infra, research results, 1 December 2026

### ed087
```yaml
status: ok
section: Tech and infra
title: What are the tech and infra layers?
page: 1/2
t:
  7: BATTERY
  10: Battery packs hold the energy for liftoff, so pack weight caps range and payload
  9: MOTORS
  11: Electric motors and propellers give vertical lift first and forward thrust after
  21: LAYERS
  12: AIRFRAME
  14: The airframe must stay light while rotors or wings tilt from hover to cruise
  13: SOFTWARE
  15: Flight control software blends many small rotors into one stable aircraft
note: We built these layers from company technical releases, FAA rulemaking and battery research on electric aircraft.
sources:
  - claim: Pack energy density matters because battery weight drives range and payload
    url: https://www.electrive.com/2026/08/10/catl-tests-350-wh-kg-battery-for-evtols/
    date: '2026-08-10'
    quote: Energy density is particularly important for electric aircraft, as battery weight directly affects both range and payload.
  - claim: These aircraft take off vertically and then fly on the wing, which is why transition is a milestone
    url: https://www.ainonline.com/aviation-news/futureflight/2026-04-16/vertical-aerospace-achieves-full-piloted-transition
    date: '2026-04-17'
    quote: The VX4 prototype's full transition flight was conducted from Vertical's home base at Kemble, Gloucestershire, in the UK.
  - claim: Autonomous designs replace cockpit controls with software and a ground supervisor
    url: https://www.aerospacetestinginternational.com/news/wisk-expands-evtol-test-fleet-with-second-generation-6-aircraft.html
    date: '2026-05-05'
    quote: The Generation 6 is an all-electric, autonomous four-passenger aircraft.
```

### ed088
```yaml
status: ok
section: Tech and infra
title: What are the tech and infra layers?
page: 2/2
t:
  7: CHARGE
  10: Fast chargers must refill a pack between short hops without cooking the cells
  9: PADS
  11: Vertiports need landing pads, power, security and a path for waiting travelers
  21: LAYERS
  12: AIR TRAFFIC
  14: Controllers need rules and tools to slot these aircraft into busy city skies
  13: PILOTS
  15: Pilots need a brand new rating, so training capacity decides fleet growth
note: We built these layers from FAA rules and program documents, charging network announcements and certified vertiport filings.
sources:
  - claim: A shared charging standard is being rolled out so chargers are not tied to one maker
    url: https://electrive.com/2026/07/21/archer-and-beta-plan-250-charging-sites-for-electric-aircraft
    date: '2026-07-21'
    quote: BETA Technologies will supply the charging hardware, which is based on the Combined Charging Standard (CCS).
  - claim: Certified vertiports are sized around passenger throughput
    url: https://www.khaleejtimes.com/uae/uae-certifies-worlds-first-commercial-vertiport-for-air-taxis
    date: '2026-07-07'
    quote: Once commercial operations begin, the facility is expected to handle up to 170,000 passengers annually.
  - claim: The FAA had to create a new pilot rating for these aircraft
    url: https://www.faa.gov/newsroom/new-rule-faa-ready-air-travel-future
    date: '2024-10-22'
    quote: The rule provides a comprehensive framework for certifying the initial cadre of powered-lift instructors and pilots.
  - claim: Integrating these aircraft into the airspace is a stated goal of the federal program
    url: https://www.faa.gov/newsroom/eipp-what-you-need-know
    date: '2026-03-09'
    quote: The program aims to accelerate the safe deployment of Advanced Air Mobility (AAM) vehicles in the National Airspace System.
```

### ed089
```yaml
status: ok
section: Tech and infra
title: Does every layer carry the same weight?
note: We ranked these layers directionally from certification milestones, company releases and infrastructure announcements, not from a standardized industry score.
t:
  38: RANKING
  6: TYPE CERT
  14: No company can sell a seat until a regulator approves the whole aircraft design
  7: BATTERY
  24: Pack weight and energy set range, payload and how often a pack must be replaced
  8: SOFTWARE
  26: Flight controls decide how safely dozens of rotors behave in gusts and failures
  9: AIRFRAME
  28: Light structures and tilting rotors give the balance of hover and cruise
  10: FACTORIES
  30: Building hundreds of aircraft a year turns a prototype into a real business
  11: PADS
  32: Without pads near where people are, a fast aircraft saves no time
  12: CHARGING
  34: Shared charging standards let one charger serve aircraft from several makers
  36: Crews can be trained in volume once the aircraft and the rules are settled
  13: PILOTS
  15: '1'
  16: '2'
  17: '3'
  18: '4'
  19: '5'
  20: '6'
  21: '7'
  22: '8'
sources:
  - claim: Type certification gates commercial passenger flights
    url: https://www.aerospacetestinginternational.com/news/beta-wins-first-us-approval-to-carry-passengers-in-evtol-aircraft.html
    date: '2026-10-21'
    quote: It is short of the fare-paying commercial service that will require full type certification.
  - claim: Battery weight drives range and payload
    url: https://www.electrive.com/2026/08/10/catl-tests-350-wh-kg-battery-for-evtols/
    date: '2026-08-10'
    quote: Energy density is particularly important for electric aircraft, as battery weight directly affects both range and payload.
  - claim: Manufacturing scale is a stated priority of the leading maker
    url: https://www.jobyaviation.com/news/joby-s-first-faa-conforming-aircraft-takes-flight
    date: '2026-03-11'
    quote: Joby plans to double production to four aircraft per month in 2027.
  - claim: Charging hardware is being standardized so it is interoperable
    url: https://electrive.com/2026/07/21/archer-and-beta-plan-250-charging-sites-for-electric-aircraft
    date: '2026-07-21'
    quote: The project aims to equip more than 250 locations with interoperable CCS charging infrastructure.
  - claim: Pilot training depends on a new category created by the FAA
    url: https://www.faa.gov/newsroom/new-rule-faa-ready-air-travel-future
    date: '2024-10-22'
    quote: Powered-lift is the first completely new category of civil aircraft since helicopters were introduced in the 1940s.
```

### ed090
```yaml
status: ok
section: Tech and infra
title: Where does 80% of eVTOL value sit?
note: We treated certification and stored energy as the main value bottlenecks because both decide when an aircraft can fly paying customers and how far it can go.
t:
  9: '💰 💰 💰 💰 💰 💰 💰 💰 💰

    💰 💰 💰 💰 💰 💰 💰 💰 💰

    💰 💰 💰 💰 💰 💰 💰 💰 💰

    💰 💰 💰 💰 💰 💰 💰 💰 💰

    💰 💰 💰 💰 💰 💰 💰 💰 💰

    💰 💰 💰 💰 💰 💰 💰 💰 💰

    💰 💰 💰 💰 💰 💰 💰 💰 💰

    💰 💰 💰 💰 💰 💰 💰 💰 💰


    💰 💰 💰 💰 💰 💰 💰 💰 💰

    💰 💰 💰 💰 💰 💰 💰 💰 💰'
  8: 'Most value today sits in the aircraft itself and in the certificate that lets it fly people, because no American maker holds one yet and both leaders have pushed passenger flights to 2027.


    Stored energy comes next, since a pack that holds 350 Wh/kg instead of todays cells turns a short city hop into a useful trip.


    Winners will pair an approved design with cheap pack life, chargers at the pads they serve and enough trained crews to fly all day.'
sources:
  - claim: No US maker holds a type certificate yet and both leaders now target 2027 for passengers
    url: https://avweb.com/aviation-news/joby-archer-initial-passenger-ops-2027/
    date: '2026-11-12'
    quote: Joby Aviation and Archer Aviation are now targeting 2027 for initial U.S. passenger operations.
  - claim: 350 Wh/kg aviation cells are well above current electric vehicle cells
    url: https://www.electrive.com/2026/08/10/catl-tests-350-wh-kg-battery-for-evtols/
    date: '2026-08-10'
    quote: At 350 Wh/kg, CATL's aviation cells significantly exceed the energy density of current EV batteries.
  - claim: Charging sites are being built out as a separate layer of the business
    url: https://electrive.com/2026/07/21/archer-and-beta-plan-250-charging-sites-for-electric-aircraft
    date: '2026-07-21'
    quote: The project aims to equip more than 250 locations with interoperable CCS charging infrastructure.
```

### ed091
```yaml
status: ok
section: Tech and infra
title: How has tech and infra evolved over the years?
note: We used certification and flight milestones rather than design dates, because they show when the technology became usable by paying customers.
t:
  6: '2013 - 2019


    Teams in Germany, China and the US flew prototypes with no rulebook of their own, as aviation had added no aircraft class since helicopters'
  7: '2020 - 2023


    Air taxi makers listed on US markets, and China approved the pilotless EH216-S, the first eVTOL to win a type certificate'
  8: '2024 - 2025


    The FAA created the powered-lift class, Joby flew 523 miles on hydrogen, and Lilium and Volocopter both ran out of money'
  9: 'TODAY


    Joby is in the last FAA test stage, Vertical Aerospace has flown a full piloted transition, and Dubai has certified two vertiports'
  10: '?


    Autonomous aircraft, 350 Wh/kg packs and hydrogen could stretch these aircraft from short city hops to regional routes'
sources:
  - claim: Powered-lift was the first new civil aircraft class since helicopters
    url: https://www.faa.gov/newsroom/new-rule-faa-ready-air-travel-future
    date: '2024-10-22'
    quote: Powered-lift is the first completely new category of civil aircraft since helicopters were introduced in the 1940s.
  - claim: China type certified the pilotless EH216-S
    url: https://www.flyingmag.com/ehang-makes-worlds-first-commercial-electric-air-taxi-flight/
    date: '2023-12-28'
    quote: The aircraft has landmark type and airworthiness certifications from Chinese regulators.
  - claim: Joby flew a hydrogen demonstrator 523 miles
    url: https://www.jobyaviation.com/news/joby-demonstrates-potential-regional-journeys-landmark-hydrogen-electric-flight
    date: '2024-07-11'
    quote: Joby has successfully flown a first-of-its-kind hydrogen-electric air taxi demonstrator 523 miles.
  - claim: Lilium filed for insolvency a second time and stopped operations
    url: https://ainonline.com/aviation-news/futureflight/2025-02-21/lilium-closes-evtol-business-new-investment-falls-through
    date: '2025-02-21'
    quote: German eVTOL aircraft developer Lilium today filed for insolvency for the second time in just under four months.
  - claim: Volocopter assets were sold out of insolvency
    url: https://www.ainonline.com/aviation-news/futureflight/2025-03-14/wanfengs-diamond-aircraft-absorbs-evtol-developer-volocopter
    date: '2025-03-14'
    quote: Wanfeng agreed to acquire the company's assets from a court-appointed insolvency administrator.
  - claim: Joby is in the final stage of FAA type certification
    url: https://www.jobyaviation.com/news/joby-s-first-faa-conforming-aircraft-takes-flight
    date: '2026-03-11'
    quote: The flight marks a major step in the final stage of FAA Type Certification.
  - claim: Vertical Aerospace flew a full piloted transition
    url: https://www.ainonline.com/aviation-news/futureflight/2026-04-16/vertical-aerospace-achieves-full-piloted-transition
    date: '2026-04-17'
    quote: UK eVTOL developer becomes second in world to accomplish testing milestone.
  - claim: Dubai has a second certified vertiport
    url: https://www.thenationalnews.com/news/uae/2026/11/18/dubai-completes-second-vertiport-to-launch-worlds-first-permanent-electric-air-taxi-route/
    date: '2026-11-18'
    quote: Commencement of commercial services remains subject to relevant operational approvals.
  - claim: A 350 Wh/kg aviation battery is in test
    url: https://www.electrive.com/2026/08/10/catl-tests-350-wh-kg-battery-for-evtols/
    date: '2026-08-10'
    quote: At 350 Wh/kg, CATL's aviation cells significantly exceed the energy density of current EV batteries.
```

### ed092
```yaml
status: ok
section: Tech and infra
title: What were the latest tech and infra developments?
page: 1/2
note: We picked milestones with direct consequences for certification, money or flight operations, using regulator and company sources.
t:
  13: '2024'
  14: The FAA created the powered-lift class, the first new class of civil aircraft since helicopters arrived in the 1940s
  15: '2024'
  16: Joby flew a converted prototype 523 miles on liquid hydrogen, with water as the only by-product of the flight
  17: '2025'
  18: EHang subsidiaries won the first Chinese certificates to sell paid passenger flights, starting in Guangzhou and Hefei
  19: '2025'
  20: Lilium filed for insolvency a second time in under four months, and said its remaining operations would be stopped
  21: '2025'
  22: Wanfeng bought Volocopter out of insolvency for 10 million euros and folded the team into Diamond Aircraft of Austria
  23: '2025'
  24: Wisk flew its first Generation 6, the first candidate for a US certificate for an autonomous passenger aircraft
sources:
  - claim: The FAA created the powered-lift class in October 2024
    url: https://www.faa.gov/newsroom/new-rule-faa-ready-air-travel-future
    date: '2024-10-22'
    quote: Powered-lift is the first completely new category of civil aircraft since helicopters were introduced in the 1940s.
  - claim: Joby flew 523 miles on hydrogen with water as the only by-product
    url: https://www.jobyaviation.com/news/joby-demonstrates-potential-regional-journeys-landmark-hydrogen-electric-flight
    date: '2024-07-11'
    quote: Joby has successfully flown a first-of-its-kind hydrogen-electric air taxi demonstrator 523 miles, with water as the only by-product.
  - claim: EHang won Chinese certificates for paid flights in Guangzhou and Hefei
    url: https://electrek.co/2025/03/31/chinese-evtol-operator-ehang-nabs-approval-paid-commercial-operations/
    date: '2025-03-31'
    quote: The certificates enable EHang to begin commercial operations and offer paid eVTOL flights to interested customers.
  - claim: Lilium filed for insolvency a second time and stopped operations
    url: https://ainonline.com/aviation-news/futureflight/2025-02-21/lilium-closes-evtol-business-new-investment-falls-through
    date: '2025-02-21'
    quote: The chance for restructuring right now is highly unlikely and therefore operations will be stopped.
  - claim: Wanfeng paid 10 million euros for Volocopter assets and merged it with Diamond Aircraft
    url: https://www.ainonline.com/aviation-news/futureflight/2025-03-14/wanfengs-diamond-aircraft-absorbs-evtol-developer-volocopter
    date: '2025-03-14'
    quote: Diamond Aircraft is absorbing eVTOL aircraft developer Volocopter, with Wanfeng paying just 10 million euros.
  - claim: Wisk flew the first Generation 6 in December 2025
    url: https://wisk.aero/newsroom/wisk-completes-first-flight-of-generation-6-autonomous-evtol
    date: '2025-12-16'
    quote: It is the first-ever candidate for certification of an autonomous passenger-carrying aircraft in the U.S.
```

### ed093
```yaml
status: ok
section: Tech and infra
title: What were the latest tech and infra developments?
page: 2/2
note: We used regulator statements and company releases to capture the 2026 milestones that move certification, charging and landing sites forward.
t:
  13: '2026'
  14: Joby began flight tests of its first FAA-conforming aircraft, the last stage before FAA pilots fly it for credit
  15: '2026'
  16: Vertical Aerospace became the second team in the world to fly a full piloted transition, at Kemble in England
  17: '2026'
  18: Archer became the first eVTOL maker to close phase three of the four-phase FAA type certification process for Midnight
  19: '2026'
  20: The UAE regulator certified VDX next to Dubai airport, a vertiport built to handle up to 170,000 passengers a year
  21: '2026'
  22: Archer, BETA and Macquarie Capital set out to fit more than 250 US sites with chargers that any aircraft maker can use
  23: '2026'
  24: BETA won the first FAA certificate that lets an eVTOL carry passengers, short of fare-paying commercial service
sources:
  - claim: Joby began flight testing its first FAA-conforming aircraft for TIA
    url: https://www.jobyaviation.com/news/joby-s-first-faa-conforming-aircraft-takes-flight
    date: '2026-03-11'
    quote: Joby today announced it has begun flight testing its first FAA-conforming aircraft for Type Inspection Authorization (TIA).
  - claim: Vertical Aerospace flew a full piloted transition at Kemble
    url: https://www.ainonline.com/aviation-news/futureflight/2026-04-16/vertical-aerospace-achieves-full-piloted-transition
    date: '2026-04-17'
    quote: The VX4 prototype's full transition flight was conducted from Vertical's home base at Kemble, Gloucestershire, in the UK.
  - claim: Archer closed phase three of the FAA four-phase type certification process
    url: https://finance.yahoo.com/sectors/technology/articles/archer-becomes-first-evtol-company-130318002.html
    date: '2026-05-12'
    quote: Archer is the first eVTOL company to close Phase 3 of the FAA's 4-phase Type Certification process for Midnight.
  - claim: The UAE certified the VDX vertiport near Dubai airport for up to 170,000 passengers a year
    url: https://www.khaleejtimes.com/uae/uae-certifies-worlds-first-commercial-vertiport-for-air-taxis
    date: '2026-07-07'
    quote: Once commercial operations begin, the facility is expected to handle up to 170,000 passengers annually.
  - claim: Archer, BETA and Macquarie plan more than 250 interoperable charging sites
    url: https://electrive.com/2026/07/21/archer-and-beta-plan-250-charging-sites-for-electric-aircraft
    date: '2026-07-21'
    quote: Archer Aviation, BETA Technologies, and Macquarie Capital plan to establish a US-wide charging network.
  - claim: BETA won the first FAA certificate allowing passengers in an eVTOL
    url: https://www.aerospacetestinginternational.com/news/beta-wins-first-us-approval-to-carry-passengers-in-evtol-aircraft.html
    date: '2026-10-21'
    quote: Beta says it is the first such certificate granted to an eVTOL.
```

### ed094
```yaml
status: ok
section: Tech and infra
title: What are the solvable bottlenecks?
note: We selected bottlenecks that regulators, makers and infrastructure partners are already working on in 2026, and that none of them has yet closed.
t:
  39: BOTTLENECK
  38: EXPLANATION
  41: BOTTLENECK
  40: EXPLANATION
  7: 'BATTERY

    RANGE'
  5: Current packs keep most air taxis to short city hops with a safety reserve on board
  24: 'LANDING

    SITES'
  22: Cities have very few certified pads, and each one needs power and approvals
  11: 'CHARGING

    NETWORK'
  9: Chargers are still rare, so an aircraft can sit waiting at the wrong landing pad
  28: 'PACK

    REPLACEMENT'
  26: Hover and climb wear a pack fast, which raises the cost of every flight hour
  15: 'PILOT

    SUPPLY'
  13: Air taxi fleets need thousands of pilots trained on a brand new class
  32: 'NOISE

    RULES'
  30: Neighbors judge these aircraft by their sound before they judge them by speed
  19: 'CERT

    TIMELINES'
  17: No American maker holds a type certificate yet, so launch dates keep sliding
  36: 'AIR

    TRAFFIC'
  34: Busy city airspace has no settled way to handle many small electric aircraft
sources:
  - claim: Current designs are limited to short hops and the leaders have slipped their launch dates
    url: https://avweb.com/aviation-news/joby-archer-initial-passenger-ops-2027/
    date: '2026-11-12'
    quote: Joby Aviation and Archer Aviation are now targeting 2027 for initial U.S. passenger operations.
  - claim: Charging sites must still be built out across the country
    url: https://electrive.com/2026/07/21/archer-and-beta-plan-250-charging-sites-for-electric-aircraft
    date: '2026-07-21'
    quote: The project aims to equip more than 250 locations with interoperable CCS charging infrastructure.
  - claim: Air taxi fleets will need tens of thousands of pilots
    url: https://gulfnews.com/business/aviation/jobs-outlook-up-to-60k-pilots-needed-for-air-taxis-by-2028-1.500289011
    date: '2025-10-01'
    quote: Optimistic forecasts soar even higher, envisioning a need for up to 60,000 pilots as soon as 2028, as per McKinsey.
  - claim: No fare-paying service is allowed before full type certification
    url: https://www.aerospacetestinginternational.com/news/beta-wins-first-us-approval-to-carry-passengers-in-evtol-aircraft.html
    date: '2026-10-21'
    quote: It is short of the fare-paying commercial service that will require full type certification.
  - claim: Certified landing sites are being built one at a time
    url: https://www.khaleejtimes.com/uae/uae-certifies-worlds-first-commercial-vertiport-for-air-taxis
    date: '2026-07-07'
    quote: VDX was developed by Skyports Infrastructure and includes two dedicated take-off and landing pads.
  - claim: eVTOL duty cycles cut battery life
    url: https://ornl.gov/news/more-flying-cars-evtol-battery-analysis-reveals-unique-operating-demands
    date: '2024-03-12'
    quote: The power and performance demands for eVTOL batteries can significantly reduce their longevity and durability.
  - claim: These aircraft are quieter than helicopters, which is what neighbors compare
    url: https://www.jobyaviation.com/blog/ambient-noise-modeling/
    date: '2025-08-28'
    quote: Noise from a traditional helicopter on the same route was above ambient conditions for 45 square miles.
  - claim: Airspace integration is still being worked out through a federal program
    url: https://www.faa.gov/newsroom/eipp-what-you-need-know
    date: '2026-03-09'
    quote: The program aims to accelerate the safe deployment of Advanced Air Mobility (AAM) vehicles in the National Airspace System.
```

### ed095
```yaml
status: ok
section: Tech and infra
title: Why can’t we solve them yet?
note: We tied each reason to how these aircraft are actually built, flown and approved, rather than assuming one engineering fix clears the whole problem.
t:
  39: BOTTLENECK
  38: REASON WHY
  41: BOTTLENECK
  40: REASON WHY
  7: 'BATTERY

    RANGE'
  5: Cells that store more energy must also give huge bursts of power for liftoff
  24: 'LANDING

    SITES'
  22: Pads compete for scarce city land, and each needs its own safety approval
  11: 'CHARGING

    NETWORK'
  9: Each site needs grid work, so a network grows one airport at a time
  28: 'PACK

    REPLACEMENT'
  26: Repeated hover and climb cycles age a pack faster than steady cruise does
  15: 'PILOT

    SUPPLY'
  13: The powered-lift rating is new, and few instructors or simulators exist
  32: 'NOISE

    RULES'
  30: Sound limits differ by city, and real figures need aircraft flying daily
  19: 'CERT

    TIMELINES'
  17: Regulators write the test program while the aircraft themselves still change
  36: 'AIR

    TRAFFIC'
  34: Controllers need procedures and tools that do not exist in todays system
sources:
  - claim: High power demand in liftoff phases is what strains the pack
    url: https://ornl.gov/news/more-flying-cars-evtol-battery-analysis-reveals-unique-operating-demands
    date: '2024-03-12'
    quote: eVTOL batteries need varying amounts of power for flight stages such as climbing, hovering and descent.
  - claim: The powered-lift rating and its training framework were created only in 2024
    url: https://www.faa.gov/newsroom/new-rule-faa-ready-air-travel-future
    date: '2024-10-22'
    quote: The rule provides a comprehensive framework for certifying the initial cadre of powered-lift instructors and pilots.
  - claim: The FAA test program is still being run on aircraft that are still in production
    url: https://www.jobyaviation.com/news/joby-s-first-faa-conforming-aircraft-takes-flight
    date: '2026-03-11'
    quote: N547JX is the first of a fleet currently in production to support TIA testing.
  - claim: Each certified vertiport is approved on its own by the regulator
    url: https://www.thenationalnews.com/news/uae/2026/11/18/dubai-completes-second-vertiport-to-launch-worlds-first-permanent-electric-air-taxi-route/
    date: '2026-11-18'
    quote: Commencement of commercial services remains subject to relevant operational approvals.
  - claim: Charging hardware is tied to specific airport and vertiport sites
    url: https://electrive.com/2026/07/21/archer-and-beta-plan-250-charging-sites-for-electric-aircraft
    date: '2026-07-21'
    quote: The project aims to equip more than 250 locations with interoperable CCS charging infrastructure.
  - claim: Noise is measured against the background sound of each place
    url: https://www.jobyaviation.com/blog/ambient-noise-modeling/
    date: '2025-08-28'
    quote: Even at these locations, our modeling shows operations at or below background noise levels.
  - claim: New airspace frameworks are still to be written
    url: https://www.faa.gov/newsroom/eipp-what-you-need-know
    date: '2026-03-09'
    quote: The program seeks to develop new frameworks and regulations for enabling safe AAM operations.
```

### ed096
```yaml
status: ok
section: Tech and infra
title: When can we realistically expect to solve them?
note: We base these dates on the stage each program has reached and on the timelines partners have published. They are directional rather than consensus forecasts.
t:
  39: BOTTLENECK
  38: WHY THIS TIMELINE
  41: BOTTLENECK
  40: WHY THIS TIMELINE
  7: 'BATTERY

    RANGE'
  5: A 350 Wh/kg pack is in test, but packs must survive many flights before fleets rely on them
  24: 'LANDING

    SITES'
  22: Dubai has certified its first two vertiports, and other big cities will take years to follow
  42: '2029'
  46: '2029'
  11: 'CHARGING

    NETWORK'
  9: Partners target more than 250 US charging sites by 2030, and each one needs its own grid work
  28: 'PACK

    REPLACEMENT'
  26: Pack life improves with new cells, but real fleet numbers arrive only once service starts
  43: '2030'
  47: '2030'
  15: 'PILOT

    SUPPLY'
  13: Training can scale once a type certificate exists, so pilots follow the first approval
  32: 'NOISE

    RULES'
  30: Noise limits need measured figures from aircraft flying city routes every day
  44: '2029'
  48: '2028'
  19: 'CERT

    TIMELINES'
  17: Joby is in the last FAA test stage, and both leaders now point to 2027 for passengers
  36: 'AIR

    TRAFFIC'
  34: The federal program runs for three years after its first project becomes operational
  45: '2027'
  49: '2031'
sources:
  - claim: A 350 Wh/kg aviation battery is in test with a first customer
    url: https://www.electrive.com/2026/08/10/catl-tests-350-wh-kg-battery-for-evtols/
    date: '2026-08-10'
    quote: AutoFlight, a Chinese eVTOL developer, is CATL's first customer for the battery system.
  - claim: The charging network target is more than 250 sites by 2030
    url: https://electrive.com/2026/07/21/archer-and-beta-plan-250-charging-sites-for-electric-aircraft
    date: '2026-07-21'
    quote: The project aims to equip more than 250 locations with interoperable CCS charging infrastructure.
  - claim: Both leading makers now target 2027 for first passengers
    url: https://avweb.com/aviation-news/joby-archer-initial-passenger-ops-2027/
    date: '2026-11-12'
    quote: Joby Aviation and Archer Aviation are now targeting 2027 for initial U.S. passenger operations.
  - claim: Dubai has completed a second certified vertiport
    url: https://www.thenationalnews.com/news/uae/2026/11/18/dubai-completes-second-vertiport-to-launch-worlds-first-permanent-electric-air-taxi-route/
    date: '2026-11-18'
    quote: Commencement of commercial services remains subject to relevant operational approvals.
  - claim: The federal integration program runs three years from the first operational project
    url: https://www.faa.gov/newsroom/eIPP-Announcement-Fact-Sheet.pdf
    date: '2026-03-09'
    quote: The program will run for three years after the first project becomes operational.
  - claim: Noise is assessed against measured ambient levels on real routes
    url: https://www.jobyaviation.com/blog/ambient-noise-modeling/
    date: '2025-08-28'
    quote: Noise from our aircraft was greater than the ambient noise for only 0.17 square miles.
```

### ed097
```yaml
status: ok
section: Tech and infra
title: Which bold bets could reshape eVTOL?
note: We grounded these bets in work already under way, including autonomy, hydrogen power, shared chargers and much lighter battery packs.
t:
  9: PAID CITY HOPS
  12: CARGO AND MEDICAL
  15: CHARGE ANYWHERE
  18: QUIET ROUTES
  33: 'NEAR-TERM HORIZON

    (0-5 YEARS)'
  7: It is a short city flight you can buy a seat on, priced like a premium car ride
  10: It is cargo and medical flights that pay first, because they carry no passengers to protect
  13: It is one charging standard, so any aircraft can refill at any pad it can reach
  16: It is city routes that neighbors accept, because the aircraft is quieter than a helicopter
  21: NO PILOT ONBOARD
  24: HYDROGEN REGIONAL
  27: 350 WH/KG PACKS
  30: FLYING CAR AT HOME
  34: 'LONG-TERM HORIZON

    (5-10 YEARS)'
  19: It is an aircraft with nobody on board flying it, watched by one person on the ground
  22: It is hydrogen power that turns a short city hop into a flight of several hundred miles
  25: It is far lighter packs that give the same aircraft a much more useful range
  28: It is a personal aircraft a private owner can keep at home and fly without a crew
sources:
  - claim: Paid city routes are the stated plan for the first certified vertiports
    url: https://www.thenationalnews.com/news/uae/2026/11/18/dubai-completes-second-vertiport-to-launch-worlds-first-permanent-electric-air-taxi-route/
    date: '2026-11-18'
    quote: Commencement of commercial services remains subject to relevant operational approvals.
  - claim: Remotely piloted cargo flights are already being flown under a federal program
    url: https://faa.gov/newsroom/faa-announces-key-demonstrations-first-remotely-piloted-hybrid-electric-flight-cargo
    date: '2026-08-31'
    quote: This is the first remotely piloted aircraft test flight under the FAA's eVTOL Integration Pilot Program (eIPP).
  - claim: Chargers are being built to a shared standard so any maker can use them
    url: https://electrive.com/2026/07/21/archer-and-beta-plan-250-charging-sites-for-electric-aircraft
    date: '2026-07-21'
    quote: BETA Technologies will supply the charging hardware, which is based on the Combined Charging Standard (CCS).
  - claim: These aircraft are modeled as much quieter than helicopters on the same route
    url: https://www.jobyaviation.com/blog/ambient-noise-modeling/
    date: '2025-08-28'
    quote: Noise from a traditional helicopter on the same route was above ambient conditions for 45 square miles.
  - claim: An autonomous passenger aircraft with ground supervision is in certification
    url: https://www.aerospacetestinginternational.com/news/wisk-expands-evtol-test-fleet-with-second-generation-6-aircraft.html
    date: '2026-05-05'
    quote: It carries no flight controls, and a ground-based operator oversees up to three aircraft.
  - claim: Hydrogen has already taken an electric vertical takeoff demonstrator 523 miles
    url: https://www.jobyaviation.com/news/joby-demonstrates-potential-regional-journeys-landmark-hydrogen-electric-flight
    date: '2024-07-11'
    quote: Joby has successfully flown a first-of-its-kind hydrogen-electric air taxi demonstrator 523 miles.
  - claim: 350 Wh/kg aviation cells are far above current electric vehicle cells
    url: https://www.electrive.com/2026/08/10/catl-tests-350-wh-kg-battery-for-evtols/
    date: '2026-08-10'
    quote: At 350 Wh/kg, CATL's aviation cells significantly exceed the energy density of current EV batteries.
```

### ed098
```yaml
status: ok
section: Tech and infra
title: Which companies are working on groundbreaking tech today?
note: We picked companies whose 2026 milestones were confirmed by a regulator, a company release or specialist press.
t:
  8: AUTOFLIGHT
  6: They are the first customer for a 350 Wh/kg aviation battery built by CATL
  24: VERTICAL AEROSPACE
  22: They are the second team in the world to fly a full piloted transition
  11: ARCHER
  9: They closed phase three of four in the FAA type certification process
  27: WISK AERO
  25: They seek the first US certificate for an autonomous passenger aircraft
  14: BETA
  12: They build both the aircraft and the shared chargers that rivals can use
  30: JOBY
  28: They are in the last FAA test stage and flew 523 miles on hydrogen
  17: ELROY AIR
  15: They fly a hybrid cargo aircraft from the ground, with no crew on board
  33: EHANG
  31: They may sell rides in China with a pilotless two-seater, still in trial runs
sources:
  - claim: AutoFlight is the first customer for CATL 350 Wh/kg aviation cells
    url: https://www.electrive.com/2026/08/10/catl-tests-350-wh-kg-battery-for-evtols/
    date: '2026-08-10'
    quote: AutoFlight, a Chinese eVTOL developer, is CATL's first customer for the battery system.
  - claim: Archer closed phase three of four in FAA type certification
    url: https://finance.yahoo.com/sectors/technology/articles/archer-becomes-first-evtol-company-130318002.html
    date: '2026-05-12'
    quote: Archer is the first eVTOL company to close Phase 3 of the FAA's 4-phase Type Certification process for Midnight.
  - claim: BETA supplies the charging hardware for a shared network
    url: https://electrive.com/2026/07/21/archer-and-beta-plan-250-charging-sites-for-electric-aircraft
    date: '2026-07-21'
    quote: BETA Technologies will supply the charging hardware, which is based on the Combined Charging Standard (CCS).
  - claim: Elroy Air flies a hybrid cargo aircraft remotely
    url: https://faa.gov/newsroom/faa-announces-key-demonstrations-first-remotely-piloted-hybrid-electric-flight-cargo
    date: '2026-08-31'
    quote: Elroy used its Chaparral aircraft, a highly automated hybrid-electric vertical takeoff and landing system.
  - claim: Vertical Aerospace is the second in the world to fly a full piloted transition
    url: https://www.ainonline.com/aviation-news/futureflight/2026-04-16/vertical-aerospace-achieves-full-piloted-transition
    date: '2026-04-17'
    quote: UK eVTOL developer becomes second in world to accomplish testing milestone.
  - claim: Wisk aims for the first US certificate for an autonomous passenger aircraft
    url: https://wisk.aero/newsroom/wisk-completes-first-flight-of-generation-6-autonomous-evtol
    date: '2025-12-16'
    quote: It is the first-ever candidate for certification of an autonomous passenger-carrying aircraft in the U.S.
  - claim: Joby is in the final FAA certification stage and flew 523 miles on hydrogen
    url: https://www.jobyaviation.com/news/joby-s-first-faa-conforming-aircraft-takes-flight
    date: '2026-03-11'
    quote: The flight marks a major step in the final stage of FAA Type Certification.
  - claim: EHang sells paid passenger flights in China with the pilotless EH216-S
    url: https://electrek.co/2025/03/31/chinese-evtol-operator-ehang-nabs-approval-paid-commercial-operations/
    date: '2025-03-31'
    quote: The certificates enable EHang to begin commercial operations and offer paid eVTOL flights to interested customers.
```

### iv_pipeline
```yaml
status: ok
section: Tech and infra
title: Which eVTOL aircraft flew or launched recently?
note: We list eight milestones from the past year, each confirmed by a regulator, a company release or specialist press. Other programs flew in the same period.
comment: Segment tags are shortened forms of our database categories so they fit one row. AIR TAXI stands for passenger air taxis, AUTONOMOUS for autonomous passenger eVTOL and CARGO for cargo and logistics eVTOL.
t:
  2: VERTICAL AEROSPACE · AIR TAXI
  3: TEST
  0: First full piloted transition flight in the United Kingdom
  6: BETA · AIR TAXI
  7: CERT
  4: First US certificate allowing passengers on board an eVTOL
  10: JOBY AVIATION · AIR TAXI
  11: TEST
  8: First FAA-conforming aircraft began type certification flights
  14: ELROY AIR · CARGO
  15: TEST
  12: First remotely piloted hybrid cargo flight for the FAA
  18: ARCHER AVIATION · AIR TAXI
  19: TEST
  16: Piloted roundtrip between two California airports
  22: WISK AERO · AUTONOMOUS
  23: TEST
  20: Second autonomous prototype flew at Hollister, California
  26: AUTOFLIGHT · CARGO
  27: TEST
  24: First customer for a 350 Wh/kg CATL aviation battery
  37: EHANG · AUTONOMOUS
  38: CERT
  34: Cleared to sell rides at two sites, still in trial runs
sources:
  - claim: Vertical Aerospace flew a full piloted transition in the United Kingdom
    url: https://www.ainonline.com/aviation-news/futureflight/2026-04-16/vertical-aerospace-achieves-full-piloted-transition
    date: '2026-04-17'
    quote: The VX4 prototype's full transition flight was conducted from Vertical's home base at Kemble, Gloucestershire, in the UK.
  - claim: BETA won the first US certificate allowing passengers in an eVTOL
    url: https://www.aerospacetestinginternational.com/news/beta-wins-first-us-approval-to-carry-passengers-in-evtol-aircraft.html
    date: '2026-10-21'
    quote: Beta says it is the first such certificate granted to an eVTOL.
  - claim: Joby began type certification flights with its first FAA-conforming aircraft
    url: https://www.jobyaviation.com/news/joby-s-first-faa-conforming-aircraft-takes-flight
    date: '2026-03-11'
    quote: Joby today announced it has begun flight testing its first FAA-conforming aircraft for Type Inspection Authorization (TIA).
  - claim: Elroy Air flew the first remotely piloted hybrid cargo flight under the FAA program
    url: https://faa.gov/newsroom/faa-announces-key-demonstrations-first-remotely-piloted-hybrid-electric-flight-cargo
    date: '2026-08-31'
    quote: This is the first remotely piloted aircraft test flight under the FAA's eVTOL Integration Pilot Program (eIPP).
  - claim: Archer flew a piloted roundtrip between two California airports
    url: https://investors.archer.com/news/news-details/2026/Archers-Midnight-Completes-City-to-City-Flights-in-California-Ahead-of-White-Houses-eIPP/default.aspx
    date: '2026-08-03'
    quote: On July 30th, Archer's all-electric Midnight aircraft completed a piloted roundtrip journey.
  - claim: Wisk flew its second autonomous Generation 6 prototype at Hollister
    url: https://www.aerospacetestinginternational.com/news/wisk-expands-evtol-test-fleet-with-second-generation-6-aircraft.html
    date: '2026-05-05'
    quote: Wisk Aero has completed the first flight of its second Generation 6 eVTOL aircraft.
  - claim: AutoFlight is the first customer for the CATL 350 Wh/kg aviation battery
    url: https://www.electrive.com/2026/08/10/catl-tests-350-wh-kg-battery-for-evtols/
    date: '2026-08-10'
    quote: AutoFlight, a Chinese eVTOL developer, is CATL's first customer for the battery system.
  - claim: EHang trial passenger operations ran at two Chinese sites
    url: https://finviz.com/news/385059/ehang-reports-second-quarter-2026-unaudited-financial-results
    date: '2026-08-25'
    quote: Routine trial operations at the two sites have remained safe and stable for 17 months.
  - claim: Those flights are sold to paying customers under Chinese certificates
    url: https://electrek.co/2025/03/31/chinese-evtol-operator-ehang-nabs-approval-paid-commercial-operations/
    date: '2025-03-31'
    quote: The certificates enable EHang to begin commercial operations and offer paid eVTOL flights to interested customers.
```
