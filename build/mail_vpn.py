"""Mail and VPN guides (Traveling Mailbox and NordVPN), added 2026-12-21.

PAGES_MV holds the two pages. INBOUND adds one line to existing guides so they link here.
NordVPN runs on CJ: tracking.py adds sid=<site>-<page>. Traveling Mailbox has one code for all sites.
"""

PAGES_MV = [
{
"path": '/plan/getting-your-mail/',
"title": 'How to Get Mail in Costa Rica: Post Offices, Couriers and Virtual Mailboxes | Costa Rica Visit Guide',
"h1": "Getting your mail while you're in Costa Rica",
"kicker": 'Plan your trip',
"description": 'How visitors receive letters and parcels in Costa Rica, why addresses are tricky, and how a virtual mailbox lets you read mail from home on a longer stay.',
"lead": 'Many places in Costa Rica have no street number, so post can be slow and hard to deliver. For a short trip, avoid having mail sent here. For a longer stay, use a courier for urgent items and a virtual mailbox to read letters from home online.',
"checked": '2026-12-21',
"facts": [
    ('Addresses', 'Often directions from a landmark'),
    ('Urgent items', 'International courier'),
    ('Letters from home', 'Virtual mailbox'),
    ('National post', 'Correos de Costa Rica'),
],
"body": """
<h2 id="how">How mail works in Costa Rica</h2>
<p>Correos de Costa Rica runs the national post. Addresses are often written as directions from a landmark, such as "200 metres south of the church", and home delivery depends on the area. Post offices also rent boxes, which suits residents more than visitors.</p>
<h2 id="courier">For something urgent</h2>
<p>Use an international courier and send it to a hotel with a staffed front desk, ideally in <a href="/destinations/san-jose/">San José</a>. Ask first, and include a phone number for the driver. Parcels from abroad can be held at customs and charged duty, so don't send anything you need within days.</p>
<h2 id="virtual-mailbox">Letters from the US: use a virtual mailbox</h2>
<p><a href="https://travelingmailbox.com/?ref=3957" rel="sponsored nofollow noopener" target="_blank">Traveling Mailbox</a> gives you a US street address. Your letters go there instead of to your old home, and you read them online from Costa Rica. You can have mail opened and scanned, forwarded anywhere in the world, or shredded.</p>
<ul>
<li><strong>Price:</strong> US$15 a month for up to 40 envelopes and 35 scanned pages, or US$25 for 100 envelopes and 80 pages. Junk mail doesn't count.</li>
<li><strong>Forwarding:</strong> postage plus US$2 a shipment, by USPS, UPS or FedEx.</li>
<li><strong>Cheques:</strong> they can be posted to your bank for deposit for US$4.95 each, plus postage.</li>
</ul>
<h3>Setting it up</h3>
<ol>
<li>Sign up at <a href="https://travelingmailbox.com/?ref=3957" rel="sponsored nofollow noopener" target="_blank">Traveling Mailbox</a> and choose your address.</li>
<li>Fill in USPS Form 1583, which lets the company receive your mail. You need two forms of ID.</li>
<li>Confirm your identity on a video call. You can do this from abroad, but it's easier before you leave.</li>
<li>File a change of address with USPS, then update your bank, card companies and tax office.</li>
</ol>
<p>Ask your bank first whether it accepts a mailbox service as your address. Some want a home address on file as well.</p>
<h2 id="not-american">If your mail isn't from the US</h2>
<p>The address is in the US, so it only helps with mail sent there. For Canada, the UK, Australia and elsewhere, use your own post office's redirection service or a trusted relative, and switch every account you can to paperless.</p>
""",
"faq": [
    ('Can I have a parcel sent to my hotel in Costa Rica?', 'By courier, usually yes if the hotel agrees. Allow time for customs, and expect to pay duty on some items.'),
    ('Does Costa Rica have home mail delivery?', 'In some areas. Coverage varies, and many people collect mail from a post office box.'),
    ('How much does Traveling Mailbox cost?', 'Plans start at US$15 a month for up to 40 envelopes and 35 scanned pages.'),
],
"sources": [
    ('CRIE: sending and receiving mail in Costa Rica', 'https://crie.cr/navigating-costa-ricas-postal-system-a-users-guide/'),
    ('Two Weeks in Costa Rica: getting mail and packages', 'https://www.twoweeksincostarica.com/getting-mail-packages-costa-rica/'),
    ('USPS: Form 1583, delivery of mail through an agent (PDF)', 'https://about.usps.com/forms/ps1583.pdf'),
],
"related": ['/plan/esim-and-wifi/', '/plan/vpn/', '/plan/packing-list/'],
},
{
"path": '/plan/vpn/',
"title": "Do You Need a VPN in Costa Rica? A Traveller's Guide | Costa Rica Visit Guide",
"h1": 'Using a VPN in Costa Rica',
"kicker": 'Plan your trip',
"description": 'Why a VPN is useful in Costa Rica: hotel and lodge Wi-Fi, home banking and streaming, plus how to set up NordVPN before you fly.',
"lead": 'A VPN keeps your browsing private on hotel, lodge and café Wi-Fi, and lets you connect through your home country if your bank blocks logins from Costa Rica. We suggest NordVPN, set up before you fly.',
"checked": '2026-12-21',
"facts": [
    ('Legal in Costa Rica', 'Yes'),
    ('Most useful for', 'Banking and shared Wi-Fi'),
    ('Our pick', 'NordVPN'),
    ('Set up', 'Before you fly'),
],
"body": """
<h2 id="why">When it helps in Costa Rica</h2>
<ul>
<li><strong>Lodges and beach hotels:</strong> guests usually share one network, often from the main building.</li>
<li><strong>Banking:</strong> some banks flag logins from abroad. Connecting through your home country can avoid that.</li>
<li><strong>Rainy afternoons:</strong> streaming apps may show a different catalogue here.</li>
<li><strong>Surf-town cafés:</strong> useful if you're working for a few weeks in a place like <a href="/destinations/nosara/">Nosara</a> or <a href="/destinations/tamarindo/">Tamarindo</a>.</li>
</ul>
<h2 id="what">What a VPN does, and what it doesn't</h2>
<p>A VPN encrypts your connection and sends it through a server in a country you choose. The Wi-Fi owner can't see which sites you visit, and websites see the server's location instead of yours.</p>
<p>It isn't a cure-all. The US Federal Trade Commission says public Wi-Fi is now usually safe, because most websites encrypt your data. A VPN adds privacy on top of that, but it won't protect you from a scam site or a weak password.</p>
<h2 id="nordvpn">Why we suggest NordVPN</h2>
<p><a href="https://www.jdoqocy.com/click-101967391-15545954" rel="sponsored nofollow noopener" target="_blank">NordVPN</a> is a well-known paid service that suits travel:</p>
<ul>
<li>One account covers up to 10 devices, so a family can share it.</li>
<li>It has servers in most countries, including the US, Canada and the UK, as well as Costa Rica.</li>
<li>There are apps for phones, computers and many TVs.</li>
<li>It has a 30-day money-back guarantee, so you can test it before you travel.</li>
</ul>
<p class="book"><a href="https://www.jdoqocy.com/click-101967391-15545954" rel="sponsored nofollow noopener" target="_blank">See NordVPN plans</a></p>
<h2 id="setup">Set it up before you leave</h2>
<ol>
<li>Install <a href="https://www.jdoqocy.com/click-101967391-15545954" rel="sponsored nofollow noopener" target="_blank">NordVPN</a> on every device while you're still at home.</li>
<li>Connect to a server in your home country and test your bank, email and streaming apps.</li>
<li>Turn on automatic connection for unknown Wi-Fi networks.</li>
<li>Check how your bank sends login codes. If it uses text messages, keep your home number working.</li>
</ol>
<p>If a site refuses to load with the VPN on, try another server or turn it off for that site. Check each streaming service's terms too, because some limit use outside your home country.</p>
<p>For maps on the road, use your own data. Compare options in <a href="/plan/esim-and-wifi/">phones, eSIMs and Wi-Fi</a>.</p>
""",
"faq": [
    ('Is it legal to use a VPN in Costa Rica?', 'Yes. VPNs are legal in Costa Rica. Anything that is illegal without one is still illegal with one.'),
    ('Do I need a VPN in Costa Rica?', "It isn't essential, but it's useful if you use hotel or café Wi-Fi a lot, log in to a home bank account, or want extra privacy."),
    ('Are free VPNs good enough?', 'Usually not for regular use. Many are slow or limit your data, and some make money from your browsing data. A paid service with a refund period is a safer choice.'),
],
"sources": [
    ('US Federal Trade Commission: are public Wi-Fi networks safe?', 'https://consumer.ftc.gov/articles/are-public-wi-fi-networks-safe-what-you-need-know'),
    ('NordVPN: features and guarantee', 'https://nordvpn.com/pro/'),
    ('Comparitech: where VPNs are legal', 'https://www.comparitech.com/vpn/where-are-vpns-legal-banned/'),
],
"related": ['/plan/esim-and-wifi/', '/plan/getting-your-mail/', '/plan/travel-insurance/'],
},
]

INBOUND = {
    '/plan/esim-and-wifi/': '<p>Using hotel Wi-Fi as well? See <a href="/plan/vpn/">using a VPN in Costa Rica</a>.</p>',
    '/plan/packing-list/': '<p>Away for more than a few weeks? Plan how to <a href="/plan/getting-your-mail/">get your mail</a> too.</p>',
}


def add_mail_vpn(pages):
    have = {p['path'] for p in pages}
    assert set(INBOUND) <= have, set(INBOUND) - have
    for p in pages:
        p['body'] += INBOUND.get(p['path'], '')
    return pages + PAGES_MV
