"""TEST ONLY (branch overview-scraper): save Profixio overview pages as GitHub receives them, for building the new parser.
Writes nothing to data.json / live.json; the files go into an Actions artifact."""
import os, time, requests
UA = "BlackebergP11-app/1.0 (private team-following app; github.com/keithhearne/bbpered)"
S = requests.Session(); S.headers["User-Agent"] = UA
P = "https://www.profixio.com/app/"
pages = {
    "serie_kommande": P + "leagueid27806/category/1184305",
    "serie_spelade": P + "leagueid27806/category/1184305?segment=historikk",
    "serie_spelade_match": P + "leagueid27806/category/1184305?segment=historikk&expandmatch=32726338",
    "serie_kommande_match": P + "leagueid27806/category/1184305?expandmatch=32726338",
    "usm1": P + "leagueid27658/category/1186504",
    "usm1_spelade": P + "leagueid27658/category/1186504?segment=historikk",
    "usm2_spelade": P + "leagueid27658/category/1187088?segment=historikk",
    "usm3": P + "leagueid27658/category/1188000",
    "usm3_spelade": P + "leagueid27658/category/1188000?segment=historikk",
    "usm3_match": P + "leagueid27658/category/1188000?expandmatch=32828925",
    "usm3_spelade_match": P + "leagueid27658/category/1188000?segment=historikk&expandmatch=32828925",
    "league27658": P + "leagueid27658",
}
os.makedirs("samples", exist_ok=True)
for name, url in pages.items():
    r = S.get(url, timeout=40)
    open(f"samples/{name}.html", "w").write(r.text)
    print(r.status_code, len(r.text), name, url)
    time.sleep(2)
