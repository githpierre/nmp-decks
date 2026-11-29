import yaml
out=["# AgriTech, chapter 06 Value creation (evergreen, written by Claude, 29 Nov 2026)\n"]
def add(i,d): out.append(f"### {i}\n```yaml\n"+yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=1000)+"```\n")
L={7:"GPS STEERING",9:"YIELD MAPS",11:"FARM APPS",13:"DRONE MAPS",15:"WEATHER DATA",17:"BASIC SENSORS",19:"GENERIC SPRAYS",21:"CHATBOTS"}
add("ed101",{"status":"ok","title":"What's commoditized today in the market?",
 "note":"We identified tools that are now broadly available and offered by many companies. They remain necessary, but value is shifting to field proof, plant-level precision, new biology and local service.",
 "t":{**L,6:"Tractors that steer themselves along rows with GPS, standard on big machines",8:"Maps of how much each part of a field yielded, made by most new combines",
 10:"Simple apps to log fields, sprays and harvests, often given away for free",12:"Photos of fields taken by small drones that anyone can buy and fly in a day",
 14:"Local weather forecasts and rain alerts, free on any phone in most farm regions",16:"Simple soil moisture probes sold by dozens of makers at falling prices",
 18:"Crop sprays whose patents have expired and that many factories now make",20:"General AI chatbots that answer farm questions for free, at any hour"}})
add("ed102",{"status":"ok","title":"Why has it become commoditized?",
 "note":"We see commoditization where tools are easy to copy, bundled by big machine makers or built on free data. New value therefore comes from tools that prove payback and fit how farms already work.",
 "t":{**L,6:"Because Deere, CNH and AGCO all fit GPS guidance on their machines",8:"Because yield monitors come built into nearly every new combine",
 10:"Because dealers and input firms give these apps away to keep clients",12:"Because DJI and many others sell cheap drones with mapping apps",
 14:"Because satellites and public weather services share the data for free",16:"Because the parts are cheap and many makers build the same probe",
 18:"Because the patents ran out and factories in China and India copy them",20:"Because big AI firms give their chatbots away to win new users"}})
add("ed103",{"status":"ok","title":"Where is value created today?","page":"1/2",
 "note":"We derived these elements from the companies that won paying farms, funding and deals, and from recent field studies. The strongest value today sits in tools that prove payback in one season.",
 "t":{9:"PROOF OF\nPAYBACK",7:"Field results that show a tool cuts costs or raises yield, which farmers ask for before they buy",
 12:"PLANT-LEVEL\nPRECISION",10:"Cameras and robots that treat each plant one by one, so farms spray and weed far less",
 17:"NEW\nBIOLOGY",15:"Gene-edited seeds and microbes that cut fertilizer needs or resist drought and disease"}})
add("ed104",{"status":"ok","title":"Where is value created today?","page":"2/2",
 "note":"We derived these elements from recent funding rounds, results and deals. Value is increasingly created by tools that fit any fleet, local service, and data that improves over many seasons.",
 "t":{9:"MIXED\nFLEET FIT",7:"Tools that work on any brand of tractor, so farmers do not have to replace their fleet",
 12:"LOCAL\nSERVICE",10:"Dealers and teams who repair machines fast, because a breakdown at harvest costs a season",
 17:"YEARS OF\nFIELD DATA",15:"Data from many seasons and farms that makes each new recommendation more accurate"}})
S=[("INPUTS AND GENETICS","Inputs and genetics","Seeds, gene editing, microbes and crop protection that make crops grow better",
 [("CORN\nGROWERS","They are farmers who spend heavily on nitrogen fertilizer every spring and want to cut that bill without losing yield"),
  ("SEED\nCOMPANIES","They are seed firms that license new traits from startups to sell crops that resist drought, pests and disease"),
  ("TROPICAL\nGROWERS","They are banana and rice growers who lose harvests to disease and need crops that resist it and keep longer"),
  ("ORGANIC\nFARMS","They are organic farms that cannot use synthetic sprays and need biological products that protect their crops"),
  ("INPUT\nDEALERS","They are dealers and co-ops that sell seeds and inputs each season and need new products that bring farmers back")],
 "A corn grower treats seed with a nitrogen-fixing microbe at planting. The crop gets part of its nitrogen from the microbe, the farmer buys less fertilizer, and the yield holds, so the next spring the grower orders it again for more acres.",
 "The farmer tries a new biological that worked in a trial far away. A dry spring changes the results, the yield gain does not show up on the farm, and the farmer goes back to the usual fertilizer and stops trusting new products.",
 {9:"🔍\nA farmer tests a new seed or microbe",7:"🌱\nIt is applied on part of the farm",6:"📊\nThe yield is compared field by field",8:"💳\nThe farmer pays for the next season",13:"🔁\nMore acres switch every season",11:"🤝\nDealers and neighbors hear of it",10:"📈\nNew strains improve with field data",12:"✅\nThe farm uses less fertilizer"}),
("FARM ROBOTICS","Farm robotics","Robots, drones and self-driving machines that weed, spray and harvest fields",
 [("VEGETABLE\nGROWERS","They are growers of lettuce, onions and carrots who pay big crews to weed by hand and struggle to hire them"),
  ("ORCHARD\nMANAGERS","They are fruit and nut growers who need machines that drive between trees to spray, mow and haul at all hours"),
  ("ROW-CROP\nFARMERS","They are large corn and soy farms that want to cut spray use and keep machines running with fewer drivers"),
  ("SPRAY\nSERVICES","They are service firms that spray fields for many farms and use drones where planes and tractors are too costly"),
  ("EQUIPMENT\nDEALERS","They are dealers who sell and repair farm machines and need robots that they can service in the field quickly")],
 "A vegetable grower runs a laser weeder at night across onion fields. The robot kills weeds without chemicals, the crew is moved to harvest, and after one season the grower sees lower weeding costs and buys a second machine.",
 "The farm buys an expensive robot that only works on flat, dry fields. It gets stuck after rain, nobody nearby can repair it, the crew is hired back at the peak of the season, and the robot sits in the barn.",
 {9:"🔍\nA grower tests a robot on one field",7:"🤖\nThe robot weeds or sprays the crop",6:"📊\nCosts are compared with hand crews",8:"💳\nThe grower buys or leases the robot",13:"🔁\nMore robots join the farm fleet",11:"🔧\nDealers learn to service the robots",10:"📈\nThe software gets better each season",12:"✅\nThe farm needs fewer hand weeders"}),
("ANIMAL TECH","Animal tech","Smart collars, vaccines, feed and breeding tools for cattle, pigs and fish",
 [("DAIRY\nFARMERS","They are dairy farmers who move hundreds of cows to fresh grass every day and want to spend less time doing it"),
  ("BEEF\nRANCHERS","They are ranchers with herds spread over large and remote pastures who need to find and move animals fast"),
  ("FARM\nVETS","They are vets who need early warnings on sick animals and better vaccines to stop disease spreading in herds"),
  ("FISH\nFARMS","They are salmon and fish farms that need cameras and robots to watch the health and feeding of their pens"),
  ("FEED\nMAKERS","They are feed firms that need new ingredients to raise milk or weight gain and cut methane from each animal")],
 "A dairy farmer sets a new grazing plan on a phone in the morning. Solar collars guide the cows to fresh grass with sounds and small pulses, an alert flags a cow eating less, and the vet treats her before the whole herd is at risk.",
 "The farmer spends hours each day moving fences and checking animals by eye. A sick cow is spotted too late, the disease spreads, milk output falls for weeks, and the vet bill wipes out the profit of the season.",
 {9:"🔍\nA farmer tests collars on a herd",7:"🔋\nThe collars guide and watch animals",6:"📊\nAlerts flag sick or lost animals",8:"💳\nThe farmer pays a fee per animal",13:"🔁\nMore of the herd wears collars",11:"👥\nNeighbors see the results",10:"📈\nData from more herds improves alerts",12:"✅\nThe farm saves hours every day"}),
("IRRIGATION AND SENSING","Irrigation and sensing","Soil sensors, weather stations and smart irrigation that save water and work",
 [("VINEYARD\nOWNERS","They are wine growers who need to know when each block of vines is stressed for water to protect their grapes"),
  ("FRUIT\nGROWERS","They are orchard and berry growers who pay a lot for water and must follow tighter limits on irrigation"),
  ("DRY REGION\nFARMS","They are farms in dry regions like California, Spain and Australia where droughts make every drop count"),
  ("FARM\nADVISERS","They are crop advisers who use soil and plant data to tell many farms when to water and how much to give"),
  ("WATER\nAGENCIES","They are local water agencies that want farms to measure and cut the water they pump from rivers and wells")],
 "A vineyard owner gets an alert that one block of vines is short of water. The sensors and camera data show exactly where, the irrigation runs only there, and the grower saves water while the grapes reach the sugar level the buyer wants.",
 "The grower waters every block on the same schedule. Some vines get too much and others too little, the water bill rises, part of the crop misses the quality the buyer pays for, and a drought year makes it worse.",
 {9:"🔍\nA grower puts sensors in one block",7:"💧\nIrrigation follows the sensor data",6:"📊\nWater use and yield are compared",8:"💳\nThe grower pays a yearly fee",13:"🔁\nMore blocks and farms are added",11:"🤝\nAdvisers bring it to other farms",10:"📈\nModels improve with more seasons",12:"✅\nThe farm uses less water"}),
("FARM SOFTWARE","Farm software","Apps that plan crops, track costs and fund farms with data and farmer credit",
 [("FARM\nOWNERS","They are farmers who want to know the real cost and profit of each field before they decide what to plant next"),
  ("CROP\nADVISERS","They are agronomists who need field maps and records from many farms to advise on seeds, sprays and doses"),
  ("FARM\nLENDERS","They are banks and lenders who need clear farm data to decide on loans when prices and yields keep moving"),
  ("SMALL\nFARMERS","They are smallholders who get advice, inputs and credit through a phone app instead of a visit from an agent"),
  ("INPUT\nFIRMS","They are seed and input firms that use farm software to reach farmers and show results field by field")],
 "A farmer sees in one app what each field cost and earned last year. The data shows two fields lose money, the farmer changes the crop plan, gets a loan based on clear records, and ends the season with a better margin.",
 "The farm keeps its records in notebooks and five apps that do not talk together. Nobody knows which fields lose money, the bank asks for papers the farmer cannot find, and the same mistakes are repeated the next year.",
 {9:"🔍\nA farm signs up for a free plan",7:"💻\nFields, costs and sprays are logged",6:"📊\nThe app shows profit by field",8:"💳\nThe farm pays for advanced features",13:"🔁\nMore seasons of data are added",11:"🏦\nLenders and advisers join the app",10:"📈\nAdvice improves with more farms",12:"✅\nThe farm earns a better margin"}),
("INDOOR FARMING","Indoor farming","Greenhouses and indoor farms where software controls light, heat and water",
 [("GREENHOUSE\nGROWERS","They are tomato, pepper and cucumber growers who want AI to run the climate and grow more per square meter"),
  ("BERRY\nGROWERS","They are strawberry and berry farms that grow indoors all year to sell fruit of steady quality to grocers"),
  ("GROCERY\nCHAINS","They are supermarkets that want fresh local produce all year, with fewer miles traveled and less food waste"),
  ("CITY\nFARMS","They are indoor farms near large cities that must keep energy costs low to sell greens at a profitable price"),
  ("DESERT\nREGIONS","They are countries with little water and farmland, like the Gulf states, that want to grow more of their own food")],
 "A greenhouse grower lets an AI adjust heat, light and water every hour. The plants grow faster, energy use falls, the grower ships more tomatoes per square meter, and the grocery chain signs a longer contract.",
 "An indoor farm grows lettuce under costly lights in a city warehouse. Energy prices rise, each head of lettuce costs more to grow than it sells for, the investors stop funding, and the farm closes within a few years.",
 {9:"🔍\nA grower tests AI in one greenhouse",7:"🏭\nThe AI runs heat, light and water",6:"📊\nYield and energy are tracked",8:"💳\nThe grower pays per square meter",13:"🔁\nMore greenhouses join the system",11:"🛒\nGrocers sign longer contracts",10:"📈\nThe AI learns from every crop cycle",12:"✅\nThe grower ships more per meter"})]
for k,(cap,name,desc,users,good,bad,flow) in enumerate(S,1):
    add(f"ed106-s{k}",{"status":"ok","t":{6:"VALUE CREATION",3:cap,5:desc}})
    t={21:cap}
    for (lab,txt),kl,kt in zip(users,[5,8,11,14,17],[7,10,13,16,19]): t[kl]=lab; t[kt]=txt
    nm=name[0].lower()+name[1:]
    add(f"ed107-s{k}",{"status":"ok","title":"Who needs it the most?","note":f"We focus on five groups where {nm} creates the clearest value today. These are priority use cases, not a full list of clients.","t":t})
    add(f"ed108-s{k}",{"status":"ok","title":"What does \"maximum customer value\" look like in practice?","t":{5:cap,10:"EXCEPTIONAL CUSTOMER EXPERIENCE",7:good,12:"VS",9:"BAD CUSTOMER EXPERIENCE",6:bad}})
    add(f"ed109-s{k}",{"status":"ok","title":"How does the money flow in this case?","t":{14:cap,**flow}})
open("/home/claude/nmp-decks/decks/agritech/research/36-agritech-deck-06-value-creation-results-research-2026-11-29.md","w").write("\n".join(out))
