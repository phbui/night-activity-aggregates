# Weekend-night activity aggregates for 29 cities

[![check](https://github.com/phbui/night-activity-aggregates/actions/workflows/check.yaml/badge.svg)](https://github.com/phbui/night-activity-aggregates/actions/workflows/check.yaml)
[![Data: four licences](https://img.shields.io/badge/data-CC%20BY%20%7C%20ODbL%20%7C%20CC%20BY--SA%20%7C%20CC%20BY--NC-lightgrey.svg)](LICENSE.md)
[![Version 0.1.1](https://img.shields.io/badge/version-0.1.1-blue.svg)](CHANGELOG.md)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24665629.svg)](https://doi.org/10.5281/zenodo.24665629)

**Open aggregates of city activity on weekend nights, with satellite night light for the same districts.** The tables hold counts from transit, bike share, taxi, police, fire brigade, 311 and pedestrian-sensor records for 12 cities, annual night-light summaries for 29 cities, and tests of dated night restrictions such as curfews and stay-home orders. Every table holds aggregates. No trip record, address or person record appears.

![Change in the average light of 28-night windows in New York, 2017 to 2019, with no added change. The shaded normal range runs from 13 percent lower to 20 percent higher. A planted 10 percent fall stays inside the range. A planted 19 percent fall leaves it.](docs/noise-range-nyc.png)

In New York, a month without real change still varies from 13 percent lower to 20 percent higher. A citywide fall of 19 percent over a month is the smallest that the detection test catches four times in five.

Philip Bui (New York University) built the dataset for the study "Detection floors of daily satellite night light for city activity shocks, with ground records for comparison". Contact: [phi.bui@nyu.edu](mailto:phi.bui@nyu.edu).

## Why

Studies use satellite night light to track activity in cities, and few of them can compare the light with ground records of the same districts and nights. This dataset places both in one format. It lets a reader test whether a change in weekend-night activity appears in the light, and how large a change must be before it does.

## What it holds

| File | Content | Rows (A, B, D) |
|---|---|---|
| `panel_night_counts.csv` | Counts per spatial unit, record, year and night window | 45,134, 5,376, 1,714 |
| `panel_excess_change.csv` | Weekend-night excess per unit and its change from 2017-19 to 2022-24 | 3,358, 346, 66 |
| `panel_viirs_annual.csv` | Annual night-light summaries per unit, 2014 to 2024 | 20,427, 220, 0 |
| `panel_viirs_floor.csv` | Detection floor of the district light share per city | 28, 1, 0 |
| `panel_shock_windows.csv` | City-wide counts by date and hour around dated events | 125,258, 0, 1,868 |
| `shocks.csv` | The dated events (curfews, stay-home orders, closing-hour rules, holidays, service changes) | 49, 2, 1 |
| `shock_tests.csv` | One row per effect test of a record around an event | 81, 2, 1 |
| `panel_unit_covariates.csv` | Density covariates for 417 units in six United States cities | 417, 0, 0 |
| `units/<city>.geojson` | Simplified outlines of the spatial units (WGS84) | 19 files, 3 files, 1 file |

The letters A, B and D name the licence records described below. Record C holds one outline file and no table. [`release_counts.json`](release_counts.json) gives the row count of every file. [`docs/DATA-DICTIONARY.md`](docs/DATA-DICTIONARY.md) defines the night windows and every column, and [`docs/DATASHEET.md`](docs/DATASHEET.md) describes how the data were collected and what they should be used for.

## Licences

The sources carry different licences, and one licence cannot cover all of them. The data therefore sit in four folders, called records. Each folder has its own `LICENSE.txt` and `NOTICE.md`. A reuse must follow the licence of the folder and repeat the attribution lines of its `NOTICE.md`.

| Folder | Licence | Contents |
|---|---|---|
| [`record-A-cc-by-4.0`](record-A-cc-by-4.0) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | Every row and outline that the other folders do not hold: count rows for 12 cities and light rows for 28 cities. Four sources inside keep their own attribution licence (see its `NOTICE.md`). |
| [`record-B-odbl-1.0`](record-B-odbl-1.0) | [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) | All Paris rows, and the outlines of Paris, Taipei and Tokyo. |
| [`record-C-cc-by-sa-4.0`](record-C-cc-by-sa-4.0) | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) | One file, the ward outlines of Mumbai. |
| [`record-D-cc-by-nc-4.0`](record-D-cc-by-nc-4.0) | [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) | Transport for NSW rows and station units of Sydney, and Indego rows of Philadelphia. Non-commercial reuse only. |

The column `licence_record` in every table, and the property `licence_record` in every outline feature, names the record of that row or feature.

## Quickstart

```bash
git clone https://github.com/phbui/night-activity-aggregates
cd night-activity-aggregates
python scripts/check_release.py
```

The check uses the standard library only. It confirms the row counts and the licence tag of every row. To load a table:

```python
import pandas as pd

counts = pd.read_csv("record-A-cc-by-4.0/panel_night_counts.csv")
nyc = counts[(counts.city == "nyc") & (counts.window == "weekend_night")]
print(nyc.groupby(["record", "year"])["count"].sum().head())
```

The outlines load with any GeoJSON reader, for example `geopandas.read_file("record-A-cc-by-4.0/units/nyc.geojson")`. The `unit_id` of an outline feature matches the `unit_id` of the table rows of the same city and `unit_type`.

## Method in brief

A night window covers 22:00 to 03:59. The weekend window is the Friday night plus the Saturday night, and the midweek window is the Tuesday night plus the Wednesday night. The weekend-night excess of a unit is log(weekend + 1) minus log(midweek + 1), minus the same quantity for the whole city. The change is the 2022-24 excess minus the 2017-19 excess. The quantity measures the density of evening activity. Night light comes from the NASA Black Marble daily products.

## Not released

Some rows that the study counts are absent from this repository, because their terms do not allow a stand-alone public dataset or because their licence could not be confirmed.

- Bike-share aggregates of Citi Bike, Divvy, Bluebikes, Capital Bikeshare, Bay Wheels, Nice Ride Minnesota and Los Angeles Metro Bike Share. Their data agreements bar publication as a stand-alone dataset.
- Rows and outlines from the City of Chicago Data Portal and the Singapore Land Transport Authority.
- Daily rows of Seoul Metro lines 1 to 8 (KOGL type 3, no modification) and Philadelphia crime rows.
- Outlines of Seattle, Dallas, New Orleans, Baltimore and Seoul. The light rows of these cities are in Record A and carry unit ids without geometry.

The released tables therefore hold 84 effect-test rows, and the study counts 123 tests. The study covers 30 cities, and this release holds rows or outlines for 29 of them.

## Limitations

A count is a record of a service or a report, and it is not a count of people. Reporting habits and service hours differ between cities and change over time, so levels are not comparable across records. Several services stop before 04:00, and the data dictionary lists each exception to the standard window. Outlines are simplified and should not be used for surveying.

The author read the licence of each source at the provider in November 2026 and contacted no provider. Four points rest on the author's reading. The Indego data page invites reuse and names no licence. The New Orleans police-zone record states no licence, so only its light rows are released. The Philadelphia neighbourhood outlines are matched to the OpenDataPhilly dataset by their 158 units. The Transport for NSW portal states CC BY 4.0 and the source workbook states non-commercial use, and this release follows the stricter text. A provider who reads its terms differently may open a licence issue or write to the contact above, and the author will correct or remove the rows.

## Citation

See [CITATION.cff](CITATION.cff), which GitHub's "Cite this repository" button reads.

Bui, P. (2026). Weekend-night activity aggregates for 29 cities, 2014-2026 (Version 0.1.1) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.24665629

The concept DOI [10.5281/zenodo.24665629](https://doi.org/10.5281/zenodo.24665629) always points to the newest version.

Please also cite the sources named in the `NOTICE.md` of each record that you reuse.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Reports of a data error or of a licence problem are welcome through the issue templates.

## License

Each record folder carries its own licence, summarised in [LICENSE.md](LICENSE.md). The documentation and the check script are CC BY 4.0.
