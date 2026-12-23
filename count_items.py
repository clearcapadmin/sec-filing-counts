import json, sys, time, urllib.request
from collections import Counter

HEADERS = {"User-Agent": "Your Name your@email.com"}  # the SEC asks for this
BASE = "https://data.sec.gov/submissions/"

def get(name):
    req = urllib.request.Request(BASE + name, headers=HEADERS)
    with urllib.request.urlopen(req) as r:
        return json.load(r)

def filings(cik):
    data = get(f"CIK{int(cik):010d}.json")
    yield data["filings"]["recent"]
    for page in data["filings"]["files"]:   # older filings sit in extra files
        time.sleep(0.2)
        yield get(page["name"])

def count(cik, item):
    seen, years = set(), Counter()
    for page in filings(cik):
        rows = zip(page["accessionNumber"], page["form"],
                   page["filingDate"], page["items"])
        for number, form, date, items in rows:
            if form == "8-K" and item in items.split(",") and number not in seen:
                seen.add(number)
                years[date[:4]] += 1
    return dict(sorted(years.items()))

if __name__ == "__main__":
    print(count(sys.argv[1], sys.argv[2]))
