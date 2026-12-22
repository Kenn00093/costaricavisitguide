"""Booking.com links through CJ Affiliate (approved 10 Dec 2026, advertiser Booking.com LATAM 7864342).

Deep links: https://www.kqzyfj.com/click-<site PID>-<link AID>?url=<Booking.com page>.
tracking.py adds sid=<site code>-<page> to every CJ link at build time.
"""
import urllib.parse as _up

CJ_PID = "101967391"      # this site's CJ promotional property ID
CJ_AID = "17293137"     # Booking.com LATAM evergreen deep link
_AFF = 'rel="sponsored nofollow noopener" target="_blank"'


def booking_url(place=None):
    """Booking.com search results for a place (or the home page)."""
    dest = "https://www.booking.com/"
    if place:
        dest = "https://www.booking.com/searchresults.html?ss=" + _up.quote_plus(place)
    return f"https://www.kqzyfj.com/click-{CJ_PID}-{CJ_AID}?url=" + _up.quote(dest, safe="")


def booking_link(place, text):
    return f'<a href="{booking_url(place)}" {_AFF}>{text}</a>'


def _box(place, what):
    return (f'<p class="book">Compare {what} on {booking_link(place, "Booking.com")}, '
            'with recent guest reviews and the cancellation terms shown before you book.</p>')


# Booking.com boxes appended to page bodies at build time (build.py).
STAY = {path: _box(place, what) for path, place, what in [
    ('/where-to-stay/', 'Costa Rica', 'hotels across Costa Rica'),
    ('/destinations/cahuita/', 'Cahuita, Costa Rica', 'places to stay in Cahuita'),
    ('/destinations/jaco/', 'Jacó, Costa Rica', 'hotels in Jacó'),
    ('/destinations/la-fortuna/', 'La Fortuna, Costa Rica', 'hotels in La Fortuna'),
    ('/destinations/manuel-antonio/', 'Manuel Antonio, Costa Rica', 'hotels in Manuel Antonio'),
    ('/destinations/monteverde/', 'Monteverde, Costa Rica', 'hotels in Monteverde'),
    ('/destinations/montezuma/', 'Montezuma, Costa Rica', 'places to stay in Montezuma'),
    ('/destinations/osa-peninsula/', 'Puerto Jiménez, Costa Rica', 'places to stay around Puerto Jiménez'),
    ('/destinations/rincon-de-la-vieja/', 'Rincón de la Vieja, Costa Rica', 'lodges near Rincón de la Vieja'),
    ('/destinations/rio-celeste/', 'Bijagua, Costa Rica', 'places to stay in Bijagua, the usual base for Río Celeste'),
    ('/destinations/san-jose/', 'San José, Costa Rica', 'hotels in San José'),
    ('/destinations/tortuguero/', 'Tortuguero, Costa Rica', 'lodges in Tortuguero'),
    ('/destinations/uvita/', 'Uvita, Costa Rica', 'places to stay in Uvita'),
    ('/plan/sjo-airport/', 'Alajuela, Costa Rica', 'hotels near the airport in Alajuela'),
    ('/plan/liberia-airport/', 'Liberia, Costa Rica', 'hotels in Liberia'),
    ('/plan/trip-cost/', 'Costa Rica', 'current room rates for your dates'),
    ('/plan/7-day-itinerary/', 'Costa Rica', 'hotels for each stop on your route'),
    ('/plan/10-day-itinerary/', 'Costa Rica', 'hotels for each stop on your route'),
    ('/plan/two-week-itinerary/', 'Costa Rica', 'hotels for each stop on your route'),
    ('/things-to-do/la-fortuna-hot-springs/', 'La Fortuna, Costa Rica', 'hotels in La Fortuna'),
    ('/things-to-do/arenal-volcano/', 'La Fortuna, Costa Rica', 'hotels near Arenal in La Fortuna'),
    ('/things-to-do/monteverde-cloud-forest/', 'Monteverde, Costa Rica', 'hotels in Monteverde'),
]}
