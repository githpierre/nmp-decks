import yaml
out=["# eVTOL, chapter 01 Market definition (evergreen, written by Claude from knowledge, 1 Dec 2026, no web research round)\n"]
def add(i,d): out.append(f"### {i}\n```yaml\n"+yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=1000)+"```\n")
add("ed006",{"status":"ok","title":"What is the eVTOL market, in simple terms?",
 "text":"eVTOL is the market for electric aircraft that take off and land straight up like a helicopter, then fly people or cargo quietly across a city or a region",
 "note":"We use a plain definition here because it makes the boundary with helicopters, small drones and runway aircraft easier to see.","icon_tl":"⚡"})
add("ed008",{"status":"ok","title":"What markets are often confused with eVTOL?",
 "t":{12:"HELICOPTER",13:"EVTOL",14:"SMALL DRONES",
 7:"eVTOL differs from both because it carries people or heavy loads on many electric rotors, with less noise and simpler upkeep",
 10:"Helicopters also take off straight up, but they burn jet fuel in a turbine engine and are loud and costly to run",
 11:"Small drones are electric too, but they carry parcels of a few pounds and never carry a passenger on board"}})
add("ed009",{"status":"ok","title":"What markets does eVTOL sit between?",
 "t":{8:"ELECTRIC\nAVIATION",9:"URBAN\nMOBILITY",10:"BATTERY\nTECHNOLOGY",
 13:"eVTOL sits between three markets: it takes the safety rules of aviation, the trip demand of city transport and the progress of batteries. Each one brings its own buyers, rules and suppliers."}})
add("ed010",{"status":"ok","title":"And what if we break it down in smaller markets?",
 "t":{21:"EVTOL",5:"PASSENGER\nAIR TAXIS",8:"REGIONAL\nEVTOL",11:"PERSONAL\nEVTOL",14:"CARGO AND\nRESCUE",17:"HYBRID AND\nHYDROGEN",
 7:"It is in the market when a piloted or self-flying aircraft flies paying riders in a city",
 10:"It is in the market when an electric aircraft links towns 100 to 250 miles apart",
 13:"It is in the market when a one or two seat aircraft is sold to a private person",
 16:"It is in the market when an electric aircraft flies parcels, organs or rescuers",
 19:"It is in the market when a fuel cell or an onboard engine powers the electric rotors"}})
add("ed011",{"status":"ok","title":"What are some common acronyms I should know?",
 "note":"We prioritized acronyms that appear often in company filings, regulator pages and investor notes rather than deep engineering terms.",
 "t":{6:"AAM",8:"Advanced Air\nMobility",4:"It is the wider field of new aircraft that fly people and goods on short trips",
 11:"EASA",12:"EU Aviation\nSafety Agency",9:"It is the European regulator that certifies new aircraft, eVTOLs included, for the EU",
 15:"UAM",16:"Urban Air\nMobility",13:"It is the part of advanced air mobility focused on air taxi trips inside cities",
 19:"TC",20:"Type\nCertificate",17:"It is the approval that an aircraft design is safe to build and to fly",
 23:"VTOL",24:"Vertical Takeoff\nand Landing",21:"It is any aircraft that rises straight up and lands on a pad, with no runway needed",
 27:"DEP",28:"Distributed Electric\nPropulsion",25:"It is the use of many small electric rotors instead of one big engine, for safety and quiet"}})
add("ed014",{"status":"ok","title":"When and where is value created in the market?","items":[
 {"e":"🚗","t":"When a 15-minute flight replaces a one-hour drive across a crowded city at rush hour"},
 {"e":"🔋","t":"When cheap power and fewer moving parts cut the cost per seat well below a helicopter"},
 {"e":"🔁","t":"When each aircraft flies many short trips a day, so its cost is spread over more riders"},
 {"e":"🏗️","t":"When existing heliports and airport roofs become vertiports without buying new land"},
 {"e":"🤖","t":"When self-flying aircraft remove the pilot seat and its salary from every trip"},
 {"e":"🚑","t":"When an aircraft flies organs, blood or medics faster than an ambulance on the road"},
 {"e":"📦","t":"When cargo eVTOLs move urgent parts to sites that have no runway or good roads"},
 {"e":"📜","t":"When a type certificate turns a test aircraft into one that can carry paying riders"}]})
N15="We focused on myths that come back often in investor, press and city debates. The counters describe what certificates, test flights and company results have shown so far."
add("ed015",{"status":"ok","title":"What are some common myths about eVTOL?","page":"1/2","note":N15,
 "t":{9:"Flying taxis will stay science fiction forever",7:"EHang's two-seat EH216-S won a Chinese type certificate in October 2023, and its operators got approval for paid passenger flights in 2025",
 12:"eVTOLs are big drones with no real rules",10:"The FAA published its final rule to train pilots and fly powered-lift aircraft in October 2024, the first new aircraft category in decades",
 15:"Batteries are too weak for any useful trip",13:"Joby and Archer plan trips of about 20 to 50 miles, enough to fly from a city center to a major airport, which is where both plan to start",
 0:"Raising billions guarantees reaching market",16:"Lilium and Volocopter, two of the best funded European pioneers, both filed for insolvency between late 2024 and early 2025, with none certified"}})
add("ed016",{"status":"ok","title":"What are some common myths about eVTOL?","page":"2/2","note":N15,
 "t":{9:"Only small startups believe in flying taxis",7:"Toyota has committed about $894M to Joby, Stellantis backs Archer, and Boeing fully owns Wisk, which builds a self-flying air taxi",
 12:"eVTOLs are only toys for rich city commuters",10:"Beta Technologies flies its electric aircraft for cargo and medical missions, and Elroy Air builds a self-flying cargo aircraft for logistics",
 15:"eVTOLs will be as loud as helicopters",13:"Joby measured about 45 decibels for its aircraft flying over at 500 meters, which is far quieter than a helicopter and close to city traffic",
 0:"Only US and European companies really count",16:"China leads the first paid flights: EHang won production and operating approvals, while AutoFlight and XPeng's ARIDGE build at scale"}})
add("ed017",{"status":"ok","title":"How mature is eVTOL as a market?","score":30,
 "text":"The market is real because China has certified a self-flying eVTOL, the FAA has written the rules to fly them and Joby, Archer and Beta have raised billions. The score stays low because no Western eVTOL carries paying riders yet, battery range is short, and well funded pioneers like Lilium and Volocopter went insolvent.",
 "note":["We rate market maturity with an internal score of certified aircraft, paid flights, rules in place and funding.","We set 30/100 because certificates and funding are real, but paid flights remain rare and mostly in China."]})
add("ed018",{"status":"ok","title":"How can we categorize companies of the eVTOL market?","page":"1/3",
 "note":"We use the eight categories of our company database, merged into six, from passenger air taxis to cargo and rescue.",
 "t":{25:"Here, we categorize by type of solution"},"categories":[
 {"label":"PASSENGER\nAIR TAXIS","description":"Piloted or self-flying aircraft carrying riders across a city","e":"🚗"},
 {"label":"REGIONAL\nEVTOL","description":"Larger aircraft linking towns and cities a few hundred miles apart","e":"🌍"},
 {"label":"PERSONAL\nEVTOL","description":"One or two seat aircraft sold to private owners for leisure trips","e":"🧑"},
 {"label":"HYBRID\nEVTOL","description":"Electric rotors fed by a battery and a small onboard engine","e":"⛽"},
 {"label":"HYDROGEN\nEVTOL","description":"Electric rotors powered by a hydrogen fuel cell for a longer range","e":"💧"},
 {"label":"CARGO AND\nRESCUE","description":"Aircraft that fly parcels, medical supplies and rescue missions","e":"📦"}]})
add("ed019",{"status":"ok","title":"How can we categorize companies of the eVTOL market?","page":"2/3",
 "note":"We also categorize by buyer because an air taxi firm, an airline and a city need very different aircraft, proof and prices.",
 "comment":"Five pain-point segments plus PRIVATE OWNERS, the buyers of personal eVTOLs, so the three categorize pages keep six rows each.",
 "t":{25:"Here, we categorize by the type of buyer"},"categories":[
 {"label":"AIR TAXI\nFIRMS","description":"Operators that fly riders on short city trips and sell seats","e":"🚗"},
 {"label":"AIRLINE\nOPERATORS","description":"Airlines that add eVTOL rides to and from their airport hubs","e":"🌐"},
 {"label":"AIRPORT\nOWNERS","description":"Airports and heliports that host pads, chargers and passengers","e":"🏢"},
 {"label":"CARGO\nCARRIERS","description":"Logistics and medical firms that fly urgent parcels and supplies","e":"📦"},
 {"label":"CITY\nPLANNERS","description":"Cities and regions that approve routes, pads and noise limits","e":"🏛️"},
 {"label":"PRIVATE\nOWNERS","description":"Wealthy individuals and clubs that buy a personal eVTOL to fly","e":"🧑"}]})
add("ed020",{"status":"ok","title":"How can we categorize companies of the eVTOL market?","page":"3/3",
 "note":"A third useful lens is the aircraft design, because the way rotors and wings share the work sets range, speed, noise and cost.",
 "t":{25:"Here, we categorize by aircraft design"},"categories":[
 {"label":"MULTI-\nCOPTER","description":"Many fixed rotors and no wing, simple but best for short hops","e":"🔁"},
 {"label":"LIFT AND\nCRUISE","description":"Some rotors lift the aircraft, others push it forward on a wing","e":"⚙️"},
 {"label":"TILT\nROTOR","description":"Rotors that tilt forward after takeoff to fly faster on a wing","e":"🔄"},
 {"label":"TILT\nWING","description":"A whole wing that rotates with its motors from takeoff to cruise","e":"🧭"},
 {"label":"DUCTED\nFANS","description":"Small fans hidden inside the wing for less noise and more safety","e":"🛡️"},
 {"label":"FLYING\nCARS","description":"Road vehicles with a flying module that takes off straight up","e":"🛞"}]})
add("ed021",{"status":"ok","title":"What do top companies do in this market?",
 "note":"Other companies could also make the top eight. We chose leaders in certification, funding and production to show the range of the market.",
 "t":{8:"JOBY",7:"Joby builds a four-passenger air taxi and has about $894M committed by Toyota",
 10:"ARCHER",9:"Archer builds the Midnight air taxi, named the official air taxi of the LA28 Games",
 12:"EHANG",11:"EHang's self-flying EH216-S was the first eVTOL to win a passenger certificate",
 14:"BETA",13:"Beta builds the ALIA in electric takeoff and runway versions for cargo",
 16:"VERTICAL",15:"Vertical is the UK firm behind the VX4, a piloted tiltrotor for four passengers",
 18:"EVE",17:"Eve is Embraer's air taxi maker, using its plants and service network",
 20:"ARIDGE",19:"ARIDGE is the XPeng unit building a six-wheel car that carries a two-seat eVTOL in its trunk",
 22:"SKYDRIVE",21:"SkyDrive is a Japanese startup that flew its eVTOL at Expo 2025 in Osaka"}})
add("ed022",{"status":"ok","title":"What is rare and that people happily pay for in this market?",
 "note":"We looked at certificates, funding rounds, insolvencies and company results to find the capabilities that look truly scarce and valuable.",
 "t":{6:"📜\nA type certificate, because no paid passenger flight can start without one",
 7:"🔋\nBatteries with enough energy for useful range and safe reserves after each trip",
 8:"🏭\nA factory that can build hundreds of aircraft a year at aviation quality",
 9:"💰\nDeep pockets, since certification can cost over $1B before the first sale",
 10:"🤝\nAirline and carmaker partners that bring buyers, factories and trusted brands",
 11:"🏗️\nVertiport sites with power and permits at airports and in city centers",
 12:"🤖\nSafe autonomy that removes the pilot and frees one more seat to sell",
 13:"🎯\nLow noise that lets cities approve frequent flights over homes and offices"}})
add("ed023",{"status":"ok","title":"Which eVTOL truths have flipped?",
 "note":"These are market shifts we see in recent certificates, deals and insolvencies. They are not formal industry rules, but they come back across the evidence.",
 "t":{6:"Air taxis used to be renderings shown at tech conferences",8:"Now EHang flies paying tourists in China on a fully certified aircraft",
 10:"Regulators used to have no rules for these aircraft",12:"Now the FAA has a powered-lift rule and a US pilot program",
 14:"Europe used to look like the leading region",16:"Now Lilium and Volocopter have failed, and China flies first",
 18:"Startups used to plan to sell aircraft to many operators",20:"Now Joby and Archer also plan to run their own air taxi services",
 22:"Investors used to fund dozens of eVTOL designs at once",24:"Now money flows to a handful of leaders closest to certification",
 26:"Flying taxis used to be framed as an everyday city commute",28:"Now first routes link airports and downtowns for premium riders"}})
NT=["We kept the milestones that most changed the rules, the money and the leading players of the market","There is no official timeline, and another analyst could reasonably pick a few different milestones here"]
add("ed024",{"status":"ok","title":"What has changed (very) recently?","page":"1/2","items":[
 {"d":"SINCE 2023","t":"China's CAAC granted EHang's EH216-S the world's first type certificate for a self-flying passenger eVTOL in October 2023, after years of testing."},
 {"d":"SINCE 2024","t":"Joby flew a hydrogen-electric version of its air taxi 523 miles in one flight in 2024, showing that fuel cells could stretch the range of eVTOLs."},
 {"d":"SINCE 2024","t":"The FAA published its final powered-lift rule in October 2024, setting out how eVTOL pilots are trained and how these aircraft can fly in US airspace."},
 {"d":"SINCE 2024","t":"Lilium and Volocopter filed for insolvency in late 2024, showing that even European pioneers with over $1B raised could run out of cash before certification."},
 {"d":"SINCE 2025","t":"EHang and its partners received China's first operating certificates for paid passenger eVTOL flights in March 2025, starting with sightseeing trips."},
 {"d":"SINCE 2025","t":"Lilium shut down in February 2025 after a rescue deal fell through, and Volocopter was bought by Wanfeng, the Chinese owner of Diamond Aircraft."}],"note":NT})
add("ed025",{"status":"ok","title":"What has changed (very) recently?","page":"2/2","items":[
 {"d":"SINCE 2025","t":"Archer was named the official air taxi provider of the LA28 Olympic and Paralympic Games in May 2025, giving it a public deadline to fly riders."},
 {"d":"SINCE 2025","t":"A US executive order of June 2025 created the eVTOL Integration Pilot Program, so that chosen cities and states can host early eVTOL flights."},
 {"d":"SINCE 2025","t":"SkyDrive, Joby and other makers flew demonstration flights at Expo 2025 in Osaka, Japan, showing eVTOLs to millions of visitors from around the world."},
 {"d":"SINCE 2025","t":"Joby agreed in August 2025 to buy the passenger business of Blade, a helicopter ride service, for up to $125M, gaining routes and riders in New York."},
 {"d":"SINCE 2025","t":"Beta Technologies listed its shares on the New York Stock Exchange in November 2025, raising about $1B to build its electric aircraft and chargers."},
 {"d":"SINCE 2025","t":"Toyota completed its $500M commitment to Joby in 2025, bringing its total backing to about $894M to help Joby build its air taxi at scale."}],"note":NT})
open("/home/claude/nmp-decks/decks/evtol/research/177-evtol-deck-01-market-definition-results-research-2026-12-01.md","w").write("\n".join(out))
