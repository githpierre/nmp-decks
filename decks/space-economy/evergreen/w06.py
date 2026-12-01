import yaml
out=["# Space economy, chapter 06 Value creation (evergreen, written by Claude, 1 Dec 2026)\n"]
def add(i,d): out.append(f"### {i}\n```yaml\n"+yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=1000)+"```\n")
L={7:"GPS SIGNALS",9:"SATELLITE TV",11:"CUBESATS",13:"FREE IMAGES",15:"GROUND DISHES",17:"WEATHER DATA",19:"BASIC PARTS",21:"SHARED RIDES"}
add("ed101",{"status":"ok","title":"What's commoditized today in the market?",
 "note":"We identified products that are now broadly available and offered by many suppliers. They remain necessary, but value is shifting to reliable launch, fresh radar data, direct-to-phone links and services in orbit.",
 "t":{**L,6:"Free position signals from GPS and Galileo that every phone already receives",8:"TV broadcast from high satellites, a mature business that grows slowly now",
 10:"Small standard satellites whose kits and parts are sold by many suppliers",12:"Free optical images from Landsat and Sentinel that anyone can download",
 14:"Simple antennas and receivers made in large numbers at falling prices",16:"Weather images from public satellites that agencies share at no cost",
 18:"Solar cells, radios and wheels for small satellites, sold from catalogs",20:"Spots on rideshare flights, now listed with a public price per kilogram"}})
add("ed102",{"status":"ok","title":"Why has it become commoditized?",
 "note":"We see commoditization where governments give data away, products are built in volume or prices are public. New value therefore comes from speed, reliability and answers that buyers can use.",
 "t":{**L,6:"Because governments pay for GPS and give its signal away for free",8:"Because streaming has replaced much of the demand for satellite TV",
 10:"Because CubeSat standards made the same parts fit many satellites",12:"Because the US and Europe chose to open their image archives to all",
 14:"Because mass production for satellite TV and GPS drove prices down",16:"Because weather agencies share their data with each other freely",
 18:"Because dozens of suppliers now sell the same parts from catalogs",20:"Because SpaceX publishes its rideshare price, about $350K for 50 kg"}})
add("ed103",{"status":"ok","title":"Where is value created today?","page":"1/2",
 "note":"We derived these elements from the companies that won contracts, funding and listings in 2025 and 2026. The strongest value today sits in reliable launch, fleets built in series and links to phones.",
 "t":{9:"RELIABLE\nLAUNCH",7:"Rockets that fly often and on schedule, so clients can plan fleets around them",
 12:"BUILT IN\nSERIES",10:"Standard platforms built every few weeks, so a fleet arrives in months, not years",
 17:"LINKS TO\nPHONES",15:"Internet and phone signals from orbit that reach clients where there are no towers"}})
add("ed104",{"status":"ok","title":"Where is value created today?","page":"2/2",
 "note":"We derived these elements from recent contracts, funding rounds and results. Value is increasingly created by answers from data, shared infrastructure and trust of defense buyers.",
 "t":{9:"ANSWERS\nFROM DATA",7:"Radar and images turned into clear answers that buyers can act on right away",
 12:"SHARED\nNETWORKS",10:"Ground networks, relays and orbit transfers that many operators rent as a service",
 17:"TRUST OF\nDEFENSE",15:"Repeat contracts with defense agencies that buy whole fleets, data and launches"}})
S=[("LAUNCH","Launch","Rockets and rides to orbit for satellites, cargo and crews",
 [("SATELLITE\nOPERATORS","They are companies that need many launches on a firm schedule to build and replace their fleets in orbit"),
  ("DEFENSE\nAGENCIES","They are military buyers that need assured access to orbit from more than one rocket and one launch site"),
  ("SPACE\nSTARTUPS","They are young companies that need a cheap shared ride to put their first satellites into orbit"),
  ("SPACE\nAGENCIES","They are NASA, ESA and others that pay private rockets to carry cargo, crews and science missions"),
  ("CARGO\nSHIPPERS","They are firms that send capsules, landers and parts to stations, the Moon and other distant orbits")],
 "An operator books a series of launches on a reusable rocket with a firm schedule. Each flight leaves on time, the fleet grows every month, and a second launcher is ready if the first one is grounded.",
 "The operator waits for a slot on the only rocket that fits its satellite. The launch slips by nine months, its first satellites miss the window promised to clients, and the cash runs low before any sale.",
 {9:"🔍\nAn operator books a launch slot",7:"🚀\nThe rocket carries the satellites",6:"📊\nThe payload reaches its orbit",8:"💳\nThe client pays per mission",13:"🔁\nBoosters fly again and again",11:"🤝\nThe client signs more flights",10:"📈\nCost per flight keeps falling",12:"✅\nFleets grow on schedule"}),
("SPACECRAFT AND PARTS","Spacecraft and parts","Satellite platforms, engines, power and the parts that fly on them",
 [("SATELLITE\nOPERATORS","They are companies that need dozens of satellites built quickly and to the same design for their fleets"),
  ("DEFENSE\nAGENCIES","They are buyers like the Space Development Agency that order large missile tracking and data fleets"),
  ("PAYLOAD\nMAKERS","They are firms with a camera, radar or radio that need a ready platform to fly it on without delay"),
  ("SPACE\nSTARTUPS","They are young firms that buy engines, solar arrays and radios instead of designing every part"),
  ("SCIENCE\nTEAMS","They are universities and agencies that need affordable craft to fly instruments and experiments")],
 "A defense buyer orders eighteen satellites built on a standard platform. The factory ships one every few weeks, each one passes its tests the first time, and the whole fleet is in orbit years sooner than a custom build.",
 "Each satellite is designed from scratch for one mission. Parts arrive late, tests reveal faults that need a redesign, the first craft launches two years behind plan, and the buyer turns to a rival supplier.",
 {9:"🔍\nA buyer orders a whole fleet",7:"🏭\nThe factory builds in series",6:"📊\nEach craft passes its tests",8:"💳\nThe buyer pays per milestone",13:"🔁\nNew orders reuse the design",11:"🤝\nThe buyer orders a new fleet",10:"📈\nVolume cuts the cost per craft",12:"✅\nFleets reach orbit sooner"}),
("EARTH DATA","Earth data","Satellite images, radar and signals sold as data or answers",
 [("DEFENSE\nAGENCIES","They are intelligence services that need images at any hour and in any weather to watch every area"),
  ("INSURANCE\nFIRMS","They are insurers that need fresh images right after a flood, a fire or a storm to settle claims"),
  ("FARMS AND\nFOOD FIRMS","They are farms and traders that watch crops from orbit to plan harvests and forecast prices"),
  ("ENERGY\nFIRMS","They are energy and mining groups that watch pipelines, power lines and sites over huge areas"),
  ("PUBLIC\nAGENCIES","They are environment and disaster agencies that track floods, forests and emissions over time")],
 "An insurer gets radar images of a flooded region within hours, through the clouds. The supplier marks every damaged building, the claims team settles cases in days, and the data feeds straight into its own tools.",
 "The insurer orders optical images, but clouds cover the area for a week. When the images arrive they are raw files that nobody on staff can read, and the claims are settled late on rough estimates.",
 {9:"🔍\nA buyer asks a question",7:"🛰️\nSatellites capture the area",6:"📊\nAnalysts turn data into answers",8:"💳\nThe buyer pays per area or year",13:"🔁\nThe image archive grows with every pass",11:"🤝\nBuyers sign yearly licenses",10:"📈\nMore satellites mean fresher data",12:"✅\nBuyers make decisions faster"}),
("CONNECTIVITY AND PNT","Connectivity and PNT","Internet, phone and position signals delivered from satellites",
 [("RURAL\nHOMES","They are homes far from cables and towers that need fast internet at a price close to the city"),
  ("TELECOM\nFIRMS","They are mobile operators that resell satellite links to cover the gaps in their own networks"),
  ("AIRLINES AND\nSHIPS","They are airlines and shipping groups that want fast internet on board, anywhere on the planet"),
  ("DEFENSE\nAGENCIES","They are military buyers that need secure links and position signals that resist jamming"),
  ("TRANSPORT\nFIRMS","They are trucking, rail and drone firms that need precise position and timing everywhere")],
 "A mobile operator adds satellite links to its plans. Its clients keep a signal on ordinary phones in the mountains and at sea, the operator wins market share in remote areas, and it never builds a single new tower.",
 "The operator leaves remote areas without coverage because towers there do not pay off. Clients lose signal on every trip, rivals with satellite deals win them over, and the gaps remain on the map for years.",
 {9:"🔍\nA client needs a signal anywhere",7:"🛰️\nThe fleet covers the whole planet",6:"📶\nPhones and dishes connect",8:"💳\nThe client pays every month",13:"🔁\nNew satellites add capacity",11:"🤝\nTelecom firms resell the link",10:"📈\nMore users fund more satellites",12:"✅\nGaps in coverage disappear"}),
("GROUND AND ORBIT SERVICES","Ground and orbit services","Ground stations, flight software, debris tracking and orbit transfers",
 [("SATELLITE\nOPERATORS","They are companies that need antenna time and flight software without building their own network"),
  ("SPACE\nSTARTUPS","They are young firms that rent ground links and tracking so they can focus on their product"),
  ("DEFENSE\nAGENCIES","They are military buyers that need to track objects in orbit and protect their own satellites"),
  ("LAUNCH\nCLIENTS","They are satellite owners that need a transfer vehicle to reach an orbit beyond the rocket's drop-off"),
  ("SPACE\nINSURERS","They are space insurers that need tracking and collision data to price the risk of each mission")],
 "An operator rents time on a shared ground network and books an orbit transfer after launch. Its satellites reach their exact orbit, data comes down at every pass, and it never builds a single ground station.",
 "The operator builds its own ground stations around the world. They sit idle most of the day, a missed pass delays data to clients, and the satellite drifts in the wrong orbit because the rocket dropped it too low.",
 {9:"🔍\nAn operator needs ground time",7:"📡\nShared antennas link the fleet",6:"📊\nData comes down at each pass",8:"💳\nThe operator pays per use",13:"🔁\nNew sites join the network",11:"🤝\nMore operators share the sites",10:"📈\nUse rises and costs fall",12:"✅\nFleets run without own sites"}),
("IN-SPACE INDUSTRY","In-space industry","Private stations, factories in orbit, lunar landers and space compute",
 [("SPACE\nAGENCIES","They are NASA and others that plan to rent room on private stations after the space station retires"),
  ("DRUG\nMAKERS","They are pharma firms that want to grow crystals in orbit to make better or entirely new medicines"),
  ("SCIENCE\nTEAMS","They are research groups that need microgravity, lunar access or long stays in orbit to test ideas"),
  ("SPACE\nTOURISTS","They are wealthy people and national programs that pay for trips to stations in orbit"),
  ("DATA\nFIRMS","They are companies that test computing in orbit to process data close to the satellites")],
 "A drug maker sends a batch to an orbital factory. The capsule grows crystals in microgravity, returns safely to Earth on schedule, and the client repeats the flight every few months as a normal step of production.",
 "The drug maker books a one-off experiment on a station. The flight slips by a year, the sample returns too late to be useful, and the company decides that space is a research curiosity, not a supplier.",
 {9:"🔍\nA client books room in orbit",7:"🏗️\nThe station or capsule flies",6:"🧪\nWork is done in microgravity",8:"💳\nThe client pays per mission",13:"🔁\nFlights repeat on schedule",11:"🏛️\nAgencies sign long contracts",10:"📈\nSafe returns build trust",12:"✅\nOrbit becomes a supplier"})]
for k,(cap,name,desc,users,good,bad,flow) in enumerate(S,1):
    add(f"ed106-s{k}",{"status":"ok","t":{6:"VALUE CREATION",3:cap,5:desc}})
    t={21:cap}
    for (lab,txt),kl,kt in zip(users,[5,8,11,14,17],[7,10,13,16,19]): t[kl]=lab; t[kt]=txt
    nm=name[0].lower()+name[1:]
    add(f"ed107-s{k}",{"status":"ok","title":"Who needs it the most?","note":f"We focus on the five groups where this segment creates the clearest value today. These are priority use cases, not a full list of clients.","t":t})
    add(f"ed108-s{k}",{"status":"ok","title":"What does \"maximum customer value\" look like in practice?","t":{5:cap,10:"EXCEPTIONAL CUSTOMER EXPERIENCE",7:good,12:"VS",9:"BAD CUSTOMER EXPERIENCE",6:bad}})
    add(f"ed109-s{k}",{"status":"ok","title":"How does the money flow in this case?","t":{14:cap,**flow}})
open("/home/claude/nmp-decks/decks/space-economy/research/18-space-economy-deck-06-value-creation-results-research-2026-12-01.md","w").write("\n".join(out))
