"""Short <title> tags (about 60 characters) so Google does not cut them off. Page headings are unchanged."""
import html

from config import SITE_NAME

SHORT_TITLES = {
    '/': 'Costa Rica Visit Guide: Up-to-Date Travel Guide',
    '/destinations/': 'Costa Rica Destinations: La Fortuna, Monteverde, Beaches',
    '/destinations/monteverde/': 'Monteverde Cloud Forest Guide: Reserves and Bridges',
    '/destinations/rincon-de-la-vieja/': 'Rincón de la Vieja National Park: Mud Pots, Hot Springs',
    '/destinations/san-jose/': 'San José, Costa Rica: Is It Worth Visiting?',
    '/plan/10-day-itinerary/': '10 Days in Costa Rica: Arenal, Monteverde and the Pacific',
    '/plan/best-time-to-visit/': 'Best Time to Visit Costa Rica: Dry vs Green Season',
    '/plan/car-rental/': 'Renting a Car in Costa Rica: Insurance, 4x4s and Prices',
    '/plan/entry-requirements/': 'Costa Rica Entry Requirements for Tourists (2026)',
    '/plan/getting-around/': 'Getting Around Costa Rica: Car, Shuttle, Bus or Flight?',
    '/plan/getting-there/': 'Getting to Costa Rica: San José (SJO) or Liberia (LIR)?',
    '/plan/getting-your-mail/': 'How to Get Mail in Costa Rica: Post, Couriers, Mailboxes',
    '/plan/': 'Plan Your Costa Rica Trip: Seasons, Entry and Driving',
    '/plan/is-costa-rica-safe/': 'Is Costa Rica Safe for Tourists in 2026?',
    '/plan/liberia-airport/': 'Liberia Airport (LIR) Guide: Transfers and Car Rental',
    '/plan/money/': 'Money in Costa Rica: Colones vs Dollars, Cards, Tipping',
    '/plan/national-park-tickets/': 'Costa Rica National Park Tickets 2026: Booking on SINAC',
    '/plan/sjo-airport/': 'San José Airport (SJO) Guide: Taxis, Shuttles, Car Rental',
    '/plan/weather-by-month/': 'Costa Rica Weather by Month: What to Expect',
    '/things-to-do/hanging-bridges/': 'Hanging Bridges in Costa Rica: The Best Ones Compared',
    '/things-to-do/': 'Things to Do in Costa Rica: Volcanoes, Wildlife, Ziplines',
    '/things-to-do/la-fortuna-hot-springs/': 'La Fortuna Hot Springs: Tabacón, Baldi and More Compared',
    '/things-to-do/monteverde-cloud-forest/': 'Monteverde Cloud Forest Tours: Which Reserve to Choose',
    '/things-to-do/poas-and-irazu-volcanoes/': 'Poás and Irazú Volcanoes: Tickets, Status and Day Trips',
    '/things-to-do/snorkelling-and-diving/': 'Snorkelling and Diving in Costa Rica: Caño Island and More',
    '/things-to-do/surfing/': 'Surfing in Costa Rica: Best Beaches for Every Level',
    '/things-to-do/turtle-nesting/': 'Turtle Nesting in Costa Rica: Where and When to Go',
    '/things-to-do/white-water-rafting/': 'White-Water Rafting in Costa Rica: Pacuare and Balsa',
    '/things-to-do/ziplining/': 'Ziplining in Costa Rica: Best Places and Safety',
    '/where-to-stay/all-inclusive-resorts/': 'All-Inclusive Resorts in Costa Rica: What to Expect',
    '/where-to-stay/caribbean-coast/': "Where to Stay on Costa Rica's Caribbean Coast",
    '/where-to-stay/': 'Where to Stay in Costa Rica: Areas, Lodges and Resorts',
    '/where-to-stay/near-sjo-airport/': 'Hotels Near San José Airport (SJO): Where to Stay',
}


def short_title(path, title):
    """Title tag text: a short version where one is set, and the site name only when it fits (Google shows it anyway)."""
    title = SHORT_TITLES.get(path, title)
    full = title if SITE_NAME in title else f"{title} | {SITE_NAME}"
    return full if len(html.unescape(full)) <= 62 else title.replace(f" | {SITE_NAME}", "")
