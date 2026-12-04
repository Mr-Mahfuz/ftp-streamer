import urllib.request
import urllib.parse
import re
from crawler_base import fetch_dir, CATEGORIES
from crawler_core import inspect_folder

print("--- 1. Testing Korean TV Series ---")
korean_cat = next((c for c in CATEGORIES if c["id"] == "korean-series"), None)
if korean_cat:
    items = fetch_dir(korean_cat["url"], korean_cat["origin"])
    print(f"Korean series root count: {len(items)}")
    for it in items[:5]:
        print(f"  Item: {it['name']} (is_folder: {it['is_folder']}) url: {it['url']}")
        # Test inspecting one
        res = inspect_folder(it["url"], korean_cat["origin"], korean_cat)
        print(f"  Inspect result: {res['title'] if res else None}")

print("\n--- 2. Testing TV & WEB Series ---")
tv_cat = next((c for c in CATEGORIES if c["id"] == "tv-web-series"), None)
if tv_cat:
    items = fetch_dir(tv_cat["url"], tv_cat["origin"])
    print(f"TV series root count: {len(items)}")
    for it in items:
        if it["is_folder"]:
            sub = fetch_dir(it["url"], tv_cat["origin"])
            print(f"  {it['name']}: {len(sub)} items inside")

print("\n--- 3. Testing other DhakaFlix servers ---")
for ip in range(4, 16):
    host = f"http://172.16.50.{ip}"
    try:
        req = urllib.request.Request(host, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=1.5) as r:
            code = r.getcode()
            print(f"{host} is ONLINE (code: {code})")
    except Exception as e:
        pass
