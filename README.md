# Weekend-night activity aggregates for 29 cities

This repository holds aggregate counts of city activity on weekend nights and midweek nights, annual summaries of satellite night light, and tests of dated night restrictions. Philip Bui (New York University) built it for the study "Detection floors of daily satellite night light for city activity shocks, with ground records for comparison". Every table holds aggregates. No trip record, address or person record appears.

Version 0.1, released 29 November 2026. Contact: [phi.bui@nyu.edu](mailto:phi.bui@nyu.edu).

## Licences

The sources carry different licences, and one licence cannot cover all of them. The data therefore sit in four folders, called records. Each folder has its own `LICENSE.txt` and `NOTICE.md`. A reuse must follow the licence of the folder and repeat the attribution lines of its `NOTICE.md`.

| Folder | Licence | Contents |
|---|---|---|
| [`record-A-cc-by-4.0`](record-A-cc-by-4.0) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | Every row and outline that the other folders do not hold: count rows for 12 cities and light rows for 28 cities. Four sources inside keep their own attribution licence (see its `NOTICE.md`). |
| [`record-B-odbl-1.0`](record-B-odbl-1.0) | [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) | All Paris rows, and the outlines of Paris, Taipei and Tokyo. |
| [`record-C-cc-by-sa-4.0`](record-C-cc-by-sa-4.0) | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) | One file, the ward outlines of Mumbai. |
| [`record-D-cc-by-nc-4.0`](record-D-cc-by-nc-4.0) | [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) | Transport for NSW rows and station units of Sydney, and Indego rows of Philadelphia. Non-commercial reuse only. |

The column `licence_record` in every table, and the property `licence_record` in every outline feature, names the record of that row or feature.

## Files

Each record folder holds the files below when it has rows for them. `release_counts.json` gives the row count of every file.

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

Record C holds one outline file and no table. [`DATA-DICTIONARY.md`](DATA-DICTIONARY.md) defines the night windows and every column.

## Method in brief

A night window covers 22:00 to 03:59. The weekend window is the Friday night plus the Saturday night, and the midweek window is the Tuesday night plus the Wednesday night. The weekend-night excess of a unit is log(weekend + 1) minus log(midweek + 1), minus the same quantity for the whole city. The change is the 2022-24 excess minus the 2017-19 excess. The quantity measures the density of evening activity. Night light comes from the NASA Black Marble daily products.

## Not released

Some rows that the study counts are absent from this repository, because their terms do not allow a stand-alone public dataset or because their licence could not be confirmed.

- Bike-share aggregates of Citi Bike, Divvy, Bluebikes, Capital Bikeshare, Bay Wheels, Nice Ride Minnesota and Los Angeles Metro Bike Share. Their data agreements bar publication as a stand-alone dataset.
- Rows and outlines from the City of Chicago Data Portal and the Singapore Land Transport Authority.
- Daily rows of Seoul Metro lines 1 to 8 (KOGL type 3, no modification) and Philadelphia crime rows.
- Outlines of Seattle, Dallas, New Orleans, Baltimore and Seoul. The light rows of these cities are in Record A and carry unit ids without geometry.

The released tables therefore hold 84 effect-test rows, and the study counts 123 tests. The study covers 30 cities, and this release holds rows or outlines for 29 of them.

## Limits of the licence review

The author read the licence of each source at the provider in November 2026 and contacted no provider. Four points rest on the author's reading. The Indego data page invites reuse and names no licence. The New Orleans police-zone record states no licence, so only its light rows are released. The Philadelphia neighbourhood outlines are matched to the OpenDataPhilly dataset by their 158 units. The Transport for NSW portal states CC BY 4.0 and the source workbook states non-commercial use, and this release follows the stricter text. A provider who reads its terms differently may write to the contact above, and the author will correct or remove the rows.

## Citation

Bui, P. (2026). Weekend-night activity aggregates for 29 cities, 2014-2026 (Version 0.1) [Data set]. GitHub. https://github.com/phi-nyu/night-activity-aggregates

Please also cite the sources named in the `NOTICE.md` of each record that you reuse.
