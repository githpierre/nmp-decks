import yaml
out=["# Space economy, chapter 01 Market definition (evergreen, written by Claude, 1 Dec 2026, facts from the research files)\n"]
def add(i,d): out.append(f"### {i}\n```yaml\n"+yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=1000)+"```\n")
add("ed006",{"status":"ok","title":"What is the space economy, in simple terms?",
 "text":"It is the business of reaching space and using it: rockets, satellites, the ground stations that talk to them, and the data and connections they sell on Earth",
 "note":"We use a plain definition here because it makes the boundary with aerospace, telecom and defense easier to see.","icon_tl":"🛰️"})
add("ed008",{"status":"ok","title":"What markets are often confused with the space economy?",
 "t":{12:"AEROSPACE",13:"SPACE",14:"TELECOM",
 7:"The space economy differs from both because its products only exist because of assets placed in orbit or beyond it",
 10:"Aerospace builds planes, engines and jets for flights inside the air, which most new space firms never sell",
 11:"Telecom sells phone and internet plans over cables and towers, and only some of it goes through satellites"}})
add("ed009",{"status":"ok","title":"What markets does the space economy sit between?",
 "t":{8:"DEFENSE\nBUYERS",9:"TELECOM\nOPERATORS",10:"DATA\nANALYTICS",
 13:"The space economy sits between three markets: governments buy its launches and intelligence, telecom groups resell its connectivity, and analytics firms turn its images into answers."}})
add("ed010",{"status":"ok","title":"And what if we break it down in smaller markets?",
 "t":{21:"SPACE",5:"IN-SPACE\nINDUSTRY",8:"GROUND AND\nORBIT",11:"EARTH\nDATA",14:"PHONE AND\nINTERNET",17:"LAUNCH AND\nSPACECRAFT",
 7:"It is in the market when a company builds a station or a factory that works in orbit",
 10:"It is in the market when a firm runs antennas, tracks debris or moves satellites up there",
 13:"It is in the market when satellites sell images, radar or signals about the Earth",
 16:"It is in the market when satellites bring internet, phone or position signals",
 19:"It is in the market when a company sends payloads to orbit or builds the craft itself"}})
add("ed011",{"status":"ok","title":"What are some common acronyms I should know?",
 "note":"We prioritized acronyms that appear often in company filings, government contracts and investor notes rather than deep engineering terms.",
 "t":{6:"LEO",8:"Low Earth\nOrbit",4:"It is the band of orbits under 2,000 km where most new satellites now fly",
 11:"GEO",12:"Fixed high\nOrbit",9:"It is the high orbit where a satellite stays above the same point on Earth",
 15:"SAR",16:"Radar\nimaging",13:"It is a radar that takes images of the Earth at night and through the clouds",
 19:"PNT",20:"Position and\nTiming",17:"It is the location and clock signal that GPS sends to phones, planes and banks",
 23:"D2D",24:"Direct to\nDevice",21:"It is a link that lets an ordinary phone talk to a satellite with no extra kit",
 27:"SDA",28:"Space Dev.\nAgency",25:"It is the US agency that buys large satellite fleets from new space companies"}})
add("ed012",{"status":"no_data","reason":"products and prices change too often to group them reliably without fresh research"})
add("ed013",{"status":"no_data","reason":"most launch and satellite prices are set in private contracts and are rarely published"})
add("ed014",{"status":"ok","title":"When and where is value created in the market?","items":[
 {"e":"🚀","t":"When a reused rocket booster flies again and cuts the cost of each launch"},
 {"e":"🛰️","t":"When a standard satellite platform ships in months instead of years"},
 {"e":"🌍","t":"When radar images tell a buyer what changed on the ground, day or night"},
 {"e":"📱","t":"When an ordinary phone gets a signal from a satellite where there is no tower"},
 {"e":"📡","t":"When a shared ground network lets many satellite owners talk to their fleets"},
 {"e":"🔁","t":"When a capsule brings products made in orbit back to Earth again and again"},
 {"e":"🤝","t":"When a government signs a contract to buy a fleet instead of building it"},
 {"e":"📈","t":"When subscribers pay every month for a service delivered from orbit"}]})
N15="We focused on myths that come back often in investor, founder and press debates. The counters describe what filings, contracts and flights have shown so far."
add("ed015",{"status":"ok","title":"What are some common myths about the space economy?","page":"1/2","note":N15,
 "t":{9:"Space is only for governments and agencies",7:"Starlink alone had 13.6M subscribers and $5.2B of sales in the quarter to September 2026, paid mostly by homes and businesses",
 12:"Launches are too rare to build a business on",10:"Falcon 9 flew 165 times in 2025, and 4,434 satellites reached orbit that year, a record for the whole industry, says the SIA trade group",
 15:"Satellites are too costly for young companies",13:"Apex sells standard satellite platforms in weeks or months, and ICEYE went from its founding in 2014 to over EUR 250M of sales",
 0:"New space companies never make any money",16:"Planet generated $53M of free cash flow in its fiscal year 2026, and ICEYE reported over EUR 100M of EBITDA on its sales of 2025"}})
add("ed016",{"status":"ok","title":"What are some common myths about the space economy?","page":"2/2","note":N15,
 "t":{9:"Investors stopped funding space after 2021",7:"Stoke Space raised $1B, CesiumAstro $730M and Northwood $375M in the second half of 2026, before most of them had large sales",
 12:"Space startups cannot reach the stock market",10:"Firefly, Voyager, York, HawkEye 360 and SpaceX all listed their shares in the US in 2025 and 2026, SpaceX with a record $75B offering",
 15:"Moon missions are only science projects",13:"Firefly landed on the Moon in March 2025 for NASA and now holds a $1.7B order backlog, so lunar missions are now real paid work",
 0:"One company does everything, so others lose",16:"Rocket Lab nearly doubled its backlog to $3.6B in 2026, and Northwood, Apex and Kepler grew in niches that SpaceX does not serve"}})
add("ed017",{"status":"ok","title":"How mature is the space economy as a market?","score":60,
 "text":"The market is real because Starlink earns billions each quarter, satellites reached orbit at a record pace in 2025 and Rocket Lab, Planet and ICEYE report large sales. The score is not higher because one company dominates launch, many startups still burn cash, and moon, station and orbital factory businesses are unproven.",
 "note":["We rate market maturity with an internal score of products on sale, paying clients, big buyers and funding.","We set 60/100 because launch and satellite data sell at scale, while newer segments still depend on public money."]})
add("ed018",{"status":"ok","title":"How can we categorize companies of the space economy?","page":"1/3",
 "note":"We use the eight solution groups of our company database, merged into six, from launch to in-space industry.",
 "t":{25:"Here, we categorize by type of solution"},"categories":[
 {"label":"LAUNCH AND\nRIDES","description":"Rockets and shared rides to orbit for satellites, cargo and crews","e":"🚀"},
 {"label":"SPACECRAFT\nAND PARTS","description":"Satellite platforms, engines, power and the parts that fly on them","e":"🛰️"},
 {"label":"EARTH\nDATA","description":"Satellite images, radar and radio signals sold as data or answers","e":"🌍"},
 {"label":"CONNECTIVITY\nAND PNT","description":"Internet, phone and position signals delivered from satellites","e":"📱"},
 {"label":"GROUND AND\nORBIT","description":"Ground stations, flight software, debris tracking and orbit transfers","e":"📡"},
 {"label":"IN-SPACE\nINDUSTRY","description":"Private stations, factories in orbit, lunar landers and space compute","e":"🏗️"}]})
add("ed019",{"status":"ok","title":"How can we categorize companies of the space economy?","page":"2/3",
 "note":"We also categorize by buyer because a defense agency, a telecom group and a farmer need very different scale, proof and prices.",
 "t":{25:"Here, we categorize by the type of buyer"},"categories":[
 {"label":"SATELLITE\nOPERATORS","description":"Firms that own satellite fleets and buy launches, parts and ground time","e":"🛰️"},
 {"label":"DEFENSE\nAGENCIES","description":"Militaries and spy agencies that buy satellites, data and launches","e":"🛡️"},
 {"label":"SPACE\nSTARTUPS","description":"Young space firms that buy parts, rides and ground links from others","e":"🚀"},
 {"label":"TELECOM\nFIRMS","description":"Phone and internet groups that resell satellite links to their clients","e":"📡"},
 {"label":"DATA\nBUYERS","description":"Insurers, farms, banks and energy firms that pay for answers from orbit","e":"📊"},
 {"label":"SPACE\nAGENCIES","description":"NASA, ESA and others that pay private firms for missions and cargo","e":"🏛️"}]})
add("ed020",{"status":"ok","title":"How can we categorize companies of the space economy?","page":"3/3",
 "note":"A third useful lens is the business model, because a launch contract, a monthly subscription and a data license earn money very differently.",
 "t":{25:"Here, we categorize by business model"},"categories":[
 {"label":"PER\nMISSION","description":"A price for each launch, landing or delivery, set in a contract","e":"🚀"},
 {"label":"BUILT TO\nORDER","description":"Satellites and parts made for a client, paid in steps as they ship","e":"🏭"},
 {"label":"MONTHLY\nPLANS","description":"Subscriptions for internet or phone links sold to homes and firms","e":"💳"},
 {"label":"DATA\nLICENSES","description":"Fees for images, radar and analytics, by area, by year or by request","e":"🌍"},
 {"label":"SHARED\nNETWORKS","description":"Pay per use of ground antennas, relays or orbit rides shared by many","e":"📡"},
 {"label":"STATE\nPROGRAMS","description":"Multi-year government contracts to build, launch and run whole fleets","e":"🏛️"}]})
add("ed021",{"status":"ok","title":"What do top companies do in this market?",
 "note":"Other companies could also make the top eight. We chose companies with the most funding, contracts or flights to show the range of the market.",
 "t":{8:"SPACEX",7:"It flies Falcon 9 most often and sells Starlink internet to 13.6M users",
 10:"ROCKET LAB",9:"It sells launches and satellites, with a $3.6B order book in 2026",
 12:"ICEYE",11:"It runs the largest radar satellite fleet and is valued above $12B",
 14:"STOKE SPACE",13:"It builds a fully reusable rocket and raised $1B in September 2026",
 16:"K2 SPACE",15:"It builds large, high-power satellites and raised $500M at $6.8B in 2026",
 18:"NORTHWOOD",17:"It runs a shared ground network for satellites and raised $375M in 2026",
 20:"IMPULSE SPACE",19:"It builds Mira vehicles that move satellites between orbits after launch",
 22:"VARDA",21:"It flies capsules that make drugs in orbit, and raised $251M in 2026"}})
add("ed022",{"status":"ok","title":"What is rare and that people happily pay for in this market?",
 "note":"We looked at funding rounds, government contracts, flights and failures to find the capabilities that look truly scarce and valuable.",
 "t":{6:"🚀\nA rocket that flies again and again on schedule, with a record of success",
 7:"🛰️\nFactories that ship reliable satellites every few weeks, not every few years",
 8:"📡\nSpectrum rights and ground links that took years of approvals to secure",
 9:"🛡️\nTrust of defense buyers, built through security clearances and past contracts",
 10:"🌍\nA long archive of images that shows how each place has changed over time",
 11:"📈\nRepeat buyers who sign multi-year deals instead of one-off test orders",
 12:"🔁\nProof of a return trip, with capsules or landers that come back safely",
 13:"💰\nEnough cash to survive delays, since a single failed launch can cost a year"}})
add("ed023",{"status":"ok","title":"Which space economy truths have flipped?",
 "note":"These are market shifts we see in recent filings, contracts and flights. They are not formal industry rules, but they come back across the evidence.",
 "t":{6:"Rockets used to be thrown away after a single launch",8:"Now some Falcon 9 boosters have flown twenty times or more in 2026",
 10:"Satellites used to take years to design one at a time",12:"Now Apex and K2 Space sell standard platforms built in series",
 14:"Space used to be paid for almost only by governments",16:"Now Starlink earns most of its billions from homes and firms",
 18:"Each satellite owner used to build its own ground sites",20:"Now Northwood sells shared antenna time as a simple paid service",
 22:"New space firms used to avoid the stock market",24:"Now SpaceX, Firefly and York have listed their shares in the US",
 26:"Moon landings used to be a matter for nations only",28:"Now Firefly lands on the Moon for NASA as a paid supplier"}})
NT=["We kept the milestones that most changed the products, the money and the big players of the market","There is no official timeline, and another analyst could reasonably pick a few different milestones here"]
add("ed024",{"status":"ok","title":"What has changed (very) recently?","page":"1/2","items":[
 {"d":"SINCE 2024","t":"SpaceX caught its giant Starship booster with the launch tower in October 2024, a key step toward a rocket that can be fully reused."},
 {"d":"SINCE 2024","t":"Varda brought its first capsule back to Earth in February 2024 after growing drug crystals in orbit, the first step toward factories in space."},
 {"d":"SINCE 2025","t":"Firefly landed Blue Ghost on the Moon in March 2025 and ran all ten NASA instruments, the first fully successful private Moon landing."},
 {"d":"SINCE 2025","t":"A record 4,434 satellites reached orbit in 2025, and satellite broadband users grew by 62% to over ten million around the world."},
 {"d":"SINCE 2025","t":"Rocket Lab won an $816M contract in December 2025 to build 18 missile tracking satellites for the US Space Development Agency, SDA."},
 {"d":"SINCE 2026","t":"Kepler launched ten laser relay satellites in January 2026 and opened the first commercial data relay service in space in August."}],"note":NT})
add("ed025",{"status":"ok","title":"What has changed (very) recently?","page":"2/2","items":[
 {"d":"SINCE 2026","t":"SpaceX listed on Nasdaq in June 2026 after a record $75B offering, and its shares passed a value of $2 trillion on the first day."},
 {"d":"SINCE 2026","t":"ICEYE raised $520M in June 2026 at a value above $12B, after it reported over EUR 250M of sales and over EUR 100M of EBITDA in 2025."},
 {"d":"SINCE 2026","t":"Rocket Lab agreed in June 2026 to buy Iridium at an $8B enterprise value, adding a global satellite phone network to its launches."},
 {"d":"SINCE 2026","t":"Stoke Space closed the first $1B of its Series E in September 2026 to build Nova, a rocket designed to reuse both of its stages."},
 {"d":"SINCE 2026","t":"Starship reached orbit for the first time in September 2026 and released 26 Starlink V3 satellites, its first real payload to orbit."},
 {"d":"SINCE 2026","t":"CesiumAstro raised $730M at a value above $4.5B in early November 2026 and announced plans to build its own fleet of 737 satellites."}],"note":NT})
open("/home/claude/nmp-decks/decks/space-economy/research/18-space-economy-deck-01-market-definition-results-research-2026-12-01.md","w").write("\n".join(out))
