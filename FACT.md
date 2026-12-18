# Fact check: nyc-mta-ridership

Claims to check: the README lede, "What stands out" and caveats, the `description` and the view.

Rebuild from the archive: `python3 scripts/build.py && git diff --stat data/` (must be unchanged).

Independent checks in `archive/mta-daily-ridership.csv` (mode "Subway"): mean daily count 2020 (from 1 March) about 1.21 million, 2022 2.77 million, 2024 3.26 million, 2025 3.51 million, 2026 to 17 December 3.63 million; maximum since 2021 is 4,714,440 on 2026-10-29; 2020-03-04 5,498,809. Mode "CRZ Entries" mean per day 2025 about 494,000, 2026 about 476,000. In `archive/mta-daily-ridership-2020-2025.csv`, mean of subways_of_comparable_pre_pandemic_day over 2024 is 0.724.

Claims not in the data: the licence (archived OPEN-NY Terms of Use); the MTA's estimation method (swipes and taps; MTA dataset overview); CBD and CRZ definitions (MTA dataset overview).
