import yaml
out=["# eVTOL, chapter 04 Pain points (evergreen, written by Claude, 1 Dec 2026)\n"]
def add(i,d):
    out.append(f"### {i}\n```yaml\n"+yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=1000)+"```\n")

add("ed054",{"status":"ok","title":"What are the pain points of yesterday vs. today?",
 "note":"We grouped the market into phases: first prototypes, the SPAC funding wave, the shakeout and today's race to certification. We used regulator material, company filings and aviation press.",
 "t":{6:"2016 - 2020\nStartups proved that electric motors can lift a small aircraft, but batteries were heavy and no rules existed to certify one",
 7:"2021 - 2023\nSPAC deals raised billions for Joby, Archer, Lilium and others, but certification dates kept slipping while costs kept rising",
 8:"2024 - 2025\nLilium and Volocopter ran out of cash, while China certified EHang's pilotless aircraft and the FAA wrote its rules for pilots",
 9:"TODAY\nLeaders are close to type certification, but most cities still lack vertiports, chargers, trained pilots and air traffic rules",
 10:"?\nAir taxis may reach many cities, but each seat must cost close to a premium car ride, which needs busy fleets and no pilot"}})
add("ed055",{"status":"ok","title":"Which old problems are now behind us?",
 "note":"We treat these as problems that regulators and leading makers have removed for the whole market. They do not mean that air taxis already fly paying passengers at scale.",
 "t":{5:"No aviation rules existed for electric aircraft that lift off vertically",
 7:"EASA published its special rules for small eVTOL aircraft in 2019, a basis that makers now certify against",
 8:"No country had ever certified a pilotless passenger aircraft",
 10:"China's CAAC certified EHang's two-seat pilotless EH216-S in October 2023",
 11:"Pilots had no legal path to train for and fly these new aircraft in the US",
 13:"The FAA set final rules for powered-lift pilot training and flights in October 2024",
 14:"Airports and cities had no guide for designing a landing site for eVTOLs",
 16:"The FAA issued its first vertiport design guide in 2022 and updated it at the end of 2024",
 17:"Battery aircraft looked unable to fly beyond short trips across a city",
 19:"Joby flew a hydrogen-electric demonstrator 523 miles in one flight in 2024, with only water as exhaust",
 20:"Startups had no way to build aircraft in large numbers",
 22:"Toyota helps Joby run its factory, and Stellantis is building Archer's Midnight aircraft in Georgia"}})
add("ed056",{"status":"ok","title":"What problems do all players face?","page":"1/2",
 "note":"We kept the problems that come back in regulator material, company filings and aviation press. We skipped generic startup issues and focused on building and certifying eVTOL aircraft.",
 "t":{25:"Test programs\ncost billions",23:"You need many\nflight-test hours",8:"Rules differ\nby country",6:"You need a\ntype certificate",
 29:"Pilots are\nscarce",27:"You need\ntrained pilots",12:"Range shrinks\nwith payload",10:"You need\nlighter batteries",
 33:"Supply chains\nare thin",31:"You need parts\nat scale",16:"You need safe\nfast charging",14:"Batteries\nwear out",
 37:"Factories\ncost a lot",35:"You need a\nreal factory",20:"Noise can\nanger people",18:"You need proof\nof safety"}})
add("ed057",{"status":"ok","title":"What problems do all players face?","page":"2/2",
 "note":"We separated the problems of building the aircraft from those of running a service. The second set matters once an aircraft is certified, because sites, power, prices and public support decide who earns money.",
 "t":{25:"Empty seats\nkill margins",23:"You need busy\nflight schedules",8:"Sites are hard\nto permit",6:"You need\nvertiports",
 29:"Early fares\nlook high",27:"You need low\nseat prices",12:"Power upgrades\ncost millions",10:"You need more\ngrid power",
 33:"Cash burn\nlasts years",31:"You need cash\nto survive",16:"Plugs are not\nyet standard",14:"You need one\ncharging plug",
 37:"Low airspace\ngets crowded",35:"You need air\ntraffic rules",20:"One crash\nhurts everyone",18:"You need public\ntrust"}})
add("ed059",{"status":"ok","title":"Which problems are startups going after?",
 "t":{16:"Pilot\nsupply",11:"Slow\napproval",14:"Grid\npower",
 21:"Pain points change sharply by user.\n\nBroad statements quickly mislead.\nSo we split air taxi firms, airlines, airports, cargo carriers and city planners into five groups first.",
 13:"Vertiport\naccess",12:"Battery\nlimits",15:"Noise\nlimits",18:"Seat\ncost",19:"Cash\nburn"}})
add("ed060",{"status":"ok","title":"How will we proceed?",
 "note":"We break the market down before scoring because the same aircraft creates very different value and risk for an air taxi firm, an airport or a city.",
 "t":{9:"😣\nPAIN POINTS\n\nWe list each group's main pains and score them to rank them.",
 6:"🎯\nGOAL\n\nFind the pains that matter most in eVTOL, and who feels them the most.",
 7:"🏷️\nCATEGORIES\n\nWe split the market by user, because who pays and what they need differ.",
 8:"👥\nSEGMENTS\n\nFor each user, we list the people who decide, pay, operate and approve."}})
SEG=[("AIR TAXI FIRMS","Air taxi firms","AIR TAXI\nFIRMS","Companies that build, certify and plan to fly their own eVTOLs for paying riders","Companies that build, certify and plan to fly\ntheir own eVTOLs for paying riders"),
("AIRLINE OPERATORS","Airline operators","AIRLINE\nOPERATORS","Airlines that order eVTOLs or back makers to fly travelers from airports to cities","Airlines that order eVTOLs or back makers to\nfly travelers from airports to cities"),
("AIRPORT OWNERS","Airport owners","AIRPORT\nOWNERS","Airport groups that must find room, grid power and safe routes for vertiports next to busy runways","Airport groups that must find room, grid power\nand safe routes for vertiports next to runways"),
("CARGO CARRIERS","Cargo carriers","CARGO\nCARRIERS","Logistics and medical networks that want eVTOLs to move urgent parcels and samples","Logistics and medical networks that want eVTOLs\nto move urgent parcels and samples"),
("CITY PLANNERS","City planners","CITY\nPLANNERS","City teams that decide where vertiports go, how loud flights can be and who they serve","City teams that decide where vertiports go,\nhow loud flights can be and who they serve")]
add("ed061",{"status":"ok","title":"Which categories will we use?",
 "note":"We split the market into five groups of users. They differ enough in what they pay for, the risks they carry and the approvals they need to score their pain points separately.",
 "t":{7:SEG[0][2],9:SEG[1][2],11:SEG[2][2],13:SEG[3][2],15:SEG[4][2],6:SEG[0][3],8:SEG[1][3],10:SEG[2][3],12:SEG[3][3],14:SEG[4][3],17:"",16:""},"holes_ok":True})
ROLES=[
 [("CEOS AND\nFOUNDERS","🚀","They need a type certificate on time, because each month of delay burns tens of millions in cash"),
  ("CHIEF\nENGINEERS","⚙️","They need batteries that carry enough people far enough with reserves, and do not wear out too soon"),
  ("FLIGHT OPS\nTEAMS","🧭","They need pilots, landing sites and chargers ready in each city before the first paid flight"),
  ("FACTORY\nLEADS","🏭","They need suppliers and plants that build hundreds of aircraft a year at a cost that still pays"),
  ("CFOS AND\nINVESTORS","💰","They need enough cash to reach revenue, as most programs burn hundreds of millions a year")],
 [("NETWORK\nPLANNERS","🌐","They need short routes where an air taxi beats the car, such as trips from a hub to the city center"),
  ("FLEET\nBUYERS","💼","They need firm prices and delivery dates before they turn options and deposits into orders"),
  ("PILOT\nTEAMS","🧑","They need new training and licenses for powered-lift aircraft, which mix helicopter and plane skills"),
  ("SAFETY\nOFFICERS","🛡️","They need a safety record that matches airline standards, since one accident hurts the brand"),
  ("LOYALTY\nTEAMS","🎯","They need seat prices that premium flyers accept, so an air taxi ride adds value to the trip")],
 [("AIRPORT\nCEOS","🏢","They need proof of demand before they give up space and money for pads, gates and chargers"),
  ("PLANNING\nTEAMS","🏗️","They need room for vertiports near terminals without slowing planes, buses, cars or taxis"),
  ("ENERGY\nMANAGERS","⚡","They need megawatts of new grid power for fast charging, which can take years to bring in"),
  ("AIR TRAFFIC\nTEAMS","📡","They need clear routes and rules so air taxis can fly near busy runways without delaying airliners"),
  ("FIRE AND\nRESCUE","🧯","They need plans for lithium battery fires, which burn longer and differently than jet fuel")],
 [("LOGISTICS\nHEADS","📦","They need aircraft that move urgent parcels faster and cheaper than vans, trucks or helicopters"),
  ("ROUTE\nPLANNERS","🧭","They need enough range and payload for real routes, not only light loads over a few miles"),
  ("HOSPITAL\nNETWORKS","🏥","They need fast, reliable trips for blood, organs and lab samples between hospitals in a region"),
  ("REMOTE\nOPERATORS","🛰️","They need permission to fly with no pilot on board, which most regulators do not grant yet"),
  ("FINANCE\nTEAMS","💵","They need a cost per pound that beats trucks and small planes once the aircraft fly every day")],
 [("MAYORS AND\nCOUNCILS","🏛️","They need air taxis that serve many residents, not only a few rich travelers on airport trips"),
  ("ZONING\nTEAMS","🗂️","They need clear rules on where vertiports can go near homes, offices, hospitals and parks"),
  ("TRANSPORT\nOFFICES","🚶","They need air taxis to link with trains, buses and roads, so that trips really save time"),
  ("RESIDENT\nGROUPS","🗣️","They need quiet aircraft and flight paths that avoid homes and parks at all hours of the day"),
  ("POWER\nUTILITIES","🔌","They need time and funding to add grid power for chargers without raising costs for others")]]
PAINS=[
 ["They see certification dates slip again and again","They burn cash for years before the first paid flight","They must carry enough riders far enough on batteries","They need vertiports and chargers in every city","They must hire and train pilots for a new aircraft type","They must build hundreds of aircraft at a low cost","They need many flights a day to make each seat pay"],
 ["They cannot get firm delivery dates from makers","They must prove air taxis fit their premium service","They need pilots licensed for powered-lift aircraft","They risk their brand if any partner aircraft fails","They see early seat prices far above a car ride","They need landing sites at both ends of each route","They tie up cash in deposits on unproven aircraft"],
 ["They must find room for vertiports near terminals","They need megawatts of new power for fast charging","They must fit air taxi routes around busy runways","They need fire plans for large lithium battery packs","They do not know how many flights will really come","They must pick a charging plug before it is standard","They pay for upgrades long before any fees come in"],
 ["They need more payload and range than most designs","They cannot fly without a pilot on board in most places","They need a cost per pound that beats a truck","They need landing spots at depots and at hospitals","They must keep medical loads safe and cold on board","They need aircraft that fly in rain, wind and at night","They wait for makers that put passengers first"],
 ["They face residents who fear noise and low flights","They must decide where vertiports may legally go","They worry that air taxis only serve rich travelers","They need grid power that the city may not have","They lack local rules for routes over homes and parks","They must link vertiports with trains and buses","They get little data on real demand or real safety"]]
ROWS=[
 [("Certification dates keep slipping as regulators test new designs",[3,3,2,2,3],"CRITICAL"),("Programs burn cash for years before the first paid passenger flight",[3,1,1,2,3],"CRITICAL"),("Batteries limit how many riders fly and how far they can go",[2,3,2,1,2],"MAJOR"),("Vertiports and chargers are missing in nearly every target city",[2,1,3,1,2],"MAJOR"),("Pilots must be hired and trained for a brand new aircraft type",[1,1,3,1,2],"HIGH"),("Building hundreds of aircraft a year at low cost is still unproven",[3,2,1,3,3],"CRITICAL"),("Each aircraft must fly many trips a day for every seat to pay",[3,2,3,2,3],"MAJOR")],
 [("Makers cannot yet promise firm dates for aircraft deliveries",[3,3,1,2,1],"CRITICAL"),("Air taxi rides must prove they fit a premium airline service",[3,1,1,2,3],"MAJOR"),("Pilots need new licenses and training for powered-lift aircraft",[1,2,3,3,1],"HIGH"),("One accident on a partner aircraft could hurt the airline brand",[3,2,2,3,3],"CRITICAL"),("Early seat prices sit far above the cost of a car to the airport",[3,1,1,1,3],"MAJOR"),("Each route needs landing sites and chargers at both of its ends",[3,2,2,1,2],"HIGH"),("Deposits on aircraft that are not yet certified tie up cash",[2,3,1,1,1],"HIGH")],
 [("Space for vertiports near terminals is scarce and costly to free",[3,3,1,2,1],"CRITICAL"),("Fast charging needs megawatts of new power the site may not have",[2,2,3,1,1],"CRITICAL"),("Air taxi routes must fit around busy runways and their airliners",[2,2,1,3,2],"MAJOR"),("Large lithium battery packs need new fire and rescue plans",[2,1,2,1,3],"MAJOR"),("Nobody knows yet how many air taxi flights will really come",[3,3,2,2,1],"HIGH"),("Chargers must be chosen before a single plug becomes the norm",[2,2,3,1,1],"HIGH"),("Upgrades must be paid for long before landing fees come in",[3,2,2,1,1],"HIGH")],
 [("Most designs carry too little payload for a full cargo route",[3,3,1,1,3],"CRITICAL"),("Most regulators do not yet allow flights with no pilot on board",[3,2,2,3,2],"CRITICAL"),("A cost per pound that beats trucks is still far from proven",[3,2,1,1,3],"MAJOR"),("Landing spots are needed at depots and at each hospital served",[2,3,3,2,1],"MAJOR"),("Medical loads must stay safe, cold and on time during each flight",[1,1,3,1,1],"HIGH"),("Aircraft must fly in rain, wind and at night to be reliable",[3,3,3,2,2],"HIGH"),("Makers focus on passengers and leave cargo models for later",[2,2,2,1,2],"HIGH")],
 [("Residents fear noise and low flights over their homes and parks",[3,2,1,3,1],"CRITICAL"),("Rules on where vertiports may go are missing in most cities",[3,3,2,2,1],"CRITICAL"),("Air taxis risk serving only a few rich travelers on short trips",[3,1,2,3,1],"MAJOR"),("Local grids may lack the power that fast chargers need",[1,2,1,1,3],"MAJOR"),("Routes over homes and parks have no local rules in most places",[2,3,2,3,1],"HIGH"),("Vertiports must link well with trains, buses and roads",[2,2,3,2,1],"HIGH"),("Cities get little real data on demand, noise or safety",[3,3,3,2,2],"HIGH")]]
for k,(cap,name,_,_,intro) in enumerate(SEG,1):
    add(f"ed062-s{k}",{"status":"ok","t":{6:"PAIN POINTS",3:cap,5:intro}})
    R=ROLES[k-1]; t={27:cap}
    for (lab,ic,txt),kl,ki,kt in zip(R,[5,8,11,14,17],[20,21,22,23,24],[7,10,13,16,19]): t[kl]=lab; t[ki]=ic; t[kt]=txt
    add(f"ed063-s{k}",{"status":"ok","title":"Who needs eVTOL aircraft?","note":"We focus on the five groups inside these users that choose, pay for, operate and approve eVTOL services.","t":t})
    t={13:cap}; t.update({14+i:p for i,p in enumerate(PAINS[k-1])})
    add(f"ed064-s{k}",{"status":"ok","title":"What are these customers' strongest pain points?","note":"We prioritized problems that recur in regulator material, company filings and aviation press on eVTOL.","t":t})
    add(f"ed065-s{k}",{"status":"ok","title":"Which pains deserve attention first?","subtitle":name,"icons":[r[1] for r in R],
      "rows":[{"pain":p,"s":s,"p":pr} for p,s,pr in ROWS[k-1]],
      "note":["Every stakeholder is different, and this table is a simplified view based on filings and studies","It gives a starting point, not a checklist, so priorities should be checked with real users"]})
open("/home/claude/nmp-decks/decks/evtol/research/177-evtol-deck-04-pain-points-results-research-2026-12-01.md","w").write("\n".join(out))
