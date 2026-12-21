"""All pages for Costa Rica Visit Guide. build.py imports PAGES from here."""
from helpers import AFF, DISCOVER, SAFETYWING
from content1 import PAGES1
from content2 import PAGES2
from content3 import PAGES3
from content4 import PAGES4

PAGES = PAGES1 + PAGES2 + PAGES3 + PAGES4

from mail_vpn import add_mail_vpn  # noqa: E402
PAGES = add_mail_vpn(PAGES)

from linker import link_page  # noqa: E402
for _p in PAGES:
    _p["body"], _n = link_page(_p["path"], _p["body"])
    _p["body"] = (_p["body"].replace("{AFF}", AFF).replace("{DISCOVER}", DISCOVER).replace("{SAFETYWING}", SAFETYWING))
