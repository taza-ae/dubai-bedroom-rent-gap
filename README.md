<p align="center"><a href="https://taza.ae/research/studies/dubai-bedroom-rent-gap/?utm_source=github&utm_medium=referral&utm_campaign=dubai-bedroom-rent-gap&utm_content=cover"><img src="cover.jpg" alt="A studio to a two-bedroom flat spanned AED 46,000 in median annual rent. The next step alone was AED 58,000." width="100%"></a></p>

# How much does an extra bedroom cost in Dubai?

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25669027.svg)](https://doi.org/10.5281/zenodo.25669027) &nbsp; **Dec 2023 – Nov 2026** · [Read the study on Taza](https://taza.ae/research/studies/dubai-bedroom-rent-gap/) · [Research library](https://taza.ae/research/studies/)

**[Try the interactive comparison](https://taza.ae/research/desk/dubai-bedroom-rent-gap/explore.html)** · [Hugging Face](https://huggingface.co/datasets/taza-ae/dubai-bedroom-rent-gap) · [Notebook](study.ipynb) · [Source CSV](data.csv) · [Method](METHOD.md) · [العربية](#بالعربية)

**In Dubai, the gap from a two-bedroom flat to a three-bedroom flat was wider than the entire gap from a studio to a two-bedroom.** The first difference came to AED 58,000 a year and the second to AED 46,000. That ordering survived all eight ways we checked the latest leases, including keeping only individual tenants and splitting the year in half.

The price ranges tell a different part of the story. Take a budget of AED 130,000. In the year to November 2026 that was the 75th percentile for a new two-bedroom lease and the 40th for a three-bedroom. A household looking across Dubai could encounter both sizes at the same price. The register cannot tell us how far apart those flats were, or how much space came with the extra door.

[Rent by percentile](analysis/percentiles.csv) · [Eight sample checks](analysis/sensitivity.csv) · [Overlapping ranges](analysis/bands.csv) · [Calculation notes](analysis/README.md)

## Four sizes, 223,035 new leases

Taza used the annual rent recorded on each new Ejari lease for one residential flat, with start dates from 1 December 2025 through 30 November 2026. A quarter of the leases for each size sit at or below its lower quartile, and roughly three quarters at or below its upper quartile. Ties can put many leases on the same number.

| Flat | Lease lines | Lower quartile | Median | Upper quartile | Gap to next size at the median |
|---|---:|---:|---:|---:|---:|
| Studio | 50,175 | 37,000 | 44,000 | 52,000 | 21,000 |
| One bedroom | 99,152 | 51,500 | 65,000 | 80,000 | 25,000 |
| Two bedrooms | 60,859 | 70,000 | 90,000 | 130,000 | 58,000 |
| Three bedrooms | 12,849 | 110,000 | 148,000 | 220,000 | — |

All amounts are AED per year. Spread evenly over 12 months the three steps come to AED 1,750, AED 2,083 and AED 4,833. Those are budget equivalents. A contract can have a different payment schedule.

## What the median misses

The jump from two bedrooms to three depends on where you start in the distribution. Compare rents a quarter of the way up each list and the difference is AED 40,000. Three quarters of the way up, it is AED 90,000. Near the top of the chart the difference alone reaches AED 140,000, more than the entire annual rent at the two-bedroom upper quartile.

![Annual rents at the 10th through 90th percentiles for four sizes of Dubai flats. The two- and three-bedroom series diverge most at higher ranks.](analysis/percentiles.svg)

| Rank within each size | Studio to one bedroom | One to two | Two to three |
|---|---:|---:|---:|
| 10th percentile | 10,000 | 10,000 | 30,000 |
| 25th | 14,500 | 18,500 | 40,000 |
| 50th | 21,000 | 25,000 | 58,000 |
| 75th | 28,000 | 50,000 | 90,000 |
| 90th | 43,000 | 65,000 | 140,000 |

Each cell subtracts two annual rents at the same rank. At the 75th percentile, for example, the two-bedroom rent is AED 130,000 and the three-bedroom rent is AED 220,000. The leases could be in different districts and include very different homes. The gap gives no estimate of what adding a bedroom to the same flat would cost.

## The two-bedroom median stood still. The overlap shrank.

![The middle halves for two and three bedrooms span AED 70,000 to 130,000 and AED 110,000 to 220,000.](analysis/bands.svg)

Between the last two annual periods, the two-bedroom median held at AED 90,000 and the three-bedroom median slipped by AED 1,999. Yet the lower quartile for three bedrooms rose from AED 105,000 to AED 110,000. The upper quartile for two bedrooms stayed at AED 130,000. The median gap narrowed while the shared part of the two ranges narrowed too.

| Year to November | Two-bedroom median | Three-bedroom median | Difference | Shared part of middle halves | Width |
|---|---:|---:|---:|---:|---:|
| 2024 | 80,000 | 130,000 | 50,000 | 92,308–120,000 | 27,692 |
| 2025 | 90,000 | 149,999 | 59,999 | 105,000–130,000 | 25,000 |
| 2026 | 90,000 | 148,000 | 58,000 | 110,000–130,000 | 20,000 |

For studios and one-bedroom flats, the shared range went from AED 6,000 wide to just AED 500 over the same two years. In the latest year it ran from AED 51,500 to AED 52,000. The width measures dirhams. It tells us nothing about the number of available homes in that interval.

## Does the result depend on which leases count?

The published two-to-three gap is 2.32 times the one-to-two gap. Restricting each category to the middle 90% of its recorded floor areas brings that multiple down to 1.86. The two-bedroom median rises by AED 5,000 under that filter, more than the rise for either neighbouring size. That pushes the two gaps in opposite directions.

| Selection | Studio to two | One to two | Two to three | Last gap ÷ preceding gap |
|---|---:|---:|---:|---:|
| All qualifying new leases | 46,000 | 25,000 | 58,000 | 2.32 |
| Exclude virtual units | 48,000 | 27,000 | 58,000 | 2.15 |
| Individual tenants | 46,000 | 24,385 | 54,800 | 2.25 |
| Terms of 360–370 days | 46,000 | 25,000 | 59,000 | 2.36 |
| Middle 90% by floor area within size | 50,000 | 29,500 | 55,000 | 1.86 |
| Each contract number once | 46,000 | 25,000 | 58,000 | 2.32 |
| December 2025 to May 2026 | 45,000 | 25,000 | 51,319 | 2.05 |
| June to November 2026 | 49,000 | 27,000 | 58,000 | 2.15 |

The two-to-three gap exceeds **both earlier steps combined** by at least AED 5,000 in every row. The narrower claim that it exceeds twice the one-to-two gap holds in seven of eight. Several selections share almost all the same leases. The rows test definitions and dates, so counting them as independent samples would overstate the evidence.

## Reading the register

The [Dubai Land Department](https://dubailand.gov.ae/en/open-data/) supplies the Ejari records. Taza’s [selection and percentile method](https://github.com/taza-ae/dubai-rent-and-salary/blob/bd36de02a71ef9071b0d245d818328623277f1db/METHOD.md) uses the annualised amount and the size label on each line. The main sample retains repeated contract numbers and excludes renewals, multi-home contracts, villas and shared rooms. Late registrations can change the final weeks. Each annual window covers a different mix of locations, floor areas and building ages.

The [main table](data.csv) compares all six pairs in each of three December–November windows. Count each size once per window when adding leases. The [supplement](analysis/README.md) explains how to rebuild all 19 percentile comparisons and the two figures.

## بالعربية

<p dir="rtl" lang="ar">بلغ الفرق بين وسيطَي الإيجار السنوي لشقق الغرفتين والثلاث غرف في دبي ٥٨ ألف درهم، مقابل ٤٦ ألف درهم بين الاستوديو وشقة الغرفتين. وظلّ الفرق الأول أكبر في كل طرق اختيار العينة الثماني. شمل الحساب الأساسي ٢٢٣٬٠٣٥ عقداً جديداً لشقق سكنية خلال السنة المنتهية في نوفمبر ٢٠٢٦.</p>

<p dir="rtl" lang="ar">عند الربيع الأول بلغ الفرق بين شقق الغرفتين والثلاث غرف ٤٠ ألف درهم، وارتفع إلى ٩٠ ألفاً عند الربيع الثالث. وتداخل النصف الأوسط من إيجارات الفئتين بين ١١٠ آلاف و١٣٠ ألف درهم. تختلف مواقع الشقق ومساحاتها، لذلك لا تحدد هذه المقارنة تكلفة الانتقال إلى شقة أكبر في المبنى نفسه.</p>

## The figures in brief

The gap between two and three bedrooms was AED 58,000 a year in Dubai’s latest new leases. That is more than twice the AED 25,000 gap between one and two bedrooms.

The three-bedroom median reached AED 148,000 against AED 90,000 for two bedrooms in the year to November 2026. The middle halves of those two distributions still overlapped by AED 20,000. Two years earlier the median gap was AED 50,000 and the overlap was AED 27,692.

![A bigger jump for the third bedroom. Gap in median yearly rent, AED · new leases to November 2026](chart.png)


### Which lease records shape the gap?

Across all eight selections of new Dubai flat leases, the gap from two bedrooms to three exceeded the gap from a studio to two bedrooms by AED 5,000 to AED 13,000 a year. The smallest margin came when we kept the middle 90% of floor areas within each size category. The largest came when we limited contracts to 360–370 days.

![Which lease records shape the gap?](analysis/extra/chart.svg)

## Try it with your own selection

**[Compare the same percentile](https://taza-ae-dubai-data-desk.static.hf.space/dubai-bedroom-rent-gap/explore.html)**. Choose a place in each rent distribution. At the 25th percentile about one lease in four is at or below the amount shown. The explorer lets you copy a link to that selection or download its table. To work offline, save [explore.html](explore.html) and [cover.jpg](cover.jpg) in one directory.

## Questions readers ask

**At AED 130,000, does a three-bedroom flat fit the budget?**

That amount is inside the middle half of the three-bedroom distribution, but below its AED 148,000 median. It is also the upper quartile for two bedrooms. At that budget the two markets overlap.

**Will one more bedroom always cost AED 58,000?**

No. Change the percentile or compare different neighbourhoods and the difference can change. The published figure is the difference of two medians in the same year.

## What is in this release

[Main CSV](data.csv) · [JSON](records.json) · [Parquet](data.parquet) · [Field guide](DATA-DICTIONARY.md) · [Table schemas](datapackage.json)

- [bands](analysis/bands.csv) · 18 rows
- [percentiles](analysis/percentiles.csv) · 19 rows
- [sensitivity](analysis/sensitivity.csv) · 8 rows

[Detailed methods](analysis/README.md) · [Versioned inputs](sources.json) · [Run a focused calculation](study.ipynb) · [What changed](CHANGELOG.md)

### Reproduce the figures

For each December–November window, take all six pairs of sizes among studios through three-bedroom flats. Subtract the smaller home’s median annual rent from the larger home’s median. Divide by 12 for a monthly budget equivalent and by the smaller median for the premium. Intersect the two 25th–75th percentile intervals and report their common width, floored at zero. The comparison covers new leases only. Do not sum the repeated contract counts across pairs.

[Dubai Land Department open data](https://dubailand.gov.ae/en/open-data/) via [Taza’s lease selection](https://github.com/taza-ae/dubai-rent-and-salary/blob/main/METHOD.md). Source: Taza (https://taza.ae), dubai-rent-and-salary.

Different locations, layouts and building ages enter each group. The difference compares citywide medians. A move within one building could cost a different amount.

Run from the project directory with Python 3.9 or later. See [METHOD.md](METHOD.md) for inputs and the offline procedure.

```sh
python3 build.py --check
python3 analysis/reproduce.py --check
python3 analysis/extra/plot.py --check
```

## For editors

**A studio to a two-bedroom flat spanned AED 46,000 in median annual rent. The next step alone was AED 58,000.** This finding covers Dec 2023 – Nov 2026. Keep the sample definition and the time period with any extract.

[Print PNG](chart.png) · [Editable chart](chart.svg) · [Bands](analysis/bands.svg) · [Chart](analysis/extra/chart.svg) · [Percentiles](analysis/percentiles.svg) · [Cover](cover.jpg) · [Newsroom kit](https://taza-ae-dubai-data-desk.static.hf.space/dubai-bedroom-rent-gap/dubai-bedroom-rent-gap.zip)

Taza’s published analysis and artwork use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code uses [MIT](LICENSE). The tables use **CC BY 4.0**. See [original provider credits and rights](NOTICE.md) and indicate changes.

Suggested source line

> [Taza Research (taza.ae)](https://taza.ae/research/studies/dubai-bedroom-rent-gap/), [How much does an extra bedroom cost in Dubai?](https://doi.org/10.5281/zenodo.25669027), Dec 2023 – Nov 2026. Data from Dubai Land Department · new Ejari flat leases.

To embed the graphic with a source link, paste this into your page or host [the HTML file](embed.html).

```html
<iframe src="https://taza.ae/research/desk/dubai-bedroom-rent-gap/embed.html" title="Dubai’s bedroom rent gaps" width="100%" height="680" style="border:0" loading="lazy" referrerpolicy="no-referrer"></iframe>
<p>Source · <a href="https://taza.ae/research/studies/dubai-bedroom-rent-gap/">Taza Research (taza.ae)</a> · How much does an extra bedroom cost in Dubai?<br>Data from Dubai Land Department · new Ejari flat leases.</p>
```

## For data users

[Story metadata](story.json) includes source, period, units through the schema, caveats, credit and reuse terms. [tables.json](tables.json) lists additional files with checksums. Link readers to the study when displaying a number.

```python
import json
from urllib.request import urlopen

study = json.load(urlopen("https://raw.githubusercontent.com/taza-ae/dubai-bedroom-rent-gap/main/story.json"))
rows = json.load(urlopen(study["json"]))
assert len(rows) == study["rows"]
print(study["credit"], "https://taza.ae/research/studies/dubai-bedroom-rent-gap/")
print(study["limitations"], rows[0])
```

## About Taza

[Taza](https://taza.ae/) publishes a free map of Dubai homes and open research on the city. Browse [all studies and interactive tools](https://taza-ae-dubai-data-desk.static.hf.space/) or read [the data catalog](https://taza-ae-dubai-data-desk.static.hf.space/catalog.json).

[Why a cheaper service charge can take more rent](https://github.com/taza-ae/dubai-service-charge-days) · [Where half of Dubai lives, down to the last 966 residents](https://github.com/taza-ae/dubai-population-concentration)
