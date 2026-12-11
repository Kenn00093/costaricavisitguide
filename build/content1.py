"""Costa Rica Visit Guide: Plan your trip, batch 1 (10 pages)."""
from helpers import (CHECKED, tours, stay, cars, insure, wiki, SRC_SINAC, SRC_ICT_ENTRY, SRC_GC, SRC_UK, SRC_US,
                     SRC_PARKS_2026, SRC_PARK_TICKETS, SRC_DRIVING, SRC_EXIT_TAX, SRC_FX, SRC_COSTS, SRC_IMN, SRC_SJO, SRC_LIR, SRC_ICT)

T = " | Costa Rica Visit Guide"

PAGES1 = [
{
"path": "/plan/best-time-to-visit/",
"title": "Best Time to Visit Costa Rica: Dry Season, Green Season and the Caribbean" + T,
"h1": "The best time to visit Costa Rica",
"kicker": "Plan your trip",
"description": "When to visit Costa Rica: the December to April dry season, the green season, why the Caribbean coast is different, and when to see turtles and whales.",
"lead": "For most of Costa Rica the most reliable weather is the dry season, roughly December to April, when Guanacaste, the Central Valley and the central Pacific get long runs of sunny days. May to November is the green season, with afternoon rain, lower prices and fewer crowds; September and October are usually the wettest months on the Pacific side. The Caribbean coast follows its own pattern and is often at its best in September and October.",
"checked": CHECKED,
"facts": [("Dry season", "About Dec to Apr (Pacific and centre)"), ("Wettest months", "Usually Sep and Oct, Pacific side"), ("Caribbean coast", "Often driest Sep–Oct and Feb–Mar"), ("Busiest weeks", "Christmas–New Year and Easter")],
"body": """
<h2 id="seasons">Two seasons: dry and green</h2>
<p>Costa Rica sits about 10 degrees north of the equator, so temperatures change little through the year. What changes is the rain. Costa Ricans call the dry season <em>verano</em> (summer) and the rainy season <em>invierno</em> (winter), even though the calendar says the opposite.</p>
<p>The <strong>dry season</strong> runs from about December to April. Guanacaste and the northern Pacific coast are the driest part of the country, with brown hills and almost no rain from January to March. This is peak season: prices are highest and the best hotels and park slots sell out early.</p>
<p>The <strong>green season</strong> runs from about May to November. A typical day starts sunny and turns to a heavy shower in the afternoon. Rivers rise, the forest is lush, and you'll pay less for hotels and cars. Many travellers find June to August a good compromise, and there's often a short dry spell in July that locals call the <em>veranillo</em> (little summer).</p>

<h2 id="regions">Regional differences</h2>
<ul>
<li><strong>Guanacaste and the Nicoya Peninsula:</strong> the driest region. December to April is reliably sunny; September and October can be very wet.</li>
<li><strong>Central Pacific (Manuel Antonio, Jacó, Uvita):</strong> wetter than Guanacaste, with the heaviest rain in September and October.</li>
<li><strong>La Fortuna and Arenal:</strong> rain can fall in any month because clouds build against the volcano. Clear views of the cone are never guaranteed, so plan at least two nights.</li>
<li><strong>Monteverde:</strong> cool and misty all year; December to February is often windy.</li>
<li><strong>Caribbean coast (Puerto Viejo, Cahuita, Tortuguero):</strong> rain is spread through the year, but September and October, and often February and March, tend to be drier, the opposite of the Pacific side.</li>
<li><strong>Osa Peninsula:</strong> one of the wettest places in the country. Some lodges near Corcovado close for part of September to November.</li>
</ul>

<h2 id="wildlife">Best time by interest</h2>
<ul>
<li><strong>Beaches:</strong> December to April for Guanacaste and Nicoya; September and October for the Caribbean coast.</li>
<li><strong>Sea turtles:</strong> green turtles nest in Tortuguero from about July to October. See <a href="/things-to-do/turtle-nesting/">turtle nesting</a>.</li>
<li><strong>Humpback whales:</strong> in Marino Ballena National Park near Uvita from about late July to October, with a second, smaller season from about December to March. See <a href="/things-to-do/whale-watching/">whale watching</a>.</li>
<li><strong>Surf:</strong> the green season brings the biggest, most consistent swells on the Pacific coast.</li>
<li><strong>Lower prices:</strong> May to November, outside July school holidays.</li>
</ul>

<h2 id="holidays">Busy dates to plan around</h2>
<p>Book early for Christmas to New Year and Easter week (<em>Semana Santa</em>), when Costa Rican families fill beach towns and hotels set minimum stays. Costa Rican schools are on holiday from about mid-December to early February and for two weeks in early July, which makes beaches and popular parks busier. During peak season, book national park tickets for <a href="/destinations/manuel-antonio/">Manuel Antonio</a> and Poás as soon as your dates are fixed.</p>
""",
"sources": [SRC_IMN, SRC_ICT, wiki("Climate_of_Costa_Rica", "Wikipedia: Climate of Costa Rica"), SRC_PARK_TICKETS],
"related": ["/plan/weather-by-month/", "/plan/7-day-itinerary/", "/plan/packing-list/"],
"faq": [
("What is the rainiest month in Costa Rica?", "September and October are usually the wettest months on the Pacific side and in the Central Valley. The Caribbean coast is often comparatively dry then."),
("Is it worth visiting Costa Rica in the green season?", "Yes, for many travellers. Mornings are often sunny, rain usually comes in the afternoon, prices are lower and parks are quieter. Plan hikes and tours early in the day."),
],
},
{
"path": "/plan/weather-by-month/",
"title": "Costa Rica Weather by Month: What to Expect from January to December" + T,
"h1": "Costa Rica weather by month",
"kicker": "Plan your trip",
"description": "Month-by-month Costa Rica weather for the Pacific beaches, the Central Valley, Arenal, Monteverde and the Caribbean, with holidays and wildlife seasons.",
"lead": "Costa Rica is warm all year at sea level and mild in the mountains, so the real question each month is rain. In short: January to April is dry on the Pacific side, May to August brings afternoon showers, September and October are the wettest months on the Pacific, and November is a transition. The Caribbean coast runs on a different calendar and is often drier in September and October.",
"checked": CHECKED,
"facts": [("Beach temperatures", "About 27–33 °C all year"), ("San José", "About 17–27 °C"), ("Monteverde", "Cool, often 15–22 °C"), ("Driest months", "Feb–Mar on the Pacific side")],
"body": """
<h2 id="jan-apr">January to April: peak dry season</h2>
<p><strong>January</strong> is sunny and breezy across Guanacaste and the Central Valley, and one of the busiest months of the year. <strong>February</strong> and <strong>March</strong> are usually the driest months on the Pacific side; Guanacaste turns golden and dusty. <strong>April</strong> is hot, and the first rains can arrive late in the month. Easter week falls in March or April and is the busiest week of the year for domestic travel.</p>

<h2 id="may-aug">May to August: green season begins</h2>
<p><strong>May</strong> brings the first regular afternoon storms and lower prices. <strong>June</strong> is green and usually manageable, with sunny mornings. <strong>July</strong> often has a drier spell, the <em>veranillo</em>, and coincides with Costa Rican school holidays and the start of green turtle nesting in Tortuguero. <strong>August</strong> is typically wetter, but still a good month for whales near Uvita and turtles on the Caribbean.</p>

<h2 id="sep-oct">September and October: wettest on the Pacific</h2>
<p>These are the wettest months for the Pacific coast, the Central Valley and the Osa Peninsula. Some roads, especially gravel ones, can wash out, and a few lodges in the Osa close for part of this period. This is the best time for the Caribbean coast, though, where seas calm down and sunny days are common in Puerto Viejo and Cahuita. Humpback whales are still present off the southern Pacific coast.</p>

<h2 id="nov-dec">November and December: transition</h2>
<p><strong>November</strong> starts wet and dries out towards the end of the month in Guanacaste. <strong>December</strong> marks the start of the dry season, with trade winds in Guanacaste and Monteverde. The weeks around Christmas and New Year are very busy, so book cars and hotels early.</p>

<h2 id="regions">Quick regional guide</h2>
<ul>
<li><strong>Guanacaste beaches:</strong> best December to April.</li>
<li><strong>Manuel Antonio and the central Pacific:</strong> best December to April; green season brings more rain than Guanacaste.</li>
<li><strong>La Fortuna (Arenal):</strong> rain possible all year; February to April often gives the best volcano views.</li>
<li><strong>Caribbean coast:</strong> best September, October, February and March.</li>
</ul>
<p>For what this means for your route, see <a href="/plan/best-time-to-visit/">the best time to visit</a> and our <a href="/plan/packing-list/">packing list</a>.</p>
""",
"sources": [SRC_IMN, wiki("Climate_of_Costa_Rica", "Wikipedia: Climate of Costa Rica"), SRC_ICT],
"related": ["/plan/best-time-to-visit/", "/plan/packing-list/", "/destinations/puerto-viejo/"],
"faq": [
("What is the weather like in Costa Rica in December?", "December is the start of the dry season in Guanacaste and the Central Valley, with sunny days and some wind. The Caribbean coast can still be rainy. It's a busy month, especially from about 20 December."),
("Does it rain all day in the green season?", "Usually not. The common pattern is a sunny morning and a heavy afternoon shower. September and October can bring longer spells of rain on the Pacific side."),
],
},
{
"path": "/plan/entry-requirements/",
"title": "Costa Rica Entry Requirements for Tourists (2026): Passport, Onward Ticket, Stay" + T,
"h1": "Costa Rica entry requirements for tourists",
"kicker": "Plan your trip",
"description": "What you need to enter Costa Rica as a tourist in 2026: who needs a visa, how long you can stay, the onward ticket rule, passport validity and the exit tax.",
"lead": "Citizens of Canada, the US, the UK, most of the EU and many other countries don't need a visa for Costa Rica and can be granted up to 180 days. The immigration officer decides how many days you get, though, and the stamp may be shorter. Everyone needs a ticket showing they will leave Costa Rica before their permitted stay ends, and officers can ask for proof that you can support yourself.",
"checked": CHECKED,
"facts": [("Visa for Canadians, Americans, Brits", "Not needed"), ("Maximum tourist stay", "Up to 180 days, at the officer's discretion"), ("Onward or return ticket", "Required"), ("Exit tax", "US$29, usually in the airfare")],
"body": """
<h2 id="who">Who needs a visa</h2>
<p>Costa Rica sorts countries into groups. Citizens of "Group 1" countries, which include Canada, the United States, the United Kingdom, most of the European Union, Australia, New Zealand and Japan, can enter without a visa. Other nationalities may get 30 days or need a consular visa. Always check the official list for your passport before you book.</p>

<h2 id="how-long">How long you can stay</h2>
<p>Group 1 visitors can be given up to 180 days, but this is not automatic. The officer stamps the number of days into your passport and may give 90 days or less, often based on your return ticket. Check the handwritten number before you leave the desk. Overstaying can lead to a fine and a ban on re-entry.</p>

<h2 id="documents">What to have ready at immigration</h2>
<ul>
<li><strong>Passport</strong> in good condition. Costa Rica's own rule for Group 1 is that it must be valid on the day you arrive, but we'd still travel with at least six months left, because airlines and countries you transit may ask for it.</li>
<li><strong>Onward or return ticket</strong> out of Costa Rica, dated within your permitted stay. One-way tickets are a common reason for being refused boarding, because airlines check this too. A bus ticket to Panama or Nicaragua counts if it's a confirmed booking.</li>
<li><strong>Proof of funds</strong> such as a credit card or bank statement, in case you're asked.</li>
<li><strong>Your first address</strong>, such as a hotel booking.</li>
</ul>

<h2 id="leaving">Leaving Costa Rica: the exit tax</h2>
<p>Departing passengers at San José (SJO) and Liberia (LIR) pay a US$29 exit tax. Since about 2016 most airlines include it in the ticket price. Check your fare breakdown; if it isn't included, pay at the airport counter before check-in. Passengers connecting through Costa Rica within 12 hours don't pay it. Leaving by land is a different, smaller charge.</p>

<h2 id="driving">Driving on your licence</h2>
<p>A 2024 change to the traffic law means a valid foreign licence can now be used for your full authorised tourist stay, up to 180 days, instead of the old 90-day limit. Carry your passport with the entry stamp when you drive. See <a href="/plan/driving-in-costa-rica/">driving in Costa Rica</a>.</p>
""",
"sources": [SRC_ICT_ENTRY, SRC_UK, SRC_GC, SRC_US, SRC_EXIT_TAX, SRC_DRIVING],
"related": ["/plan/getting-there/", "/plan/travel-insurance/", "/plan/is-costa-rica-safe/"],
"faq": [
("Do Canadians need a visa for Costa Rica?", "No. Canadians can enter without a visa and may be granted up to 180 days, at the immigration officer's discretion. You need an onward or return ticket."),
("Can I enter Costa Rica with a one-way ticket?", "Tourists are required to show onward travel out of Costa Rica, and airlines usually check this before boarding. Book a return, an onward flight or a confirmed bus ticket to a neighbouring country."),
],
},
{
"path": "/plan/getting-there/",
"title": "Getting to Costa Rica: San José (SJO) or Liberia (LIR) Airport?" + T,
"h1": "Getting to Costa Rica: which airport to fly into",
"kicker": "Plan your trip",
"description": "How to choose between San José (SJO) and Liberia (LIR) airports, flight options from North America and Europe, open-jaw routes and getting from the airport.",
"lead": "Costa Rica has two main international airports: Juan Santamaría (SJO) near San José in the Central Valley, and Daniel Oduber (LIR), also called Guanacaste Airport, in Liberia in the north-west. Fly into LIR if your trip is mostly Guanacaste beaches; fly into SJO for Manuel Antonio, the Caribbean, the south and most mixed routes. Many travellers fly into one and out of the other.",
"checked": CHECKED,
"facts": [("SJO", "Alajuela, about 20 km from San José"), ("LIR", "About 13 km west of Liberia"), ("LIR to Tamarindo", "About 1 h 15 min by road"), ("SJO to La Fortuna", "About 3 h by road")],
"body": """
<h2 id="sjo-or-lir">SJO or LIR?</h2>
<p><strong>Choose SJO</strong> if you're heading to Manuel Antonio, Jacó, Uvita, the Osa Peninsula, the Caribbean coast or Tortuguero, or if you want the widest choice of flights. It's the bigger airport with more routes, including to South America. Despite the name, it's in Alajuela, west of the capital.</p>
<p><strong>Choose LIR</strong> if you're spending most of your trip on the Guanacaste beaches (Papagayo, Playas del Coco, Tamarindo, Nosara, Sámara) or at Rincón de la Vieja. It's smaller and quicker to get through, and several North American airlines fly there direct, often seasonally.</p>
<p><strong>Open-jaw:</strong> for a classic route such as Arenal, Monteverde and then the Guanacaste beaches, fly into SJO and out of LIR, or the reverse. It saves a long backtrack. Rental companies charge a one-way fee if you drop the car at a different airport, so include that in your comparison.</p>

<h2 id="flights">Flights</h2>
<p>There are direct flights to SJO and LIR from many cities in the US and Canada, including seasonal winter routes from Canadian cities, plus long-haul flights from Europe. Copa Airlines connects through Panama City and Avianca through San Salvador or Bogotá. Fares rise sharply for Christmas, New Year and Easter, so book early for those dates.</p>

<h2 id="from-airport">Getting from the airport</h2>
<ul>
<li><strong>Rental car:</strong> rental desks or meeting points are at arrivals, and most companies run free shuttles to offices a few minutes away. See <a href="/plan/car-rental/">car rental</a>.</li>
<li><strong>Official airport taxi:</strong> SJO's official taxis are orange and use a meter. Uber and other apps operate too.</li>
<li><strong>Shared or private shuttle:</strong> door-to-door vans run from both airports to the main tourist towns. See <a href="/plan/getting-around/">getting around</a>.</li>
</ul>
<p>Arriving late at SJO? Many travellers sleep near the airport and start driving in daylight; see <a href="/where-to-stay/near-sjo-airport/">hotels near SJO</a>.</p>
""" + tours("Costa Rica airport transfer", "airport transfers and shuttles"),
"sources": [SRC_SJO, SRC_LIR, wiki("Guanacaste_Airport", "Wikipedia: Guanacaste Airport (LIR)"), SRC_EXIT_TAX],
"related": ["/plan/sjo-airport/", "/plan/liberia-airport/", "/plan/getting-around/"],
"faq": [
("Is it better to fly into San José or Liberia?", "Fly into Liberia (LIR) for the Guanacaste beaches and San José (SJO) for Manuel Antonio, the Caribbean, the south and most mixed routes. Many travellers fly into one and out of the other."),
("How far is San José airport from the city?", "Juan Santamaría airport is in Alajuela, about 20 km west of central San José. Allow 30 minutes to an hour by road depending on traffic."),
],
},
{
"path": "/plan/sjo-airport/",
"title": "San José Airport (SJO) Guide: Arrivals, Taxis, Shuttles and Car Rental" + T,
"h1": "San José Juan Santamaría Airport (SJO)",
"kicker": "Plan your trip",
"description": "A practical guide to Costa Rica's main airport, Juan Santamaría (SJO) in Alajuela: arrivals, official taxis, Uber, shuttles, car rental pick-up and the exit tax.",
"lead": "Juan Santamaría International Airport (SJO) is Costa Rica's main gateway, in Alajuela about 20 km west of San José. It's a single-terminal airport. After immigration and customs you walk out into a busy arrivals area where official taxi staff, rental car reps and shuttle drivers wait. Knowing which one you're looking for saves a lot of hassle.",
"checked": CHECKED,
"facts": [("Location", "Alajuela, about 20 km from San José"), ("Official taxis", "Orange, with a meter"), ("Exit tax", "US$29, usually in the ticket"), ("Operator", "AERIS")],
"body": """
<h2 id="arrival">Arrival</h2>
<p>Immigration queues can be long when several flights from North America land together in the early afternoon, especially in peak season. Have your onward ticket and first address ready; see <a href="/plan/entry-requirements/">entry requirements</a>. After baggage claim, bags go through an X-ray at customs.</p>
<p>When you walk out, you'll pass people offering taxis and tours. If you've booked a transfer or rental car, look for your company's sign; you don't need to deal with anyone else. The airport doesn't have luggage lockers.</p>

<h2 id="transport">Getting away</h2>
<ul>
<li><strong>Official taxis:</strong> the orange airport taxis (<em>taxis aeropuerto</em>) have a stand outside arrivals and are allowed to charge a higher airport rate. Insist the meter (<em>la maría</em>) is used or agree the fare first.</li>
<li><strong>Uber and other apps:</strong> widely used in the Central Valley. Pickups usually happen at a designated area; follow the app's instructions.</li>
<li><strong>Shuttles and private transfers:</strong> the easiest way to go straight to La Fortuna, Manuel Antonio or Monteverde without driving after a long flight.</li>
<li><strong>Rental cars:</strong> most companies meet you outside arrivals and drive you a few minutes to their office. See <a href="/plan/car-rental/">car rental</a>.</li>
<li><strong>Public bus:</strong> buses to San José and Alajuela stop on the main road outside the airport. Cheap, but awkward with big bags.</li>
</ul>

<h2 id="departure">Departure</h2>
<p>Arrive about three hours before international flights in peak season. Check whether the US$29 exit tax is included in your ticket (it usually is); if not, pay at the counter before check-in. Return rental cars early: the shuttle back to the terminal and the vehicle inspection take time.</p>

<h2 id="sleep">Sleeping near SJO</h2>
<p>If you land after about 3 pm, consider a night near the airport rather than driving mountain roads in the dark, which falls around 5:30–6 pm all year. See <a href="/where-to-stay/near-sjo-airport/">hotels near SJO airport</a>.</p>
""" + tours("San Jose airport transfer Costa Rica", "SJO transfers"),
"sources": [SRC_SJO, wiki("Juan_Santamaría_International_Airport", "Wikipedia: Juan Santamaría International Airport"), SRC_EXIT_TAX],
"related": ["/plan/getting-there/", "/where-to-stay/near-sjo-airport/", "/plan/car-rental/"],
"faq": [
("Is Uber available at San José airport?", "Yes, Uber and similar apps operate in the Central Valley, including pickups at SJO from a designated area. Official orange airport taxis are the alternative."),
("How early should I get to SJO airport?", "About three hours before an international flight in peak season, and longer if you're returning a rental car first."),
],
},
{
"path": "/plan/liberia-airport/",
"title": "Liberia Airport (LIR) Guide: Guanacaste Arrivals, Transfers and Car Rental" + T,
"h1": "Liberia Guanacaste Airport (LIR)",
"kicker": "Plan your trip",
"description": "A practical guide to Liberia's Daniel Oduber airport (LIR) in Guanacaste: who flies there, transfer times to the beaches, car rental pick-up and departure tips.",
"lead": "Daniel Oduber Quirós International Airport (LIR), branded as Guanacaste Airport, is Costa Rica's second international airport, about 13 km west of the town of Liberia. It's the closest airport to the Papagayo resorts and the northern Guanacaste beaches, and most flights come from North America, many of them seasonal.",
"checked": CHECKED,
"facts": [("Location", "About 13 km west of Liberia"), ("To Papagayo resorts", "About 30–40 min"), ("To Tamarindo", "About 1 h 15 min"), ("To Nosara", "About 2 h 15 min")],
"body": """
<h2 id="who">Who it suits</h2>
<p>LIR is the natural choice for a beach-focused trip: Papagayo, Playas del Coco, Flamingo, Conchal, Tamarindo, Nosara and Sámara. It also works well for Rincón de la Vieja and Río Celeste, and La Fortuna is about three hours away by road. For Manuel Antonio or the Caribbean, San José is usually better; see <a href="/plan/getting-there/">which airport to choose</a>.</p>

<h2 id="arrival">Arrival</h2>
<p>The terminal is modern and compact. Immigration can still take an hour when several flights arrive together on winter weekends. Outside, rental companies and transfer drivers wait with signs, and taxis use a stand by the exit.</p>

<h2 id="transport">Getting to the beaches</h2>
<ul>
<li><strong>Rental car:</strong> most companies have offices a short shuttle ride away. A standard car is fine for the main paved roads to Coco, Flamingo and Tamarindo; a 4x4 helps for Nosara and parts of the Nicoya Peninsula.</li>
<li><strong>Private transfer or shared shuttle:</strong> fixed prices to all the main beach towns, and many resorts arrange their own.</li>
<li><strong>Taxi:</strong> available at the terminal; agree the fare for longer trips.</li>
</ul>

<h2 id="departure">Departure</h2>
<p>Arrive two to three hours before an international flight. The US$29 exit tax is usually included in the ticket. The departure area has limited food options, so eat before you go through security if you're early.</p>
""" + tours("Liberia airport transfer Guanacaste", "transfers from Liberia airport") + cars(),
"sources": [SRC_LIR, wiki("Guanacaste_Airport", "Wikipedia: Guanacaste Airport"), SRC_EXIT_TAX],
"related": ["/plan/getting-there/", "/destinations/tamarindo/", "/destinations/papagayo/"],
"faq": [
("How far is Liberia airport from Tamarindo?", "About 1 hour 15 minutes by road, depending on traffic."),
("Do I need a 4x4 from Liberia airport?", "Not for the main paved roads to Playas del Coco, Flamingo or Tamarindo. A 4x4 is useful for Nosara, parts of the Nicoya Peninsula and some rural lodges."),
],
},
{
"path": "/plan/getting-around/",
"title": "Getting Around Costa Rica: Car, Shuttle, Bus or Domestic Flight?" + T,
"h1": "Getting around Costa Rica",
"kicker": "Plan your trip",
"description": "How to get around Costa Rica: rental cars, shared tourist shuttles, private drivers, public buses, domestic flights and boats, with typical travel times.",
"lead": "Costa Rica is small on the map but slow on the road: mountain highways, rivers and gravel roads mean a 150 km journey can take three or four hours. Most visitors either rent a car or use the shared tourist shuttles that run door to door between the main destinations. Public buses are cheap and cover the whole country, and short domestic flights save a day on long routes.",
"checked": CHECKED,
"facts": [("SJO to La Fortuna", "About 3 h"), ("La Fortuna to Monteverde", "About 3 h by road"), ("SJO to Manuel Antonio", "About 3–3.5 h"), ("Dark by", "About 5:30–6 pm all year")],
"body": """
<h2 id="car">Rental car</h2>
<p>A car gives you the most freedom, especially for early starts in national parks and for beaches between towns. Waze works well and is what most locals use. Budget for Costa Rica's mandatory liability insurance, which is added to every rental. See <a href="/plan/car-rental/">car rental</a> and <a href="/plan/driving-in-costa-rica/">driving in Costa Rica</a>.</p>

<h2 id="shuttles">Shared and private shuttles</h2>
<p>Tourist shuttle companies run air-conditioned vans between the main destinations, picking you up at your hotel. They cost more than the bus but much less than a private driver, and you don't have to drive. Private transfers cost more but leave when you want and can stop on the way.</p>

<h2 id="boat">Jeep-boat-jeep and boats</h2>
<p>Between La Fortuna and Monteverde, many travellers take the "jeep-boat-jeep" transfer: a van to Lake Arenal, a boat across, and a van up to Monteverde. It's quicker and more scenic than the road. Tortuguero has no road access at all; you arrive by boat or small plane. See <a href="/destinations/tortuguero/">Tortuguero</a>.</p>

<h2 id="bus">Public buses</h2>
<p>Buses connect almost every town, mostly through San José, which has several separate terminals for different regions. They are very cheap and safe enough in daytime, but slow, and connections between beach towns often mean going back via a hub. Keep your bag with you or in sight.</p>

<h2 id="flights">Domestic flights</h2>
<p>Small-plane flights from San José link places such as Tortuguero, Drake Bay, Puerto Jiménez, Tamarindo, Quepos and Tambor. They save several hours on long routes but have strict luggage limits, so pack light.</p>

<h2 id="times">Typical driving times</h2>
<ul>
<li>SJO to La Fortuna: about 3 hours</li>
<li>La Fortuna to Monteverde: about 3 hours by road (about 2.5–3 hours by jeep-boat-jeep)</li>
<li>Monteverde to Manuel Antonio: about 3.5–4 hours</li>
<li>SJO to Manuel Antonio: about 3–3.5 hours</li>
<li>SJO to Puerto Viejo: about 4–5 hours</li>
<li>Liberia airport to Tamarindo: about 1 hour 15 minutes</li>
</ul>
""" + tours("Costa Rica shuttle transfer", "shuttles and transfers between destinations") + cars(),
"sources": [SRC_ICT, SRC_SJO, SRC_LIR, SRC_DRIVING],
"related": ["/plan/car-rental/", "/plan/driving-in-costa-rica/", "/plan/7-day-itinerary/"],
"faq": [
("Is it better to rent a car or use shuttles in Costa Rica?", "A car gives more freedom and is often cheaper for families or groups. Shuttles suit solo travellers and couples who don't want to drive and are sticking to the main destinations."),
("What is jeep-boat-jeep?", "A popular transfer between La Fortuna and Monteverde: a van to Lake Arenal, a boat across the lake and a van up to Monteverde. It's usually quicker and more scenic than the road."),
],
},
{
"path": "/plan/car-rental/",
"title": "Renting a Car in Costa Rica: Mandatory Insurance, 4x4s and Real Prices" + T,
"h1": "Renting a car in Costa Rica",
"kicker": "Plan your trip",
"description": "How car rental works in Costa Rica: the mandatory liability insurance, whether you need a 4x4, credit card cover, deposits, one-way fees and how to avoid surprises.",
"lead": "Renting a car in Costa Rica is easy, but the price you see online is often not the price you pay. Costa Rican law requires third-party liability insurance on every rental, and it can't be replaced by your credit card's cover. Compare total prices with that insurance included, decide whether you really need a 4x4, and expect a large security deposit on your card.",
"checked": CHECKED,
"facts": [("Mandatory cover", "Third-party liability (SLI/TPL), can't be waived"), ("Minimum age", "Usually 21–25, depending on company"), ("Licence", "Valid for your authorised stay, up to 180 days"), ("Deposit", "Often US$1,000+ on a credit card")],
"body": """
<h2 id="insurance">How the insurance works</h2>
<p>Every rental in Costa Rica must include <strong>third-party liability insurance</strong> (called SLI, TPL, PLI or SOA depending on the company). It covers damage you cause to other people and their property, and it's required by law. It can't be declined, and credit card benefits don't replace it.</p>
<p><strong>Collision damage waiver (CDW)</strong>, which covers damage to the rental car itself, is the part you may be able to decline if your credit card covers it in Costa Rica. Companies that accept this usually want a letter from your card issuer and put a much larger deposit on your card, sometimes several thousand dollars.</p>
<p>That's why a car advertised at a few dollars a day often costs US$50 to US$100 a day or more once insurance is added. Compare full prices, not headline rates.</p>

<h2 id="4x4">Do you need a 4x4?</h2>
<ul>
<li><strong>Not needed</strong> for the main routes between SJO, La Fortuna, Manuel Antonio, Jacó, Uvita and the northern Guanacaste beaches in the dry season.</li>
<li><strong>Recommended</strong> for Nosara, Santa Teresa and much of the Nicoya Peninsula, the Osa Peninsula, rural lodges and many places in the green season. Main roads to Monteverde are now largely paved, but a higher car still helps.</li>
<li><strong>Never</strong> drive through rivers, even in a 4x4: water damage isn't covered by any rental insurance.</li>
</ul>

<h2 id="tips">Tips that save money and stress</h2>
<ul>
<li>Book early for December to April and holiday weeks; automatics and 4x4s sell out.</li>
<li>Photograph or film the car, including the tyres and windscreen, before you leave the lot.</li>
<li>Expect a one-way fee if you pick up at SJO and drop off at LIR.</li>
<li>Never leave anything visible in a parked car; break-ins at beaches and trailheads are common.</li>
<li>Petrol stations are full-service: an attendant fills the tank. Say "lleno, regular, por favor" for a full tank.</li>
</ul>
""" + cars(),
"sources": [SRC_DRIVING, ("Adobe Rent a Car: FAQ on mandatory liability protection", "https://www.adobecar.com/en/?p=1736"), SRC_GC, SRC_US],
"related": ["/plan/driving-in-costa-rica/", "/plan/getting-around/", "/plan/trip-cost/"],
"faq": [
("Is car insurance mandatory in Costa Rica?", "Yes. Third-party liability insurance is required by law on every rental car and can't be replaced by credit card cover. Collision cover for the car itself can sometimes be declined if your card covers it."),
("Can I use my Canadian or US licence in Costa Rica?", "Yes. Since a 2024 law change, a valid foreign licence can be used for your full authorised tourist stay, up to 180 days. Carry your passport with the entry stamp."),
],
},
{
"path": "/plan/driving-in-costa-rica/",
"title": "Driving in Costa Rica: Rules, Roads, Waze and Safety Tips" + T,
"h1": "Driving in Costa Rica",
"kicker": "Plan your trip",
"description": "What to expect driving in Costa Rica: road conditions, speed limits, Waze, San José's plate restriction, one-lane bridges, police stops and avoiding car break-ins.",
"lead": "Driving in Costa Rica is very doable if you plan for slow roads and avoid driving after dark. Main highways are paved but often narrow and winding, gravel roads are common in rural areas, and one-lane bridges, potholes, cyclists and animals all demand attention. Waze is the navigation app most locals use.",
"checked": CHECKED,
"facts": [("Drive on", "The right"), ("Typical highway limit", "60–80 km/h, signs vary"), ("Emergency", "911"), ("Sunset", "About 5:30–6 pm all year")],
"body": """
<h2 id="roads">Roads</h2>
<p>Expect two-lane mountain roads, frequent speed changes and slow trucks. Landslides can close roads in the green season. Many rural and beach roads are gravel or dirt, which is where a 4x4 earns its cost. Allow more time than the map suggests and don't drive at night: unlit roads, pedestrians and potholes are much harder to see.</p>

<h2 id="rules">Rules to know</h2>
<ul>
<li>Seat belts are compulsory for everyone, and holding a phone while driving is illegal.</li>
<li><strong>One-lane bridges</strong> are common. A "Ceda el paso" sign means you give way to traffic coming from the other side.</li>
<li>Speed limits are low and signs are inconsistent; fines can be high.</li>
<li><strong>San José plate restriction:</strong> on weekdays, cars are barred from central San José during set hours depending on the last digit of the plate. It applies to rental cars too; ask your rental company and check Waze.</li>
<li>Your foreign licence is valid for your authorised stay, up to 180 days. Carry your passport (or a copy plus the entry stamp page) and the rental contract.</li>
</ul>

<h2 id="police">Police stops</h2>
<p>Traffic police (<em>Tránsito</em>) can stop you for document checks. Be polite, show your documents, and never offer cash. Fines are issued as tickets and paid at a bank or through the rental company, not at the roadside.</p>

<h2 id="safety">Avoiding break-ins</h2>
<p>Thefts from parked cars are the most common crime affecting visitors. Leave nothing visible, use guarded parking where available (tip the attendant a few hundred colones), and keep passports and electronics with you or locked in your hotel.</p>

<h2 id="fuel">Fuel</h2>
<p>Stations are full-service and fuel prices are set nationally, so they're the same everywhere. Cards are accepted at most stations, but carry some colones in rural areas.</p>
""" + cars(),
"sources": [SRC_DRIVING, SRC_GC, SRC_US],
"related": ["/plan/car-rental/", "/plan/getting-around/", "/plan/is-costa-rica-safe/"],
"faq": [
("Is it safe to drive in Costa Rica?", "Yes, for careful drivers in daylight. Roads are slow and winding, and the main risks are night driving, potholes and break-ins at parking spots, not crime on the road itself."),
("Does Waze work in Costa Rica?", "Yes. It's the app most Costa Ricans use and handles local road closures well. Download offline maps in Google Maps too, as a backup for areas with no signal."),
],
},
{
"path": "/plan/money/",
"title": "Money in Costa Rica: Colones vs Dollars, Cards, ATMs and Tipping" + T,
"h1": "Money in Costa Rica: colones, dollars, cards and tipping",
"kicker": "Plan your trip",
"description": "How money works in Costa Rica: the colón and US dollar, current exchange rate, using cards and ATMs, what's included in restaurant bills and how much to tip.",
"lead": "Costa Rica's currency is the colón (₡), but US dollars are accepted in most tourist businesses, and tours and hotels usually quote in dollars. Cards are widely accepted, and national parks are cashless. In December 2026 the dollar was at a 20-year low of about 440–450 colones, which makes Costa Rica more expensive for visitors earning in dollars.",
"checked": CHECKED,
"facts": [("Currency", "Costa Rican colón (₡, CRC)"), ("Exchange rate", "About ₡440–450 per US$ (Dec 2026)"), ("Restaurant bills", "Include 13% VAT and 10% service"), ("National parks", "Card only")],
"body": """
<h2 id="colones-or-dollars">Colones or dollars?</h2>
<p>You can pay in US dollars at most hotels, tour companies and larger restaurants, but change usually comes back in colones and the rate used may be poor. For small purchases, sodas (local restaurants), buses and markets, colones are easier. A good approach is to pay by card where you can and carry a modest amount of colones for everything else.</p>
<p>The colón has strengthened a lot: the dollar fell from about ₡497 in January 2026 to about ₡440–450 in December 2026. Check the Central Bank's daily reference rate before you go.</p>

<h2 id="cards">Cards and ATMs</h2>
<ul>
<li>Visa and Mastercard are accepted almost everywhere in tourist areas; American Express less so.</li>
<li>ATMs (<em>cajeros</em>) at banks such as Banco Nacional, Banco de Costa Rica and BAC usually let you choose dollars or colones. Use machines inside banks or shopping centres where possible.</li>
<li>Tell your bank you're travelling, and carry two cards in case one is blocked.</li>
<li>National park tickets must be paid by card, usually online in advance.</li>
</ul>

<h2 id="tipping">Tipping</h2>
<p>Restaurant bills in Costa Rica include 13% VAT and a 10% service charge by law, so extra tipping isn't expected, though many visitors leave a little more for great service. For guides, a tip of about US$5–10 per person for a half-day tour is common, more for private guides. Shuttle drivers and hotel porters appreciate a small tip too.</p>

<h2 id="send-money">Moving money</h2>
<p>If you're paying a deposit to a local lodge or a guide by bank transfer, a service such as Wise is usually cheaper than a bank wire. For longer stays, see our sister site <a href="https://costaricaexpatlife.com/">Costa Rica Expat Life</a>.</p>
""",
"sources": [SRC_FX, ("Banco Central de Costa Rica: Exchange rates", "https://www.bccr.fi.cr/"), SRC_COSTS, SRC_PARK_TICKETS],
"related": ["/plan/trip-cost/", "/plan/national-park-tickets/", "/plan/packing-list/"],
"faq": [
("Should I bring US dollars to Costa Rica?", "Some small US bills are handy, and dollars are widely accepted in tourist areas. For everyday purchases, colones from an ATM and a credit card are usually the simplest."),
("Do you tip in restaurants in Costa Rica?", "A 10% service charge is already included in restaurant bills by law, so extra tipping is optional. Many visitors add a little for excellent service."),
],
},
]
