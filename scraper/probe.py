"""Temporary diagnostic: what does Profixio answer from GitHub's servers?"""
import sys, requests
sys.path.insert(0, "scraper")
from playwright.sync_api import sync_playwright
UA = "BlackebergP11-app/1.0 (private team-following app; github.com/keithhearne/bbpered)"
URLS = ["https://www.profixio.com/app/league/registrations/25232?sn=776&t=Pojkar%20U16",
        "https://www.profixio.com/app/leagueid27658/teams/1625380?k=1188000",
        "https://www.profixio.com/app/leagueid27658/category/1188000",
        "https://www.profixio.com/"]
print("IP:", requests.get("https://api.ipify.org", timeout=20).text)
for u in URLS:
    try:
        r = requests.get(u, timeout=30, headers={"User-Agent": UA})
        print("REQ", r.status_code, u, {k: v for k, v in r.headers.items() if k.lower() in ("server", "cf-ray", "x-cache", "via", "retry-after", "content-type")}, repr(r.text[:300]))
    except Exception as e:
        print("REQ ERR", u, e)
with sync_playwright() as p:
    b = p.chromium.launch()
    for ua in (UA, None):
        ctx = b.new_context(locale="sv-SE", **({"user_agent": ua} if ua else {}))
        pg = ctx.new_page()
        for u in URLS:
            try:
                r = pg.goto(u, wait_until="domcontentloaded", timeout=60000)
                pg.wait_for_timeout(6000)
                print("PW", "ourUA" if ua else "defaultUA", r.status if r else None, u, "| final:", pg.url, "| title:", pg.title(),
                      {k: v for k, v in (r.headers if r else {}).items() if k in ("server", "cf-ray", "via", "x-cache")},
                      "| body:", repr(pg.inner_text("body")[:200]))
            except Exception as e:
                print("PW ERR", u, str(e)[:200])
        ctx.close()
    b.close()
