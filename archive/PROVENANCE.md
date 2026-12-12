# Provenance

Retrieved 2026-12-12 by `scripts/fetch.mjs`. No key or login. Request header `User-Agent: datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)`.

| File here | Source | Notes |
|---|---|---|
| `events-US-1980-2024.csv` | https://www.ncei.noaa.gov/access/billions/events-US-1980-2024.csv | NOAA NCEI event list, two preamble lines ("Weather and Climate Billion-Dollar Disasters to affect the U.S. from 1980-2024", "Cost values are in millions of dollars") then one row per event: Name, Disaster, Begin Date, End Date, CPI-Adjusted Cost, Unadjusted Cost, Deaths. 403 events. Byte for byte. A request for `events-US-1980-2025.csv` returns the same 1980-2024 file. |
| `billions-home.html` | https://www.ncei.noaa.gov/access/billions/ | Product home page with the citation (DOI 10.25921/stkw-7w73). Contains only a public Google Analytics measurement ID; no keys or tokens. |

`sources.json` records URL, size, sha256 and retrieval date.

## What the build does

`scripts/build.py` converts dates to ISO format, keeps NOAA's costs and deaths unchanged, and sums events, cost and deaths per year (by the year an event began), with counts by type. Checks (the build stops if any fails): the preamble is as expected; seven known disaster types; end date not before start date; CPI-adjusted cost at least $1,000 million; no negative deaths; no duplicate name and start date (three names repeat for different events in 2017, 2018 and 2022); last year 2024; yearly counts add up to the 403 events.

## Licence

Work of the US federal government (NOAA), public domain in the US under 17 U.S.C. § 105. NOAA's requested citation is in the README.
