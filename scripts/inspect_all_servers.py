import urllib.request
from crawler_base import fetch_dir

servers = [4, 7, 8, 10, 12, 14]
for s in servers:
    base = f"http://172.16.50.{s}"
    root = fetch_dir(base, base)
    print(f"\n================ Server {base} ================")
    for r in root:
        print(f"  [{'DIR' if r['is_folder'] else 'FILE'}] {r['name']} -> {r['url']}")
        if r['is_folder']:
            sub = fetch_dir(r['url'], base)
            print(f"    contains {len(sub)} items: {[x['name'] for x in sub[:10]]}")
