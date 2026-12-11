"""Site-wide settings for CostaRicaVisitGuide.com."""

SITE_NAME = "Costa Rica Visit Guide"
SITE_URL = "https://costaricavisitguide.com"
SITE_TAGLINE = "A practical, up-to-date travel guide to Costa Rica"
LANG = "en-CA"

# While False, every page is noindex. Flip to True once Ken approves the design (then submit the sitemap).
SITE_LIVE = False

NAV = [
    ("/plan/", "Plan your trip"),
    ("/destinations/", "Destinations"),
    ("/things-to-do/", "Things to do"),
    ("/where-to-stay/", "Where to stay"),
]

SECTIONS = {
    "plan": ("Plan your trip", "/plan/"),
    "destinations": ("Destinations", "/destinations/"),
    "things-to-do": ("Things to do", "/things-to-do/"),
    "where-to-stay": ("Where to stay", "/where-to-stay/"),
}
