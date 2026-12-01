import yaml
out=["# eVTOL, chapter 06 Value creation (evergreen, written by Claude, 1 Dec 2026)\n"]
def add(i,d): out.append(f"### {i}\n```yaml\n"+yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=1000)+"```\n")
L={7:"DEMO FLIGHTS",9:"MOTOR PARTS",11:"BATTERY CELLS",13:"MANY ROTORS",15:"CARBON FRAMES",17:"ORDER BOOKS",19:"CONCEPT ART",21:"STOCK LISTINGS"}
add("ed101",{"status":"ok","title":"What's commoditized today in the market?",
 "note":"We identified elements that are now broadly available and shown by many makers. They remain necessary, but value is shifting to safety approval, low cost per seat, quiet flight and real routes.",
 "t":{**L,6:"Short hover and test flights, now shown on video by dozens of eVTOL makers",8:"Electric motors and propellers that many suppliers now sell off the shelf",
 10:"Lithium-ion cells much like those in electric cars, bought from big firms",12:"Simple aircraft lifted by many small rotors, a layout copied by many teams",
 14:"Light carbon fiber airframes, built with methods long used in small planes",16:"Long lists of conditional orders and partner deals that most makers announce",
 18:"Glossy pictures of sleek four-seat air taxis, published by a long list of new teams",20:"Public listings through blank-check mergers, used by many makers since 2021"}})
add("ed102",{"status":"ok","title":"Why has it become commoditized?",
 "note":"We see commoditization where parts, layouts and announcements are easy to copy or buy. New value therefore comes from what is hard to get: safety approval, low running costs and routes that work.",
 "t":{**L,6:"Because cheap drone parts and test rigs make a first hover easy to show",8:"Because drone and electric car makers already built these parts at scale",
 10:"Because electric cars drove cell output up and prices down for a decade",12:"Because a multicopter is the simplest way to fly on electric power",
 14:"Because carbon fiber has been used in gliders and light planes for decades",16:"Because an order often needs only a small deposit or none at all",
 18:"Because design software lets any small team draw a credible aircraft",20:"Because blank-check mergers in 2021 offered fast cash to firms with no sales"}})
add("ed103",{"status":"ok","title":"Where is value created today?","page":"1/2",
 "note":"We derived these elements from the hardest open problems and from what the leading makers spend on. The strongest value today sits in safety approval, a low cost per seat and quiet flight.",
 "t":{9:"SAFETY\nAPPROVAL",7:"Approval from regulators like the FAA or EASA that the aircraft is safe to carry paying riders",
 12:"LOW COST\nPER SEAT",10:"Aircraft cheap enough to build, fly and maintain that a seat sells near a premium car ride",
 17:"QUIET\nFLIGHT",15:"Aircraft quiet enough to fly over homes and land near city centers without public pushback"}})
add("ed104",{"status":"ok","title":"Where is value created today?","page":"2/2",
 "note":"We derived these elements from recent funding, factory plans and launch partnerships. Value is increasingly created by long battery life, factory scale and routes ready from day one.",
 "t":{9:"BATTERY\nLIFE",7:"Battery packs that last thousands of flights and charge fast between trips, keeping aircraft busy",
 12:"FACTORY\nSCALE",10:"Production lines that build hundreds of approved aircraft a year at steady quality and cost",
 17:"ROUTES AND\nPADS",15:"Landing pads, chargers and airline partners that let a maker run real routes from day one"}})
S=[("PASSENGER AIR TAXIS","passenger air taxis","Electric aircraft that fly a few riders across a city in minutes",
 [("AIRPORT\nTRAVELERS","They are busy travelers who lose an hour or more in traffic between the airport and downtown, and would pay to skip it"),
  ("AIRLINE\nPARTNERS","They are airlines like United and Delta that want to fly premium flyers from home to the gate and keep them loyal"),
  ("RIDE\nAPPS","They are ride apps like Uber that want to add a short flight to the trips their users already book on a phone"),
  ("BIG EVENT\nHOSTS","They are hosts of events like the Olympics that want fast, showcase transport between venues and airports"),
  ("CORPORATE\nTRAVELERS","They are firms whose staff travel between nearby offices and sites, and today pay for costly helicopter charters")],
 "A traveler books a seat in the same app as a car ride. The aircraft lifts off quietly from a pad near the airport, flies over traffic in about ten minutes, lands downtown, and the fare costs close to a premium car ride.",
 "The rider pays a high fare for a flight that leaves late from a pad far from home. Weather cancels many trips, neighbors complain about noise, and after the launch hype the route is quietly closed.",
 {9:"🔍\nA city and an operator pick a route",7:"🏛️\nRegulators approve aircraft and pilots",6:"🏗️\nPads and chargers are built",8:"💳\nRiders pay a fare per seat",13:"🔁\nMore routes join the network",11:"🤝\nAirlines and ride apps sell seats",10:"📈\nBusy aircraft cut the cost per trip",12:"✅\nFares fall toward a car ride"}),
("REGIONAL EVTOL","regional eVTOL aircraft","Electric aircraft that link nearby cities and towns without a runway",
 [("REGIONAL\nAIRLINES","They are small carriers that fly short routes with old turboprops and need cheaper, quieter aircraft to keep them open"),
  ("ISLAND\nTOWNS","They are island and coastal communities that rely on ferries or rare flights and want direct links to the mainland"),
  ("RURAL\nTRAVELERS","They are people in towns far from a big airport who now drive for hours to catch a flight or see a specialist"),
  ("BUSINESS\nTRAVELERS","They are executives who make day trips between nearby cities and want to skip both the airport and the highway"),
  ("TRANSPORT\nAGENCIES","They are regional transport bodies that want to link small airfields without building new rail lines or roads")],
 "A business traveler takes off from a pad near home and lands in a city a short flight away. There are no security lines and no long drive, and the trip costs about the same as a business class train ticket.",
 "The aircraft reaches the next city only with a fresh battery and no headwind. Reserve rules cut the seats it can sell, the operator loses money on every trip, and travelers go back to their car.",
 {9:"🔍\nAn operator picks a city pair",7:"🏛️\nThe aircraft wins its approval",6:"🔋\nChargers are set at both ends",8:"💳\nTravelers pay per seat",13:"🔁\nNew city pairs are added",11:"🤝\nAirlines feed their own flyers",10:"📈\nBetter batteries add range",12:"✅\nTowns get fast links"}),
("PERSONAL EVTOL","personal eVTOL aircraft","Small one-seat electric aircraft that people own and fly for fun",
 [("WEALTHY\nHOBBYISTS","They are private buyers who want a small electric aircraft to fly for fun, the way others own a boat or a sports car"),
  ("EARLY\nADOPTERS","They are tech fans who want to be among the first to fly, and accept tight rules on where and when they can go"),
  ("FLIGHT\nCLUBS","They are clubs that want low-cost aircraft their members can fly for short hops after brief training"),
  ("TOUR\nOPERATORS","They are tourism firms that want to offer short scenic flights over lakes, coasts or mountains"),
  ("RANCH\nOWNERS","They are owners of large ranches and estates who want to check land and fences without a truck or a helicopter")],
 "An owner unloads a one-seat aircraft from a trailer at a quiet field, runs a short checklist and flies a loop over open land. Training took days, not months, charging costs little, and the aircraft keeps itself level if the pilot lets go.",
 "The buyer pays a large deposit and waits years for delivery. Rules forbid flying over towns, the battery lasts only a short time, and the aircraft sits in a garage because there is nowhere useful to fly it.",
 {9:"🔍\nA buyer picks a model",7:"🎓\nThe owner gets short training",6:"🛡️\nSafety systems keep it level",8:"💳\nThe owner pays for the aircraft",13:"🔁\nOwners buy upgrades and service",11:"👥\nClubs and fans spread the word",10:"📈\nMore sales lower the price",12:"✅\nMore people fly for fun"}),
("HYBRID EVTOL","hybrid eVTOL aircraft","Electric lift aircraft with an onboard engine that adds range",
 [("DEFENSE\nFORCES","They are armed forces that need vertical lift over long distances where no charger exists, with less noise than a helicopter"),
  ("AIR\nAMBULANCES","They are air medical services that cover wide rural areas and need more range than batteries alone can give"),
  ("ENERGY\nFIRMS","They are oil, gas and wind firms that fly crews to offshore rigs and remote sites, today by costly helicopter"),
  ("CHARTER\nFIRMS","They are charter operators that want vertical takeoff with the range of a small plane, without the cost of a helicopter"),
  ("RURAL\nREGIONS","They are areas with no charging network, where an aircraft must refuel with ordinary fuel and keep flying")],
 "A rescue or charter operator flies a long mission with no charger along the way. The onboard engine tops up the battery in flight, the aircraft takes off and lands on electric power, and it costs less to run than a helicopter.",
 "The engine and battery together weigh so much that only a few seats remain. The aircraft is still noisy and still burns fuel, approval takes longer because there are two power systems, and buyers see no real gain.",
 {9:"🔍\nAn operator needs long range",7:"⛽\nThe engine refills the battery",6:"⚡\nElectric lift keeps takeoff quiet",8:"💳\nThe buyer pays per aircraft",13:"🔁\nCleaner fuels cut emissions",11:"🛡️\nDefense and rescue sign up",10:"📈\nFewer stops widen the routes",12:"✅\nVertical trips go much further"}),
("HYDROGEN EVTOL","hydrogen eVTOL aircraft","Electric aircraft powered by hydrogen fuel cells for long range",
 [("REGIONAL\nAIRLINES","They are carriers that want zero-emission flights between cities too far apart for a battery aircraft to reach"),
  ("AIR\nAMBULANCES","They are medical services in large, thinly populated regions that need long range and fast refills between missions"),
  ("HYDROGEN\nPRODUCERS","They are energy firms making clean hydrogen that want new buyers for their fuel and see aviation as one"),
  ("PUBLIC\nAGENCIES","They are governments with net zero goals that fund hydrogen hubs and want clean aircraft to use them"),
  ("REMOTE\nSITES","They are mines and research stations far from roads that need loads and crews flown in without a runway")],
 "An aircraft fills its hydrogen tank in minutes at a hub, flies far longer trips than a battery allows with only water as exhaust, and turns around for the next flight. The operator gets real range with no engine noise.",
 "The operator finds no hydrogen for sale near its routes. Fuel is trucked in at a high price, the tanks take space that seats should use, and regulators have no rules yet for fueling at a busy landing site.",
 {9:"🔍\nAn operator plans a long route",7:"💧\nHydrogen is made and stored",6:"⚡\nFuel cells power the rotors",8:"💳\nThe operator buys aircraft and fuel",13:"🔁\nMore hubs open on new routes",11:"🏛️\nStates fund hydrogen hubs",10:"📈\nCheaper hydrogen cuts costs",12:"✅\nLong clean flights become real"}),
("CARGO AND RESCUE","cargo and rescue eVTOL aircraft","Electric aircraft that carry goods, patients and aid where roads fail",
 [("PARCEL\nCARRIERS","They are delivery firms like UPS that want to fly parcels between hubs faster than trucks and cheaper than planes"),
  ("HOSPITAL\nNETWORKS","They are hospitals that move organs, blood and lab samples between sites and need speed when every minute counts"),
  ("ARMED\nFORCES","They are armed forces that must resupply troops at remote posts without risking a pilot or waiting for a convoy"),
  ("FIRE AND\nRESCUE","They are fire and rescue teams that need to reach people in floods, fires or mountains where trucks cannot go"),
  ("OFFSHORE\nENERGY","They are offshore oil and wind sites that need tools and parts flown out fast, without booking a crewed helicopter")],
 "A hospital sends a donor organ across the region in under an hour. The aircraft lifts off from the roof, flies without a stop, lands at the other hospital, and the same aircraft later flies supplies to a flooded town.",
 "The aircraft carries only a small box and must stay in sight of a pilot on the ground. Bad weather grounds it, each trip needs a special permit, and the hospital goes back to its van and its helicopter.",
 {9:"🔍\nA shipper picks an urgent route",7:"📦\nGoods or a patient are loaded",6:"🧭\nIt flies with or without a pilot",8:"💳\nThe client pays per flight",13:"🔁\nNew routes and missions are added",11:"🏥\nHospitals and armies sign up",10:"📈\nAutonomy cuts the cost per trip",12:"✅\nAid arrives where roads fail"})]
for k,(cap,nm,desc,users,good,bad,flow) in enumerate(S,1):
    add(f"ed106-s{k}",{"status":"ok","t":{6:"VALUE CREATION",3:cap,5:desc}})
    t={21:cap}
    for (lab,txt),kl,kt in zip(users,[5,8,11,14,17],[7,10,13,16,19]): t[kl]=lab; t[kt]=txt
    add(f"ed107-s{k}",{"status":"ok","title":"Who needs it the most?","note":f"We focus on five groups where {nm} could create the clearest value. These are priority use cases, not a list of paying clients.","t":t})
    add(f"ed108-s{k}",{"status":"ok","title":"What does \"maximum customer value\" look like in practice?","t":{5:cap,10:"EXCEPTIONAL CUSTOMER EXPERIENCE",7:good,12:"VS",9:"BAD CUSTOMER EXPERIENCE",6:bad}})
    add(f"ed109-s{k}",{"status":"ok","title":"How does the money flow in this case?","t":{14:cap,**flow}})
open("/home/claude/nmp-decks/decks/evtol/research/177-evtol-deck-06-value-creation-results-research-2026-12-01.md","w").write("\n".join(out))
