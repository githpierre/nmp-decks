import yaml
out=["# Space economy, chapter 04 Pain points (evergreen, written by Claude, 1 Dec 2026)\n"]
def add(i,d):
    out.append(f"### {i}\n```yaml\n"+yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=1000)+"```\n")


add("ed054",{"status":"ok","title":"What are the pain points of yesterday vs. today?",
 "note":"We grouped the market into phases: the era of state rockets, the first reusable boosters, the constellation wave and today's scale-up. We used filings, contracts and company news.",
 "t":{6:"2000 - 2014\nOnly governments could afford launches, satellites took years to build, and private buyers had almost no way to reach orbit",
 7:"2015 - 2020\nReusable boosters cut launch costs, but small satellites still waited months for a ride and few buyers trusted young suppliers",
 8:"2021 - 2024\nSPAC listings funded many firms, but several ran out of cash as launches slipped and paying customers came slower than planned",
 9:"TODAY\nLaunch and satellite data sell at scale, but one launcher dominates, orbits get crowded and spectrum approvals still take years",
 10:"?\nBuyers will need more launchers, safer orbits and services like stations and orbital factories that pay their own way"}})
add("ed055",{"status":"ok","title":"Which old problems are now behind us?",
 "note":"We treat these as problems that new products have removed for many buyers. They do not mean that every operator or agency now uses these services.",
 "t":{5:"Every rocket was thrown away after a single launch to orbit",7:"Reusable Falcon 9 boosters now fly again in routine service, some more than twenty times",
 8:"A small satellite had to book a whole rocket to reach orbit",10:"Shared rides now sell 50 kg to orbit for about $350K, so small teams can fly, says SpaceX",
 11:"Each satellite had to be designed from scratch for one mission",13:"Apex and K2 Space now sell standard platforms that ship in weeks or months, not years",
 14:"Each operator had to build its own ground stations worldwide",16:"Northwood now sells shared antenna time on a network of six sites on two continents",
 17:"Data from orbit had to wait for a pass over a ground station",19:"Kepler opened a laser relay service in 2026 that moves data between satellites in orbit",
 20:"Landing on the Moon was a feat that only nations could achieve",22:"Firefly landed Blue Ghost in 2025 and ran all ten NASA instruments on the Moon"}})
add("ed056",{"status":"ok","title":"What problems do all players face?","page":"1/2",
 "note":"We kept the problems that come back in filings, contracts and agency reports. We skipped generic startup issues and focused on building and running space businesses.",
 "t":{25:"Launch slots\nare scarce",23:"You need backup\nlaunchers",8:"Orbits get\ncrowded",6:"You need debris\ntracking",
 29:"Spectrum takes\nyears",27:"You need early\nfilings",12:"Broken craft\ncannot be fixed",10:"You need tested\nhardware",
 33:"Factories are\nslow to scale",31:"You need standard\nplatforms",16:"Ground links\nare costly",14:"You need shared\nnetworks",
 37:"Data arrives\ntoo late",35:"You need relays\nand fast links",20:"Insurance\ncosts a lot",18:"You need a flight\nrecord"}})
add("ed057",{"status":"ok","title":"What problems do all players face?","page":"2/2",
 "note":"We separated the problems of building and flying from those of selling. The second set matters once a satellite works, because buyers, prices, rivals and investors still decide who wins.",
 "t":{25:"Few buyers pay\nmost bills",23:"You need many\nclients",8:"SpaceX competes\neverywhere",6:"You need a clear\nniche",
 29:"Prices keep\nfalling",27:"You need high\nvalue services",12:"Budgets change\nwith politics",10:"You need private\nbuyers too",
 33:"Engineers are\nhard to hire",31:"You need a\ntalent pool",16:"Payback takes\nyears",14:"You need patient\ninvestors",
 37:"Delays burn\ncash",35:"You need a cash\nbuffer",20:"Investors want\nrevenue",18:"You need signed\ncontracts"}})
add("ed059",{"status":"ok","title":"Which problems are startups going after?",
 "t":{16:"Launch\naccess",11:"Build\ntime",14:"Ground\nlinks",
 21:"Pain points change sharply by buyer.\n\nBroad statements quickly mislead.\nSo we split satellite operators, defense agencies, startups, telecom firms and data buyers into five groups first.",
 13:"Orbit\nsafety",12:"Data\ndelays",15:"Orbit\ntransfer",18:"Phone\ncoverage",19:"Clear\nanswers"}})
add("ed060",{"status":"ok","title":"How will we proceed?",
 "note":"We break the market down before scoring because the same satellite creates very different value and risk for an operator, a defense agency or an insurer buying data.",
 "t":{9:"😣\nPAIN POINTS\n\nWe list each group's main pains and score them to rank them.",
 6:"🎯\nGOAL\n\nFind the pains that matter most in the space economy, and who feels them most.",
 7:"🏷️\nCATEGORIES\n\nWe split the market by buyer, because who pays and what they need differ.",
 8:"👥\nSEGMENTS\n\nFor each buyer, we list the people who decide, pay, use and check the products."}})
SEG=[("SATELLITE OPERATORS","Satellite operators","SATELLITE\nOPERATORS","Companies that own satellite fleets and buy launches, parts, ground time and insurance","Companies that own satellite fleets and buy\nlaunches, parts, ground time and insurance"),
("DEFENSE AGENCIES","Defense agencies","DEFENSE\nAGENCIES","Militaries and spy agencies that buy satellites, images, launches and secure links","Militaries and spy agencies that buy satellites,\nimages, launches and secure links"),
("SPACE STARTUPS","Space startups","SPACE\nSTARTUPS","Young space companies that buy rides, parts and ground links before their first sales","Young space companies that buy rides, parts and\nground links before their first sales"),
("TELECOM FIRMS","Telecom firms","TELECOM\nFIRMS","Phone and internet groups that resell satellite links to fill gaps in their networks","Phone and internet groups that resell satellite\nlinks to fill gaps in their networks"),
("DATA BUYERS","Data buyers","DATA\nBUYERS","Insurers, farms, banks and energy firms that pay for answers drawn from satellite data","Insurers, farms, banks and energy firms that pay\nfor answers drawn from satellite data")]
add("ed061",{"status":"ok","title":"Which categories will we use?",
 "note":"We split the market into five types of buyer. They differ enough in budget, scale, proof needed and how they buy to score their pain points separately.",
 "t":{7:SEG[0][2],9:SEG[1][2],11:SEG[2][2],13:SEG[3][2],15:SEG[4][2],6:SEG[0][3],8:SEG[1][3],10:SEG[2][3],12:SEG[3][3],14:SEG[4][3],17:"",16:""},"holes_ok":True})
ROLES=[
 [("FLEET\nMANAGERS","🛰️","They need every satellite to stay healthy and in the right orbit for its whole planned life"),
  ("MISSION\nPLANNERS","🧭","They need launch slots that match the orbit, date and mass of each new satellite they fly"),
  ("GROUND\nTEAMS","📡","They need enough antenna time to send commands and download all data at each pass"),
  ("FINANCE\nCHIEFS","💰","They need each satellite to earn back its cost of building, launch and insurance in time"),
  ("SPECTRUM\nLAWYERS","⚖️","They need radio rights secured in every country before the satellites start to sell")],
 [("PROGRAM\nOFFICERS","🛡️","They need whole fleets delivered on time and on budget, under strict military security rules"),
  ("INTEL\nANALYSTS","🔍","They need fresh images and signals at any hour, in any weather, with no gaps in coverage"),
  ("BUYING\nOFFICES","📋","They need several qualified suppliers so no program depends on a single company"),
  ("CYBER\nTEAMS","🔒","They need every radio link and ground site protected from jamming, spoofing and hacking"),
  ("SPACE\nCOMMANDERS","⭐","They need satellites that can move, survive attacks and be replaced quickly if lost")],
 [("STARTUP\nFOUNDERS","🚀","They need to reach orbit and show a working product to buyers before their cash runs out"),
  ("SPACE\nENGINEERS","🔧","They need reliable parts and test sites to qualify all their hardware before each flight"),
  ("OPERATIONS\nLEADS","📡","They need ground time and flight software without building a network of their own"),
  ("SALES\nLEADS","📈","They need a first paying buyer, often a government, to prove that the product sells"),
  ("STARTUP\nINVESTORS","💰","They need proof of flight and signed contracts before they fund the next round of cash")],
 [("NETWORK\nPLANNERS","🗺️","They need satellite links to cover the remote areas where building towers does not pay off"),
  ("PRODUCT\nMANAGERS","📱","They need plans that work on the ordinary phones of clients, with no new device to buy"),
  ("SPECTRUM\nTEAMS","📶","They need to share their radio bands with satellites without any harmful interference"),
  ("PARTNER\nMANAGERS","🤝","They need fair revenue splits with satellite firms that may also sell to clients direct"),
  ("CUSTOMER\nSERVICE","🎧","They need clear rules on what satellite links can do, so clients are not let down")],
 [("RISK\nANALYSTS","📊","They need fresh images after a flood or a fire to measure the damage and settle claims fast"),
  ("FARM\nADVISERS","🌱","They need regular views of each field to spot stress in the crops well before the harvest"),
  ("ENERGY\nTEAMS","⚡","They need to watch pipelines, mines and power lines across very large distances"),
  ("DATA\nSCIENTISTS","🧮","They need clean, ready-to-use satellite data that fits their own tools and their models"),
  ("BUDGET\nOWNERS","💵","They need answers worth the price, not raw images that someone on staff must still read")]]
PAINS=[
 ["They wait months for a launch slot in the right orbit","They depend on SpaceX for most of their launches","They cannot repair a satellite once it is in orbit","They pay high insurance after launch failures","They must dodge debris in ever more crowded orbits","They wait years for spectrum rights in each country","They pay for ground stations they barely use"],
 ["They wait years for fleets from a few big contractors","They need images at night and through the clouds","They must protect links from jamming and hacking","They rely too much on a single launch provider","They need satellites that can move and survive attacks","They struggle to buy fast from young companies","They need data shared quickly with their allies"],
 ["They burn cash for years before the first sale","They depend on a ride that can slip by many months","They struggle to qualify parts for space at low cost","They need a first buyer that trusts a new company","They lack ground time and flight software of their own","They must win spectrum rights with few lawyers","They face SpaceX as a rival in many of their niches"],
 ["They cannot cover remote areas with towers at a profit","They need plans that work on all ordinary phones","They must share radio bands with satellite firms","They fear satellite firms will sell to clients directly","They need fair splits of the revenue with partners","They see slow speeds on early phone links to space","They wait for regulators to approve each new service"],
 ["They get raw images when they need clear answers","They need fresh images right after each disaster","They cannot see through clouds with optical images","They struggle to fit satellite data into their tools","They find prices hard to compare between suppliers","They need a long archive to see how places change","They lack staff who know how to read satellite data"]]
ROWS=[
 [("Launch slots in the right orbit are scarce and often slip by months",[3,3,1,3,1],"CRITICAL"),("Most launches depend on one provider, so a halt hits every client",[3,2,1,3,1],"CRITICAL"),("A satellite that breaks in orbit can rarely be repaired or replaced",[3,1,2,3,1],"MAJOR"),("Insurance after launch failures adds a heavy cost to every mission",[1,1,1,3,1],"HIGH"),("Debris in crowded orbits forces more moves and shortens their lives",[3,2,2,2,1],"MAJOR"),("Spectrum rights take years to secure in each country of service",[1,1,1,2,3],"HIGH"),("Ground stations sit idle most of the day but cost a lot to run",[1,1,3,2,1],"HIGH")],
 [("Big fleets take years to arrive from a few large contractors",[3,2,3,1,3],"CRITICAL"),("Images must come at night and through the clouds, with no gaps",[2,3,1,1,3],"CRITICAL"),("Links and ground sites must resist jamming, spoofing and hacking",[2,2,1,3,3],"MAJOR"),("Too many programs rely on one single launch provider",[3,1,3,1,3],"MAJOR"),("Satellites must be able to move, survive attacks and be replaced",[2,1,2,2,3],"HIGH"),("Buying rules make it slow to sign deals with young companies",[3,1,3,1,2],"HIGH"),("Data must be shared quickly and safely with allied countries",[2,3,2,3,2],"HIGH")],
 [("Startups burn cash for years before they make their first sale",[3,1,1,2,3],"CRITICAL"),("A delayed ride to orbit can push back the whole business plan",[3,2,3,2,3],"CRITICAL"),("Qualifying parts for space is slow and costly for small teams",[2,3,1,1,2],"MAJOR"),("Winning a first buyer is hard without a record of flights",[3,1,1,3,3],"MAJOR"),("Building ground links and flight software in house takes too long",[2,2,3,1,1],"HIGH"),("Spectrum rights need lawyers and years that startups lack",[2,1,2,2,2],"HIGH"),("SpaceX competes in launch, internet and more of their niches",[3,1,1,3,3],"HIGH")],
 [("Towers cannot cover remote areas at a profit for the operator",[3,1,1,2,1],"CRITICAL"),("Plans must work on ordinary phones, with no extra device",[2,3,2,1,3],"CRITICAL"),("Radio bands must be shared with satellites without interference",[2,2,3,1,1],"MAJOR"),("Satellite firms may sell directly to the operator's own clients",[3,3,1,3,1],"MAJOR"),("Revenue splits with satellite partners are hard to agree on",[2,2,1,3,1],"HIGH"),("Early phone links to satellites only carry texts and light data",[2,3,1,1,3],"HIGH"),("Regulators must approve each new satellite service country by country",[2,2,3,2,2],"HIGH")],
 [("Raw images arrive when buyers need a clear answer to a question",[3,2,2,3,3],"CRITICAL"),("Fresh images are needed within hours after a flood or a fire",[3,1,2,1,2],"CRITICAL"),("Optical satellites cannot see through clouds or at night",[3,3,3,1,1],"MAJOR"),("Satellite data is hard to plug into the tools buyers already use",[1,2,2,3,2],"MAJOR"),("Prices are hard to compare because each supplier sells differently",[2,1,1,1,3],"HIGH"),("A long archive is needed to see how each place has changed",[2,3,3,2,1],"HIGH"),("Few staff know how to read satellite data and trust the results",[2,2,2,3,2],"HIGH")]]
for k,(cap,name,_,_,intro) in enumerate(SEG,1):
    add(f"ed062-s{k}",{"status":"ok","t":{6:"PAIN POINTS",3:cap,5:intro}})
    R=ROLES[k-1]; t={27:cap}
    for (lab,ic,txt),kl,ki,kt in zip(R,[5,8,11,14,17],[20,21,22,23,24],[7,10,13,16,19]): t[kl]=lab; t[ki]=ic; t[kt]=txt
    add(f"ed063-s{k}",{"status":"ok","title":"Who needs the space economy?","note":"We focus on the five groups inside these buyers that choose, pay for, use and check space products.","t":t})
    t={13:cap}; t.update({14+i:p for i,p in enumerate(PAINS[k-1])})
    add(f"ed064-s{k}",{"status":"ok","title":"What are these customers' strongest pain points?","note":"We prioritized problems that recur in filings, contracts, company news and reports on the space economy.","t":t})
    add(f"ed065-s{k}",{"status":"ok","title":"Which pains deserve attention first?","subtitle":name,"icons":[r[1] for r in R],
      "rows":[{"pain":p,"s":s,"p":pr} for p,s,pr in ROWS[k-1]],
      "note":["Every stakeholder is different, and this table is a simplified view based on reports and studies","It gives a starting point, not a checklist, so priorities should be checked with real buyers"]})
open("/home/claude/nmp-decks/decks/space-economy/research/18-space-economy-deck-04-pain-points-results-research-2026-12-01.md","w").write("\n".join(out))
