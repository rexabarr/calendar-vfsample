#!/usr/bin/env python3
"""Screen land for sale by who would rent it. Standard library only.

  python3 land_finder.py listings.csv report.html CASH_TO_INVEST

listings.csv columns: market,address,price,acres,lat,lon,url and optionally note
Adds traffic counts and highway distance (FHWA HPMS 2024) and FEMA flood zone,
scores each site for three tenant types, and writes an interactive report.
"""
import csv, datetime, json, math, pathlib, sys, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

ROADS = "https://services.arcgis.com/xOi1kZaI0eWDREZv/arcgis/rest/services/HPMS_National_Current/FeatureServer/0/query"
FLOOD = "https://services.arcgis.com/P3ePLMYs2RVChkJx/arcgis/rest/services/USA_Flood_Hazard_Reduced_Set_gdb/FeatureServer/0/query"
MILE = 1609.34


def query(url, lat, lon, meters, **params):
    params = dict(where="1=1", geometry=f"{lon},{lat}", geometryType="esriGeometryPoint", inSR=4326,
                  distance=meters, units="esriSRUnit_Meter", returnGeometry="false", f="json") | params
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url + "?" + urllib.parse.urlencode(params), timeout=60) as r:
                data = json.load(r)
            if "error" in data:  # ArcGIS reports failures with HTTP 200
                raise OSError(data["error"])
            return data
        except (OSError, ValueError):
            if attempt == 2:
                raise


def enrich(s):
    lat, lon = s["lat"], s["lon"]
    # shortcut: parcel treated as a square around the listing pin; use county parcel shapes if frontage must be exact
    reach = math.sqrt(s["acres"] * 4046.86) * 0.75 + 40
    # leave out freeways: their traffic can't turn straight into the site
    roads = [f["attributes"] for f in query(ROADS, lat, lon, reach,
             where="AADT>0 AND (F_SYSTEM>2 OR (F_SYSTEM=2 AND ACCESS_CONTROL IN (2,3)))",
             outFields="AADT,AADT_COMBINATION,RouteName,RouteNumber,F_SYSTEM")["features"]]
    top = max(roads, key=lambda r: r["AADT"], default={})
    s["aadt"] = top.get("AADT") or 0
    s["trucks"] = top.get("AADT_COMBINATION") or 0
    s["road"] = str(top.get("RouteName") or top.get("RouteNumber") or "").title()
    s["hwy"] = next((m for m in (0.5, 1, 2, 3, 5) if query(
        ROADS, lat, lon, m * MILE, where="F_SYSTEM IN (1,2)", returnCountOnly="true")["count"]), None)
    zone = lambda meters: any(f["attributes"]["SFHA_TF"] == "T" for f in query(
        FLOOD, lat, lon, meters, outFields="SFHA_TF")["features"])
    s["flood"] = "in" if zone(1) else "touches" if zone(reach) else "none"
    s["fit"] = fit(s)
    return s


def ramp(x, lo, hi):
    return max(0.0, min(1.0, (x - lo) / (hi - lo)))


def fit(s):
    """0-100 demand fit per tenant type."""
    ac, dry = s["acres"], {"none": 1, "touches": 0.7, "in": 0.3}[s["flood"]]
    near = {0.5: 1, 1: 0.9, 2: 0.7, 3: 0.5, 5: 0.25, None: 0}[s["hwy"]]
    size_yard = ramp(ac, 0.4, 1.5) * (1 if ac <= 15 else 0.6)
    size_pad = ramp(ac, 0.3, 0.7) * (1 if ac <= 3 else 0.6)
    return {
        "yard": round(100 * dry * size_yard * (0.65 * near + 0.35 * ramp(s["aadt"], 1000, 12000))),
        "pad": round(100 * dry * size_pad * ramp(s["aadt"], 8000, 25000)),
        "farm": round(100 * ramp(ac, 5, 40)),
    }


def load(path):
    sites, skipped, seen = [], [], set()
    with open(path, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            try:
                s = {"market": row["market"], "address": row["address"], "url": row["url"], "note": row.get("note") or "",
                     **{k: float(row[k].replace(",", "").replace("$", "")) for k in ("price", "acres", "lat", "lon")}}
                if s["price"] <= 0 or s["acres"] <= 0 or not s["url"].startswith("https://"):
                    raise ValueError
            except ValueError:
                skipped.append(row["address"])
                continue
            key = (s["lat"], s["lon"], s["price"])
            if key not in seen:
                seen.add(key)
                sites.append(s)
    return sites, skipped


def check():
    base = dict(acres=2, flood="none", hwy=0.5, aadt=30000)
    assert fit(base)["yard"] == 100 and fit(base)["pad"] == 100 and fit(base)["farm"] == 0
    assert fit(base | {"flood": "in"})["yard"] == 30
    assert fit(base | {"hwy": None, "aadt": 500})["yard"] == 0
    assert fit(base | {"acres": 80, "aadt": 0})["farm"] == 100


def main(src, out, cash):
    cash = int(cash)
    check()
    sites, skipped = load(src)

    def safe(s):
        try:
            return enrich(s)
        except (OSError, ValueError) as e:
            print(f"  lookup failed, left out: {s['address']} ({e})")

    with ThreadPoolExecutor(12) as pool:
        done = [s for s in pool.map(safe, sites) if s]
    if not done:
        sys.exit("No sites could be screened.")
    page = pathlib.Path(__file__).with_name("template.html").read_text(encoding="utf-8")
    pathlib.Path(out).write_text(page.replace("/*SITES*/[]", json.dumps(done).replace("<", "\\u003c"))
                                  .replace("/*CASH*/", str(cash)).replace("/*DATE*/", datetime.date.today().isoformat()), encoding="utf-8")
    print(f"{len(done)} sites screened, {len(skipped)} skipped for missing price, size or map location -> {out}")
    for a in skipped:
        print("  skipped:", a)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
