# How much does an extra bedroom cost in Dubai?

Dec 2023 – Nov 2026 · Taza

## Main sample

For each December–November window, take all six pairs of sizes among studios through three-bedroom flats. Subtract the smaller home’s median annual rent from the larger home’s median. Divide by 12 for a monthly budget equivalent and by the smaller median for the premium. Intersect the two 25th–75th percentile intervals and report their common width, floored at zero. The comparison covers new leases only. Do not sum the repeated contract counts across pairs.

[Dubai Land Department open data](https://dubailand.gov.ae/en/open-data/) via [Taza’s lease selection](https://github.com/taza-ae/dubai-rent-and-salary/blob/main/METHOD.md). Source: Taza (https://taza.ae), dubai-rent-and-salary.

## Replication

From the repository root, run these commands with Python 3.9 or later and a current system time zone database. The scripts obtain only the source files they require. Instructions for local copies and supplementary tests are in [analysis/README.md](analysis/README.md).

```sh
python3 build.py --check
python3 analysis/reproduce.py --check
python3 analysis/extra/plot.py --check
```

The main build checks each input against [the pinned checksums](sources.json). Use `--inputs /path/to/parent` with `build.py` to read previously downloaded input repositories. Rebuilding from a later revision requires a new review of the selection and its coverage. The reference outputs include every row, even when the main chart shows only a subset.

## Interpretation

Different locations, layouts and building ages enter each group. The difference compares citywide medians. A move within one building could cost a different amount.

At AED 130,000, does a three-bedroom flat fit the budget?

That amount is inside the middle half of the three-bedroom distribution, but below its AED 148,000 median. It is also the upper quartile for two bedrooms. At that budget the two markets overlap.

## Detailed checks

Comparing the bedroom categories · [Calculations, input files and field notes](analysis/README.md) · [Reuse conditions](NOTICE.md)
