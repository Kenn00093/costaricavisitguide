"""Costa Rica Visit Guide: Destinations (18 pages)."""
from helpers import CHECKED, tours, stay, cars, wiki, SRC_SINAC, SRC_PARKS_2026, SRC_PARK_TICKETS, SRC_ICT, SRC_LIR, SRC_SJO

T = " | Costa Rica Visit Guide"


def dest(path, title, h1, desc, lead, facts, body, sources, related, faq):
    return {"path": path, "title": title + T, "h1": h1, "kicker": "Destinations", "description": desc, "lead": lead,
            "checked": CHECKED, "facts": facts, "body": body, "sources": sources, "related": related, "faq": faq}


PAGES3 = [
dest("/destinations/san-jose/", "San José, Costa Rica: Is It Worth Visiting? Museums, Markets and Day Trips",
"San José", "A practical guide to San José, Costa Rica's capital: whether to stay, the best museums and neighbourhoods, the Central Market, safety and day trips.",
"Most visitors pass through San José on the way to somewhere else, and many skip the city entirely by staying near the airport in Alajuela. But a day in the capital is worthwhile if you like museums and food: the National Theatre, the Pre-Columbian Gold Museum and the Central Market are all within walking distance, and Barrio Escalante has some of the country's best restaurants.",
[("Altitude", "About 1,150 m, mild all year"), ("Time needed", "One day is plenty"), ("From SJO airport", "About 30–60 min by road"), ("Best area to eat", "Barrio Escalante")],
"""
<h2 id="see">What to see</h2>
<ul>
<li><strong>Teatro Nacional:</strong> the 1897 National Theatre, with guided tours and a café.</li>
<li><strong>Museos del Banco Central:</strong> the Pre-Columbian Gold Museum, under the Plaza de la Cultura.</li>
<li><strong>Museo del Jade:</strong> a large collection of pre-Columbian jade.</li>
<li><strong>Mercado Central:</strong> the 1880 covered market, with sodas serving cheap lunches.</li>
<li><strong>Museo Nacional:</strong> history and archaeology in a former army barracks.</li>
</ul>

<h2 id="stay">Where to stay</h2>
<p>For a short stopover, Escazú and Santa Ana (west, near the highway) or Alajuela near the airport are the easiest bases. Barrio Amón and Barrio Escalante suit travellers who want to walk to museums and restaurants. See <a href="/where-to-stay/near-sjo-airport/">hotels near SJO</a>.</p>

<h2 id="safety">Safety</h2>
<p>Central San José has pickpockets and bag snatchers. Keep valuables out of sight, use ride-hailing apps or registered red taxis at night, and avoid quiet streets after dark.</p>

<h2 id="day-trips">Day trips</h2>
<p>From San José you can visit <a href="/things-to-do/poas-and-irazu-volcanoes/">Poás and Irazú volcanoes</a>, coffee farms in the Central Valley, the Orosi Valley, or go rafting on the Pacuare from Turrialba.</p>
""" + tours("San Jose Costa Rica day trip", "day trips from San José"),
[wiki("San_José,_Costa_Rica", "Wikipedia: San José, Costa Rica"), ("Teatro Nacional de Costa Rica", "https://www.teatronacional.go.cr/"), ("Museos del Banco Central", "https://www.museosdelbancocentral.org/")],
["/where-to-stay/near-sjo-airport/", "/things-to-do/poas-and-irazu-volcanoes/", "/things-to-do/coffee-and-chocolate-tours/"],
[("Is San José worth visiting?", "For a day, yes, if you enjoy museums, markets and food. Most visitors spend their time elsewhere and treat San José as a stopover."),
 ("Where should I stay in San José for one night?", "Near the airport in Alajuela for convenience, or Escazú or Barrio Escalante if you want restaurants nearby.")]),

dest("/destinations/la-fortuna/", "La Fortuna and Arenal Volcano: Complete Visitor Guide",
"La Fortuna and Arenal Volcano", "A guide to La Fortuna and the Arenal area: getting there, the volcano park, waterfall, hot springs, hanging bridges, tours and how many days to stay.",
"La Fortuna is the town at the foot of Arenal Volcano and Costa Rica's adventure capital. Within a short drive you have lava-flow trails, a 70-metre waterfall, hot springs, hanging bridges, rafting, canyoning and wildlife tours. Arenal's last major eruptive period ended in 2010; today the cone is quiet, often hidden in cloud, and you can't climb to the top.",
[("From SJO", "About 3 h by road"), ("Stay", "At least 3 nights"), ("Volcano summit", "Closed, no climbing"), ("Weather", "Rain possible any month")],
"""
<h2 id="do">Things to do</h2>
<ul>
<li><a href="/things-to-do/arenal-volcano/">Arenal Volcano National Park</a> and the private Arenal 1968 trails, over old lava flows.</li>
<li><a href="/things-to-do/la-fortuna-waterfall/">La Fortuna Waterfall</a>, down about 500 steps.</li>
<li><a href="/things-to-do/la-fortuna-hot-springs/">Hot springs</a>, from luxury resorts to day passes.</li>
<li><a href="/things-to-do/hanging-bridges/">Hanging bridges</a> through the rainforest canopy.</li>
<li>Rafting on the Balsa River, canyoning, ziplining and guided sloth walks.</li>
<li>Lake Arenal for kayaking, and the jeep-boat-jeep transfer to Monteverde.</li>
</ul>

<h2 id="days">How long to stay</h2>
<p>Three nights is the sweet spot: enough for the volcano trails, waterfall, a bridge or wildlife walk and an evening at the hot springs, plus a spare morning in case cloud hides the volcano.</p>

<h2 id="getting-there">Getting there</h2>
<p>From SJO, drive about 3 hours via San Ramón or Ciudad Quesada, or take a shared shuttle. From Liberia airport it's also about 3 hours. You don't need a 4x4 for the main roads.</p>
<p>Where to sleep: <a href="/where-to-stay/la-fortuna/">where to stay in La Fortuna</a>.</p>
""" + tours("La Fortuna Arenal", "tours in La Fortuna"),
[SRC_SINAC, wiki("Arenal_Volcano", "Wikipedia: Arenal Volcano"), SRC_ICT],
["/where-to-stay/la-fortuna/", "/things-to-do/la-fortuna-hot-springs/", "/destinations/monteverde/"],
[("How many days do you need in La Fortuna?", "Three nights is ideal: enough for the volcano trails, waterfall, a canopy or wildlife tour and the hot springs, with a buffer for cloudy weather."),
 ("Can you hike to the top of Arenal Volcano?", "No. Hiking to the summit is prohibited. Trails in the national park and nearby reserves take you over old lava flows with views of the cone.")]),

dest("/destinations/monteverde/", "Monteverde Cloud Forest: Visitor Guide to Reserves, Bridges and Night Walks",
"Monteverde", "A guide to Monteverde and Santa Elena: which cloud forest reserve to visit, hanging bridges and ziplines, night walks, coffee tours and how to get there.",
"Monteverde is a cool, misty mountain area in the Tilarán range, known for its cloud forests, hanging bridges and some of Costa Rica's longest ziplines. The area was settled in the 1950s by Quaker families from the US, who helped protect the forest that now draws visitors from around the world. The main town is Santa Elena.",
[("Altitude", "About 1,300–1,600 m"), ("Temperature", "Often 15–22 °C"), ("From La Fortuna", "About 3 h by road or jeep-boat-jeep"), ("Stay", "2–3 nights")],
"""
<h2 id="reserves">Cloud forest reserves</h2>
<ul>
<li><strong>Monteverde Cloud Forest Biological Reserve:</strong> the best known, managed by the Tropical Science Center.</li>
<li><strong>Santa Elena Cloud Forest Reserve:</strong> community-run, higher and often quieter.</li>
<li><strong>Curi-Cancha:</strong> a private reserve with open areas that are good for birds, including the resplendent quetzal.</li>
<li><strong>Children's Eternal Rainforest (Bosque Eterno de los Niños):</strong> the country's largest private reserve, with the Bajo del Tigre trail.</li>
</ul>
<p>A guide makes a huge difference in the cloud forest, where animals hide in dense green. See <a href="/things-to-do/monteverde-cloud-forest/">Monteverde cloud forest tours</a>.</p>

<h2 id="more">More to do</h2>
<p>Walk the <a href="/things-to-do/hanging-bridges/">hanging bridges</a>, ride one of the long <a href="/things-to-do/ziplining/">zipline</a> courses, join a guided night walk, or visit a coffee and chocolate farm.</p>

<h2 id="getting-there">Getting there</h2>
<p>Main access roads are now largely paved, but the last stretches are steep and winding. From La Fortuna, the jeep-boat-jeep transfer across Lake Arenal is the favourite option. From SJO, allow about 3–3.5 hours.</p>
<p>See <a href="/where-to-stay/monteverde/">where to stay in Monteverde</a>.</p>
""" + tours("Monteverde", "tours in Monteverde"),
[("Monteverde Cloud Forest Biological Reserve (Tropical Science Center)", "https://reservamonteverde.com/"), wiki("Monteverde_Cloud_Forest_Reserve", "Wikipedia: Monteverde Cloud Forest Reserve"), SRC_ICT],
["/things-to-do/monteverde-cloud-forest/", "/where-to-stay/monteverde/", "/destinations/la-fortuna/"],
[("Is Monteverde worth it?", "Yes, if you enjoy forests, birds and cooler weather. It's a very different experience from the beaches and lowland rainforest."),
 ("Which is better, Monteverde reserve or Santa Elena?", "Monteverde is larger and better known; Santa Elena is higher, community-run and often quieter. Both are excellent with a guide.")]),

dest("/destinations/manuel-antonio/", "Manuel Antonio National Park and Quepos: Visitor Guide (2026)",
"Manuel Antonio", "A guide to Manuel Antonio National Park and Quepos: tickets, the Tuesday closure, guides, wildlife, beaches, what you can't bring in and where to stay.",
"Manuel Antonio is Costa Rica's most visited national park and one of its smallest, a stretch of rainforest that runs down to white-sand coves on the central Pacific coast. Sloths, monkeys and iguanas are easy to see along short, flat trails. Outside the park, the road between Quepos and the park entrance is lined with hotels, restaurants and viewpoints.",
[("Entry", "US$18 foreign adults, online only"), ("Closed", "Tuesdays"), ("From SJO", "About 3–3.5 h by road"), ("Daily visitor cap", "Yes, book early")],
"""
<h2 id="tickets">Tickets and rules</h2>
<ul>
<li>Book online on the official SINAC site; tickets aren't sold at the gate.</li>
<li>The park is closed on Tuesdays and has a daily visitor cap.</li>
<li>Arrive at opening time for cooler temperatures and more wildlife.</li>
<li>Food and drink rules are strict; check SINAC's current list before you go. Feeding animals is prohibited.</li>
</ul>
<p>See <a href="/plan/national-park-tickets/">how to book park tickets</a>.</p>

<h2 id="guide">Is a guide worth it?</h2>
<p>Yes, for most visitors. Guides carry spotting scopes and find sloths, owls and snakes you would walk past. Many guided tours include park tickets. Avoid unofficial "guides" touting at the entrance; book a certified naturalist guide.</p>

<h2 id="beaches">Beaches</h2>
<p>Inside the park, Playa Manuel Antonio and Playa Espadilla Sur are sheltered and great for swimming. Outside, Playa Espadilla is a long public beach with surf and rip currents in places.</p>

<h2 id="beyond">Beyond the park</h2>
<p>Catamaran trips, mangrove kayaking, sport fishing from the Quepos marina and rafting on the Savegre River are popular. See <a href="/where-to-stay/manuel-antonio/">where to stay in Manuel Antonio</a>.</p>
""" + tours("Manuel Antonio", "Manuel Antonio tours"),
[SRC_SINAC, SRC_PARKS_2026, SRC_PARK_TICKETS, wiki("Manuel_Antonio_National_Park", "Wikipedia: Manuel Antonio National Park")],
["/where-to-stay/manuel-antonio/", "/plan/national-park-tickets/", "/things-to-do/wildlife-and-sloths/"],
[("What day is Manuel Antonio closed?", "Tuesdays. The park is open the other six days, with tickets sold online only."),
 ("Do you need a guide in Manuel Antonio?", "It's not required, but a certified guide with a scope greatly improves your chances of seeing sloths and other wildlife.")]),

dest("/destinations/tamarindo/", "Tamarindo, Costa Rica: Beach, Surf and Visitor Guide",
"Tamarindo", "A guide to Tamarindo in Guanacaste: the beach and surf, getting there from Liberia airport, day trips, leatherback turtles at Playa Grande and nearby beaches.",
"Tamarindo is Guanacaste's busiest beach town: a long, sunset-facing beach with beginner-friendly surf, plenty of restaurants and nightlife, and easy access from Liberia airport. It's lively rather than quiet. Next door, across the estuary, Playa Grande is part of Las Baulas National Marine Park, a nesting beach for leatherback turtles.",
[("From LIR", "About 1 h 15 min"), ("Best for", "Learning to surf, nightlife"), ("Dry season", "Dec–Apr"), ("Nearby", "Playa Grande, Avellanas, Conchal")],
"""
<h2 id="beach">The beach and surf</h2>
<p>Tamarindo has gentle, consistent waves that make it one of Costa Rica's best places for a first surf lesson; see <a href="/things-to-do/surfing/">surfing in Costa Rica</a>. Watch for rip currents and crocodiles near the estuary mouth at the north end.</p>

<h2 id="trips">Day trips</h2>
<ul>
<li>Catamaran sunset sails along the coast.</li>
<li>Boat trips to Witch's Rock and Ollie's Point for experienced surfers.</li>
<li>Rincón de la Vieja for hot springs and volcanic mud pots.</li>
<li>Nearby beaches: Playa Avellanas, Playa Negra and Playa Conchal.</li>
</ul>

<h2 id="turtles">Leatherbacks at Playa Grande</h2>
<p>Leatherback turtles nest at Playa Grande in Las Baulas National Marine Park, mostly between about October and February, at night and only with official guides. Numbers have fallen sharply, so sightings aren't guaranteed.</p>
<p>See <a href="/where-to-stay/guanacaste-beaches/">where to stay in Guanacaste</a>.</p>
""" + tours("Tamarindo", "tours from Tamarindo") + stay("Tamarindo, Costa Rica", "hotels in Tamarindo"),
[SRC_LIR, wiki("Tamarindo,_Costa_Rica", "Wikipedia: Tamarindo"), wiki("Las_Baulas_National_Marine_Park", "Wikipedia: Las Baulas National Marine Park")],
["/where-to-stay/guanacaste-beaches/", "/things-to-do/surfing/", "/plan/liberia-airport/"],
[("Is Tamarindo good for families?", "Yes, with easy beginner surf and plenty of facilities, though it's busy and has nightlife. Families wanting calmer water often prefer Sámara or Playa Hermosa."),
 ("How far is Tamarindo from Liberia airport?", "About 1 hour 15 minutes by road.")]),

dest("/destinations/nosara/", "Nosara, Costa Rica: Playa Guiones, Yoga and Surf Guide",
"Nosara", "A guide to Nosara on the Nicoya Peninsula: Playa Guiones surf, yoga, the Ostional turtle arribadas, rough roads and how to get there.",
"Nosara is a laid-back surf and yoga community on the Nicoya Peninsula, centred on Playa Guiones, a long beach with consistent surf and protected land behind it. There's no big hotel strip; lodging is tucked into the forest. Getting there means rough gravel roads, which keeps it quieter than Tamarindo.",
[("From LIR", "About 2 h 15 min"), ("Roads", "Gravel and dusty, 4x4 recommended"), ("Best for", "Surf, yoga, nature"), ("Nearby", "Ostional Wildlife Refuge")],
"""
<h2 id="surf">Surf and yoga</h2>
<p>Playa Guiones has waves for every level and is one of the most reliable surf beaches in Costa Rica. Nosara is also known for its yoga schools and wellness retreats.</p>

<h2 id="ostional">Ostional's arribadas</h2>
<p>Just north, Ostional National Wildlife Refuge sees mass nesting events of olive ridley turtles, called <em>arribadas</em>, when thousands of turtles come ashore over a few nights. They happen several times a year, most often in the rainy season. Visits must be with a local guide. See <a href="/things-to-do/turtle-nesting/">turtle nesting</a>.</p>

<h2 id="getting-there">Getting there</h2>
<p>Drive from Liberia airport via Nicoya (about 2 hours 15 minutes), the last stretch on gravel; a 4x4 is recommended, especially in the rainy season. Small planes also fly to Nosara from San José.</p>
""" + tours("Nosara Costa Rica", "tours in Nosara") + stay("Nosara, Costa Rica", "places to stay in Nosara"),
[wiki("Nosara", "Wikipedia: Nosara"), wiki("Ostional_Wildlife_Refuge", "Wikipedia: Ostional Wildlife Refuge"), SRC_LIR],
["/destinations/samara/", "/things-to-do/surfing/", "/things-to-do/turtle-nesting/"],
[("Do you need a 4x4 for Nosara?", "It's strongly recommended. The roads into Nosara and around town are gravel, dusty in the dry season and muddy in the wet."),
 ("Is Nosara good for beginner surfers?", "Yes. Playa Guiones has gentle waves on the inside for beginners and better waves further out for experienced surfers.")]),

dest("/destinations/samara/", "Sámara, Costa Rica: Calm Beach Town Guide",
"Sámara", "A guide to Sámara on the Nicoya Peninsula: a calm, swimmable bay, family-friendly beach, kayaking to Isla Chora and nearby Carrillo beach.",
"Sámara is one of Costa Rica's most relaxed beach towns, set on a wide bay protected by a reef that keeps the water calmer than most Pacific beaches. It's a good choice for families and anyone who wants to swim rather than surf, and it's reachable on paved roads.",
[("From LIR", "About 2 h"), ("Water", "Calmer than most Pacific beaches"), ("Best for", "Families, swimming, beginner surf"), ("Nearby", "Playa Carrillo")],
"""
<h2 id="beach">The beach</h2>
<p>The reef offshore breaks the swell, so Sámara usually has gentle waves for swimming and beginner surfing. You can kayak or paddleboard out to Isla Chora, and snorkel when the water is clear.</p>

<h2 id="nearby">Nearby</h2>
<p>Playa Carrillo, a few minutes south, is a beautiful palm-lined beach. Nosara is about an hour north on gravel roads.</p>
""" + tours("Samara Costa Rica", "tours in Sámara") + stay("Sámara, Costa Rica", "places to stay in Sámara"),
[wiki("Sámara,_Costa_Rica", "Wikipedia: Sámara"), SRC_ICT],
["/destinations/nosara/", "/where-to-stay/guanacaste-beaches/", "/plan/is-costa-rica-safe/"],
[("Is Sámara good for swimming?", "Yes. A reef across the bay keeps waves smaller than on most Pacific beaches, but always check conditions and flags."),
 ("Can you reach Sámara without a 4x4?", "Yes. The main route via Nicoya is paved.")]),

dest("/destinations/santa-teresa/", "Santa Teresa and Mal País: Surf Town Guide",
"Santa Teresa", "A guide to Santa Teresa and Mal País on the southern Nicoya Peninsula: surf, sunsets, getting there by ferry or plane, dusty roads and Cabo Blanco.",
"Santa Teresa is a stylish surf town on the southern tip of the Nicoya Peninsula, with consistent waves, spectacular sunsets and a strip of cafés, yoga studios and boutique hotels along one dusty main road. It's popular with surfers and digital nomads, and busy in the dry season.",
[("Access", "Ferry Puntarenas–Paquera, or fly to Tambor"), ("Roads", "Dusty, unpaved main road"), ("Best for", "Surf, sunsets, boutique stays"), ("Nearby", "Cabo Blanco Reserve, Montezuma")],
"""
<h2 id="surf">Surf</h2>
<p>Playa Santa Teresa and Playa Carmen have waves most of the year, better suited to intermediate surfers; beginners do best at Playa Carmen with an instructor.</p>

<h2 id="getting-there">Getting there</h2>
<p>From San José, drive to Puntarenas and take the car ferry to Paquera (about 70 minutes), then drive about 1.5 hours. Small planes fly from San José to Tambor, about 45 minutes away. From Liberia it's a long drive of about 4 hours.</p>

<h2 id="nearby">Nearby</h2>
<p>Cabo Blanco Absolute Natural Reserve, Costa Rica's first protected area, has a beautiful trail to a remote beach. Montezuma and its waterfall are about 40 minutes away.</p>
""" + tours("Santa Teresa Costa Rica", "tours in Santa Teresa") + stay("Santa Teresa, Costa Rica", "places to stay in Santa Teresa"),
[wiki("Santa_Teresa,_Costa_Rica", "Wikipedia: Santa Teresa"), wiki("Cabo_Blanco_Absolute_Natural_Reserve", "Wikipedia: Cabo Blanco Reserve"), SRC_SINAC],
["/destinations/montezuma/", "/things-to-do/surfing/", "/plan/getting-around/"],
[("How do you get to Santa Teresa from San José?", "Drive to Puntarenas, take the car ferry to Paquera and drive about 1.5 hours, or fly to Tambor."),
 ("Is Santa Teresa good for beginners?", "Some beaches suit beginners with a lesson, especially Playa Carmen. Much of the surf is better for intermediates.")]),

dest("/destinations/montezuma/", "Montezuma, Costa Rica: Waterfalls and Beaches Guide",
"Montezuma", "A guide to Montezuma on the Nicoya Peninsula: the Montezuma waterfalls, beaches, the boat to Isla Tortuga and how it compares with Santa Teresa.",
"Montezuma is a small, bohemian village on the southern Nicoya Peninsula, set between jungle and rocky coves. It's quieter and older than Santa Teresa, with a famous three-tiered waterfall a short walk from town and boat trips to Isla Tortuga.",
[("Access", "Ferry to Paquera, then about 45 min"), ("Highlight", "Montezuma waterfalls"), ("Best for", "Relaxed stays, nature"), ("Nearby", "Cabo Blanco, Santa Teresa")],
"""
<h2 id="falls">The waterfalls</h2>
<p>A trail along the river leads to the lower falls in about 20 minutes. The upper falls are reached by a steeper, slippery trail or via the Sun Trails entrance. People have died jumping from the cliffs; don't.</p>

<h2 id="beaches">Beaches and boat trips</h2>
<p>Many beaches near town have strong currents; ask locally before swimming. Boat trips to Isla Tortuga offer white sand and snorkelling.</p>
""" + tours("Montezuma Costa Rica", "tours from Montezuma"),
[wiki("Montezuma,_Costa_Rica", "Wikipedia: Montezuma"), SRC_ICT],
["/destinations/santa-teresa/", "/plan/is-costa-rica-safe/", "/things-to-do/snorkelling-and-diving/"],
[("Is Montezuma worth visiting?", "Yes, if you want a small, relaxed village with waterfalls and forest. It has less surf and nightlife than Santa Teresa."),
 ("Can you swim at Montezuma waterfall?", "Yes, in the pools, but avoid jumping from the cliffs and take care on slippery rocks.")]),

dest("/destinations/puerto-viejo/", "Puerto Viejo de Talamanca: Caribbean Coast Guide",
"Puerto Viejo de Talamanca", "A guide to Puerto Viejo on Costa Rica's Caribbean coast: beaches by bike, Afro-Caribbean food and culture, the Jaguar Rescue Center, Manzanillo and the best season.",
"Puerto Viejo de Talamanca is the heart of Costa Rica's southern Caribbean coast: a colourful, reggae-soundtracked town with Afro-Caribbean cooking, jungle running down to the sand, and a string of beaches you can reach by bicycle. Its weather runs opposite to the Pacific's, so it's often at its best in September and October.",
[("From SJO", "About 4–5 h by road"), ("Best months", "Sep–Oct, Feb–Mar"), ("Getting around", "Bicycle"), ("To Panama", "Sixaola border, about 1 h")],
"""
<h2 id="beaches">Beaches</h2>
<p>Rent a bicycle and ride east along the coast road: Playa Cocles (surf, lifeguards in places), Playa Chiquita, Punta Uva (calm, great for swimming) and Manzanillo, at the edge of the Gandoca-Manzanillo Wildlife Refuge.</p>

<h2 id="do">Things to do</h2>
<ul>
<li>The Jaguar Rescue Center, which rehabilitates injured and orphaned animals.</li>
<li>Chocolate tours on small cacao farms.</li>
<li>Snorkelling at Manzanillo or <a href="/destinations/cahuita/">Cahuita</a> with a guide.</li>
<li>Salsa Brava, a powerful reef break for experienced surfers.</li>
</ul>

<h2 id="food">Food</h2>
<p>Try rice and beans cooked in coconut milk, Caribbean "rondón" seafood stew and patí pastries.</p>

<h2 id="panama">Continuing to Panama</h2>
<p>Bocas del Toro is a few hours away via the Sixaola–Guabito border; shuttle companies run the full trip. See <a href="/plan/costa-rica-vs-panama/">Costa Rica vs Panama</a>.</p>
""" + tours("Puerto Viejo Costa Rica", "tours in Puerto Viejo") + stay("Puerto Viejo de Talamanca", "places to stay in Puerto Viejo"),
[wiki("Puerto_Viejo_de_Talamanca", "Wikipedia: Puerto Viejo de Talamanca"), ("Jaguar Rescue Center", "https://www.jaguarrescue.foundation/"), SRC_ICT],
["/where-to-stay/caribbean-coast/", "/destinations/cahuita/", "/plan/costa-rica-vs-panama/"],
[("When is the best time to visit Puerto Viejo?", "September and October are often the driest and calmest months on the Caribbean coast, with a second good window around February and March."),
 ("Is Puerto Viejo safe?", "It's a popular, friendly town, but petty theft happens. Lock your bike, keep valuables in your room and use lit roads at night.")]),

dest("/destinations/cahuita/", "Cahuita, Costa Rica: National Park and Village Guide",
"Cahuita", "A guide to Cahuita on the Caribbean coast: the national park trail by donation, sloths and monkeys, guided reef snorkelling and the quiet village.",
"Cahuita is a small, quiet Caribbean village beside Cahuita National Park, where a flat trail follows the coast through jungle full of sloths, howler monkeys and raccoons. The park protects one of Costa Rica's few coral reefs, which you can snorkel with a licensed guide.",
[("Park entry, Kelly Creek", "By donation"), ("Puerto Vargas entrance", "Set fee"), ("From Puerto Viejo", "About 20 min"), ("Snorkelling", "Guided only")],
"""
<h2 id="park">Cahuita National Park</h2>
<p>The main trail runs about 8 km from the Kelly Creek entrance in the village to Puerto Vargas, mostly flat beside the beach. Entry at Kelly Creek is by donation; Puerto Vargas charges a fee. Guides help you spot wildlife, especially sloths and snakes, and are required for the reef.</p>

<h2 id="village">The village</h2>
<p>Cahuita is calmer than Puerto Viejo, with a few small restaurants and guesthouses. Playa Negra, north of town, has black sand and surf.</p>
""" + tours("Cahuita National Park", "Cahuita tours and snorkelling"),
[SRC_PARK_TICKETS, wiki("Cahuita_National_Park", "Wikipedia: Cahuita National Park"), SRC_SINAC],
["/destinations/puerto-viejo/", "/things-to-do/snorkelling-and-diving/", "/things-to-do/wildlife-and-sloths/"],
[("How much does Cahuita National Park cost?", "Entry at the Kelly Creek entrance in the village is by donation. The Puerto Vargas entrance charges a set fee."),
 ("Can you snorkel in Cahuita?", "Yes, on guided trips only, to protect the reef. Visibility is best in calm, dry spells, often in September and October.")]),

dest("/destinations/tortuguero/", "Tortuguero, Costa Rica: Turtles, Canals and How to Get There",
"Tortuguero", "A guide to Tortuguero National Park: how to get there by boat or plane, turtle nesting seasons, canal tours, lodge packages and how long to stay.",
"Tortuguero is a remote village and national park on the northern Caribbean coast, reached only by boat or small plane. Its canals and lagoons are full of wildlife, and its beach is one of the most important nesting sites in the western hemisphere for green sea turtles, which come ashore at night from about July to October.",
[("Road access", "None, boat or plane only"), ("Green turtles", "About Jul–Oct, peak Aug"), ("Leatherbacks", "About Mar–May"), ("Stay", "2 nights")],
"""
<h2 id="getting-there">Getting there</h2>
<ul>
<li><strong>Lodge package:</strong> most visitors book 2-night packages that include a shuttle from San José, the boat, meals and tours.</li>
<li><strong>Independently:</strong> drive or bus to La Pavona, park in a guarded lot, and take a public boat to the village.</li>
<li><strong>By air:</strong> small planes fly from San José to Tortuguero's airstrip.</li>
</ul>

<h2 id="turtles">Turtle tours</h2>
<p>Night visits to the nesting beach are only allowed with a certified guide, in small groups, with no flash or phone lights. See <a href="/things-to-do/turtle-nesting/">turtle nesting</a>.</p>

<h2 id="canals">Canals and wildlife</h2>
<p>Early-morning boat or canoe tours through the canals are the best way to see caimans, monkeys, sloths, river otters and many birds. Park tickets are needed for canal tours inside the park.</p>
""" + tours("Tortuguero", "Tortuguero packages and tours"),
[wiki("Tortuguero_National_Park", "Wikipedia: Tortuguero National Park"), ("Sea Turtle Conservancy: Tortuguero", "https://conserveturtles.org/"), SRC_SINAC],
["/things-to-do/turtle-nesting/", "/plan/two-week-itinerary/", "/where-to-stay/eco-lodges/"],
[("When can you see turtles in Tortuguero?", "Green turtles nest from about July to October, with the peak in August. Leatherbacks nest from about March to May in smaller numbers."),
 ("How many days do you need in Tortuguero?", "Two nights is typical: enough for a canal tour, a night turtle tour in season and a walk in the park.")]),

dest("/destinations/uvita/", "Uvita and Dominical: Whale's Tail, Waterfalls and Beaches",
"Uvita and Dominical", "A guide to Uvita and Dominical on the southern Pacific: Marino Ballena National Park's whale's tail, humpback season, Nauyaca waterfalls and surf.",
"Uvita and Dominical anchor the Costa Ballena, the southern Pacific coast where rainforest meets long, empty beaches. Uvita is home to Marino Ballena National Park, famous for its whale's-tail-shaped sandbar and for humpback whales that arrive twice a year. Dominical, 20 minutes north, is a surf village.",
[("From SJO", "About 3.5–4 h"), ("Humpback seasons", "Late Jul–Oct and Dec–Mar"), ("Whale's tail", "Walk out at low tide"), ("Nearby", "Nauyaca waterfalls")],
"""
<h2 id="ballena">Marino Ballena National Park</h2>
<p>At low tide you can walk out along the Punta Uvita sandbar that forms the "whale's tail". Check tide times and pay the park fee at the entrance. Humpback whales visit from the south from about late July to October and from the north from about December to March. See <a href="/things-to-do/whale-watching/">whale watching</a>.</p>

<h2 id="waterfalls">Waterfalls</h2>
<p>The Nauyaca waterfalls, near Dominical, are a two-tier cascade with a big swimming pool, reached on foot, on horseback or by 4x4 transport. Uvita also has its own smaller waterfall.</p>

<h2 id="dominical">Dominical</h2>
<p>A surf town with powerful beach breaks best for experienced surfers, plus cafés and a weekend market.</p>

<h2 id="onward">Onward to the Osa</h2>
<p>Uvita is the gateway to the <a href="/destinations/osa-peninsula/">Osa Peninsula</a> and boat trips to Caño Island.</p>
""" + tours("Uvita whale watching", "Uvita tours"),
[wiki("Marino_Ballena_National_Park", "Wikipedia: Marino Ballena National Park"), SRC_SINAC, SRC_ICT],
["/things-to-do/whale-watching/", "/destinations/osa-peninsula/", "/plan/two-week-itinerary/"],
[("When is whale season in Uvita?", "Humpback whales visit from about late July to October and from about December to March."),
 ("Can you walk the whale's tail in Uvita?", "Yes, at low tide, inside Marino Ballena National Park. Check tide tables and allow time to return before the tide comes in.")]),

dest("/destinations/osa-peninsula/", "Osa Peninsula and Corcovado National Park: How to Visit",
"The Osa Peninsula and Corcovado", "How to visit the Osa Peninsula and Corcovado National Park: Drake Bay vs Puerto Jiménez, mandatory guides, the Sirena station, Caño Island and seasons.",
"The Osa Peninsula is Costa Rica's wildest corner, and Corcovado National Park at its heart protects one of the most biologically intense places on Earth. It's harder and pricier to reach than the rest of the country, but it's where you have the best chance of seeing tapirs, all four of Costa Rica's monkey species and scarlet macaws in the wild.",
[("Corcovado entry", "About US$17 + licensed guide"), ("Guides", "Mandatory in Corcovado"), ("Gateways", "Drake Bay, Puerto Jiménez"), ("Wettest", "About Sep–Nov")],
"""
<h2 id="gateways">Drake Bay or Puerto Jiménez?</h2>
<p><strong>Drake Bay</strong> on the north coast is reached by boat from Sierpe or by small plane. Its lodges arrange boat trips to Corcovado's San Pedrillo and Sirena stations and to Caño Island for snorkelling and diving.</p>
<p><strong>Puerto Jiménez</strong> on the Golfo Dulce side is reachable by road and plane, and is the base for the La Leona entrance and overnight trips to Sirena.</p>

<h2 id="corcovado">Visiting Corcovado</h2>
<p>All visits require a licensed guide, and tickets and any overnight stays at Sirena must be arranged in advance, usually through your guide or lodge. Day trips by boat to Sirena are popular; overnight stays give the best wildlife chances. Expect heat, humidity, mud and river crossings.</p>

<h2 id="season">When to go</h2>
<p>December to April is the driest and easiest time. September to November is very wet, and some lodges close for part of it.</p>
""" + tours("Corcovado National Park", "Corcovado and Caño Island tours"),
[SRC_PARKS_2026, wiki("Corcovado_National_Park", "Wikipedia: Corcovado National Park"), SRC_SINAC],
["/destinations/uvita/", "/things-to-do/snorkelling-and-diving/", "/where-to-stay/eco-lodges/"],
[("Do you need a guide for Corcovado?", "Yes. Since 2014 all visitors to Corcovado National Park must be accompanied by a licensed guide."),
 ("Is Drake Bay or Puerto Jiménez better?", "Drake Bay suits boat trips to Sirena and Caño Island; Puerto Jiménez is easier to reach by road and suits hikes from La Leona.")]),

dest("/destinations/rincon-de-la-vieja/", "Rincón de la Vieja National Park: Volcano, Mud Pots and Hot Springs",
"Rincón de la Vieja", "A guide to Rincón de la Vieja near Liberia: the Las Pailas trail, fumaroles and mud pots, waterfalls, hot springs and adventure ranches.",
"Rincón de la Vieja is an active volcano and national park about an hour from Liberia, with bubbling mud pots, steaming fumaroles, waterfalls and dry forest full of wildlife. Nearby ranches combine hot springs, ziplines and horse riding, making it an easy day trip from the Guanacaste beaches.",
[("From Liberia", "About 1 h"), ("Main trail", "Las Pailas loop"), ("Summit", "Closed because of volcanic activity"), ("Good for", "Day trips from Guanacaste")],
"""
<h2 id="park">The national park</h2>
<p>The Las Pailas sector has a loop trail past fumaroles, a "volcancito" and bubbling mud pots. Longer trails lead to waterfalls. Access to the crater has been closed for years because of eruptive activity. Check current hours and sector openings with SINAC.</p>

<h2 id="ranches">Adventure ranches and hot springs</h2>
<p>Ranches around the park offer combo days: ziplining, tubing on the river, horse riding, volcanic mud baths and hot springs. They're popular with families staying in Guanacaste.</p>
""" + tours("Rincon de la Vieja", "Rincón de la Vieja tours"),
[wiki("Rincón_de_la_Vieja_Volcano", "Wikipedia: Rincón de la Vieja Volcano"), SRC_SINAC],
["/destinations/papagayo/", "/destinations/rio-celeste/", "/plan/liberia-airport/"],
[("Can you hike to the crater of Rincón de la Vieja?", "No. The trail to the crater has been closed because of volcanic activity. The Las Pailas loop shows mud pots and fumaroles safely."),
 ("Is Rincón de la Vieja a good day trip from Tamarindo?", "Yes. It's about 1.5–2 hours each way and many tours include transport.")]),

dest("/destinations/rio-celeste/", "Río Celeste and Tenorio Volcano National Park: Visitor Guide",
"Río Celeste", "How to visit Río Celeste in Tenorio Volcano National Park: online tickets, the waterfall and Los Teñidores, why the river is blue, and getting there from La Fortuna.",
"Río Celeste is a river of startling sky-blue water in Tenorio Volcano National Park, between La Fortuna and Liberia. A trail through rainforest leads to the Río Celeste waterfall, a blue lagoon, bubbling springs and Los Teñidores, where two clear rivers meet and the water turns blue. The colour comes from fine mineral particles that scatter sunlight.",
[("Tickets", "Online in advance"), ("Swimming", "Not allowed in the park"), ("From La Fortuna", "About 1.5–2 h"), ("Trail", "About 6 km return, muddy")],
"""
<h2 id="visit">Visiting</h2>
<p>Buy tickets online in advance on the SINAC site. The trail is about 6 km return with a long staircase down to the waterfall, and can be very muddy; rubber boots are often rented near the entrance. Swimming is prohibited inside the park.</p>
<p>The water is most vivid after a few dry days; after heavy rain it can turn murky.</p>

<h2 id="getting-there">Getting there</h2>
<p>About 1.5–2 hours from La Fortuna or Liberia. Many day tours from La Fortuna include the park, a farm lunch and a swim in the river outside the park.</p>
""" + tours("Rio Celeste", "Río Celeste tours"),
[SRC_SINAC, wiki("Tenorio_Volcano_National_Park", "Wikipedia: Tenorio Volcano National Park"), SRC_PARK_TICKETS],
["/destinations/la-fortuna/", "/plan/national-park-tickets/", "/destinations/rincon-de-la-vieja/"],
[("Can you swim in Río Celeste?", "Not inside Tenorio Volcano National Park. Some private properties downstream allow swimming."),
 ("Why is Río Celeste blue?", "Fine aluminosilicate mineral particles in the water scatter sunlight, making the river look sky blue where two rivers mix.")]),

dest("/destinations/papagayo/", "Papagayo Peninsula and Playas del Coco: Guanacaste Guide",
"Papagayo and Playas del Coco", "A guide to the Gulf of Papagayo: luxury resorts on the Papagayo Peninsula, Playas del Coco, Playa Hermosa, diving trips and getting there from Liberia airport.",
"The Gulf of Papagayo is the closest beach area to Liberia airport, home to Costa Rica's biggest luxury resorts on the Papagayo Peninsula and to the lively town of Playas del Coco. Nearby Playa Hermosa and Playa Panamá have calm water, and the area is a base for diving trips to the Catalina and Bat islands.",
[("From LIR", "About 30–40 min"), ("Water", "Often calm in the gulf"), ("Diving", "Catalina and Bat islands"), ("Windy season", "About Dec–Mar")],
"""
<h2 id="areas">Areas</h2>
<ul>
<li><strong>Papagayo Peninsula:</strong> large resorts and golf, with private-feeling beaches. See <a href="/where-to-stay/all-inclusive-resorts/">all-inclusive resorts</a>.</li>
<li><strong>Playas del Coco:</strong> a busy town with restaurants, nightlife and dive shops.</li>
<li><strong>Playa Hermosa and Playa Panamá:</strong> calmer, family-friendly beaches.</li>
</ul>

<h2 id="diving">Diving and boat trips</h2>
<p>Dive boats leave Coco for the Catalina Islands, known for manta rays, and the Bat Islands, where bull sharks gather seasonally for experienced divers. See <a href="/things-to-do/snorkelling-and-diving/">snorkelling and diving</a>.</p>
""" + tours("Playas del Coco", "tours from Playas del Coco") + stay("Playas del Coco, Costa Rica", "hotels in the Papagayo area"),
[SRC_LIR, wiki("Gulf_of_Papagayo", "Wikipedia: Gulf of Papagayo"), SRC_ICT],
["/where-to-stay/all-inclusive-resorts/", "/where-to-stay/guanacaste-beaches/", "/plan/liberia-airport/"],
[("How far is Papagayo from Liberia airport?", "About 30–40 minutes by road."),
 ("Is Playas del Coco nice?", "It's a lively, practical town with good diving. Many visitors stay at nearby Playa Hermosa or on the Papagayo Peninsula for nicer beaches.")]),

dest("/destinations/jaco/", "Jacó, Costa Rica: Beach Town Guide and Day Trips",
"Jacó", "A guide to Jacó, the closest beach town to San José: surfing, nightlife, Carara National Park's scarlet macaws, the Tárcoles crocodile bridge and Playa Hermosa.",
"Jacó is the closest real beach town to San José, about 1.5 hours away, with a long grey-sand surf beach, plenty of restaurants and a busy nightlife scene. It's less scenic than Manuel Antonio but convenient for a short trip, and it sits near Carara National Park, one of the best places in the country to see scarlet macaws.",
[("From SJO", "About 1.5 h"), ("Best for", "Surf, convenience, nightlife"), ("Nearby park", "Carara (book online)"), ("Swimming", "Watch for rip currents")],
"""
<h2 id="do">Things to do</h2>
<ul>
<li>Surf lessons on the main beach; experienced surfers head to Playa Hermosa, south of town.</li>
<li>Carara National Park for scarlet macaws and dry-to-wet forest transition; tickets are sold online.</li>
<li>The Tárcoles River bridge, where large crocodiles bask below; don't leave the car unattended.</li>
<li>Ziplining, ATV tours and waterfall hikes inland.</li>
</ul>
""" + tours("Jaco Costa Rica", "tours from Jacó"),
[wiki("Jacó", "Wikipedia: Jacó"), SRC_SINAC, wiki("Carara_National_Park", "Wikipedia: Carara National Park")],
["/destinations/manuel-antonio/", "/things-to-do/surfing/", "/plan/is-costa-rica-safe/"],
[("Is Jacó worth visiting?", "It's a convenient, lively beach close to San José. For scenery and wildlife, Manuel Antonio about 1 hour further south is the better choice."),
 ("Where can you see scarlet macaws near Jacó?", "In Carara National Park and along the coast around Tárcoles, especially early in the morning.")]),
]
