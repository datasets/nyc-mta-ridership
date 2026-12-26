New York's subway carried 3.6 million riders a day on average in 2026, up from 3.3 million in 2024, and 4.7 million on 29 October 2026, its busiest day since mid-March 2020. This dataset has the Metropolitan Transportation Authority's daily ridership and traffic since 1 March 2020: subway, buses, Long Island Rail Road, Metro-North, Staten Island Railway, Access-A-Ride, bridges and tunnels, and, since congestion pricing began on 5 January 2025, vehicle entries into the Manhattan congestion zone.

## What stands out

- **Subway ridership has risen every year since 2020; bus ridership has not.** Subway riders averaged 1.2 million a day from March to December 2020, 2.8 million in 2022, 3.3 million in 2024, 3.5 million in 2025 and 3.6 million in 2026 to 17 December. October 2026 averaged 3.9 million a day, the highest complete month since the data begins in March 2020. Buses carried about 1.2 million riders a day in 2023 and 1.1 million in 2024. They were back at 1.2 million in 2025, then down about 5% to 1.1 million in 2026 to 17 December.
- **Still below 2019.** The MTA's own comparison put the subway at about 72% of a comparable pre-pandemic day on average in 2024; the busiest day since mid-March 2020 (4.7 million) is below the 5.5 million of 4 March 2020.
- **About half a million vehicles a day enter the congestion zone.** Entries into the Congestion Relief Zone (Manhattan south of 60th Street, excluding the FDR Drive and West Side Highway) averaged about 490,000 a day in 2025 and 480,000 in 2026.

## Data

- `data/mta-daily.csv`: one row per day since 1 March 2020, one column per mode, plus the subway and bus shares of a comparable pre-pandemic day as the MTA gave them until 9 January 2025.
- `data/mta-monthly.csv`: the average per day in each month, per mode, with a flag for the month still running.

## Caveats

- **Estimates.** The subway figure comes from MetroCard and OMNY swipes and taps, and the bus figure from taps plus an estimate of cash fares; the MTA revises the figures.
- **The running month can look high.** The latest month is an average of the days so far (December 2026 is 17 days, mostly before the holidays); `complete` flags it.
- **The subway figure includes the Staten Island Railway,** as the MTA describes it; the Staten Island Railway also has its own column, so do not add the two.
- **Pre-pandemic shares stop in January 2025.** The MTA's newer dataset gives counts only; the shares come from its earlier dataset, which ended on 9 January 2025.
- **Different units.** Access-A-Ride is scheduled trips; bridges, tunnels and the congestion zone are vehicles, not people.

## Source and licence

Metropolitan Transportation Authority, [MTA Daily Ridership and Traffic: Beginning 2020](https://data.ny.gov/d/sayj-mze2) and [MTA Daily Ridership Data: 2020-2025](https://data.ny.gov/d/vxuj-8kew), on the New York State open data portal, retrieved 18 December 2026; copies are in `archive/`.

[OPEN-NY Terms of Use](https://data.ny.gov/download/77gx-ii52/application/pdf) (archived in `archive/`): "The OPEN NY Terms of Service do not contain restrictions requiring members of the public to use attribution, to re-post the license terms with any re-uses of the data, to impose share-alike or technical restrictions, nor require the public to obtain pre-approval before re-use of the data ... So long as you are not doing anything malicious with NYS data, you may use it as you wish." Credit (not required): "Source: Metropolitan Transportation Authority, data.ny.gov".

Changes made here: the long table turned into one column per mode, the earlier dataset's pre-pandemic shares joined to 9 January 2025, and monthly averages computed.

## Upkeep

Living, updated monthly. The MTA updates its data daily; a GitHub Action (`.github/workflows/update.yml`) runs on the 3rd of each month, re-downloads the data, rebuilds `data/`, runs the data gate and commits, and opens an issue so the figures quoted here and in the chart are updated.
