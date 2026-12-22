"""Shared link helpers for Costa Rica Visit Guide content files."""
from urllib.parse import quote_plus
from booking import booking_url

AFF = 'rel="sponsored nofollow noopener" target="_blank"'
CHECKED = "2026-12-11"


def gyg(q):
    return f"https://www.getyourguide.com/s/?q={quote_plus(q)}&amp;partner_id=FSCTQJQ&amp;utm_medium=online_publisher&amp;cmp=costaricavisitguide"


def via(q):
    return f"https://www.viator.com/searchResults/all?text={quote_plus(q)}&amp;pid=P00334768&amp;mcid=42383&amp;medium=link&amp;campaign=costaricavisitguide"


def tours(q, what):
    return (f'<p class="book">Compare {what} on <a href="{gyg(q)}" {{AFF}}>GetYourGuide</a> '
            f'or <a href="{via(q)}" {{AFF}}>Viator</a>. Both show the full price, what\'s included and the cancellation terms before you pay.</p>')


def stay(place, what):
    return (f'<p class="book">See {what} on <a href="{booking_url(place).replace("&", "&amp;")}" {{AFF}}>Booking.com</a>. '
            f'Filter by free cancellation and check the map before you book: in Costa Rica, a few kilometres can mean a steep gravel road.</p>')


DISCOVER = "https://www.discovercars.com/?a_aid=panamaexpatlife&amp;data1=costaricavisitguide"
SAFETYWING = "https://safetywing.com/nomad-insurance?referenceID=26645558&amp;utm_source=26645558&amp;utm_medium=Ambassador&amp;utm_campaign=costaricavisitguide"


def cars():
    return (f'<p class="book">Compare rental cars on <a href="{DISCOVER}" {{AFF}}>Discover Cars</a>. '
            'Look at the total with Costa Rica\'s mandatory liability insurance included, not just the headline daily rate.</p>')


def insure():
    return (f'<p class="book">For travel medical cover, compare <a href="{SAFETYWING}" {{AFF}}>SafetyWing</a> and <a href="https://genki.world/products/traveler?with=panamaexpatlife" {{AFF}}>Genki Traveler</a> with your own provider. '
            'Check each activity list first: SafetyWing\'s Nomad Insurance Essential plan excludes white-water rafting. See <a href="/plan/travel-insurance/">more options</a>.</p>')

# Official and reference sources used across pages
SRC_SINAC = ("SINAC: Official national park ticket portal", "https://serviciosenlinea.sinac.go.cr/")
SRC_ICT_ENTRY = ("Visit Costa Rica (ICT): Entry requirements", "https://www.visitcostarica.com/en/costa-rica/planning-your-trip/entry-requirements")
SRC_GC = ("Government of Canada: Costa Rica travel advice", "https://travel.gc.ca/destinations/costa-rica")
SRC_UK = ("UK Foreign Office: Costa Rica entry requirements", "https://www.gov.uk/foreign-travel-advice/costa-rica/entry-requirements")
SRC_US = ("US State Department: Costa Rica country information", "https://travel.state.gov/content/travel/en/international-travel/International-Travel-Country-Information-Pages/CostaRica.html")
SRC_PARKS_2026 = ("Rio Times: Costa Rica national parks and what each costs (Aug 2026)", "https://www.riotimesonline.com/costa-rica-national-parks-guide-2026/")
SRC_PARK_TICKETS = ("Costa Rica Vibes: How to book national park tickets on SINAC", "https://www.costaricavibes.com/costa-rica-national-park-tickets/")
SRC_DRIVING = ("Tico Times: Costa Rica scrapped the three-month driving limit for foreign licences (Aug 2026)", "https://ticotimes.net/2026/08/30/costa-rica-eases-driving-license-rules-for-tourists-and-expats")
SRC_EXIT_TAX = ("Tico Times: Costa Rica exit tax and airport fees (Nov 2026)", "https://ticotimes.net/2026/11/30/costa-rica-exit-tax-airport-fees-plane-ticket")
SRC_FX = ("Tico Times: Dollar falls to lowest level since 2004 (Dec 2026)", "https://ticotimes.net/2026/12/05/costa-rica-dollar-official-exchange-rate-lowest-since-2004")
SRC_COSTS = ("Rio Times: Costa Rica travel costs 2026", "https://www.riotimesonline.com/costa-rica-travel-guide-costs/")
SRC_IMN = ("Instituto Meteorológico Nacional (IMN)", "https://www.imn.ac.cr/")
SRC_SJO = ("Juan Santamaría International Airport (SJO), official site", "https://www.sjoairport.com/?lang=en")
SRC_LIR = ("Guanacaste Airport (LIR), official site", "https://guanacasteairport.com/")
SRC_ICT = ("Visit Costa Rica: Official tourism board site", "https://www.visitcostarica.com/en")


def wiki(title, label=None):
    return (label or f"Wikipedia: {title.replace('_', ' ')}", f"https://en.wikipedia.org/wiki/{title}")
