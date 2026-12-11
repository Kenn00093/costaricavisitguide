"""Costa Rica Visit Guide: Things to do (14) and Where to stay (8)."""
from helpers import CHECKED, tours, stay, cars, insure, wiki, SRC_SINAC, SRC_PARKS_2026, SRC_PARK_TICKETS, SRC_ICT, SRC_SJO, SRC_LIR

T = " | Costa Rica Visit Guide"


def pg(path, kicker, title, h1, desc, lead, facts, body, sources, related, faq):
    return {"path": path, "title": title + T, "h1": h1, "kicker": kicker, "description": desc, "lead": lead,
            "checked": CHECKED, "facts": facts, "body": body, "sources": sources, "related": related, "faq": faq}


TD = "Things to do"
WS = "Where to stay"

PAGES4 = [
pg("/things-to-do/arenal-volcano/", TD, "Arenal Volcano National Park: Trails, Tickets and Viewpoints",
"Arenal Volcano National Park", "How to visit Arenal Volcano National Park: the lava-flow and Peninsula trails, the private Arenal 1968 reserve, tickets, best times for views and guided tours.",
"Arenal Volcano National Park protects the near-perfect cone above La Fortuna. You can't climb the volcano, but easy trails cross old lava flows and secondary forest with views of the summit, and a lookout on the Peninsula sector faces Lake Arenal. Next to the park, the private Arenal 1968 reserve has trails over the lava from the eruption that began that year.",
[("Entry", "About US$15, card at the gate"), ("Summit", "Closed, no climbing"), ("Best views", "Early morning"), ("Time needed", "2–3 hours")],
"""
<h2 id="trails">Trails</h2>
<p>The main sector has short loops (about 3–4 km in total) through forest to a viewpoint over the 1992 lava flow. The Peninsula sector has a lookout tower over Lake Arenal. Trails are easy but can be muddy.</p>

<h2 id="history">A short history</h2>
<p>Arenal was thought to be dormant until July 1968, when an eruption destroyed nearby villages. It then erupted almost continuously for over four decades, with glowing lava visible at night, until activity faded around 2010. Today it's quiet but still considered active.</p>

<h2 id="tips">Tips</h2>
<ul>
<li>Go early: clouds often cover the summit by late morning.</li>
<li>Pay by card; national parks are cashless.</li>
<li>A guided walk adds wildlife: toucans, coatis, howler monkeys and snakes.</li>
<li>Combine with the hanging bridges and an evening at the <a href="/things-to-do/la-fortuna-hot-springs/">hot springs</a>.</li>
</ul>
""" + tours("Arenal Volcano hike", "guided Arenal volcano hikes"),
[SRC_SINAC, SRC_PARK_TICKETS, wiki("Arenal_Volcano", "Wikipedia: Arenal Volcano")],
["/destinations/la-fortuna/", "/things-to-do/hanging-bridges/", "/things-to-do/la-fortuna-waterfall/"],
[("Can you see lava at Arenal?", "Not any more. Arenal's long eruptive period ended around 2010. You walk over old, overgrown lava flows."),
 ("Do you need a guide for Arenal Volcano National Park?", "No, the trails are easy to follow alone. A guide helps you spot wildlife and explains the eruption history.")]),

pg("/things-to-do/la-fortuna-hot-springs/", TD, "La Fortuna Hot Springs: Tabacón, Baldi and the Best Options Compared",
"La Fortuna hot springs compared", "Which hot springs to choose in La Fortuna: Tabacón, Baldi, Ecotermales, Paradise and resort day passes, plus the free river and tips for an evening soak.",
"The rain that falls on Arenal is heated deep underground and emerges as hot rivers and springs around La Fortuna. Several resorts have turned these into pools and natural-looking streams, from the lush, upmarket Tabacón to busy, family-friendly Baldi and smaller, quieter options. Most offer day or evening passes, often with a buffet.",
[("Best known", "Tabacón (upmarket)"), ("Biggest", "Baldi"), ("Quieter", "Ecotermales, Paradise"), ("Best time", "Evening, after a day of tours")],
"""
<h2 id="options">The main options</h2>
<ul>
<li><strong>Tabacón:</strong> a naturally heated river running through landscaped gardens; the most atmospheric and the priciest.</li>
<li><strong>Baldi:</strong> many pools, slides and swim-up bars; lively and popular with groups.</li>
<li><strong>Ecotermales Fortuna:</strong> limited entry times keep it calm; book ahead.</li>
<li><strong>Paradise Hot Springs:</strong> smaller, relaxed pools.</li>
<li><strong>Resort passes:</strong> several hotels sell day passes to their thermal pools.</li>
</ul>

<h2 id="free">The free river</h2>
<p>A warm river flows under a road bridge near Tabacón where locals bathe for free. There are no facilities, the rocks are slippery, and cars parked there are targets for theft, so go with a local guide or not at all.</p>

<h2 id="tips">Tips</h2>
<ul>
<li>Go in the evening, when pools are lit and the air is cooler.</li>
<li>Bring sandals and a waterproof phone pouch.</li>
<li>Many passes include dinner; compare packages that combine hot springs with a volcano hike.</li>
</ul>
""" + tours("La Fortuna hot springs", "hot spring passes and combo tours"),
[wiki("Tabacón_Hot_Springs", "Wikipedia: Tabacón Hot Springs"), SRC_ICT],
["/destinations/la-fortuna/", "/where-to-stay/la-fortuna/", "/things-to-do/arenal-volcano/"],
[("Which hot springs are best in La Fortuna?", "Tabacón for a luxurious, natural setting; Baldi for lots of pools and a lively atmosphere; Ecotermales for a calm visit with limited entry."),
 ("Are there free hot springs in La Fortuna?", "There's a warm river near Tabacón where locals bathe, but there are no facilities and car break-ins are common. A guided visit is safer.")]),

pg("/things-to-do/la-fortuna-waterfall/", TD, "La Fortuna Waterfall: Tickets, the 500 Steps and Swimming",
"La Fortuna Waterfall", "How to visit La Fortuna Waterfall: entry, the 500-step trail, swimming tips, best times and how to combine it with other Arenal activities.",
"La Fortuna Waterfall (Catarata Río Fortuna) drops about 70 metres into an emerald pool in the forest a few kilometres from town. It's managed by a local community association, and the entry fee helps fund the area. Getting to the bottom means about 500 steps down, and back up.",
[("Height", "About 70 m"), ("Steps", "About 500 each way"), ("From La Fortuna", "About 10 min by car"), ("Best time", "Opening time")],
"""
<h2 id="visit">Visiting</h2>
<p>Pay at the entrance (cards accepted), then follow the staircase down through the forest. At the bottom, you can swim in the pool to the side of the falls; the current under the falls is dangerous. Allow about 1.5–2 hours in total.</p>

<h2 id="tips">Tips</h2>
<ul>
<li>Arrive at opening time to beat tour groups.</li>
<li>Wear shoes with grip: the steps and rocks are wet.</li>
<li>The upper viewpoint is an easy alternative if you can't manage the stairs.</li>
</ul>
""" + tours("La Fortuna waterfall", "tours including La Fortuna Waterfall"),
[wiki("La_Fortuna_Waterfall", "Wikipedia: La Fortuna Waterfall"), SRC_ICT],
["/destinations/la-fortuna/", "/things-to-do/arenal-volcano/", "/things-to-do/la-fortuna-hot-springs/"],
[("Can you swim at La Fortuna Waterfall?", "Yes, in the pool beside the falls and in the river downstream. Don't swim directly under the falls."),
 ("How many steps are at La Fortuna Waterfall?", "About 500 steps down to the base, and the same back up.")]),

pg("/things-to-do/monteverde-cloud-forest/", TD, "Monteverde Cloud Forest Tours: Which Reserve, Guides and Night Walks",
"Monteverde cloud forest tours", "How to experience the Monteverde cloud forest: choosing a reserve, guided morning walks, the quetzal, night tours and what to wear.",
"A cloud forest is a mountain forest wrapped in mist for much of the year, where trees are draped in moss, orchids and bromeliads. Monteverde has several reserves, and a guided walk in the early morning is the single best way to see it: guides spot quetzals, sloths and hidden frogs that are almost impossible to find alone.",
[("Best time", "Early morning"), ("Quetzal season", "Often Jan–Jun"), ("Night walks", "Guided, about 2 h"), ("Bring", "Rain jacket and a warm layer")],
"""
<h2 id="choose">Which reserve?</h2>
<p>The <strong>Monteverde Cloud Forest Biological Reserve</strong> is the classic choice. <strong>Santa Elena</strong> is higher and quieter. <strong>Curi-Cancha</strong> is excellent for birds, including the resplendent quetzal. See <a href="/destinations/monteverde/">our Monteverde guide</a> for details.</p>

<h2 id="night">Night walks</h2>
<p>After dark, guides lead small groups with torches to find tarantulas, stick insects, glass frogs, sleeping birds and sometimes sloths and kinkajous. Several private reserves run them nightly.</p>

<h2 id="tips">Tips</h2>
<ul>
<li>Book a guide for your first morning; go back alone later if you like.</li>
<li>Mornings are clearest; afternoons are often misty and wet.</li>
<li>Binoculars make a huge difference in the canopy.</li>
</ul>
""" + tours("Monteverde cloud forest guided tour", "Monteverde guided walks and night tours"),
[("Monteverde Cloud Forest Biological Reserve", "https://reservamonteverde.com/"), wiki("Monteverde_Cloud_Forest_Reserve", "Wikipedia: Monteverde Cloud Forest Reserve")],
["/destinations/monteverde/", "/things-to-do/hanging-bridges/", "/where-to-stay/monteverde/"],
[("Is a guide worth it in Monteverde?", "Yes. In the dense, misty forest, a guide with a spotting scope finds far more wildlife than you will alone."),
 ("When is the best time to see quetzals in Monteverde?", "Often from about January to June, especially during nesting season. A guide will know where they've been seen recently.")]),

pg("/things-to-do/hanging-bridges/", TD, "Hanging Bridges in Costa Rica: Mistico, Selvatura and Sky Walk Compared",
"Costa Rica's hanging bridges", "Where to walk Costa Rica's hanging bridges: Mistico in Arenal and the Monteverde bridges at Selvatura and Sky Adventures, with tips on guides and timing.",
"Hanging bridges let you walk at canopy level, where much of the rainforest's life happens. The best-known parks are Mistico near Arenal, with views of the volcano, and Selvatura and Sky Adventures in Monteverde, where the bridges cross misty cloud forest. They're suitable for most ages and fitness levels.",
[("Arenal", "Mistico Park"), ("Monteverde", "Selvatura, Sky Adventures"), ("Walk length", "About 2–3 km"), ("Guide", "Optional, recommended")],
"""
<h2 id="arenal">Arenal: Mistico</h2>
<p>Mistico Arenal Hanging Bridges Park has a 3 km loop with long suspension bridges, a waterfall and views of Arenal on clear days. Morning and twilight tours are both popular.</p>

<h2 id="monteverde">Monteverde</h2>
<p>Selvatura and Sky Adventures both combine bridges with ziplines and other activities. The cloud forest bridges feel very different: cooler, misty and full of epiphytes.</p>

<h2 id="tips">Tips</h2>
<ul>
<li>Take a guide or a guided tour for wildlife; you'll see birds, sloths and snakes you'd otherwise miss.</li>
<li>Bridges are fine for most people with mild fear of heights; they're wide and fenced.</li>
</ul>
""" + tours("hanging bridges Costa Rica", "hanging bridge tours"),
[("Mistico Arenal Hanging Bridges Park", "https://www.misticopark.com/"), ("Selvatura Park Monteverde", "https://selvatura.com/"), SRC_ICT],
["/destinations/la-fortuna/", "/destinations/monteverde/", "/things-to-do/ziplining/"],
[("Which hanging bridges are best, Arenal or Monteverde?", "Mistico in Arenal for volcano views and lowland rainforest; Monteverde for misty cloud forest. Both are excellent."),
 ("Are hanging bridges scary?", "Most people find them fine. They're wide, fenced and stable, though they sway slightly.")]),

pg("/things-to-do/ziplining/", TD, "Ziplining in Costa Rica: Best Places, Safety and What to Expect",
"Ziplining in Costa Rica", "Where to zipline in Costa Rica: Monteverde's long cables, Arenal volcano views and beach-area courses, plus safety tips, age limits and what to wear.",
"Costa Rica helped popularise canopy ziplining, and nearly every tourist area has a course. Monteverde has some of the longest cables in the region, including 'superman' lines where you fly face down over the valley; Arenal courses add volcano views; and Guanacaste and Manuel Antonio have shorter courses near the beach.",
[("Longest lines", "Monteverde"), ("Volcano views", "Arenal"), ("Typical cost", "About US$60–110"), ("Check", "Insurance and weight limits")],
"""
<h2 id="where">Where to go</h2>
<ul>
<li><strong>Monteverde:</strong> long, high cables over cloud forest, including Tarzan swings at some parks.</li>
<li><strong>Arenal:</strong> cables with views of the volcano and Lake Arenal.</li>
<li><strong>Manuel Antonio, Jacó and Guanacaste:</strong> shorter courses that fit easily into beach days.</li>
</ul>

<h2 id="safety">Safety</h2>
<p>Choose established operators with recent good reviews, double-line safety systems and a clear briefing. Most have minimum ages and weight limits. Check that your <a href="/plan/travel-insurance/">travel insurance</a> covers ziplining.</p>

<h2 id="wear">What to wear</h2>
<p>Closed shoes, long shorts or trousers, and nothing loose. Leave phones in a zipped pocket or with the staff; many parks sell photos.</p>
""" + tours("zipline Costa Rica", "zipline tours") + insure(),
[SRC_ICT, ("100% Aventura Monteverde", "https://www.aventuracanopytour.com/")],
["/things-to-do/hanging-bridges/", "/destinations/monteverde/", "/plan/travel-insurance/"],
[("Where is the best ziplining in Costa Rica?", "Monteverde has the longest and highest cables; Arenal combines ziplines with volcano views."),
 ("Is ziplining safe in Costa Rica?", "With established operators, yes. Choose companies with double-line systems, good reviews and clear safety briefings.")]),

pg("/things-to-do/white-water-rafting/", TD, "White-Water Rafting in Costa Rica: Pacuare, Balsa and Savegre Rivers",
"White-water rafting in Costa Rica", "Where to go rafting in Costa Rica: the Pacuare River's class III–IV rapids, the Balsa near La Fortuna, the Sarapiquí and the Savegre near Manuel Antonio.",
"Costa Rica's mountain rivers make it one of the best rafting destinations in the Americas. The Pacuare, flowing through a rainforest gorge towards the Caribbean, is the classic, with class III–IV rapids and multi-day trips that stay at riverside lodges. Gentler trips near La Fortuna and Manuel Antonio suit families.",
[("Classic river", "Pacuare (class III–IV)"), ("Near La Fortuna", "Balsa River"), ("Near Manuel Antonio", "Savegre River"), ("Best water", "Green season")],
"""
<h2 id="rivers">The main rivers</h2>
<ul>
<li><strong>Pacuare:</strong> day trips from San José or Turrialba, or two-day trips with a night at a jungle lodge.</li>
<li><strong>Balsa:</strong> class II–III, easy from La Fortuna.</li>
<li><strong>Sarapiquí:</strong> options from gentle floats to class III.</li>
<li><strong>Savegre:</strong> scenic class II–III trips from Manuel Antonio.</li>
</ul>

<h2 id="safety">Safety</h2>
<p>Choose licensed operators with experienced guides and safety kayaks. Water levels change with rain, so operators may change routes. Check your insurance covers rafting.</p>
""" + tours("Pacuare River rafting", "rafting trips"),
[wiki("Pacuare_River", "Wikipedia: Pacuare River"), SRC_ICT],
["/things-to-do/ziplining/", "/destinations/la-fortuna/", "/plan/travel-insurance/"],
[("What is the best river for rafting in Costa Rica?", "The Pacuare, with class III–IV rapids through a rainforest canyon."),
 ("Can beginners go rafting in Costa Rica?", "Yes. Class II–III trips on the Balsa, Sarapiquí or Savegre suit first-timers and families.")]),

pg("/things-to-do/wildlife-and-sloths/", TD, "Where to See Sloths and Wildlife in Costa Rica",
"Where to see sloths and wildlife in Costa Rica", "The best places to see sloths, monkeys, toucans, frogs and other wildlife in Costa Rica, with tips on guides, timing and responsible viewing.",
"Costa Rica is one of the best countries in the world for seeing wildlife without special expeditions. Sloths, monkeys, toucans, coatis and colourful frogs are common in many tourist areas, and with a good guide you'll see far more. Mornings and late afternoons are the most active times.",
[("Easiest sloths", "Manuel Antonio, La Fortuna, Cahuita"), ("Wildest", "Corcovado, Tortuguero"), ("Best time", "Early morning"), ("Rule", "Never touch or feed animals")],
"""
<h2 id="where">Best places</h2>
<ul>
<li><strong>Sloths:</strong> <a href="/destinations/manuel-antonio/">Manuel Antonio</a>, guided sloth walks in La Fortuna, <a href="/destinations/cahuita/">Cahuita</a>.</li>
<li><strong>Monkeys:</strong> howler, white-faced capuchin, spider and squirrel monkeys; Corcovado has all four.</li>
<li><strong>Birds:</strong> scarlet macaws at Carara and the Osa; quetzals in Monteverde and San Gerardo de Dota; toucans almost everywhere.</li>
<li><strong>Frogs and night creatures:</strong> night walks in Monteverde, La Fortuna and Drake Bay.</li>
<li><strong>Caimans, crocodiles and otters:</strong> <a href="/destinations/tortuguero/">Tortuguero</a> canals, the Tárcoles River.</li>
</ul>

<h2 id="responsible">Responsible viewing</h2>
<p>Don't touch, feed or take selfies holding wild animals, and avoid places that offer it. Keep a distance, keep noise down, and choose guides who don't bait animals.</p>
""" + tours("sloth tour Costa Rica", "wildlife and sloth tours"),
[SRC_SINAC, SRC_ICT, ("Jaguar Rescue Center", "https://www.jaguarrescue.foundation/")],
["/destinations/osa-peninsula/", "/things-to-do/monteverde-cloud-forest/", "/destinations/tortuguero/"],
[("Where is the best place to see sloths in Costa Rica?", "Manuel Antonio, La Fortuna and Cahuita are among the easiest, especially with a guide."),
 ("Can you hold a sloth in Costa Rica?", "You shouldn't. Handling stresses wild animals, and responsible sanctuaries don't allow it.")]),

pg("/things-to-do/turtle-nesting/", TD, "Turtle Nesting in Costa Rica: Where and When to See Sea Turtles",
"Sea turtle nesting in Costa Rica", "When and where to see nesting sea turtles in Costa Rica: green turtles in Tortuguero, olive ridley arribadas at Ostional, leatherbacks and responsible tours.",
"Several species of sea turtle nest on Costa Rica's beaches. The most famous spectacle is green turtles nesting in Tortuguero from about July to October, and the mass arribadas of olive ridleys at Ostional. Turtle watching is at night, in small groups with a certified guide, and is strictly regulated to protect nesting females.",
[("Green turtles", "Tortuguero, about Jul–Oct"), ("Olive ridley arribadas", "Ostional, mainly rainy season"), ("Leatherbacks", "Caribbean Mar–May; Pacific Oct–Feb"), ("Tours", "Guided only, no lights")],
"""
<h2 id="where">Where and when</h2>
<ul>
<li><strong>Tortuguero:</strong> green turtles from about July to October, peaking in August; leatherbacks in smaller numbers about March to May. See <a href="/destinations/tortuguero/">Tortuguero</a>.</li>
<li><strong>Ostional (near Nosara):</strong> olive ridley arribadas several times a year, most often in the rainy season. See <a href="/destinations/nosara/">Nosara</a>.</li>
<li><strong>Playa Grande (near Tamarindo):</strong> leatherbacks, about October to February, now in low numbers.</li>
</ul>

<h2 id="rules">Rules on the beach</h2>
<p>No flash, torches or phone screens; dark clothing; stay behind your guide; never touch turtles or hatchlings. Hatchling releases should only happen naturally, not as a show.</p>
""" + tours("Tortuguero turtle tour", "turtle nesting tours"),
[("Sea Turtle Conservancy", "https://conserveturtles.org/"), wiki("Ostional_Wildlife_Refuge", "Wikipedia: Ostional Wildlife Refuge"), SRC_SINAC],
["/destinations/tortuguero/", "/destinations/nosara/", "/plan/best-time-to-visit/"],
[("When is turtle season in Costa Rica?", "Green turtles nest in Tortuguero from about July to October; olive ridley arribadas at Ostional happen mainly in the rainy season."),
 ("Can you see turtles without a guide?", "No. Night access to nesting beaches in protected areas requires a certified guide.")]),

pg("/things-to-do/whale-watching/", TD, "Whale Watching in Costa Rica: Uvita, Drake Bay and When to Go",
"Whale watching in Costa Rica", "When and where to see humpback whales in Costa Rica: Marino Ballena National Park near Uvita, Drake Bay and Golfo Dulce, with seasons and tour tips.",
"Humpback whales visit Costa Rica's southern Pacific coast twice a year: from the southern hemisphere from about late July to October, and from the northern hemisphere from about December to March. That makes the area around Uvita one of the longest whale-watching seasons in the world. Dolphins are seen year round.",
[("Southern humpbacks", "About late Jul–Oct"), ("Northern humpbacks", "About Dec–Mar"), ("Best base", "Uvita"), ("Festival", "Whale and Dolphin Festival, Sept")],
"""
<h2 id="where">Where to go</h2>
<ul>
<li><strong>Uvita and Marino Ballena National Park:</strong> the main hub, with many licensed boat operators. See <a href="/destinations/uvita/">Uvita</a>.</li>
<li><strong>Drake Bay:</strong> combine whales with Caño Island snorkelling.</li>
<li><strong>Golfo Dulce:</strong> calm waters where mothers and calves rest.</li>
</ul>

<h2 id="tours">Choosing a tour</h2>
<p>Boats leave in the morning, when the sea is calmest. Choose operators that follow Costa Rica's whale-watching rules on distance and speed. Seasickness tablets help on choppy days.</p>
""" + tours("Uvita whale watching tour", "whale watching tours"),
[wiki("Marino_Ballena_National_Park", "Wikipedia: Marino Ballena National Park"), SRC_SINAC, SRC_ICT],
["/destinations/uvita/", "/destinations/osa-peninsula/", "/plan/best-time-to-visit/"],
[("What is the best month for whale watching in Costa Rica?", "September is often the best month, at the peak of the southern humpback season near Uvita."),
 ("Can you see whales from shore in Costa Rica?", "Occasionally, but a boat tour gives a much better chance and a closer view.")]),

pg("/things-to-do/surfing/", TD, "Surfing in Costa Rica: Best Beaches for Beginners and Experienced Surfers",
"Surfing in Costa Rica", "Where to surf in Costa Rica: beginner beaches like Tamarindo and Playa Guiones, classic breaks like Witch's Rock, Pavones and Salsa Brava, seasons and surf lessons.",
"Costa Rica has surf on both coasts almost all year, with warm water and a huge choice of surf schools. Beginners do well at Tamarindo, Nosara's Playa Guiones, Sámara and Playa Carmen; experienced surfers head for Witch's Rock, Playa Hermosa near Jacó, Pavones and Puerto Viejo's Salsa Brava.",
[("Best for beginners", "Tamarindo, Guiones, Sámara"), ("Big swell season", "About Apr–Oct, Pacific"), ("Caribbean season", "About Dec–Mar"), ("Water", "Warm, no wetsuit needed")],
"""
<h2 id="beginners">For beginners</h2>
<ul>
<li><a href="/destinations/tamarindo/">Tamarindo</a>: gentle waves and dozens of schools.</li>
<li><a href="/destinations/nosara/">Playa Guiones, Nosara</a>: consistent and uncrowded.</li>
<li><a href="/destinations/samara/">Sámara</a>: smaller waves inside the reef.</li>
<li>Playa Carmen, Santa Teresa, with lessons.</li>
</ul>

<h2 id="experienced">For experienced surfers</h2>
<ul>
<li>Witch's Rock and Ollie's Point, by boat from Coco or Tamarindo.</li>
<li>Playa Hermosa, south of Jacó, a powerful beach break.</li>
<li>Pavones, one of the longest left-hand waves in the world.</li>
<li>Salsa Brava, Puerto Viejo, a shallow reef break in the Caribbean season.</li>
</ul>

<h2 id="safety">Safety</h2>
<p>Learn about rip currents before you paddle out, and respect locals in the line-up. Sunburn happens fast; wear a rash guard.</p>
""" + tours("surf lesson Costa Rica", "surf lessons"),
[SRC_ICT, wiki("Surfing_in_Costa_Rica", "Wikipedia: Surfing in Costa Rica")],
["/destinations/tamarindo/", "/destinations/santa-teresa/", "/destinations/nosara/"],
[("Where is the best place to learn to surf in Costa Rica?", "Tamarindo, Playa Guiones in Nosara and Sámara are excellent for first lessons."),
 ("When is surf season in Costa Rica?", "The Pacific coast has surf all year, with the biggest swells from about April to October. The Caribbean is best from about December to March.")]),

pg("/things-to-do/snorkelling-and-diving/", TD, "Snorkelling and Diving in Costa Rica: Caño Island, Catalinas and Cahuita",
"Snorkelling and diving in Costa Rica", "The best snorkelling and diving in Costa Rica: Caño Island, the Catalina and Bat islands, Cahuita's reef, Isla Tortuga and Cocos Island liveaboards.",
"Costa Rica isn't a classic Caribbean-reef destination, but it has excellent diving with big animals. Caño Island off the Osa Peninsula and the Catalina and Bat islands off Guanacaste are the main dive sites, while Cocos Island, a 36-hour boat ride offshore, is one of the world's top shark dives. Snorkelling is best at Caño Island and Cahuita.",
[("Best snorkelling", "Caño Island, Cahuita"), ("Guanacaste diving", "Catalina and Bat islands"), ("World-class", "Cocos Island liveaboards"), ("Visibility", "Varies with season and rain")],
"""
<h2 id="sites">Main sites</h2>
<ul>
<li><strong>Caño Island:</strong> a biological reserve reached from Drake Bay or Uvita, with reef sharks, turtles and rays. Visitor numbers are capped.</li>
<li><strong>Catalina Islands:</strong> manta rays in season, from Playas del Coco or Flamingo.</li>
<li><strong>Bat Islands:</strong> bull sharks for experienced divers, seasonally.</li>
<li><strong>Cahuita:</strong> guided snorkelling on the reef in calm months.</li>
<li><strong>Cocos Island:</strong> liveaboard trips only, for hammerheads and whale sharks.</li>
</ul>
""" + tours("Cano Island snorkeling", "snorkelling and diving trips"),
[wiki("Caño_Island", "Wikipedia: Caño Island"), wiki("Cocos_Island", "Wikipedia: Cocos Island"), SRC_SINAC],
["/destinations/osa-peninsula/", "/destinations/papagayo/", "/destinations/cahuita/"],
[("Where is the best snorkelling in Costa Rica?", "Caño Island off the Osa Peninsula, followed by Cahuita's reef in calm conditions."),
 ("Is Costa Rica good for diving?", "Yes, especially for big animals: rays and sharks at the Catalina and Bat islands, and world-class shark diving at Cocos Island.")]),

pg("/things-to-do/coffee-and-chocolate-tours/", TD, "Coffee and Chocolate Tours in Costa Rica",
"Coffee and chocolate tours in Costa Rica", "Where to take coffee and chocolate tours in Costa Rica: Central Valley estates, Monteverde farms, Tarrazú, La Fortuna chocolate tours and Caribbean cacao.",
"Coffee shaped modern Costa Rica, and a farm tour is a great way to understand the country. You'll see the whole process from cherry to cup, and usually taste the result. Chocolate tours, especially in La Fortuna and on the Caribbean coast, show how cacao is grown and made into chocolate.",
[("Near SJO", "Central Valley estates"), ("Monteverde", "Small family farms"), ("Famous region", "Tarrazú"), ("Cacao", "La Fortuna, Caribbean coast")],
"""
<h2 id="coffee">Coffee tours</h2>
<p>Large estates near San José and Alajuela offer polished tours that fit easily into an arrival or departure day. In Monteverde, small family farms show traditional methods and often include sugar cane and chocolate. Tarrazú, south of San José, is the country's most famous high-altitude coffee region. Harvest season is roughly November to March.</p>

<h2 id="chocolate">Chocolate tours</h2>
<p>La Fortuna has several hands-on chocolate tours. On the Caribbean coast, small farms near Puerto Viejo, some run by Bribri families, show how cacao is grown and processed.</p>
""" + tours("coffee tour Costa Rica", "coffee and chocolate tours"),
[SRC_ICT, wiki("Coffee_production_in_Costa_Rica", "Wikipedia: Coffee production in Costa Rica")],
["/destinations/monteverde/", "/destinations/san-jose/", "/destinations/puerto-viejo/"],
[("When is coffee harvest in Costa Rica?", "Roughly November to March, varying with altitude."),
 ("Where is the best coffee tour in Costa Rica?", "Monteverde's family farms for an intimate tour; Central Valley estates for convenience near San José.")]),

pg("/things-to-do/poas-and-irazu-volcanoes/", TD, "Poás and Irazú Volcanoes: Tickets, Status and Day Trips from San José",
"Poás and Irazú volcanoes", "How to visit Poás and Irazú volcanoes from San José: online tickets, timed entry, closures for volcanic activity, best times for clear views and combining with coffee or Orosi.",
"Poás and Irazú are the two volcanoes you can visit on a day trip from San José. Poás has a huge crater with an acidic lake; Irazú is Costa Rica's highest active volcano, at about 3,430 metres, with a lunar landscape and, on rare clear days, views towards both coasts. Both require advance online tickets, and Poás has closed at times because of volcanic activity.",
[("Poás", "About US$15, timed online entry"), ("Irazú", "Online tickets, about 3,430 m"), ("Best views", "Early morning, dry season"), ("Check before", "Volcanic activity status")],
"""
<h2 id="poas">Poás</h2>
<p>Visits are timed, with a short walk to the crater viewpoint and a limited time at the rim. Clouds often roll in by mid-morning, so book the earliest slot. Check SINAC and news reports before you go, as eruptive activity has closed the park at times.</p>

<h2 id="irazu">Irazú</h2>
<p>A road climbs almost to the summit, making it easy to visit. It's cold and windy at the top, so bring layers. Combine with the Orosi Valley, Cartago's basilica or Lankester Botanical Garden.</p>
""" + tours("Poas Volcano tour", "Poás and Irazú day trips"),
[SRC_SINAC, wiki("Poás_Volcano", "Wikipedia: Poás Volcano"), wiki("Irazú_Volcano", "Wikipedia: Irazú Volcano")],
["/destinations/san-jose/", "/plan/national-park-tickets/", "/things-to-do/coffee-and-chocolate-tours/"],
[("Is Poás Volcano open?", "It has closed at times because of volcanic activity. Check the SINAC site and recent news before booking."),
 ("Do you need tickets in advance for Irazú?", "Yes. Irazú and Poás tickets are sold online through SINAC.")]),

# ---------------------------------------------------------------- WHERE TO STAY
pg("/where-to-stay/la-fortuna/", WS, "Where to Stay in La Fortuna: Town vs Volcano-View Hotels",
"Where to stay in La Fortuna", "Where to stay in La Fortuna and Arenal: in town for walkable restaurants, on the road to the volcano for views and hot springs, or by Lake Arenal for peace.",
"La Fortuna has three main areas to stay. The town itself is walkable and best for restaurants and tours on a budget. The road west towards the volcano has resorts with volcano views and their own hot springs. Lake Arenal, further west, is quiet and scenic but more remote.",
[("Walkable", "La Fortuna town"), ("Volcano views", "Road to Arenal, near Tabacón"), ("Quiet", "Lake Arenal"), ("Nights", "3")],
"""
<h2 id="areas">Areas compared</h2>
<ul>
<li><strong>La Fortuna town:</strong> guesthouses and mid-range hotels close to restaurants and tour pick-ups.</li>
<li><strong>Road to the volcano:</strong> resorts with thermal pools and views of the cone; you'll need a car or taxis.</li>
<li><strong>Lake Arenal:</strong> lodges with lake views, closer to the jeep-boat-jeep and the drive to Monteverde.</li>
</ul>
<p>See <a href="/destinations/la-fortuna/">La Fortuna</a> and <a href="/things-to-do/la-fortuna-hot-springs/">hot springs</a>.</p>
""" + stay("La Fortuna, Costa Rica", "hotels in La Fortuna"),
[SRC_ICT, wiki("La_Fortuna,_San_Carlos", "Wikipedia: La Fortuna")],
["/destinations/la-fortuna/", "/things-to-do/la-fortuna-hot-springs/", "/where-to-stay/monteverde/"],
[("Is it better to stay in La Fortuna town or near the volcano?", "Town is cheaper and walkable; the volcano road gives views and hot springs at your hotel."),
 ("Do you need a car in La Fortuna?", "Not if you stay in town and book tours with pick-ups. For hotels on the volcano road, a car or taxis help.")]),

pg("/where-to-stay/monteverde/", WS, "Where to Stay in Monteverde: Santa Elena vs the Forest Road",
"Where to stay in Monteverde", "Where to stay in Monteverde: Santa Elena town for convenience, the road towards the reserve for forest lodges, and what to look for in a cloud forest hotel.",
"Most hotels in Monteverde are either in or near Santa Elena, the small town with restaurants and tour offices, or along the road towards the Monteverde reserve, where lodges sit in the forest. It's cool here, so heating or warm bedding matters more than air conditioning.",
[("Convenient", "Santa Elena"), ("In the forest", "Road to the reserve"), ("Climate", "Cool and misty"), ("Nights", "2–3")],
"""
<h2 id="areas">Areas compared</h2>
<ul>
<li><strong>Santa Elena:</strong> walk to restaurants; good for budget and mid-range stays.</li>
<li><strong>Road to the reserve (Cerro Plano):</strong> forest lodges with birds in the garden, a short drive from both town and the reserves.</li>
</ul>
<p>See <a href="/destinations/monteverde/">Monteverde</a>.</p>
""" + stay("Monteverde, Costa Rica", "hotels in Monteverde"),
[SRC_ICT, wiki("Monteverde", "Wikipedia: Monteverde")],
["/destinations/monteverde/", "/things-to-do/monteverde-cloud-forest/", "/where-to-stay/la-fortuna/"],
[("Where should I stay in Monteverde?", "Santa Elena for convenience and restaurants; the road towards the reserve for a quiet forest lodge."),
 ("Is Monteverde cold at night?", "It's cool, often around 15 °C at night. Look for hotels with good bedding or heating.")]),

pg("/where-to-stay/manuel-antonio/", WS, "Where to Stay in Manuel Antonio: Hillside, Beach or Quepos",
"Where to stay in Manuel Antonio", "Where to stay in Manuel Antonio: hillside hotels with ocean views, near the park entrance and beach, or Quepos for value, plus tips on hills and parking.",
"Manuel Antonio's hotels line a hilly road between Quepos and the national park. Hillside hotels have spectacular ocean views; places near the bottom are walkable to the beach and the park entrance; and Quepos town is cheaper and closer to the marina.",
[("Views", "Hillside hotels"), ("Walk to beach and park", "Lower Manuel Antonio"), ("Value", "Quepos"), ("Nights", "3")],
"""
<h2 id="areas">Areas compared</h2>
<ul>
<li><strong>Hillside:</strong> sunsets and wildlife from your balcony, but steep roads; you'll drive or use the bus.</li>
<li><strong>Near the park and Playa Espadilla:</strong> walk to the beach and the park entrance early.</li>
<li><strong>Quepos:</strong> lower prices, local restaurants and the marina for boat trips.</li>
</ul>
<p>See <a href="/destinations/manuel-antonio/">Manuel Antonio</a>.</p>
""" + stay("Manuel Antonio, Costa Rica", "hotels in Manuel Antonio"),
[SRC_ICT, wiki("Manuel_Antonio_National_Park", "Wikipedia: Manuel Antonio National Park")],
["/destinations/manuel-antonio/", "/plan/national-park-tickets/", "/where-to-stay/guanacaste-beaches/"],
[("Is it better to stay in Quepos or Manuel Antonio?", "Manuel Antonio for views and beach access; Quepos for value and the marina."),
 ("Can you walk to Manuel Antonio National Park from your hotel?", "From hotels near the bottom of the hill, yes. From hillside hotels you'll usually drive or take the local bus.")]),

pg("/where-to-stay/guanacaste-beaches/", WS, "Where to Stay in Guanacaste: Choosing the Right Beach",
"Where to stay in Guanacaste", "Which Guanacaste beach to stay at: Papagayo for resorts, Coco and Hermosa for convenience, Flamingo and Conchal, Tamarindo for action, Nosara and Sámara for calm.",
"Guanacaste's beaches suit very different trips. Choose Papagayo or Conchal for resorts, Playa Hermosa or Sámara for calm water, Tamarindo for surf and nightlife, and Nosara for a laid-back surf-and-yoga stay. The closer you are to Liberia airport, the easier the transfer.",
[("Resorts", "Papagayo, Conchal"), ("Calm swimming", "Hermosa, Sámara"), ("Lively", "Tamarindo, Coco"), ("Laid-back", "Nosara")],
"""
<h2 id="beaches">Beaches compared</h2>
<ul>
<li><strong><a href="/destinations/papagayo/">Papagayo and Playas del Coco</a>:</strong> 30–40 minutes from LIR.</li>
<li><strong>Flamingo and Conchal:</strong> upscale, with white-shell sand at Conchal.</li>
<li><strong><a href="/destinations/tamarindo/">Tamarindo</a>:</strong> busy surf town.</li>
<li><strong><a href="/destinations/nosara/">Nosara</a> and <a href="/destinations/samara/">Sámara</a>:</strong> further south, quieter.</li>
</ul>
""" + stay("Guanacaste, Costa Rica", "beach hotels in Guanacaste"),
[SRC_LIR, SRC_ICT],
["/destinations/tamarindo/", "/where-to-stay/all-inclusive-resorts/", "/destinations/samara/"],
[("Which Guanacaste beach is best for families?", "Playa Hermosa, Sámara and the Papagayo resorts usually have calmer water and good facilities."),
 ("Which beach is closest to Liberia airport?", "Playas del Coco, Playa Hermosa and the Papagayo Peninsula, about 30–40 minutes away.")]),

pg("/where-to-stay/caribbean-coast/", WS, "Where to Stay on Costa Rica's Caribbean Coast: Puerto Viejo, Cocles, Punta Uva, Cahuita",
"Where to stay on the Caribbean coast", "Where to stay on Costa Rica's southern Caribbean coast: Puerto Viejo for action, Cocles and Playa Chiquita for jungle stays, Punta Uva for calm water, Cahuita for quiet.",
"On the southern Caribbean coast, the choice is between lively Puerto Viejo town, jungle lodges along the road to Manzanillo, and quiet Cahuita to the north. Most visitors get around by bicycle, so staying near the beach you like best is the key decision.",
[("Lively", "Puerto Viejo town"), ("Jungle stays", "Cocles, Playa Chiquita"), ("Calm swimming", "Punta Uva"), ("Quiet village", "Cahuita")],
"""
<h2 id="areas">Areas compared</h2>
<ul>
<li><strong>Puerto Viejo town:</strong> restaurants, bars and tour offices on your doorstep.</li>
<li><strong>Cocles and Playa Chiquita:</strong> cabins and lodges in the forest, a short bike ride from town.</li>
<li><strong>Punta Uva and Manzanillo:</strong> calm water and quiet, further from restaurants.</li>
<li><strong><a href="/destinations/cahuita/">Cahuita</a>:</strong> a small village by the national park.</li>
</ul>
""" + stay("Puerto Viejo de Talamanca", "places to stay on the Caribbean coast"),
[SRC_ICT, wiki("Puerto_Viejo_de_Talamanca", "Wikipedia: Puerto Viejo de Talamanca")],
["/destinations/puerto-viejo/", "/destinations/cahuita/", "/where-to-stay/eco-lodges/"],
[("Where should I stay near Puerto Viejo?", "In town for nightlife and restaurants; Cocles or Playa Chiquita for jungle cabins; Punta Uva for calm swimming."),
 ("Do you need a car on the Caribbean coast?", "Not really. Bicycles, buses and taxis cover the coast road between Cahuita and Manzanillo.")]),

pg("/where-to-stay/all-inclusive-resorts/", WS, "All-Inclusive Resorts in Costa Rica: Where They Are and What to Expect",
"All-inclusive resorts in Costa Rica", "Where Costa Rica's all-inclusive resorts are: mainly Guanacaste's Papagayo Gulf, Playa Conchal and Tamarindo area, plus what's included and when they make sense.",
"Most of Costa Rica's all-inclusive resorts are in Guanacaste, close to Liberia airport, especially around the Gulf of Papagayo and Playa Conchal. They're good for a relaxed beach holiday with children or for combining a few resort days with tours, but in Costa Rica much of the appeal is outside the resort.",
[("Main area", "Gulf of Papagayo"), ("Also", "Playa Conchal, Tamarindo area"), ("Closest airport", "Liberia (LIR)"), ("Tip", "Add a night or two inland")],
"""
<h2 id="where">Where they are</h2>
<p>The biggest concentration is on and around the <a href="/destinations/papagayo/">Papagayo Peninsula</a>, Playa Hermosa and Playa Panamá, 30–40 minutes from LIR. Playa Conchal and the Flamingo area have several large resorts too.</p>

<h2 id="tips">Tips</h2>
<ul>
<li>Check what tours and drinks are actually included.</li>
<li>Resorts in the Gulf of Papagayo can be windy from about December to March.</li>
<li>Consider two or three nights at La Fortuna or Rincón de la Vieja before the resort part.</li>
</ul>
""" + stay("Papagayo Peninsula, Costa Rica", "all-inclusive and resort stays"),
[SRC_LIR, SRC_ICT],
["/destinations/papagayo/", "/where-to-stay/guanacaste-beaches/", "/destinations/rincon-de-la-vieja/"],
[("Where are the all-inclusive resorts in Costa Rica?", "Mostly in Guanacaste: the Papagayo Gulf, Playa Hermosa, Playa Panamá and Playa Conchal."),
 ("Is an all-inclusive worth it in Costa Rica?", "For a relaxed beach holiday, yes. To see the country's wildlife and volcanoes, combine it with a few nights inland.")]),

pg("/where-to-stay/eco-lodges/", WS, "Eco-Lodges in Costa Rica: Where to Stay in the Rainforest",
"Eco-lodges in Costa Rica", "The best areas for eco-lodges in Costa Rica: the Osa Peninsula, Tortuguero, Sarapiquí, Monteverde and the Caribbean coast, plus what 'eco' should mean.",
"Staying in a rainforest lodge is one of the best ways to see Costa Rica's wildlife, often from your balcony. The most immersive lodges are on the Osa Peninsula and in Tortuguero, where meals and guided tours are usually included. Sarapiquí, Monteverde and the Caribbean coast have easier-to-reach options.",
[("Wildest", "Osa Peninsula, Tortuguero"), ("Easy access", "Sarapiquí, Monteverde"), ("Often included", "Meals and guided walks"), ("Look for", "CST certification")],
"""
<h2 id="areas">Where to find them</h2>
<ul>
<li><strong><a href="/destinations/osa-peninsula/">Osa Peninsula</a>:</strong> remote lodges near Corcovado and Drake Bay.</li>
<li><strong><a href="/destinations/tortuguero/">Tortuguero</a>:</strong> canal-side lodges with packages.</li>
<li><strong>Sarapiquí:</strong> lowland rainforest lodges about 1.5–2 hours from San José.</li>
<li><strong>Monteverde and the Caribbean coast:</strong> forest cabins close to towns.</li>
</ul>

<h2 id="eco">What "eco" should mean</h2>
<p>Look for Costa Rica's Certification for Sustainable Tourism (CST), local guides and staff, and real conservation work, not just the word "eco" in the name.</p>
""" + stay("Drake Bay, Costa Rica", "rainforest lodges"),
[("ICT: Certification for Sustainable Tourism (CST)", "https://www.ict.go.cr/"), SRC_ICT],
["/destinations/osa-peninsula/", "/destinations/tortuguero/", "/things-to-do/wildlife-and-sloths/"],
[("What is the best area for eco-lodges in Costa Rica?", "The Osa Peninsula for the wildest experience; Sarapiquí and Monteverde for easier access."),
 ("What is CST certification?", "Costa Rica's Certification for Sustainable Tourism, run by the tourism board, rates businesses on environmental and social practices.")]),

pg("/where-to-stay/near-sjo-airport/", WS, "Hotels Near San José Airport (SJO): Where to Stay Before or After a Flight",
"Where to stay near San José airport", "Where to stay near Juan Santamaría airport (SJO): Alajuela hotels with shuttles, Heredia and coffee-farm stays, and Escazú, with tips for late arrivals.",
"If you land late or fly out early, sleeping near Juan Santamaría airport (SJO) makes sense. Alajuela has many hotels within 10–15 minutes, several with free airport shuttles. Heredia and the coffee country north of the airport have quieter, greener options, and Escazú suits travellers who want restaurants and shopping.",
[("Closest", "Alajuela, 10–15 min"), ("Quieter", "Heredia hills, coffee farms"), ("Restaurants", "Escazú, about 30 min"), ("Shuttle", "Many hotels offer one")],
"""
<h2 id="areas">Areas compared</h2>
<ul>
<li><strong>Alajuela:</strong> the most convenient; check for a free airport shuttle.</li>
<li><strong>Heredia hills:</strong> boutique hotels among coffee farms, about 20–30 minutes away.</li>
<li><strong>Escazú and Santa Ana:</strong> more restaurants and shopping, about 30 minutes in light traffic.</li>
</ul>
<p>See <a href="/plan/sjo-airport/">the SJO airport guide</a>.</p>
""" + stay("Alajuela, Costa Rica", "hotels near SJO airport"),
[SRC_SJO, SRC_ICT],
["/plan/sjo-airport/", "/destinations/san-jose/", "/plan/getting-there/"],
[("Should I stay near San José airport on arrival?", "If you land after about 3 pm, yes. It avoids driving mountain roads in the dark."),
 ("Do hotels near SJO have airport shuttles?", "Many in Alajuela do, sometimes free. Check when you book.")]),
]
