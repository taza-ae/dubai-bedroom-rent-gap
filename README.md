[![How far apart are rents for studios and one to three bedrooms?](cover.jpg)](https://taza.ae/)

# Dubai’s bedroom rent gaps

**The gap between two and three bedrooms was AED 58,000 a year in Dubai’s latest new leases. That is more than twice the AED 25,000 gap between one and two bedrooms.**

The three-bedroom median reached AED 148,000 against AED 90,000 for two bedrooms in the year to November 2026. The middle halves of those two distributions still overlapped by AED 20,000. Two years earlier the median gap was AED 50,000 and the overlap was AED 27,692.

[Download CSV](https://raw.githubusercontent.com/taza-ae/dubai-bedroom-rent-gap/v1.0.0/data.csv) · [JSON](https://raw.githubusercontent.com/taza-ae/dubai-bedroom-rent-gap/v1.0.0/records.json) · [Story and credit](story.json) · [Data dictionary](datapackage.json) · [Taza Data Desk](https://taza-ae-dubai-data-desk.static.hf.space/)

![A bigger jump for the third bedroom. Gap in median yearly rent, AED · new leases to November 2026. Citywide groups differ in location and quality.](chart.png)

> Different locations, layouts and building ages enter each group. The difference compares citywide medians. A move within one building could cost a different amount.

## بالعربية

<p dir="rtl" lang="ar">بلغ الفرق بين وسيطَي الإيجار السنوي لشقق الغرفتين والثلاث غرف ٥٨ ألف درهم في العقود الجديدة خلال السنة المنتهية في نوفمبر ٢٠٢٦.</p>

## Method

**Dec 2023 – Nov 2026 · 18 rows**

For each December–November window, take all six pairs of sizes among studios through three-bedroom flats. Subtract the smaller home’s median annual rent from the larger home’s median. Divide by 12 for a monthly budget equivalent and by the smaller median for the premium. Intersect the two 25th–75th percentile intervals and report their common width, floored at zero. The comparison covers new leases only. Do not sum the repeated contract counts across pairs.

[Dubai Land Department open data](https://dubailand.gov.ae/en/open-data/) via [Taza’s lease selection](https://github.com/taza-ae/dubai-rent-and-salary/blob/main/METHOD.md). Source: Taza (https://taza.ae), dubai-rent-and-salary.

### Reproduce the numbers

Run `python3 build.py --check` in the release directory with Python 3.9 or later. The script downloads the public files in [sources.json](sources.json), verifies each SHA-256 and compares both output files byte for byte. Omit `--check` to regenerate them. For an offline rebuild, use `--inputs /path/to/parent` with the named upstream repositories at the specified revisions inside that folder.

## For editors and developers

[Print PNG](chart.png) · [Editable SVG](chart.svg) · [Cover](cover.jpg) · [Live chart](https://taza-ae-dubai-data-desk.static.hf.space/dubai-bedroom-rent-gap/embed.html) · [Standalone HTML](embed.html)

Taza’s derived tables are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit Taza and the upstream data sources and indicate changes. Taza’s original text and artwork are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [credits and terms](NOTICE.md) before reuse. Please place a visible source link next to the figures.

> [Taza](https://taza.ae/) · [Dubai’s bedroom rent gaps](https://github.com/taza-ae/dubai-bedroom-rent-gap) · Dubai Land Department · new Ejari flat leases

Embed the chart on a site or host the single script-free HTML file yourself.

```html
<iframe src="https://taza-ae-dubai-data-desk.static.hf.space/dubai-bedroom-rent-gap/embed.html" title="Dubai’s bedroom rent gaps" width="100%" height="680" style="border:0" loading="lazy"></iframe>
```

For a fixed edition, read [story.json](https://raw.githubusercontent.com/taza-ae/dubai-bedroom-rent-gap/v1.0.0/story.json) first. It includes coverage, units through the schema link, source URLs, limitations and credit. Keep those fields with the records. CSV blanks correspond to JSON null.

```python
import json
from urllib.request import urlopen

story = json.load(urlopen("https://raw.githubusercontent.com/taza-ae/dubai-bedroom-rent-gap/v1.0.0/story.json"))
rows = json.load(urlopen(story["json"]))
assert len(rows) == story["rows"]
print(story["credit"], story["limitations"], rows[0])
```
