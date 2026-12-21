"""Costa Rica Visit Guide: Plan your trip, batch 2 (10 pages)."""
from insurance import insurance_table
from helpers import (CHECKED, tours, stay, cars, insure, wiki, SRC_SINAC, SRC_ICT_ENTRY, SRC_GC, SRC_UK, SRC_US,
                     SRC_PARKS_2026, SRC_PARK_TICKETS, SRC_DRIVING, SRC_EXIT_TAX, SRC_FX, SRC_COSTS, SRC_IMN, SRC_ICT, SRC_LIR, SRC_SJO)

T = " | Costa Rica Visit Guide"

PAGES2 = [
{
"path": "/plan/trip-cost/",
"title": "How Much Does a Trip to Costa Rica Cost? 2026 Budget Guide" + T,
"h1": "How much a trip to Costa Rica costs",
"kicker": "Plan your trip",
"description": "A realistic 2026 budget for Costa Rica: hotels, food, rental cars, tours, park fees and shuttles, with sample daily budgets and ways to save.",
"lead": "Costa Rica is the most expensive country in Central America to visit, and the strong colón made it pricier again in 2026. A comfortable mid-range trip usually costs about US$150–250 per person per day including a rental car share, hotels and a tour, while careful budget travellers can manage on well under US$100 a day. Tours and car insurance are the costs people most often underestimate.",
"checked": CHECKED,
"facts": [("Casado at a soda", "Often about ₡4,000–6,000"), ("Mid-range double room", "Often US$100–200 a night"), ("Guided tours", "Often US$60–150 per person"), ("Manuel Antonio entry", "US$18 per adult")],
"body": """
<h2 id="daily">Sample daily budgets (per person, two people sharing)</h2>
<ul>
<li><strong>Budget, about US$60–100:</strong> hostels or simple cabinas, sodas, public buses and a few self-guided parks.</li>
<li><strong>Mid-range, about US$150–250:</strong> comfortable hotels, a rental car shared between two, restaurants, and a guided tour most days.</li>
<li><strong>Upscale, US$350+:</strong> boutique eco-lodges or resorts, private transfers and private guides.</li>
</ul>
<p>Prices rise for Christmas, New Year and Easter, and drop in the green season from May to November.</p>

<h2 id="breakdown">What things cost</h2>
<ul>
<li><strong>Food:</strong> a <em>casado</em> (rice, beans, salad, plantain and meat or fish) at a local soda is the best-value meal. Tourist-area restaurants cost much more, and bills include 13% VAT and 10% service.</li>
<li><strong>Car rental:</strong> often US$50–100 a day once mandatory insurance is added, more for a 4x4 in peak season. See <a href="/plan/car-rental/">car rental</a>.</li>
<li><strong>Tours:</strong> a guided national park walk, ziplining, rafting or a night tour typically costs US$60–150 per person.</li>
<li><strong>Park fees:</strong> most national parks charge foreign adults about US$12–21 a day, paid by card. See <a href="/plan/national-park-tickets/">park tickets</a>.</li>
<li><strong>Shuttles:</strong> shared tourist shuttles between main destinations often cost about US$55–75 per person.</li>
</ul>

<h2 id="save">Ways to save</h2>
<ul>
<li>Travel in the green season, especially May, June and November.</li>
<li>Eat lunch at sodas and buy snacks at supermarkets.</li>
<li>Choose self-guided trails where a guide is optional, and book one great guided walk rather than several.</li>
<li>Stay longer in fewer places to cut transfer costs.</li>
<li>Pay by card in colones where you can, rather than in dollars with change at a poor rate.</li>
</ul>
""",
"sources": [SRC_COSTS, SRC_FX, SRC_PARKS_2026],
"related": ["/plan/money/", "/plan/car-rental/", "/plan/best-time-to-visit/"],
"faq": [
("Is Costa Rica expensive to visit?", "It's the priciest country in Central America for visitors, especially in peak season and after the colón's strong rise in 2026. Sodas, buses and green-season travel keep costs down."),
("How much should I budget per day in Costa Rica?", "Roughly US$150–250 per person per day for a mid-range trip with a shared rental car and tours, or under US$100 for careful budget travel."),
],
},
{
"path": "/plan/is-costa-rica-safe/",
"title": "Is Costa Rica Safe for Tourists in 2026? Crime, Beaches and Practical Tips" + T,
"h1": "Is Costa Rica safe for tourists?",
"kicker": "Plan your trip",
"description": "An honest look at safety in Costa Rica in 2026: travel advisories, petty theft and car break-ins, rip currents, wildlife, natural hazards and how to stay safe.",
"lead": "Most visits to Costa Rica pass without any problems, and millions of tourists travel there every year. But crime has risen, and the US State Department has rated Costa Rica at Level 2, \"exercise increased caution\", since an advisory in April 2026. For visitors the real risks are petty theft, break-ins at parked cars, and strong rip currents at unguarded beaches.",
"checked": CHECKED,
"facts": [("US advisory", "Level 2, exercise increased caution"), ("Emergency number", "911"), ("Main risk for visitors", "Theft from cars and bags"), ("Biggest natural risk", "Rip currents")],
"body": """
<h2 id="crime">Crime: what actually affects visitors</h2>
<p>Most violent crime in Costa Rica is linked to the drug trade and happens away from tourist areas. Visitors are mostly affected by opportunistic theft: bags left on a beach, phones snatched in San José, and especially break-ins at parked rental cars at beaches, trailheads and viewpoints.</p>
<ul>
<li>Never leave anything visible in a car, even for a few minutes.</li>
<li>Take only what you need to the beach, and don't leave bags unattended while swimming.</li>
<li>Use registered taxis or ride-hailing apps at night, and avoid walking alone after dark in central San José and Limón.</li>
<li>Use ATMs inside banks or shops, in daylight.</li>
</ul>

<h2 id="ocean">Rip currents</h2>
<p>Drowning is one of the main causes of tourist deaths in Costa Rica. Many Pacific and Caribbean beaches have strong rip currents and no lifeguards. Swim at calmer beaches such as Sámara, Playa Hermosa (Guanacaste) or Manuel Antonio's sheltered coves, ask locals about conditions, and if you're caught in a rip, swim parallel to the shore rather than against it.</p>

<h2 id="nature">Wildlife and natural hazards</h2>
<ul>
<li>Don't feed or touch wildlife. Monkeys and coatis bite, and crocodiles live in rivers and estuaries near the coast.</li>
<li>Wear closed shoes on forest trails at night; a guide will point out snakes.</li>
<li>Costa Rica has active volcanoes and earthquakes. Follow park closures and evacuation signs.</li>
<li>Dengue occurs, so use insect repellent, especially in the rainy season.</li>
</ul>

<h2 id="health">Health and water</h2>
<p>Tap water is safe to drink in most of the country, though in some beach towns many people prefer bottled or filtered water. Private hospitals in San José are good. Make sure your <a href="/plan/travel-insurance/">travel insurance</a> covers medical evacuation and adventure activities.</p>
""" + insure(),
"sources": [SRC_US, SRC_GC, SRC_UK, SRC_COSTS],
"related": ["/plan/travel-insurance/", "/plan/driving-in-costa-rica/", "/destinations/san-jose/"],
"faq": [
("Is Costa Rica safe for solo female travellers?", "Many women travel solo in Costa Rica without problems. Take the usual precautions: use registered transport at night, watch your drink, and choose well-reviewed accommodation."),
("Is the tap water safe in Costa Rica?", "In most of the country, yes. In some beach towns and rural areas many people prefer bottled or filtered water. Ask at your hotel."),
],
},
{
"path": "/plan/travel-insurance/",
"title": "Travel Insurance for Costa Rica: What to Look For" + T,
"h1": "Travel insurance for Costa Rica",
"kicker": "Plan your trip",
"description": "What travel insurance to get for Costa Rica: medical and evacuation cover, adventure activities like ziplining and rafting, rental cars and what's usually excluded.",
"lead": "Costa Rica doesn't require tourists to have travel insurance, but it's strongly worth having. Private hospital care is expensive, many activities people come for, such as ziplining, rafting and surfing, carry real injury risk, and remote areas like the Osa Peninsula can need an evacuation flight. Check what your policy says about adventure sports before you buy.",
"checked": CHECKED,
"facts": [("Required for tourists", "No"), ("Most important cover", "Medical and evacuation"), ("Check for", "Ziplining, rafting, surfing"), ("Rental car damage", "Usually separate")],
"body": """
<h2 id="medical">Medical cover first</h2>
<p>Costa Rica's public system (the Caja) is for residents; as a visitor you'll normally be treated at private hospitals and clinics, such as those in San José and the larger tourist towns. They're good, but you'll be asked to pay or show insurance. Look for medical cover of at least US$100,000 plus emergency evacuation.</p>

<h2 id="activities">Adventure activities</h2>
<p>Many standard policies exclude or limit "hazardous activities". Check specifically for:</p>
<ul>
<li>ziplining and canopy tours</li>
<li>white-water rafting (and the river grade)</li>
<li>surfing and scuba diving (with a depth limit)</li>
<li>volcano and multi-day hikes such as Chirripó</li>
</ul>

<h2 id="other">Other things to check</h2>
<ul>
<li><strong>Trip cancellation</strong> if you've prepaid lodges or tours.</li>
<li><strong>Theft of belongings</strong>, including from vehicles; many policies require a police report (<em>denuncia</em>) from the OIJ, the judicial police.</li>
<li><strong>Rental car damage:</strong> usually covered by the rental company's own insurance or your credit card, not travel insurance. See <a href="/plan/car-rental/">car rental</a>.</li>
</ul>

<h2 id="options">Insurance options compared</h2>
<p>The first two are for trips. The last two are for people moving to Costa Rica or staying long term.</p>
""" + insurance_table("moving to Costa Rica") + """
<p>Going white-water rafting? SafetyWing's Nomad Insurance Essential plan excludes it, even with the adventure sports add-on, so choose a policy that names rafting. Read the full wording of any policy before you buy.</p>
""",
"sources": [SRC_GC, SRC_US, SRC_UK, ("SafetyWing: Nomad Insurance policy wording", "https://safetywing.com/nomad-insurance/policy")],
"related": ["/plan/is-costa-rica-safe/", "/things-to-do/ziplining/", "/things-to-do/white-water-rafting/"],
"faq": [
("Is travel insurance mandatory for Costa Rica?", "No, not for tourists. It's still strongly recommended because private medical care is expensive and many popular activities carry injury risk."),
("Does travel insurance cover ziplining in Costa Rica?", "Some policies do and some don't. Check the list of covered activities before you buy, and add an adventure option if needed."),
],
},
{
"path": "/plan/esim-and-wifi/",
"title": "eSIM, SIM Cards and Wi-Fi in Costa Rica: Staying Connected" + T,
"h1": "Phones, eSIMs and Wi-Fi in Costa Rica",
"kicker": "Plan your trip",
"description": "How to stay connected in Costa Rica: travel eSIMs, local SIM cards from Kölbi, Claro and Liberty, coverage in remote areas and Wi-Fi at hotels.",
"lead": "Mobile coverage is good in towns and along main roads, and weaker in remote areas such as the Osa Peninsula, Tortuguero and parts of the Nicoya Peninsula. You can use a travel eSIM set up before you fly, buy a local prepaid SIM from Kölbi, Claro or Liberty, or rely on your home plan's roaming. Most hotels and cafés have Wi-Fi.",
"checked": CHECKED,
"facts": [("Main networks", "Kölbi (ICE), Claro, Liberty"), ("Best coverage", "Kölbi, especially rural"), ("Weak areas", "Osa, Tortuguero, remote beaches"), ("Plug type", "A/B, 120 V")],
"body": """
<h2 id="options">Your options</h2>
<ul>
<li><strong>Travel eSIM:</strong> buy before you fly and it works as soon as you land, which is handy for Waze and contacting your car rental or shuttle. Check that your phone supports eSIM and is unlocked.</li>
<li><strong>Local SIM:</strong> prepaid SIMs from Kölbi (the state provider, usually with the best rural coverage), Claro and Liberty are sold at the airports, phone shops and many supermarkets. You'll need your passport.</li>
<li><strong>Home roaming:</strong> some North American plans include Costa Rica; check the daily cost.</li>
</ul>

<h2 id="coverage">Coverage tips</h2>
<p>Download offline Google Maps for the regions you'll visit as a backup for Waze. In remote lodges, Wi-Fi may be limited to the main building. In the cloud forest and deep in national parks, expect no signal at all.</p>

<h2 id="power">Power</h2>
<p>Costa Rica uses the same plugs and 120-volt power as Canada and the US. Visitors from the UK and Europe need an adapter.</p>
""",
"sources": [("Kölbi (ICE): Prepaid plans", "https://www.kolbi.cr/"), ("Claro Costa Rica", "https://www.claro.cr/"), SRC_ICT],
"related": ["/plan/packing-list/", "/plan/driving-in-costa-rica/", "/plan/getting-around/"],
"faq": [
("Which phone company has the best coverage in Costa Rica?", "Kölbi, run by the state utility ICE, usually has the widest rural coverage. Claro and Liberty work well in towns and along main roads."),
("Do I need an adapter for Costa Rica?", "Not if you're from Canada or the US: Costa Rica uses the same type A/B plugs and 120 V power. Visitors from the UK and Europe need an adapter."),
],
},
{
"path": "/plan/packing-list/",
"title": "What to Pack for Costa Rica: A Practical Packing List" + T,
"h1": "What to pack for Costa Rica",
"kicker": "Plan your trip",
"description": "A practical Costa Rica packing list: rain gear, layers for Monteverde, shoes for muddy trails, reef-safe sunscreen, binoculars and documents.",
"lead": "Pack for heat, rain and cool mountains on the same trip. A light rain jacket, quick-dry clothes, shoes with grip for muddy trails and a warm layer for Monteverde or a dawn volcano visit cover most itineraries. Bring more sunscreen and insect repellent than you think you'll need, because both are expensive in Costa Rica.",
"checked": CHECKED,
"facts": [("Must-have", "Light rain jacket"), ("For Monteverde", "Fleece or warm layer"), ("Footwear", "Trail shoes plus sandals"), ("Documents", "Passport, onward ticket, licence")],
"body": """
<h2 id="clothes">Clothes</h2>
<ul>
<li>Light, quick-dry shirts and trousers; long sleeves help against sun and mosquitoes.</li>
<li>A light waterproof jacket, all year.</li>
<li>A fleece or sweater for Monteverde, San José evenings and early volcano visits.</li>
<li>Swimwear, and a rash guard for surfing or snorkelling.</li>
</ul>

<h2 id="shoes">Shoes</h2>
<p>Trails are often muddy, even in the dry season. Bring trail shoes or light hiking shoes with good grip, plus sandals you can wear in water for river crossings and waterfalls. Many lodges in the Osa and Tortuguero lend rubber boots.</p>

<h2 id="kit">Useful kit</h2>
<ul>
<li>Insect repellent with DEET or picaridin.</li>
<li>Reef-safe sunscreen and a hat.</li>
<li>Binoculars for birds and sloths, and a small dry bag for boat trips.</li>
<li>A head torch for night tours and remote lodges.</li>
<li>A refillable water bottle.</li>
</ul>

<h2 id="documents">Documents</h2>
<p>Passport, proof of onward travel, driving licence and the credit card you'll use for the car deposit. Keep photos of everything on your phone. See <a href="/plan/entry-requirements/">entry requirements</a>.</p>
""",
"sources": [SRC_IMN, SRC_ICT_ENTRY],
"related": ["/plan/weather-by-month/", "/plan/best-time-to-visit/", "/destinations/monteverde/"],
"faq": [
("Do I need hiking boots for Costa Rica?", "Light hiking or trail shoes with good grip are enough for most trails. Heavy boots are only worth it for long hikes such as Chirripó."),
("Is it cold in Monteverde?", "It's cool rather than cold, often about 15–22 °C, and frequently misty and windy. Bring a fleece and a rain jacket."),
],
},
{
"path": "/plan/7-day-itinerary/",
"title": "7 Days in Costa Rica: A Realistic One-Week Itinerary" + T,
"h1": "7 days in Costa Rica: a one-week itinerary",
"kicker": "Plan your trip",
"description": "A realistic one-week Costa Rica itinerary: La Fortuna and Arenal Volcano, then Manuel Antonio, with driving times, tour ideas and alternatives for beach lovers.",
"lead": "With a week, pick two bases rather than four. The classic first-timer route is three nights in La Fortuna for Arenal Volcano, hot springs and waterfalls, then three nights in Manuel Antonio for wildlife and beaches, with a night near the airport if your flight times need it. If you're flying into Liberia, swap Manuel Antonio for a Guanacaste beach.",
"checked": CHECKED,
"facts": [("Bases", "La Fortuna (3 nights), Manuel Antonio (3 nights)"), ("Airport", "SJO in and out"), ("Longest drive", "About 4 h, La Fortuna to Manuel Antonio"), ("Book ahead", "Manuel Antonio park tickets")],
"body": """
<h2 id="days-1-3">Days 1–3: La Fortuna and Arenal</h2>
<p>Drive or take a shuttle from SJO to <a href="/destinations/la-fortuna/">La Fortuna</a> (about 3 hours). Over the next two days, walk the lava-flow trails in <a href="/things-to-do/arenal-volcano/">Arenal Volcano National Park</a>, climb down to the <a href="/things-to-do/la-fortuna-waterfall/">La Fortuna Waterfall</a>, cross the hanging bridges, and spend an evening at the <a href="/things-to-do/la-fortuna-hot-springs/">hot springs</a>. A guided sloth or night walk is a highlight for many visitors.</p>

<h2 id="days-4-6">Days 4–6: Manuel Antonio</h2>
<p>Drive to <a href="/destinations/manuel-antonio/">Manuel Antonio</a> (about 4 hours via the Central Valley or the Pacific coast road). Visit the national park early with a guide, remembering it's closed on Tuesdays and tickets must be booked online. Spend the rest of your time on the beaches, kayaking, or on a catamaran trip.</p>

<h2 id="day-7">Day 7: back to San José</h2>
<p>The drive to SJO takes about 3–3.5 hours. For an early flight, spend the last night near the airport.</p>

<h2 id="alternatives">Alternatives</h2>
<ul>
<li><strong>Flying into Liberia:</strong> 3 nights in La Fortuna, then 4 nights in Tamarindo, Playas del Coco or Papagayo.</li>
<li><strong>Cloud forest instead of beach:</strong> La Fortuna, then Monteverde via jeep-boat-jeep, then back to SJO.</li>
<li><strong>Caribbean:</strong> Tortuguero (2 nights) and Puerto Viejo (4 nights), ideal in September and October.</li>
</ul>
""" + tours("La Fortuna Arenal tour", "tours in La Fortuna and Manuel Antonio") + cars(),
"sources": [SRC_SINAC, SRC_PARKS_2026, SRC_ICT],
"related": ["/plan/10-day-itinerary/", "/plan/two-week-itinerary/", "/destinations/la-fortuna/"],
"faq": [
("Is 7 days enough for Costa Rica?", "Yes, for two areas. A week works well for La Fortuna plus one beach area. Trying to add Monteverde and a third region usually means spending most of the trip in a car."),
("Should I do Monteverde or Manuel Antonio with one week?", "Manuel Antonio if you want beaches and easy wildlife viewing; Monteverde if you prefer cool cloud forest, hanging bridges and night walks."),
],
},
{
"path": "/plan/10-day-itinerary/",
"title": "10 Days in Costa Rica: Arenal, Monteverde and the Pacific Coast" + T,
"h1": "10 days in Costa Rica: an itinerary",
"kicker": "Plan your trip",
"description": "A 10-day Costa Rica itinerary covering La Fortuna and Arenal, the Monteverde cloud forest and Manuel Antonio or the Guanacaste beaches, with travel times.",
"lead": "Ten days lets you combine Costa Rica's three classic experiences: the volcano and hot springs of Arenal, the Monteverde cloud forest, and a few days on the Pacific coast. Fly into San José and out of Liberia, or the reverse, if you choose the Guanacaste beaches; return to San José if you end at Manuel Antonio.",
"checked": CHECKED,
"facts": [("Route", "La Fortuna, Monteverde, beach"), ("Nights", "3 + 3 + 4"), ("Best transfer", "Jeep-boat-jeep, La Fortuna to Monteverde"), ("Airports", "SJO in, LIR or SJO out")],
"body": """
<h2 id="fortuna">Days 1–3: La Fortuna</h2>
<p>Arrive at SJO and head to <a href="/destinations/la-fortuna/">La Fortuna</a>. Hike the lava flows, visit the waterfall and the hanging bridges, and soak in the hot springs.</p>

<h2 id="monteverde">Days 4–6: Monteverde</h2>
<p>Take the jeep-boat-jeep transfer across Lake Arenal to <a href="/destinations/monteverde/">Monteverde</a>. Walk a cloud forest reserve with a guide in the early morning, try one of the big <a href="/things-to-do/ziplining/">zipline</a> courses, and join a night walk to look for tarantulas, sloths and sleeping birds.</p>

<h2 id="beach">Days 7–10: the coast</h2>
<p><strong>Option A, Guanacaste:</strong> drive about 3 hours to Tamarindo, Playas del Coco or Sámara for four nights of beach time, then fly home from Liberia.</p>
<p><strong>Option B, Manuel Antonio:</strong> drive about 3.5–4 hours to <a href="/destinations/manuel-antonio/">Manuel Antonio</a> for wildlife and beaches, then return to SJO.</p>
""" + tours("Monteverde tour", "tours in Monteverde and La Fortuna") + cars(),
"sources": [SRC_ICT, SRC_SINAC, SRC_LIR],
"related": ["/plan/7-day-itinerary/", "/plan/two-week-itinerary/", "/destinations/monteverde/"],
"faq": [
("What is the best 10-day route in Costa Rica?", "La Fortuna, Monteverde and a Pacific beach is the classic route. Fly into San José and out of Liberia if you end in Guanacaste."),
("How do you get from La Fortuna to Monteverde?", "By road (about 3 hours) or by the jeep-boat-jeep transfer across Lake Arenal, which is usually quicker and more scenic."),
],
},
{
"path": "/plan/two-week-itinerary/",
"title": "Two Weeks in Costa Rica: A 14-Day Itinerary" + T,
"h1": "Two weeks in Costa Rica: a 14-day itinerary",
"kicker": "Plan your trip",
"description": "A 14-day Costa Rica itinerary: Tortuguero or the Caribbean, La Fortuna, Monteverde, Manuel Antonio and Uvita or the Osa Peninsula, with timing tips.",
"lead": "Two weeks is enough to see a real cross-section of Costa Rica without rushing: the Caribbean canals of Tortuguero, the volcano country around La Fortuna, the Monteverde cloud forest and the southern Pacific coast. If turtles or whales are a priority, the season decides the order.",
"checked": CHECKED,
"facts": [("Route", "Tortuguero, La Fortuna, Monteverde, Manuel Antonio, Uvita"), ("Airport", "SJO in and out"), ("Turtles", "Jul–Oct in Tortuguero"), ("Whales", "Late Jul–Oct and Dec–Mar near Uvita")],
"body": """
<h2 id="tortuguero">Days 1–3: Tortuguero</h2>
<p>Take a lodge package or shuttle-and-boat from San José to <a href="/destinations/tortuguero/">Tortuguero</a>. Spend two nights exploring the canals by boat or canoe, and in season join a guided night tour to watch turtles nesting.</p>

<h2 id="fortuna">Days 4–6: La Fortuna</h2>
<p>Many Tortuguero packages offer a drop-off in La Fortuna. Enjoy the volcano trails, waterfall and hot springs.</p>

<h2 id="monteverde">Days 7–8: Monteverde</h2>
<p>Cross Lake Arenal by jeep-boat-jeep for two nights in the cloud forest.</p>

<h2 id="manuel-antonio">Days 9–11: Manuel Antonio</h2>
<p>Drive to Manuel Antonio for wildlife, beaches and a sunset catamaran.</p>

<h2 id="uvita">Days 12–13: Uvita or the Osa</h2>
<p>Continue an hour south to <a href="/destinations/uvita/">Uvita</a> for Marino Ballena National Park and the Nauyaca waterfalls, or, if you're comfortable with more effort, fly to Drake Bay for <a href="/destinations/osa-peninsula/">Corcovado</a>.</p>

<h2 id="day-14">Day 14: back to San José</h2>
<p>Uvita to SJO is about 3.5–4 hours by road.</p>
""" + tours("Tortuguero tour from San Jose", "Tortuguero packages and tours") + cars(),
"sources": [SRC_ICT, SRC_SINAC, wiki("Tortuguero_National_Park", "Wikipedia: Tortuguero National Park")],
"related": ["/plan/10-day-itinerary/", "/destinations/tortuguero/", "/destinations/uvita/"],
"faq": [
("Is two weeks too long for Costa Rica?", "No. Two weeks lets you see four or five regions at a comfortable pace, with time for beaches at the end."),
("Can I combine Costa Rica and Panama in two weeks?", "Yes, and it's popular: Puerto Viejo connects to Bocas del Toro across the Sixaola border. See our Costa Rica vs Panama guide."),
],
},
{
"path": "/plan/national-park-tickets/",
"title": "Costa Rica National Park Tickets: How to Book on SINAC, Fees and Rules (2026)" + T,
"h1": "Costa Rica national park tickets: how to book",
"kicker": "Plan your trip",
"description": "How to buy Costa Rica national park tickets on the official SINAC site: which parks need online booking, 2026 fees for Manuel Antonio, Poás, Corcovado and more.",
"lead": "Costa Rica's national parks are run by SINAC, the national conservation agency, and tickets are sold through its official online portal. Several of the most popular parks, including Manuel Antonio, Poás and Irazú volcanoes, Río Celeste (Tenorio) and Carara, must be booked online in advance and won't sell tickets at the gate. Parks no longer take cash: pay by card.",
"checked": CHECKED,
"facts": [("Manuel Antonio", "US$18 adult, closed Tuesdays"), ("Poás Volcano", "US$15, timed online entry"), ("Corcovado", "About US$17 + mandatory guide"), ("Payment", "Card only, cashless parks")],
"body": """
<h2 id="online">Parks to book online in advance</h2>
<ul>
<li><strong>Manuel Antonio:</strong> about US$18 for foreign adults, closed on Tuesdays and capped at a daily limit. Book as soon as your dates are fixed in peak season.</li>
<li><strong>Poás Volcano:</strong> about US$15, with a timed entry slot. The park has closed at times because of volcanic activity, so check status before you go.</li>
<li><strong>Irazú Volcano, Río Celeste (Tenorio Volcano), Carara and Chirripó:</strong> also need advance online purchase. Chirripó has a separate overnight permit system and costs about US$21 a day.</li>
</ul>

<h2 id="gate">Parks where you can buy at the entrance</h2>
<p>Many parks, including Arenal Volcano (about US$15), still sell tickets at the gate, but only by card. Cahuita's Kelly Creek entrance in Cahuita town runs on donations; the Puerto Vargas entrance charges a set fee.</p>

<h2 id="how">How to book</h2>
<ol>
<li>Create an account on the official SINAC portal (<em>serviciosenlinea.sinac.go.cr</em>) rather than a reseller.</li>
<li>Pick the park, date, time slot and number of tickets. Some parks limit how many tickets one account can buy.</li>
<li>Pay by card and keep the confirmation with your passport details, which may be checked at the entrance.</li>
</ol>
<p>If you book a guided tour that includes the entrance, the operator buys the tickets for you.</p>

<h2 id="free-day">Free entry day</h2>
<p>Entry to national parks is free on National Parks Day, 24 August, for locals and visitors alike. Expect crowds.</p>
""" + tours("Manuel Antonio National Park guided tour", "guided park tours with tickets included"),
"sources": [SRC_SINAC, SRC_PARKS_2026, SRC_PARK_TICKETS, ("Tico Times: National Parks Day free admission (Aug 2026)", "https://ticotimes.net/2026/08/21/costa-rica-national-parks-free-entry")],
"related": ["/destinations/manuel-antonio/", "/things-to-do/poas-and-irazu-volcanoes/", "/destinations/rio-celeste/"],
"faq": [
("Do I need to book Manuel Antonio tickets in advance?", "Yes. Tickets are sold online only through SINAC, the park closes on Tuesdays and there's a daily visitor cap, so book as soon as your dates are fixed."),
("Can I pay cash at Costa Rica national parks?", "No. National parks are cashless; pay by card online or at the gate. Cahuita's donation entrance is the main exception."),
],
},
{
"path": "/plan/costa-rica-vs-panama/",
"title": "Costa Rica vs Panama: Which Should You Visit?" + T,
"h1": "Costa Rica vs Panama: which to visit",
"kicker": "Plan your trip",
"description": "Costa Rica or Panama? An honest comparison of wildlife, beaches, costs, crowds, getting around and city life, plus how to combine both on one trip.",
"lead": "Costa Rica is the better choice for a first nature trip: its national parks, wildlife-watching infrastructure, tour operators and tourist shuttles make it easy. Panama is usually cheaper, less crowded and offers things Costa Rica doesn't, such as the Panama Canal, a big modern capital, the San Blas Islands and the US dollar as everyday currency. Many travellers do both.",
"checked": CHECKED,
"facts": [("Easier for first-timers", "Costa Rica"), ("Usually cheaper", "Panama"), ("Currency", "Colón vs US dollar (with the balboa)"), ("Border crossing", "Sixaola–Guabito, Caribbean side")],
"body": """
<h2 id="nature">Nature and wildlife</h2>
<p>Costa Rica has decades of eco-tourism behind it: easy-to-reach parks, trained naturalist guides, hanging bridges, night walks and sloth tours in almost every region. Panama has comparable wildlife and fewer people, but you'll often need to plan more yourself.</p>

<h2 id="beaches">Beaches and islands</h2>
<p>Costa Rica's Pacific coast is famous for surf towns and sunsets. Panama has island chains, Bocas del Toro and the Guna Yala (San Blas) islands, that Costa Rica can't match.</p>

<h2 id="cost">Cost and crowds</h2>
<p>Costa Rica is more expensive, especially in 2026 with the strong colón, and its top spots are busier. Panama generally offers better value on hotels and meals, and uses the US dollar.</p>

<h2 id="combine">Combining both</h2>
<p>The popular link is the Caribbean border at Sixaola (Costa Rica) and Guabito (Panama), connecting Puerto Viejo with Bocas del Toro by shuttle in a few hours. On the Pacific side, the Paso Canoas crossing links the Osa region with Panama's Chiriquí province and Boquete.</p>
<p>For Panama planning, see our sister site <a href="https://panamavisitorguide.com/">Panama Visitor Guide</a>. If you're thinking of living in either country, <a href="https://panamaexpatlife.com/">Panama Expat Life</a> and <a href="https://costaricaexpatlife.com/">Costa Rica Expat Life</a> cover residency, costs and healthcare.</p>
""",
"sources": [SRC_ICT, ("Panama Visitor Guide", "https://panamavisitorguide.com/"), SRC_FX, SRC_GC],
"related": ["/destinations/puerto-viejo/", "/plan/trip-cost/", "/plan/two-week-itinerary/"],
"faq": [
("Is Panama cheaper than Costa Rica?", "Generally yes, especially for hotels and food, and the gap widened in 2026 as the colón strengthened against the dollar."),
("How do you cross from Costa Rica to Panama?", "Most travellers use the Sixaola–Guabito crossing between Puerto Viejo and Bocas del Toro, or Paso Canoas on the Pan-American Highway. You'll need an onward ticket to enter Panama."),
],
},
]
