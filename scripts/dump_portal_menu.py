import urllib.request
import re

url = "http://172.16.50.14/"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
with urllib.request.urlopen(req, timeout=3) as r:
    html = r.read().decode('utf-8', 'ignore')

links = re.findall(r'<a\s+[^>]*href="([^"]+)"[^>]*>([\s\S]*?)</a>', html)
print(f"Total links on DhakaFlix navigation menu: {len(links)}")
categories = []
for href, text in links:
    clean_text = re.sub(r'<[^>]+>', '', text).strip()
    if href.startswith("http://172.16.50."):
        print(f"  [{clean_text}] -> {href}")
        categories.append({"name": clean_text, "url": href})

print(f"\nUnique category targets: {len(categories)}")
