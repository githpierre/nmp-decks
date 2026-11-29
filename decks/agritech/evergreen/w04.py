import yaml
out=["# AgriTech, chapter 04 Pain points (evergreen, written by Claude, 29 Nov 2026)\n"]
def add(i,d):
    out.append(f"### {i}\n```yaml\n"+yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=1000)+"```\n")

add("ed054",{"status":"ok","title":"What are the pain points of yesterday vs. today?",
 "note":"We grouped the market into phases: early GPS farming, the funding boom, the reset after it and today's push for fast returns. We used USDA data, filings and farm surveys.",
 "t":{6:"2000 - 2019\nGPS steering and new seeds spread on big farms, but most sensors and farm apps stayed costly pilots that few farmers renewed",
 7:"2020 - 2021\nFood and farm startups raised record sums, and investors poured money into indoor farms, robots and farm data platforms",
 8:"2022 - 2024\nEnergy costs and high rates hit, indoor farms went bankrupt one after another, and funding fell as farmers kept their cash",
 9:"TODAY\nFarm income is falling, inputs stay costly and labor is short, so farmers buy only the tools that pay back within one season",
 10:"?\nFarmers will need tools that cut costs in the first season, fit the machines they own and come with local service and repair"}})
add("ed055",{"status":"ok","title":"Which old problems are now behind us?",
 "note":"We treat these as problems that new products have removed for many farms. They do not mean that every farm has adopted these tools yet.",
 "t":{5:"Weeds had to be sprayed over the whole field at the same dose",7:"Ecorobotix sprayers now treat each plant one by one and cut crop chemical use by up to 95%",
 8:"Moving cattle to new grass needed fences, dogs and a full day",10:"Halter's solar collars now guide herds by phone, with one million collars sold to date",
 11:"Organic vegetable growers had to pay big crews to pull weeds by hand",13:"Carbon Robotics' LaserWeeder now kills weeds with lasers for more than 100 growers",
 14:"Spraying large fields from the air needed a pilot and a plane",16:"The FAA now lets one Hylio operator fly a swarm of large spray drones at the same time",
 17:"Precision tools only worked on a single brand of tractor or sprayer",19:"PTx Trimble now sells guidance and spraying tools that fit mixed fleets of machines",
 20:"Corn needed heavy doses of synthetic nitrogen every spring",22:"Pivot Bio's microbes now replace about 33 pounds of nitrogen fertilizer per acre of corn"}})
add("ed056",{"status":"ok","title":"What problems do all players face?","page":"1/2",
 "note":"We kept the problems that come back in USDA, GAO and farm survey reviews. We skipped generic startup issues and focused on building farm tools.",
 "t":{25:"Fields change\nevery season",23:"You need many\nfield trials",8:"Farms mix many\nmachine brands",6:"You need open\nlinks",
 29:"Each crop needs\nits own model",27:"You need crop\nby crop data",12:"Rural areas have\nweak signal",10:"You need offline\nmodes",
 33:"Machines break\nat harvest",31:"You need local\nrepair",16:"Farmers have\nlittle time",14:"You need simple\ntools",
 37:"New traits need\napprovals",35:"You need years\nof trials",20:"Weather wipes\nout results",18:"You need robust\nproof"}})
add("ed057",{"status":"ok","title":"What problems do all players face?","page":"2/2",
 "note":"We separated the problems of building tools from those of selling them. The second set matters once a tool works, because farm income, dealers, proof and rivals still decide who wins.",
 "t":{25:"Farm income\nis falling",23:"You need cheaper\noffers",8:"Trials take two\nfull seasons",6:"You need patient\ncash",
 29:"Dealers control\nthe sale",27:"You need strong\nchannels",12:"Farmers want proof\nof payback",10:"You need field\nresults",
 33:"Big brands bundle\ntheir tools",31:"You need a clear\nedge",16:"Investors want\nprofits",14:"You need early\nrevenue",
 37:"Tools go unused\nafter year one",35:"You need daily\nusers",20:"Big groups buy\nthe leaders",18:"You need strong\npartners"}})
add("ed059",{"status":"ok","title":"Which problems are startups going after?",
 "t":{16:"Slow\nROI",11:"Labor\nshortage",14:"Low\nuse",
 21:"Pain points change sharply by farm.\n\nBroad statements quickly mislead.\nSo we split crop farms, specialty growers, livestock farms, smallholders and agribusiness into five groups first.",
 13:"Input\ncosts",12:"Falling\nincome",15:"Water\nstress",18:"Crop\ndisease",19:"Weak\nsignal"}})
add("ed060",{"status":"ok","title":"How will we proceed?",
 "note":"We break the market down before scoring because the same tool creates very different value and risk for a corn grower, a rancher or a smallholder.",
 "t":{9:"😣\nPAIN POINTS\n\nWe list each group's main pains and score them to rank them.",
 6:"🎯\nGOAL\n\nFind the pains that matter most in AgriTech, and who feels them most.",
 7:"🏷️\nCATEGORIES\n\nWe split the market by buyer, because who pays and what they need differ.",
 8:"👥\nSEGMENTS\n\nFor each buyer, we list the people who decide, pay, use and check the tools."}})
SEG=[("ROW-CROP FARMERS","Row-crop farmers","ROW-CROP\nFARMERS","Large farms that grow corn, soy, wheat or cotton and buy seeds, inputs and machines","Large farms that grow corn, soy, wheat or cotton\nand buy seeds, inputs and machines"),
("SPECIALTY CROP GROWERS","Specialty crop growers","SPECIALTY CROP\nGROWERS","Fruit, vegetable, nut and wine growers who need many hands and a lot of water","Fruit, vegetable, nut and wine growers who\nneed many hands and a lot of water"),
("LIVESTOCK AND DAIRY FARMERS","Livestock and dairy farmers","LIVESTOCK AND\nDAIRY FARMERS","Ranchers and dairy farmers who raise cattle, pigs, poultry or fish for a living","Ranchers and dairy farmers who raise cattle,\npigs, poultry or fish for a living"),
("SMALLHOLDER FARMERS","Smallholder farmers","SMALLHOLDER\nFARMERS","Small family farms, mostly in Asia, Africa and Latin America, that sell their crops locally","Small family farms in Asia, Africa and Latin\nAmerica that sell their crops locally"),
("AGRIBUSINESS AND CO-OPS","Agribusiness and co-ops","AGRIBUSINESS\nAND CO-OPS","Input makers, dealers, co-ops and greenhouse groups that serve or run many farms","Input makers, dealers, co-ops and greenhouse\ngroups that serve or run many farms")]
add("ed061",{"status":"ok","title":"Which categories will we use?",
 "note":"We split the market into five types of buyer. They differ enough in who pays, what proof they need and how they buy to score their pain points separately.",
 "t":{7:SEG[0][2],9:SEG[1][2],11:SEG[2][2],13:SEG[3][2],15:SEG[4][2],6:SEG[0][3],8:SEG[1][3],10:SEG[2][3],12:SEG[3][3],14:SEG[4][3],17:"",16:""},"holes_ok":True})
ROLES=[
 [("FARM\nOWNERS","💰","They need every new tool to pay back within one season while farm income keeps falling"),
  ("MACHINE\nOPERATORS","⚙️","They need guidance and spray tools that are simple to run during long days at planting"),
  ("CROP\nADVISERS","🌱","They need field data they trust before they tell a farmer to change seed, spray or dose"),
  ("FARM\nLENDERS","🏦","They need clear farm numbers to judge each loan when prices and yields keep moving"),
  ("EQUIPMENT\nDEALERS","🔧","They need machines they can service fast, because a breakdown at harvest costs a season")],
 [("GROWER\nOWNERS","🍎","They need to cut hand labor costs and still harvest on time when crews are hard to find"),
  ("FIELD\nMANAGERS","👷","They need robots and sprayers that work between rows of fruit trees, vines and vegetables"),
  ("IRRIGATION\nLEADS","💧","They need to water each block of crops exactly, as droughts and water limits grow"),
  ("QUALITY\nTEAMS","🔍","They need to check sugar, size and residues before fruit and vegetables leave the farm"),
  ("BUYERS AND\nPACKERS","🛒","They need steady volumes of produce and proof of how each crop was grown and sprayed")],
 [("RANCH\nOWNERS","💰","They need to cut labor and feed costs per animal while keeping their herd healthy and growing"),
  ("HERD\nMANAGERS","🔋","They need to know where each animal is and which one is sick before the vet has to come"),
  ("FARM\nVETS","🩺","They need early alerts and better vaccines to stop disease spreading through a whole herd"),
  ("FEED\nADVISERS","🧪","They need feed tools that raise milk or weight gain and cut methane from each animal"),
  ("DAIRY\nBUYERS","🤝","They need milk and meat with clear records on animal welfare, health and emissions")],
 [("FAMILY\nFARMERS","🌱","They need better seeds and inputs at a price they can pay before the harvest comes in"),
  ("FIELD\nAGENTS","📱","They need phone tools to advise hundreds of farmers spread across many distant villages"),
  ("RURAL\nLENDERS","🏦","They need farm data to lend to farmers who have no credit history and no land title"),
  ("INPUT\nRETAILERS","🛒","They need to stock the right seeds and inputs for each village and each new season"),
  ("FARM\nMINISTRIES","📋","They need digital farmer IDs and land records to send subsidies to the right farmers")],
 [("INPUT\nMAKERS","🧪","They need new seeds, microbes and sprays that pass approvals and win farmers each season"),
  ("FARM\nDEALERS","🔧","They need tools that fit the brands they sell and come with parts, training and support"),
  ("CO-OP\nLEADERS","🤝","They need services that help their members cut costs and keep buying through the co-op"),
  ("GREENHOUSE\nGROUPS","🏭","They need AI and climate control that grow more per square meter with much less energy"),
  ("DATA\nTEAMS","📊","They need farm data from many machines and apps to flow into one single shared system")]]
PAINS=[
 ["They see farm income fall while input costs stay high","They pay a lot for seed, fertilizer and crop sprays","They cannot hire enough skilled machine operators","They find that tools from different brands do not link","They need proof that a tool pays back in one season","They lose crops to drought, floods and new weeds","They wait for repairs when machines break at harvest"],
 ["They cannot find enough workers for picking and weeding","They see labor costs rise faster than crop prices","They face tighter limits on water for irrigation","They lose fruit to pests, disease and late frosts","They must meet residue limits set by buyers","They find most robots too costly for smaller blocks","They need tools that fit trees, vines and rows"],
 ["They spend long days moving and checking animals","They pay more for feed, fuel and fencing each year","They spot sick animals too late to save the herd","They lose animals to disease outbreaks and heat","They face new rules on methane and animal welfare","They find weak signal across their remote pastures","They need staff who know how to use new tools"],
 ["They earn too little to pay for new seeds and inputs","They cannot get loans without any credit history","They get little advice on what to plant and when","They sell their crops at low prices to middlemen","They lose harvests to drought and crop disease","They own phones but have weak data signal in fields","They find fake seeds and inputs in local shops"],
 ["They spend years and millions to get new traits approved","They see farmers cut spending when income falls","They must train dealers to sell and service tools","They find farm data spread over many apps and tools","They face high energy costs in greenhouses","They must prove results across many farms and crops","They see big brands bundle tools with their machines"]]
ROWS=[
 [("Farm income is falling while input costs stay high",[3,1,1,3,2],"CRITICAL"),("Seed, fertilizer and crop sprays cost a lot every season",[3,1,3,2,1],"CRITICAL"),("Farms cannot hire enough skilled machine operators",[3,3,1,1,2],"MAJOR"),("Tools from different machine brands often do not link",[2,3,2,1,3],"HIGH"),("Farmers need proof that a tool pays back in one season",[3,1,3,3,2],"CRITICAL"),("Drought, floods and new weeds keep cutting yields",[3,2,3,3,1],"MAJOR"),("Repairs take too long when machines break at harvest",[3,3,1,1,3],"HIGH")],
 [("Growers cannot find enough workers to pick and weed",[3,3,1,1,2],"CRITICAL"),("Labor costs rise faster than the prices of crops",[3,2,1,1,2],"CRITICAL"),("Water for irrigation faces tighter limits every year",[3,2,3,1,1],"MAJOR"),("Pests, disease and late frosts destroy part of the crop",[3,3,1,3,3],"MAJOR"),("Buyers set strict limits on spray residues on produce",[2,2,1,3,3],"HIGH"),("Most robots are still too costly for smaller orchards",[3,2,1,1,1],"MAJOR"),("Tools must fit trees, vines and narrow rows of crops",[2,3,2,1,1],"HIGH")],
 [("Moving and checking animals takes long days of work",[3,3,1,1,1],"CRITICAL"),("Feed, fuel and fencing cost more and more each year",[3,2,1,3,1],"MAJOR"),("Sick animals are spotted too late to protect the herd",[3,3,3,1,2],"CRITICAL"),("Disease outbreaks and heat waves kill or weaken animals",[3,3,3,2,2],"MAJOR"),("New rules on methane and welfare add costs and records",[2,1,2,3,3],"HIGH"),("Remote pastures have weak or no mobile signal at all",[2,3,1,1,1],"HIGH"),("Few staff are trained to use new farm technology",[2,3,1,1,1],"MAJOR")],
 [("Farmers earn too little to pay for new seeds and inputs",[3,2,2,3,2],"CRITICAL"),("Loans are hard to get without any credit history",[3,1,3,1,2],"CRITICAL"),("Farmers get little advice on what to plant and when",[3,3,1,2,2],"MAJOR"),("Middlemen buy crops at low prices after the harvest",[3,1,2,1,2],"MAJOR"),("Drought and crop disease can wipe out a whole harvest",[3,3,3,2,3],"CRITICAL"),("Mobile data signal is weak or missing in most rural fields",[2,3,1,1,1],"HIGH"),("Fake seeds and inputs are sold in many local shops",[3,2,1,3,3],"HIGH")],
 [("New traits take years and millions to get approved",[3,1,1,1,1],"CRITICAL"),("Farmers cut spending on new tools when income falls",[3,3,3,1,1],"CRITICAL"),("Dealers must be trained to sell and service new tools",[2,3,1,1,1],"MAJOR"),("Farm data sits in many apps that do not talk together",[2,2,2,1,3],"HIGH"),("Greenhouses face high energy bills for light and heat",[1,1,1,3,1],"MAJOR"),("Results must be proven across many farms and crops",[3,2,3,2,3],"MAJOR"),("Big brands bundle their own tools with their machines",[2,3,2,1,2],"HIGH")]]
for k,(cap,name,_,_,intro) in enumerate(SEG,1):
    add(f"ed062-s{k}",{"status":"ok","t":{6:"PAIN POINTS",3:cap,5:intro}})
    R=ROLES[k-1]; t={27:cap}
    for (lab,ic,txt),kl,ki,kt in zip(R,[5,8,11,14,17],[20,21,22,23,24],[7,10,13,16,19]): t[kl]=lab; t[ki]=ic; t[kt]=txt
    add(f"ed063-s{k}",{"status":"ok","title":"Who needs AgriTech?","note":"We focus on the five groups inside these buyers that choose, pay for, use and check farm tools.","t":t})
    t={13:cap}; t.update({14+i:p for i,p in enumerate(PAINS[k-1])})
    add(f"ed064-s{k}",{"status":"ok","title":"What are these customers' strongest pain points?","note":"We prioritized problems that recur in USDA data, farmer surveys, company results and field studies on farm tools.","t":t})
    add(f"ed065-s{k}",{"status":"ok","title":"Which pains deserve attention first?","subtitle":name,"icons":[r[1] for r in R],
      "rows":[{"pain":p,"s":s,"p":pr} for p,s,pr in ROWS[k-1]],
      "note":["Every stakeholder is different, and this table is a simplified view based on reports and studies","It gives a starting point, not a checklist, so priorities should be checked with real buyers"]})
open("/home/claude/nmp-decks/decks/agritech/research/36-agritech-deck-04-pain-points-results-research-2026-11-29.md","w").write("\n".join(out))
