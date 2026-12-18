"""Build data/*.csv from the MTA files in archive/.

- mta-daily.csv: one row per day, one column per mode (blank where the MTA gives no figure), plus the subway and
  bus shares of a comparable pre-pandemic day from the earlier MTA dataset (to 9 January 2025).
- mta-monthly.csv: average per day in each month, per mode; the latest month is flagged as incomplete.

    python3 scripts/build.py
"""
import collections, csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
MODES = {  # MTA code -> output column
    "Subway": "subway", "Bus": "bus", "LIRR": "lirr", "MNR": "metro_north", "SIR": "staten_island_railway",
    "AAR": "access_a_ride_trips", "BT": "bridges_tunnels_vehicles", "CRZ Entries": "congestion_zone_entries",
    "CBD Entries": "cbd_entries",
}


def main():
    days = collections.defaultdict(dict)
    for r in csv.DictReader(open(ROOT / "archive" / "mta-daily-ridership.csv")):
        assert r["mode"] in MODES, r["mode"]
        if r["count"].strip() != "":
            days[r["date"][:10]][MODES[r["mode"]]] = int(float(r["count"]))
    share = {}
    for r in csv.DictReader(open(ROOT / "archive" / "mta-daily-ridership-2020-2025.csv")):
        share[r["date"][:10]] = (r["subways_of_comparable_pre_pandemic_day"], r["buses_of_comparable_pre_pandemic_day"])
    cols = list(MODES.values())
    daily = []
    for d in sorted(days):
        row = {"date": d, **{c: days[d].get(c, "") for c in cols}}
        s = share.get(d, ("", ""))
        row["subway_pct_of_pre_pandemic"] = round(100 * float(s[0])) if s[0] else ""
        row["bus_pct_of_pre_pandemic"] = round(100 * float(s[1])) if s[1] else ""
        daily.append(row)
    months = collections.defaultdict(lambda: collections.defaultdict(list))
    for row in daily:
        for c in cols:
            if row[c] != "":
                months[row["date"][:7]][c].append(row[c])
    keys = sorted(months)
    monthly = []
    for i, m in enumerate(keys):
        row = {"month": m}
        row.update({c: round(sum(months[m][c]) / len(months[m][c])) if months[m][c] else "" for c in cols})
        row["days"] = len(months[m]["subway"])
        row["complete"] = "false" if i == len(keys) - 1 else "true"
        monthly.append(row)
    (ROOT / "data").mkdir(exist_ok=True)
    for name, rows in (("mta-daily.csv", daily), ("mta-monthly.csv", monthly)):
        with open(ROOT / "data" / name, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        print(name, len(rows), rows[0]["date" if name == "mta-daily.csv" else "month"], "to", rows[-1]["date" if name == "mta-daily.csv" else "month"])


if __name__ == "__main__":
    main()
