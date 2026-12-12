The United States had 27 weather and climate disasters that each cost at least $1 billion in 2024, close to the record of 28 in 2023; in the 1980s it averaged three a year. This dataset lists all 403 such disasters from 1980 to 2024 recorded by NOAA, the US weather agency, with their type, dates, estimated cost and deaths, plus a summary by year. Together they cost about $2.9 trillion in 2024 dollars and killed about 16,900 people.

## What stands out

- **From three a year to one every two weeks.** Billion-dollar disasters averaged 3.3 a year in the 1980s, 5.7 in the 1990s, 6.7 in the 2000s, 13 in the 2010s and 23 a year in 2020-2024. Their yearly cost rose from $22 billion on average in the 1980s to $149 billion in 2020-2024 (2024 dollars).
- **Tropical cyclones are a sixth of the events but half the cost.** The 67 hurricanes and tropical storms cost $1.5 trillion, 53% of the total. Severe storms (hail, tornadoes, high winds) are half of all events (203) but 18% of the cost; droughts are 13%.
- **The costliest disasters were hurricanes.** Katrina (2005) cost $201 billion in 2024 dollars, Harvey (2017) $160 billion, Ian (2022) $120 billion, Maria (2017) $115 billion and Sandy (2012) $88 billion. In 2024, Helene cost $79 billion and killed 219 people.
- **2017 was the costliest year**, at $396 billion, with Harvey, Irma and Maria; NOAA counts 2,981 deaths from Maria.

## Data

- `data/events.csv`: one row per disaster (403 rows): name, type (drought, flooding, freeze, severe storm, tropical cyclone, wildfire, winter storm), start and end dates, the year it began, estimated cost in million dollars adjusted to 2024 prices and in the dollars of the day, and deaths.
- `data/by-year.csv`: one row per year, 1980 to 2024 (45 rows): number of events, total cost (billion dollars, 2024 prices), deaths and the number of events of each type. 1987 had none. Events are counted in the year they began, so 2023 has 27 here; NOAA's own count for 2023 is 28 because it also counts the California floods that began in December 2022.

## Caveats

- **More disasters partly means more to damage.** The count rises with climate change, but also because more people and property sit in exposed places such as coasts and the edges of forests. The $1 billion threshold is adjusted for inflation, not for that growth in wealth, so the count is not a pure measure of weather.
- **Costs are NOAA's estimates**, combining insured and uninsured losses (property, infrastructure, crops, business interruption), and each has a range of uncertainty.
- **The series ends in 2024.** NOAA retired the product in 2025, so this 1980-2024 list is the last edition ([NOAA notice](https://www.nesdis.noaa.gov/news/billion-dollar-weather-and-climate-disasters)).

## Source and licence

NOAA National Centers for Environmental Information (NCEI), [U.S. Billion-Dollar Weather and Climate Disasters](https://www.ncei.noaa.gov/access/billions/) (2025), DOI: 10.25921/stkw-7w73. Event list downloaded from `https://www.ncei.noaa.gov/access/billions/events-US-1980-2024.csv` on 12 December 2026 and archived in `archive/`.

Licence: a work of the US federal government, in the public domain in the United States (17 U.S.C. § 105). NOAA asks to be cited as: NOAA National Centers for Environmental Information (NCEI) U.S. Billion-Dollar Weather and Climate Disasters (2025). https://www.ncei.noaa.gov/access/billions/, DOI: 10.25921/stkw-7w73.

## Upkeep

Frozen snapshot of NOAA's 1980-2024 event list, retrieved on 12 December 2026. `scripts/fetch.mjs` downloads it again and `scripts/build.py` rebuilds both CSVs with checks.
