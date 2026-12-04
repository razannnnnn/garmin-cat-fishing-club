"""Scan all Garmin Connect IQ devices installed in the local SDK Manager."""
import glob
import json
import os
from collections import defaultdict


def scan_devices():
    base = os.path.expandvars(r"%APPDATA%\Garmin\ConnectIQ\Devices")
    watches = []
    non_watches = []
    for p in sorted(glob.glob(os.path.join(base, "*", "compiler.json"))):
        with open(p, encoding="utf-8") as f:
            d = json.load(f)
        wf = [a for a in d.get("appTypes", []) if a.get("type") == "watchFace"]
        if not wf:
            non_watches.append((d.get("deviceId"), d.get("displayName")))
            continue
        res = d.get("resolution", {})
        pns = d.get("partNumbers", [])
        ciq_versions = [pn.get("connectIQVersion", "0.0.0") for pn in pns if pn.get("connectIQVersion")]
        min_ciq = min(ciq_versions, key=lambda v: tuple(int(x) for x in v.split("."))) if ciq_versions else "0.0.0"
        langs = set()
        for pn in pns:
            for l in pn.get("languages", []):
                langs.add(l.get("code"))
        li = d.get("launcherIcon", {})
        watches.append({
            "id": d.get("deviceId"),
            "name": d.get("displayName"),
            "family": d.get("deviceFamily"),
            "w": res.get("width", 0),
            "h": res.get("height", 0),
            "display": d.get("displayType"),
            "bpp": d.get("bitsPerPixel"),
            "mem": wf[0].get("memoryLimit"),
            "ciq": min_ciq,
            "has_ind": "ind" in langs,
            "launcher": f"{li.get('width')}x{li.get('height')}",
            "palette_len": len(d.get("palette", {}).get("colors", [])) if isinstance(d.get("palette"), dict) else 0,
        })
    return watches, non_watches


if __name__ == "__main__":
    watches, non_watches = scan_devices()
    print(f"WATCH DEVICES: {len(watches)} | NON-WATCH: {len(non_watches)}")
    if non_watches:
        print("Non-watch skipped:", non_watches)
    by_family = defaultdict(list)
    for w in watches:
        by_family[(w["family"], w["w"], w["h"])].append(w)
    print("\n--- SUMMARY BY SCREEN FAMILY ---")
    for (fam, rw, rh), items in sorted(by_family.items(), key=lambda kv: (kv[0][1], kv[0][2], kv[0][0])):
        ids = [i["id"] for i in items]
        min_mem = min(i["mem"] for i in items)
        min_ciq = min((i["ciq"] for i in items), key=lambda v: tuple(int(x) for x in v.split(".")))
        disps = sorted({str(i["display"]) for i in items})
        bpps = sorted({str(i["bpp"]) for i in items})
        print(f"{fam:<22} {rw}x{rh:<4} | count={len(items):2d} | disp={','.join(disps):<10} | bpp={','.join(bpps):<5} | minMem={min_mem//1024}KB | minCIQ={min_ciq:<6} | {', '.join(ids)}")
    print("\n--- FULL LIST ---")
    for w in watches:
        print(f"{w['id']:<20} | {w['family']:<18} | {w['w']}x{w['h']} | {w['display']:<6} | bpp={w['bpp']:<2} | {w['mem']//1024:>3}KB | CIQ {w['ciq']:<6} | ind={str(w['has_ind']):<5} | {w['launcher']:<6} | {w['name']}")
