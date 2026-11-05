#!/usr/bin/env python3
"""
Fetch live cheapest EA FC Ultimate Team players by rating from FUT.GG.
Extracts directly from the TanStack Router hydration stream without needing a headless browser.
"""

import json
import re
import sys
import urllib.request

URL = "https://www.fut.gg/cheapest-by-rating/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
}

def fetch_cheapest_by_rating():
    req = urllib.request.Request(URL, headers=HEADERS)
    with urllib.request.urlopen(req) as resp:
        html = resp.read().decode("utf-8")

    pattern = r'\{price:(\d+),eaId:(\d+),name:\"([^\"]+)\",overall:(\d+)'
    matches = re.findall(pattern, html)
    if not matches:
        return {}

    by_rating = {}
    for price_str, ea_id, name, overall_str in matches:
        overall = int(overall_str)
        price = int(price_str)
        if overall not in by_rating:
            by_rating[overall] = []
        by_rating[overall].append({"name": name, "price": price, "id": int(ea_id)})

    result = {}
    for r in sorted(by_rating.keys(), reverse=True):
        sorted_players = sorted(by_rating[r], key=lambda x: x["price"])
        result[r] = {
            "cheapest_price": sorted_players[0]["price"],
            "cheapest_players": sorted_players[:3]
        }
    return result

if __name__ == "__main__":
    data = fetch_cheapest_by_rating()
    if not data:
        print("Failed to extract data or no players found.", file=sys.stderr)
        sys.exit(1)
    print(json.dumps(data, indent=2))
