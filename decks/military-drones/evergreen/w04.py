import yaml
out=["# Military drones, chapter 04 Pain points (evergreen, written by Claude, 1 Dec 2026)\n"]
def add(i,d):
    out.append(f"### {i}\n```yaml\n"+yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=1000)+"```\n")

add("ed054",{"status":"ok","title":"What are the pain points of yesterday vs. today?",
 "note":"We grouped the market into phases: big drones for a few armies, cheap hobby drones, the war in Ukraine and mass buying today. We used army, think tank and press reports.",
 "t":{6:"2001 - 2013\nBig drones like Predator and Reaper flew for a few rich armies, but each one cost millions and needed long runways",
 7:"2014 - 2021\nSmall drones got cheap thanks to hobby parts, but armies bought only a few and most of the parts came from China",
 8:"2022 - 2024\nUkraine sent millions of cheap drones to the front, but jamming brought most of them down before they hit anything",
 9:"TODAY\nArmies want drones by the hundred thousand, but motors, batteries and factories outside China cannot keep up",
 10:"?\nArmies will need drones that keep flying when jammed, cost little and come from factories close to the front line"}})
add("ed055",{"status":"ok","title":"Which old problems are now behind us?",
 "note":"We treat these as problems that new products have removed for many units. They do not mean that every army or every drone now has these fixes.",
 "t":{5:"Small drones got lost as soon as their GPS signal was jammed",7:"Camera-based navigation from Skydio and Auterion now lets drones fly with no GPS at all",
 8:"Jamming cut the radio link before the drone reached its target",10:"Fiber optic drones, used at scale in Ukraine since 2024, cannot be jammed at all",
 11:"Every drone needed a skilled pilot on the stick until the very end",13:"Terminal guidance from Auterion and Helsing now locks on and finishes the dive alone",
 14:"Armies bought small drones in tiny batches, mostly for tests",16:"Ukraine made about 2 million drones in 2024, and the Pentagon now buys them like ammo",
 17:"Western units could only buy small drones full of Chinese parts",19:"The Pentagon's Blue UAS list now names drones cleared for US forces",
 20:"Startups waited years for a first real order from an army",22:"Replicator picked Anduril's Ghost-X and PDW's C100 within a year of its 2023 launch"}})
add("ed056",{"status":"ok","title":"What problems do all players face?","page":"1/2",
 "note":"We kept the problems that come back in army reports, think tank studies and company news. We skipped generic startup issues and focused on building military drones.",
 "t":{25:"Drones get\njammed",23:"You need\nautonomy",8:"Batteries run\nout fast",6:"You need longer\nflights",
 29:"Parts come\nfrom China",27:"You need local\nsuppliers",12:"Designs age\nin weeks",10:"You need fast\nupdates",
 33:"Night flights\nare hard",31:"You need good\nthermals",16:"Video links\nbreak",14:"You need strong\nradios",
 37:"Drones are\nshot down",35:"You need cheap\nunits",20:"Crews need\ntraining",18:"You need easy\ncontrols"}})
add("ed057",{"status":"ok","title":"What problems do all players face?","page":"2/2",
 "note":"We separated the problems of building drones from those of selling them. The second set matters once a drone works, because buyers, prices, rivals and investors still decide who wins.",
 "t":{25:"Army buying\nis slow",23:"You need fast\ncontracts",8:"Primes win big\nprograms",6:"You need a\nstrong partner",
 29:"Prices keep\nfalling",27:"You need low\ncosts",12:"Orders come\nin waves",10:"You need steady\ndemand",
 33:"Export rules\nare strict",31:"You need\nlicenses",16:"Ceasefires cut\nurgency",14:"You need many\nbuyers",
 37:"Tests take\nmonths",35:"You need field\nproof",20:"Investors want\nrevenue",18:"You need real\norders"}})
add("ed059",{"status":"ok","title":"Which problems are startups going after?",
 "t":{16:"Radio\njamming",11:"Flight\ntime",14:"Night\nvision",
 21:"Pain points change sharply by unit.\n\nBroad statements quickly mislead.\nSo we split infantry squads, artillery units, special forces, border guards and navy crews into five groups first.",
 13:"Chinese\nparts",12:"Video\nlinks",15:"Pilot\nworkload",18:"Unit\ncost",19:"Repair\ndelays"}})
add("ed060",{"status":"ok","title":"How will we proceed?",
 "note":"We break the market down before scoring because the same drone creates very different value and risk for a rifle squad, a gun battery or a ship at sea.",
 "t":{9:"😣\nPAIN POINTS\n\nWe list each group's main pains and score them to rank them.",
 6:"🎯\nGOAL\n\nFind the pains that matter most in military drones, and who feels them most.",
 7:"🏷️\nCATEGORIES\n\nWe split the market by user, because missions and needs differ a lot.",
 8:"👥\nSEGMENTS\n\nFor each user, we list the people who choose, fly, fix and pay for the drones."}})
SEG=[("INFANTRY SQUADS","Infantry squads","INFANTRY\nSQUADS","Small groups of soldiers on foot who fly cheap drones to see and strike just ahead","Small groups of soldiers on foot who fly cheap\ndrones to see and strike just ahead"),
("ARTILLERY UNITS","Artillery units","ARTILLERY\nUNITS","Gun and rocket batteries that use drones to find targets far away and to check every hit","Gun and rocket batteries that use drones to find\ntargets far away and to check every hit"),
("SPECIAL FORCES","Special forces","SPECIAL\nFORCES","Small elite teams on raids deep behind the lines that need quiet drones they can carry","Small elite teams on raids deep behind the lines\nthat need quiet drones they can carry"),
("BORDER GUARDS","Border guards","BORDER\nGUARDS","Patrols that watch long borders day and night and need drones that stay up for many hours","Patrols that watch long borders day and night and\nneed drones that stay up for many hours"),
("NAVY CREWS","Navy crews","NAVY\nCREWS","Ship crews that launch drones at sea to scout far ahead and to defend against attack drones","Ship crews that launch drones at sea to scout far\nahead and to defend against attack drones")]
add("ed061",{"status":"ok","title":"Which categories will we use?",
 "note":"We split the market into five types of military user. They differ enough in missions, range, budgets and how they buy to score their pain points separately.",
 "t":{7:SEG[0][2],9:SEG[1][2],11:SEG[2][2],13:SEG[3][2],15:SEG[4][2],6:SEG[0][3],8:SEG[1][3],10:SEG[2][3],12:SEG[3][3],14:SEG[4][3],17:"",16:""},"holes_ok":True})
ROLES=[
 [("SQUAD\nLEADERS","🧭","They need a drone that is ready in minutes and shows what waits behind the next tree line"),
  ("DRONE\nPILOTS","🎮","They need a drone that keeps flying when jammed and that they can learn in a few days"),
  ("SUPPLY\nTEAMS","📦","They need spare drones, batteries and parts at the front each week, not after months"),
  ("COMPANY\nCOMMANDERS","🎯","They need live video from every squad drone to plan the next move with their officers"),
  ("BUYING\nOFFICERS","💼","They need low prices per drone and makers that can deliver thousands every single month")],
 [("BATTERY\nCOMMANDERS","🎯","They need drones that find targets far away fast, so their guns fire before the enemy moves"),
  ("TARGETING\nTEAMS","📡","They need exact target positions and live video they can pass to the guns in a few seconds"),
  ("DRONE\nPILOTS","🎮","They need drones that fly far over enemy lines and come back through heavy jamming"),
  ("GUN\nCREWS","💥","They need drones that check each hit, so they waste fewer shells on targets already destroyed"),
  ("BUYING\nOFFICERS","💼","They need long range drones at a price they can lose every week without breaking the budget")],
 [("TEAM\nLEADERS","🧭","They need drones that scout a target quietly before the team moves in, by day and at night"),
  ("RECON\nTEAMS","🔍","They need small drones that fit in a pack and send clear video far behind enemy lines"),
  ("TECH\nSERGEANTS","🔧","They need drones they can fix and update in the field, with no help from the factory"),
  ("MISSION\nPLANNERS","📋","They need drones that work with allied units and with the radios that teams already carry"),
  ("SOF\nBUYERS","💰","They need to buy new drones in weeks, through fast contracts made for small special units")],
 [("PATROL\nTEAMS","🚶","They need drones that fly for hours along the border and warn them before anyone crosses"),
  ("WATCH\nCENTERS","🖥️","They need live video from many drones on one screen, so a few staff can watch a long border"),
  ("SECTOR\nCHIEFS","🏛️","They need drones that work in rain, wind and cold, every night of the year, without gaps"),
  ("TECH\nTEAMS","🛠️","They need drones that are easy to repair, with parts in stock and makers that answer fast"),
  ("BUDGET\nOFFICERS","💵","They need a low cost per hour of flight, because border budgets are far smaller than armies'")],
 [("SHIP\nCAPTAINS","🧭","They need drones that scout far ahead of the ship and spot threats before radar can see them"),
  ("DECK\nCREWS","👷","They need drones that take off and land on a moving deck, even in strong wind and high waves"),
  ("RADAR\nOPERATORS","📡","They need interceptor drones that bring down attack drones for far less than a missile"),
  ("REPAIR\nTEAMS","🔩","They need drones that resist salt water and can be fixed on board, far from any port"),
  ("NAVY\nBUYERS","💳","They need drones that fit the ship systems they have, without a costly refit in a dock")]]
PAINS=[
 ["They lose drones to jamming before seeing anything","They get only about 30 minutes from small batteries","They wait weeks for new drones and spare parts","They need days of training before a pilot is ready","They cannot share live video with other squads","They struggle to fly at night without thermals","They lose the video link behind hills and trees"],
 ["They need drones that fly 30 km or more past the line","They lose long range drones to jamming far away","They wait too long to pass targets to the guns","They waste shells when hits are not checked","They pay too much for drones they lose every week","They depend on GPS that the enemy jams easily","They lose drones to enemy air defense on the way"],
 ["They need quiet drones that the enemy cannot hear","They carry heavy packs and want very light drones","They fly deep behind lines where links fail first","They must fix and update drones far from any base","They need drones that work with allied radios","They wait months for drones through normal buying","They need good thermal cameras for night raids"],
 ["They need drones that stay up for 10 hours or more","They watch hundreds of kilometers with few staff","They fly in rain, wind and cold every single night","They pay a lot per hour of flight with big drones","They need to spot people and small drones at night","They must follow civil air rules near border towns","They wait weeks for repairs and spare parts"],
 ["They must launch and land drones on a moving deck","They need drones that scout far beyond the horizon","They pay $1M missiles to stop $50,000 attack drones","They need drones that resist salt water and wind","They must fit drones into old ship systems","They lose their links to drones far out at sea","They have little room on board to store drones"]]
ROWS=[
 [("Drones are lost to jamming before they see anything useful",[3,3,1,3,2],"CRITICAL"),("Small batteries give only about 30 minutes of flight time",[3,2,3,2,2],"CRITICAL"),("New drones and spare parts take weeks to reach the front",[2,2,3,2,3],"MAJOR"),("Pilots need days of training before they can fly in combat",[2,3,1,2,2],"MAJOR"),("Live drone video cannot be shared fast with other squads",[3,2,1,3,1],"HIGH"),("Night flights fail without good and affordable thermal cameras",[2,3,1,2,2],"HIGH"),("The video link drops behind hills, trees and buildings",[3,3,1,2,1],"HIGH")],
 [("Drones must fly 30 km or more past the front to find targets",[3,2,3,1,2],"CRITICAL"),("Long range drones are lost to jamming far over enemy lines",[3,3,3,2,2],"CRITICAL"),("Targets reach the guns too late, after the enemy has moved",[3,3,1,3,1],"MAJOR"),("Shells are wasted when nobody checks whether a hit landed",[2,2,1,3,2],"MAJOR"),("Drones lost every week cost too much for the unit budget",[2,1,2,1,3],"HIGH"),("GPS that the enemy jams sends drones off course or down",[2,3,3,1,1],"HIGH"),("Enemy air defense shoots drones down on the way to targets",[2,2,3,1,2],"HIGH")],
 [("Drones must be quiet enough that the enemy cannot hear them",[3,3,1,2,1],"CRITICAL"),("Heavy packs leave room only for very small and light drones",[2,3,1,2,2],"CRITICAL"),("Links fail first on missions deep behind the enemy lines",[3,3,2,3,1],"MAJOR"),("Drones must be fixed and updated far from any supply base",[1,2,3,1,2],"MAJOR"),("Drones must work with allied units and the radios they carry",[2,1,2,3,2],"HIGH"),("Normal buying takes months, too slow for special missions",[2,1,1,2,3],"HIGH"),("Night raids need good thermal cameras on very small drones",[3,3,1,2,1],"HIGH")],
 [("Drones must stay in the air for many hours to watch a border",[3,2,3,1,2],"CRITICAL"),("Few staff must watch hundreds of kilometers of border at once",[2,3,3,1,2],"CRITICAL"),("Drones must fly in rain, wind and cold every night of the year",[3,1,3,2,1],"MAJOR"),("Big surveillance drones cost a lot for every hour of flight",[1,1,2,1,3],"MAJOR"),("People and small drones are hard to spot on dark nights",[3,3,2,1,1],"HIGH"),("Civil air rules limit flights near towns and airports",[2,1,3,1,1],"HIGH"),("Repairs and spare parts take weeks to arrive at remote posts",[2,1,2,3,2],"HIGH")],
 [("Drones must take off and land on a deck that moves in waves",[2,3,1,2,2],"CRITICAL"),("Ships need drones that scout far beyond the horizon of radar",[3,1,3,1,2],"CRITICAL"),("Ships fire costly missiles at cheap attack drones to stop them",[3,1,3,1,3],"MAJOR"),("Salt water and strong wind wear drones out much faster at sea",[1,3,1,3,2],"MAJOR"),("Drones must fit into old ship systems without a costly refit",[2,1,2,2,3],"HIGH"),("Links to drones far out at sea drop when they fly too far",[2,2,3,1,1],"HIGH"),("Ships have very little room on board to store and fix drones",[2,3,1,3,2],"HIGH")]]
for k,(cap,name,_,_,intro) in enumerate(SEG,1):
    add(f"ed062-s{k}",{"status":"ok","t":{6:"PAIN POINTS",3:cap,5:intro}})
    R=ROLES[k-1]; t={27:cap}
    for (lab,ic,txt),kl,ki,kt in zip(R,[5,8,11,14,17],[20,21,22,23,24],[7,10,13,16,19]): t[kl]=lab; t[ki]=ic; t[kt]=txt
    add(f"ed063-s{k}",{"status":"ok","title":"Who needs military drones?","note":"We focus on the five groups inside these units that choose, fly, fix and pay for drones.","t":t})
    t={13:cap}; t.update({14+i:p for i,p in enumerate(PAINS[k-1])})
    add(f"ed064-s{k}",{"status":"ok","title":"What are these customers' strongest pain points?","note":"We prioritized problems that recur in army reports, think tank studies, company news and reporting from the front.","t":t})
    add(f"ed065-s{k}",{"status":"ok","title":"Which pains deserve attention first?","subtitle":name,"icons":[r[1] for r in R],
      "rows":[{"pain":p,"s":s,"p":pr} for p,s,pr in ROWS[k-1]],
      "note":["Every stakeholder is different, and this table is a simplified view based on reports and studies","It gives a starting point, not a checklist, so priorities should be checked with real units"]})
open("/home/claude/nmp-decks/decks/military-drones/research/55-military-drones-deck-04-pain-points-results-research-2026-12-01.md","w").write("\n".join(out))
