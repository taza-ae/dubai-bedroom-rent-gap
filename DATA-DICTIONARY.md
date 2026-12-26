# Table guide

Each of the 18 rows in [data.csv](data.csv) corresponds to the same object in [records.json](records.json). UTF-8, decimal point, comma separator. Empty cells represent unavailable values. Percentages are in units of 1%, so 12 means 12%. Percentage-point differences compare two rates.

| Field | Meaning |
| --- | --- |
| `start` | Window opens |
| `end` | Window closes |
| `smaller` | Smaller flat type |
| `larger` | Larger flat type |
| `n_small` | New leases for smaller type |
| `n_large` | New leases for larger type |
| `small_aed` | Smaller median annual rent, AED |
| `large_aed` | Larger median annual rent, AED |
| `difference_aed` | Larger less smaller, AED per year |
| `monthly_equivalent_aed` | Gap divided by 12, AED |
| `premium_pct` | Gap as % of smaller median |
| `middle_half_overlap_aed` | Width of shared interquartile interval, AED per year |

## Supplementary files

[Definitions and denominators](analysis/README.md) · [Machine-readable inventory](tables.json)

### [bands](analysis/bands.csv) · 18 rows

`end_year`, `smaller`, `larger`, `overlap_low_aed`, `overlap_high_aed`, `overlap_width_aed`, `separation_aed`, `median_gap_aed`

### [percentiles](analysis/percentiles.csv) · 19 rows

`percentile`, `studio_aed`, `1br_aed`, `2br_aed`, `3br_aed`, `studio_to_1br_aed`, `studio_to_2br_aed`, `studio_to_3br_aed`, `1br_to_2br_aed`, `1br_to_3br_aed`, `2br_to_3br_aed`

### [sensitivity](analysis/sensitivity.csv) · 8 rows

`selection`, `lease_lines`, `studio_to_1br_aed`, `1br_to_2br_aed`, `2br_to_3br_aed`, `last_step_multiple`, `final_step_minus_first_two_aed`
