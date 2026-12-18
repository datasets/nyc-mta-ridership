"""Write datapackage.json (metadata only; data comes from scripts/build.py)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = lambda name, type_, desc, **kw: {"name": name, "type": type_, "description": desc, **kw}
MODES = [
    F("subway", "integer", "Estimated subway riders (the MTA says its subway figure includes the Staten Island Railway; the SIR also has its own column)."),
    F("bus", "integer", "Estimated bus riders (NYC Transit and MTA Bus)."),
    F("lirr", "integer", "Estimated Long Island Rail Road riders."),
    F("metro_north", "integer", "Estimated Metro-North Railroad riders."),
    F("staten_island_railway", "integer", "Estimated Staten Island Railway riders."),
    F("access_a_ride_trips", "integer", "Access-A-Ride paratransit trips scheduled."),
    F("bridges_tunnels_vehicles", "integer", "Vehicles crossing MTA bridges and tunnels."),
    F("congestion_zone_entries", "integer", "Vehicle entries into the Congestion Relief Zone: entries into Manhattan south of 60th Street excluding those on the FDR Drive and West Side Highway, from 5 January 2025, when congestion pricing began."),
    F("cbd_entries", "integer", "Vehicle entries into the Central Business District: any vehicle crossing into Manhattan south of 60th Street, tolled or not, including on the FDR Drive and West Side Highway, from 5 January 2025."),
]
pkg = {
    "name": "nyc-mta-ridership",
    "title": "New York MTA Daily Ridership since 2020",
    "description": "New York's subway carried 3.6 million riders a day on average in 2026, up from 3.3 million in 2024, and 4.7 million on its busiest day since mid-March 2020. Daily ridership and traffic since March 2020 for the subway, buses, commuter rail, paratransit, bridges and tunnels, and vehicle entries into the congestion pricing zone, from the Metropolitan Transportation Authority. Updated monthly.",
    "status": "monitored",
    "version": "2026.12.0",
    "keywords": [
        "NYC subway ridership daily", "MTA ridership data", "New York subway riders per day", "MTA bus ridership",
        "LIRR ridership", "Metro-North ridership", "congestion pricing entries", "NYC congestion relief zone",
        "subway ridership recovery pandemic", "MTA bridges and tunnels traffic", "NYC transit data", "Access-A-Ride trips",
    ],
    "licenses": [{"name": "OPEN-NY-Terms-of-Use", "title": "OPEN-NY Terms of Use (data.ny.gov): free use and reuse for any lawful purpose; no attribution, share-alike or pre-approval required",
                  "path": "https://data.ny.gov/download/77gx-ii52/application/pdf"}],
    "sources": [
        {"title": "Metropolitan Transportation Authority, MTA Daily Ridership and Traffic: Beginning 2020 (data.ny.gov sayj-mze2)", "path": "https://data.ny.gov/d/sayj-mze2"},
        {"title": "MTA Daily Ridership Data: 2020-2025 (data.ny.gov vxuj-8kew), for shares of a comparable pre-pandemic day", "path": "https://data.ny.gov/d/vxuj-8kew"},
        {"title": "OPEN-NY Terms of Use", "path": "https://data.ny.gov/download/77gx-ii52/application/pdf"},
    ],
    "upkeep": {"mode": "living", "refresh": "monthly", "workflow": ".github/workflows/update.yml", "maxLagDays": 45,
               "gate": {"resources": {"mta-daily": {"key": "date", "dateField": "date", "maxKeyLoss": 0, "minRows": 2400}}}},
    "resources": [
        {"path": "data/mta-daily.csv", "name": "mta-daily", "title": "MTA ridership and traffic per day since 1 March 2020",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [F("date", "date", "Date of travel.")] + MODES + [
             F("subway_pct_of_pre_pandemic", "integer", "Subway riders as a percent of a comparable pre-pandemic day, as the MTA gave it (1 March 2020 to 9 January 2025 only)."),
             F("bus_pct_of_pre_pandemic", "integer", "Bus riders as a percent of a comparable pre-pandemic day, as the MTA gave it (to 9 January 2025)."),
         ], "primaryKey": ["date"]}},
        {"path": "data/mta-monthly.csv", "name": "mta-monthly", "title": "MTA ridership and traffic, average per day in each month",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [F("month", "yearmonth", "Month (YYYY-MM).")] + [dict(f, description="Average per day in the month: " + f["description"][0].lower() + f["description"][1:]) for f in MODES] + [
             F("days", "integer", "Days in the month with a subway figure."),
             F("complete", "boolean", "False for the latest month, which is still running."),
         ], "primaryKey": ["month"]}},
    ],
    "views": [{
        "name": "subway-riders-per-day",
        "title": "New York subway ridership keeps rising, to 3.9 million a day in October 2026",
        "description": "Average subway riders per day in each month, March 2020 to November 2026. The yearly average rose from 3.3 million in 2024 to 3.5 million in 2025 and 3.6 million in 2026. The MTA put 2024 at about 72% of pre-pandemic ridership.",
        "resourceName": "mta-monthly",
        "specType": "plot",
        "spec": {
            "height": 340, "marginLeft": 55, "dateFields": ["month"],
            "x": {"label": None},
            "y": {"grid": True, "label": "Subway riders per day", "tickFormat": "~s", "domain": [0, 4500000]},
            "marks": [{"type": "line", "x": "month", "y": "subway", "stroke": "#111827", "filter": [{"field": "complete", "eq": True}]}],
        },
    }],
}
(ROOT / "datapackage.json").write_text(json.dumps(pkg, indent=2, ensure_ascii=False) + "\n")
