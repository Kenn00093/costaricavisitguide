"""Contextual internal linking: link the first natural mention of a key place or topic in each guide.

Rules: only in body text (<p>/<li>), never inside an existing link, heading or affiliate box;
each target at most once per page; skip targets the page already links to; skip self-links;
at most MAX_NEW new links per page.
"""
import re

MAX_NEW = 6

# (regex, target). First match wins; order = priority.
TERMS = [
    (r"Corcovado", "/destinations/osa-peninsula/"),
    (r"Tortuguero", "/destinations/tortuguero/"),
    (r"Monteverde", "/destinations/monteverde/"),
    (r"La Fortuna", "/destinations/la-fortuna/"),
    (r"Manuel Antonio", "/destinations/manuel-antonio/"),
    (r"Tamarindo", "/destinations/tamarindo/"),
    (r"Nosara", "/destinations/nosara/"),
    (r"Sámara", "/destinations/samara/"),
    (r"Santa Teresa", "/destinations/santa-teresa/"),
    (r"Montezuma", "/destinations/montezuma/"),
    (r"Puerto Viejo", "/destinations/puerto-viejo/"),
    (r"Cahuita", "/destinations/cahuita/"),
    (r"Uvita", "/destinations/uvita/"),
    (r"Rincón de la Vieja", "/destinations/rincon-de-la-vieja/"),
    (r"Río Celeste", "/destinations/rio-celeste/"),
    (r"Papagayo|Playas del Coco", "/destinations/papagayo/"),
    (r"Jacó", "/destinations/jaco/"),
    (r"Poás|Irazú", "/things-to-do/poas-and-irazu-volcanoes/"),
    (r"hot springs", "/things-to-do/la-fortuna-hot-springs/"),
    (r"hanging bridges?", "/things-to-do/hanging-bridges/"),
    (r"ziplin(?:e|es|ing)", "/things-to-do/ziplining/"),
    (r"rafting", "/things-to-do/white-water-rafting/"),
    (r"sloths?", "/things-to-do/wildlife-and-sloths/"),
    (r"humpback whales?|whale watching", "/things-to-do/whale-watching/"),
    (r"surf lessons?|learn to surf", "/things-to-do/surfing/"),
    (r"Caño Island", "/things-to-do/snorkelling-and-diving/"),
    (r"coffee (?:farm|tour)s?", "/things-to-do/coffee-and-chocolate-tours/"),
    (r"SINAC", "/plan/national-park-tickets/"),
    (r"rental car|rent a car|car rental", "/plan/car-rental/"),
    (r"travel insurance", "/plan/travel-insurance/"),
    (r"green season", "/plan/weather-by-month/"),
    (r"rip currents?", "/plan/is-costa-rica-safe/"),
    (r"Liberia airport|\(LIR\)", "/plan/liberia-airport/"),
    (r"SJO", "/plan/sjo-airport/"),
    (r"eSIM", "/plan/esim-and-wifi/"),
    (r"colones", "/plan/money/"),
    (r"all-inclusive", "/where-to-stay/all-inclusive-resorts/"),
    (r"eco-lodges?", "/where-to-stay/eco-lodges/"),
]
TERMS = [(re.compile(r"\b(?:" + p + r")\b"), t) for p, t in TERMS]

TOKEN = re.compile(r"(<[^>]+>)")


def link_page(path, body):
    existing = set(re.findall(r'href="(/[^"#?]*)"', body))
    used = set(existing) | {path}
    parts = TOKEN.split(body)
    stack = []          # open tags we care about
    added = 0
    for i, part in enumerate(parts):
        if part.startswith("<"):
            m = re.match(r"<(/?)([a-z0-9]+)([^>]*)>", part)
            if not m:
                continue
            closing, tag, attrs = m.group(1), m.group(2), m.group(3)
            if tag in ("a", "h2", "h3", "p", "li", "strong", "em"):
                if closing:
                    # pop to the matching tag
                    for j in range(len(stack) - 1, -1, -1):
                        if stack[j][0] == tag:
                            del stack[j:]
                            break
                else:
                    stack.append((tag, 'class="book"' in attrs))
            continue
        if added >= MAX_NEW or not part.strip():
            continue
        tags = [t for t, _ in stack]
        if "a" in tags or "h2" in tags or "h3" in tags or any(b for _, b in stack):
            continue
        if not ("p" in tags or "li" in tags):
            continue
        text = part
        for rx, target in TERMS:
            if added >= MAX_NEW:
                break
            if target in used:
                continue
            mm = rx.search(text)
            if not mm:
                continue
            text = text[:mm.start()] + f'<a href="{target}">{mm.group(0)}</a>' + text[mm.end():]
            used.add(target)
            added += 1
            # only one new link per text node to keep prose readable
            break
        parts[i] = text
    return "".join(parts), added
