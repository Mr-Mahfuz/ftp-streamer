import urllib.request
import re

for s in [4, 7, 8, 10, 12, 14]:
    url = f"http://172.16.50.{s}/"
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=2) as r:
            html = r.read().decode('utf-8', 'ignore')
            links = re.findall(r'href="([^"]+)"', html)
            print(f"Server {url} links: {links[:10]}")
    except Exception as e:
        print(f"Server {url} error: {e}")
