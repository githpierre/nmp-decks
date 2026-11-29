import yaml
out=["# AgriTech, chapter 01 Market definition (evergreen, written by Claude, 29 Nov 2026, facts from the research files)\n"]
def add(i,d): out.append(f"### {i}\n```yaml\n"+yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=1000)+"```\n")
add("ed006",{"status":"ok","title":"What is AgriTech, in simple terms?",
 "text":"It is the market for seeds, farm inputs, robots, sensors, software and indoor farms built to grow more crops and animals with less work, water and chemicals",
 "note":"We use a plain definition here because it makes the boundary with food brands, food processing and generic software easier to see.","icon_tl":"🌱"})
add("ed008",{"status":"ok","title":"What markets are often confused with AgriTech?",
 "t":{12:"FOOD TECH",13:"AGRITECH",14:"FARM MACHINES",
 7:"AgriTech differs from both because each product is bought to grow crops or animals better, and farms judge it on yield and cost",
 10:"Food tech makes, sells or delivers food after the farm gate, from plant-based meat to grocery apps and kitchen robots",
 11:"Classic tractors and combines sell on horsepower and price, with no software, sensors or new biology of their own"}})
add("ed009",{"status":"ok","title":"What markets does AgriTech sit between?",
 "t":{8:"INPUT\nMAKERS",9:"FARM\nEQUIPMENT",10:"FARM\nSOFTWARE",
 13:"AgriTech sits between three markets: it brings new biology to seed and chemical makers, it puts robots and sensors on the machines that dealers sell, and it turns field data into decisions that farmers pay for."}})
add("ed010",{"status":"ok","title":"And what if we break it down in smaller markets?",
 "t":{21:"AGRITECH",5:"INPUTS AND\nGENETICS",8:"FARM\nROBOTICS",11:"ANIMAL\nTECH",14:"FARM\nSOFTWARE",17:"IRRIGATION\nAND SENSING",
 7:"It is in the market when a farmer buys a gene-edited seed or a microbe that feeds crops",
 10:"It is in the market when a robot or a drone weeds or sprays a field without a driver",
 13:"It is in the market when a rancher buys smart collars or vaccines for the herd",
 16:"It is in the market when a farm pays for software that plans crops, costs or loans",
 19:"It is in the market when a sensor in the soil tells a grower how much water to use"}})
add("ed011",{"status":"ok","title":"What are some common acronyms I should know?",
 "note":"We prioritized acronyms that appear often in farmer, investor and vendor materials rather than very technical agronomy terms.",
 "t":{6:"UAV",15:"ROI",23:"IPM",8:"Unmanned\nAerial Vehicle",16:"Return on\nInvestment",24:"Integrated Pest\nManagement",
 4:"It is the formal name for a drone, now widely used to spray crops and map fields",
 13:"It is what a tool earns back for the farm compared with what it cost, often in a season",
 21:"It is fighting pests with insects, traps and timing, and using sprays only when needed",
 11:"RTK",19:"NGT",27:"VRA",12:"Real-Time\nKinematic",20:"New Genomic\nTechniques",28:"Variable Rate\nApplication",
 9:"It is a satellite correction that places a seed or a spray within about one inch",
 17:"It is the EU term for plant gene editing, with new rules in force since July 2026",
 25:"It is spreading more fertilizer or spray where a field needs it and less where it does not"}})
add("ed012",{"status":"no_data","reason":"products and their names change too often to group them reliably without fresh research"})
add("ed013",{"status":"no_data","reason":"prices depend on the farm, the crop and the dealer and are rarely published"})
add("ed014",{"status":"ok","title":"When and where is value created in the market?","items":[
 {"e":"🤖","t":"When a weeding robot clears a field of lettuce without a crew of hand weeders"},
 {"e":"💧","t":"When a soil sensor tells a grower to skip a watering and the crop still does well"},
 {"e":"🦠","t":"When a microbe on the seed feeds corn with nitrogen and the farmer buys less fertilizer"},
 {"e":"🛰️","t":"When a satellite map shows which corner of a field needs more fertilizer this week"},
 {"e":"🔋","t":"When a solar collar moves a herd to fresh grass without a single new fence"},
 {"e":"🧬","t":"When a gene-edited seed keeps its yield through a drought that ruins older crops"},
 {"e":"🎯","t":"When a camera sprayer hits only the weeds and cuts the chemical bill by more than half"},
 {"e":"📊","t":"When a farmer sees the real cost of each field and stops planting the ones that lose money"}]})
N15="We focused on myths that come back often in farmer, investor and founder debates. The counters describe what results, sales and deals have shown so far."
add("ed015",{"status":"ok","title":"What are some common myths about AgriTech?","page":"1/2","note":N15,
 "t":{9:"Indoor farms will soon replace field farming",7:"AeroFarms, Plenty, Bowery and Infarm all went bankrupt or closed sites since 2023, and Local Bounti trades more than 99% below its peak",
 12:"Farmers buy any new tool that saves time",10:"Cost is the top barrier for 43% of farmers surveyed, and 56% still rely on their agronomist before they buy any new farm product",
 15:"Robots have already replaced farm crews",13:"Carbon Robotics' LaserWeeder is run by just over 100 growers since 2022, and FarmWise and Monarch shut down when sales fell short",
 0:"A microbe cannot replace chemical fertilizer",16:"Pivot Bio's microbes replace about 33 pounds of nitrogen fertilizer per acre of corn on average, and the company raised $430M in 2021"}})
add("ed016",{"status":"ok","title":"What are some common myths about AgriTech?","page":"2/2","note":N15,
 "t":{9:"Investors have stopped funding AgriTech",7:"Halter raised $220M at a $2B value in 2026 and Ecorobotix raised $105M in 2025, while upstream farm investment rose 7% in 2025",
 12:"Gene-edited crops will never reach Europe",10:"New EU rules for gene-edited plants entered into force in July 2026 and will apply from July 2028, giving seed makers a clear path",
 15:"Farm data only matters to the largest farms",13:"Halter collars track one in five New Zealand dairy cows, and India has created 110 million digital IDs for its farmers and their land",
 0:"A unicorn valuation means lasting success",16:"Farmers Business Network was valued at $3.9B in 2021, and Benson Hill went from a stock listing to a Chapter 11 filing in 2025"}})
add("ed017",{"status":"ok","title":"How mature is AgriTech as a market?","score":55,
 "text":"The market is real because farmers pay every season for better seeds, inputs, collars and machines, and Halter alone has sold one million cattle collars. The score is not higher because farm income is under pressure, many indoor farms failed, and most robots and sensors still sell only to the largest farms.",
 "note":["We rate market maturity with an internal score of products on sale, paying clients, big buyers and funding.","We set 55/100 because farmers pay for proven tools, but farm income and adoption beyond big farms stay weak."]})
add("ed018",{"status":"ok","title":"How can we categorize companies of the AgriTech market?","page":"1/3",
 "note":"We use the solution groups of our company database, merged into six, from new seeds to indoor farms run on software.",
 "t":{25:"Here, we categorize by type of solution"},"categories":[
 {"label":"INPUTS AND\nGENETICS","description":"Seeds, gene editing, microbes and sprays that help crops grow better","e":"🧬"},
 {"label":"FARM\nROBOTICS","description":"Robots, drones and self-driving machines that weed and spray fields","e":"🤖"},
 {"label":"ANIMAL\nTECH","description":"Smart collars, vaccines and feed tools for cattle, pigs and fish","e":"🔋"},
 {"label":"IRRIGATION\nAND SENSING","description":"Soil sensors and smart irrigation that save water and hours of work","e":"💧"},
 {"label":"FARM\nSOFTWARE","description":"Apps that plan crops, track costs and lend to farmers using data","e":"📊"},
 {"label":"INDOOR\nFARMING","description":"Greenhouses and indoor farms where software runs light and heat","e":"🏭"}]})
add("ed019",{"status":"ok","title":"How can we categorize companies of the AgriTech market?","page":"2/3",
 "note":"We also categorize by buyer because a corn grower, a rancher and a smallholder need very different proof, prices and ways to pay.",
 "t":{25:"Here, we categorize by the type of buyer"},"categories":[
 {"label":"ROW-CROP\nFARMERS","description":"Large corn, soy and wheat farms that buy seeds, inputs and machines","e":"📏"},
 {"label":"SPECIALTY\nGROWERS","description":"Fruit, vegetable and vineyard growers who pay for robots and water tools","e":"🍎"},
 {"label":"LIVESTOCK\nFARMERS","description":"Ranchers and dairy farmers who buy collars, health and feed technology","e":"🔋"},
 {"label":"SMALLHOLDER\nFARMERS","description":"Small family farms that buy inputs, advice and credit by phone","e":"📱"},
 {"label":"AGRIBUSINESS\nAND CO-OPS","description":"Input makers, dealers and co-ops that resell tools to their members","e":"🏢"},
 {"label":"INDOOR\nGROWERS","description":"Greenhouse and indoor farm operators that buy AI climate control","e":"🏭"}]})
add("ed020",{"status":"ok","title":"How can we categorize companies of the AgriTech market?","page":"3/3",
 "note":"A third useful lens is the business model, because a seed sale, a robot lease and a software plan earn money very differently.",
 "t":{25:"Here, we categorize by business model"},"categories":[
 {"label":"INPUT\nSALES","description":"Selling seeds, microbes or sprays each season through farm dealers","e":"🌱"},
 {"label":"MACHINE\nSALES","description":"Selling robots, drones or sprayers once, then parts and service","e":"🤖"},
 {"label":"ROBOTS AS\nA SERVICE","description":"Charging per acre or per season for a robot that the startup runs itself","e":"🔄"},
 {"label":"SOFTWARE\nPLANS","description":"Yearly fees per farm, per acre or per animal for data, maps and advice","e":"💻"},
 {"label":"TRAIT\nLICENSES","description":"Licensing gene-edited traits to seed firms for a fee on each sale","e":"🧬"},
 {"label":"PRODUCE\nSALES","description":"Selling greens, berries or tomatoes from indoor farms to grocers","e":"🛒"}]})
add("ed021",{"status":"ok","title":"What do top companies do in this market?",
 "note":"Other companies could also make the top eight. We chose startups with the most paying farms, funding or yearly sales to show the range of the market.",
 "t":{8:"HALTER",16:"CROPX",7:"Its solar collars steer cattle, and it raised $220M at a $2B value in 2026",
 15:"It runs soil and water data for growers and made its eighth deal in 2026",
 10:"ECOROBOTIX",18:"TROPIC",9:"Its camera sprayer is sold in 20+ countries, and it raised $105M in 2025",
 17:"It gene-edits bananas and rice, and it raised a $105M Series C in 2026",
 12:"PIVOT BIO",20:"INARI",11:"Its microbes feed corn with nitrogen, and it raised $430M in 2021",
 19:"It improves seeds with gene editing and raised $144M in January 2025",
 14:"SOURCE.AG",22:"NOFENCE",13:"Its AI helps grow tomatoes and peppers in more than 500 greenhouses",
 21:"Its virtual fence collars for goats and cattle raised over $35M"}})
add("ed022",{"status":"ok","title":"What is rare and that people happily pay for in this market?",
 "note":"We looked at funding rounds, sales, deals and field trials to find the capabilities that look truly scarce and valuable.",
 "t":{6:"📈\nProof in the field, because farmers renew only what paid off in their own crop",
 7:"🔌\nTools that fit any tractor, so farmers keep the fleet they already own",
 8:"🧬\nNew traits cleared by regulators, which can take years and cost millions",
 9:"🔧\nLocal repair and service, because a broken robot at harvest costs a season",
 10:"🛰️\nYears of field data, which make every new recommendation more accurate",
 11:"🤝\nTrust of dealers and agronomists, who still guide what most farmers buy",
 12:"🎯\nPlant-level precision, which used to need a crew walking every crop row",
 13:"💰\nLow prices for mid-size farms, which most robots and sensors still miss"}})
add("ed023",{"status":"ok","title":"Which AgriTech truths have flipped?",
 "note":"These are market shifts we see in recent studies, deals and company results. They are not formal industry rules, but they come back across the evidence.",
 "t":{6:"Indoor farms used to be the darling of food investors",8:"Now AeroFarms, Bowery, Infarm and Plenty have closed or gone bankrupt",
 10:"Weeds used to be sprayed over the whole field",12:"Now camera sprayers hit each weed and cut chemicals by up to 95%",
 14:"Gene-edited crops used to be stuck in Europe",16:"Now new EU rules are in force and will apply from 17 July 2028",
 18:"Cattle used to be moved with fences and dogs",20:"Now Halter collars guide one in five New Zealand dairy cows by phone",
 22:"Precision tools used to work only on one tractor brand",24:"Now AGCO and Trimble sell precision tools for mixed fleets of machines",
 26:"AgriTech money used to chase indoor farms and fast growth",28:"Now investors back robots, collars and inputs that farmers already pay for"}})
NT=["We kept the milestones that most changed the products, the money and the big players of the market","There is no official timeline, and another analyst could reasonably pick a few different milestones here"]
add("ed024",{"status":"ok","title":"What has changed (very) recently?","page":"1/2","items":[
 {"d":"SINCE 2023","t":"AppHarvest filed for Chapter 11 and its shares were suspended from Nasdaq in 2023, and AeroFarms filed for Chapter 11 the same year, ending the indoor farm boom."},
 {"d":"SINCE 2024","t":"AGCO and Trimble formed PTx Trimble in 2024 to sell precision tools that work across tractors of every brand, with AGCO holding 85% of the joint venture."},
 {"d":"SINCE 2025","t":"Inari raised $144M in January 2025 for its gene-edited seeds, and Benson Hill filed for Chapter 11 in 2025, showing how hard seed startups can be to fund."},
 {"d":"SINCE 2025","t":"Bonsai Robotics bought farm-ng in July 2025 to combine its vision-based autonomy for orchards with small electric robots that farms can use across many crops."},
 {"d":"SINCE 2025","t":"Ecorobotix raised $105M in its Series D in 2025 for its camera sprayer, which treats each plant one by one and cuts the use of crop chemicals by up to 95%."},
 {"d":"SINCE 2025","t":"Halter reported almost 700,000 live cattle collars at the end of 2025, as ranchers in New Zealand, Australia and the US moved their herds with their phones."}],"note":NT})
add("ed025",{"status":"ok","title":"What has changed (very) recently?","page":"2/2","items":[
 {"d":"SINCE 2026","t":"Halter raised $220M at a $2B valuation in March 2026 and reported one million solar-powered collars sold to more than 2,000 ranchers and farmers."},
 {"d":"SINCE 2026","t":"Tropic raised a $105M Series C in March 2026 to scale its gene-edited bananas and rice, which resist disease and stay fresh for longer after harvest."},
 {"d":"SINCE 2026","t":"New EU rules for gene-edited plants entered into force on 16 July 2026, and they will apply from July 2028, opening a clear path for European seed developers."},
 {"d":"SINCE 2026","t":"Deere settled the FTC right-to-repair case in July 2026, with a ten-year order that gives farmers and repair shops more access to the tools to fix machines."},
 {"d":"SINCE 2026","t":"CropX bought SCIO in August 2026, its eighth acquisition since 2020, adding crop quality scans to its soil and water platform as its yearly sales near $20M."},
 {"d":"SINCE 2026","t":"The USDA forecast that real US net farm income will fall 5.5% in 2026, which pushes farmers to buy only the tools that cut their costs within one season."}],"note":NT})
open("/home/claude/nmp-decks/decks/agritech/research/36-agritech-deck-01-market-definition-results-research-2026-11-29.md","w").write("\n".join(out))
