"""TEST ONLY (branch overview-scraper): run the new overview-page reader against live Profixio from GitHub.
Reads data.json for comparison; writes ONLY to samples/ (pushed to the throwaway branch overview-samples).
Never calls save(), commit(), push_live() or relaunch()."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import scrape as S

os.makedirs("samples", exist_ok=True)
prev = json.load(open("data.json"))
ok = True
for mode in ("full", "live_only"):
    print(f"\n===== {mode} =====")
    out = S.scrape_profixio(prev, live_only=(mode == "live_only"))
    json.dump(out, open(f"samples/result_{mode}.json", "w"), ensure_ascii=False, indent=1)
    print("Profixio failed flag:", S.PROFIXIO_FAILED)
    ok = ok and not S.PROFIXIO_FAILED
    for k, v in out["series"].items():
        old = prev["series"].get(k, {})
        om = {m[7]: m for m in old.get("matches", [])}
        nm = {m[7]: m for m in v.get("matches", [])}
        print(f"{k}: games {len(nm)} (before {len(om)}), played {sum(1 for m in nm.values() if m[5] is not None)}"
              f" (before {sum(1 for m in om.values() if m[5] is not None)}), table rows {len(v.get('table', []))} (before {len(old.get('table', []))})")
        for i in sorted(set(om) | set(nm)):
            if om.get(i) != nm.get(i):
                print("   ", i, om.get(i), "->", nm.get(i))
        if v.get("table") != old.get("table"):
            print("    table now:", [(r[0], r[1], r[2], r[3], r[4]) for r in v.get("table", [])])
    print("new comps:", list(out.get("comps", {})), "| match logs:", list(out["pbp"]), "| line-ups:", list(out["lineups"]), "| live:", out["live"])
    for mid in out["pbp"]:
        if mid in prev.get("pbp", {}):
            print("   pbp", mid, "identical to saved" if prev["pbp"][mid] == out["pbp"][mid] else "DIFFERS from saved")
print("\nRESULT:", "OK" if ok else "PROFIXIO FAILED")
