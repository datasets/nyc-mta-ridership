"""Download MTA daily ridership and traffic from data.ny.gov (Socrata, no key) into archive/.

- archive/mta-daily-ridership.csv: dataset sayj-mze2 (2020-03-01 on), long format: date, mode, count.
- archive/mta-daily-ridership-2020-2025.csv: the earlier dataset vxuj-8kew (2020-03-01 to 2025-01-09), which also
  gives each day as a share of a comparable pre-pandemic day. It is no longer updated; fetched once.

    python3 scripts/fetch.py
"""
import pathlib, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://data.ny.gov/resource/"
FILES = {
    "mta-daily-ridership.csv": ("sayj-mze2.csv?$limit=1000000&$order=date,mode", '"date","mode","count"', 15000),
    "mta-daily-ridership-2020-2025.csv": ("vxuj-8kew.csv?$limit=1000000&$order=date", '"date","subways_total_estimated_ridership"', 1700),
}


def main():
    for name, (q, header, min_rows) in FILES.items():
        dest = ROOT / "archive" / name
        if name.endswith("2020-2025.csv") and dest.exists():
            continue
        req = urllib.request.Request(BASE + q, headers={"User-Agent": "datahub.io data bot"})
        with urllib.request.urlopen(req, timeout=120) as r:
            body = r.read()
        text = body.decode("utf-8")
        if not text.startswith(header) or text.count("\n") < min_rows:
            raise SystemExit(f"{name}: unexpected response")
        dest.write_bytes(body)
        print("fetched", name)


if __name__ == "__main__":
    main()
