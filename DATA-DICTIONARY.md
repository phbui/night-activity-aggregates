# Data dictionary

This file describes the grain, the night windows and every column of the released tables. Paths that begin with `runs/`, `build/` or `research/` name the author's analysis scripts and notes. They are not part of this repository. A column description may mention the tier `supplement` or a file such as `seoul_rule_labels.csv`. Those rows and files are not released here (see the README, section "Not released").

## Grain and windows

The unit is the spatial unit named in unit_type. It is a neighbourhood, borough, ward, community area, community district, planning area, arrondissement, commune, sensor, LGA (local government area) or station. A point record is assigned to a unit by point-in-polygon. Where two source polygons overlap, the point is kept in every unit that contains it, exactly as in the analysis scripts. This affects 1 of 6,449 Boston crime cells, 39 of 17,576 Philadelphia crime cells, and a handful of others (see build logs).

The standard windows are weekend_night and midweek_night. Each covers the hours 22:00 to 03:59. weekend_night is Friday 22-24, Saturday 00-04, Saturday 22-24 and Sunday 00-04. That is the Friday night plus the Saturday night. midweek_night is Tuesday 22-24, Wednesday 00-04, Wednesday 22-24 and Thursday 00-04. Day of week follows the calendar day of the event time. London Santander assigns a night to the date of its start minus four hours, which gives the same set. BART shifts hours 0-3 to the previous service day. The exceptions follow.

- London Underground uses saturday_night and friday_night from TfL survey days, and midweek_night from the MTT (Monday to Thursday, 2016-19) or TWT (Tuesday to Thursday, 2022-24) day type. Surveys are one autumn sample day per type and year.
- Paris and Singapore use weekend_pooled and midweek_pooled (Paris) or weekday_pooled (Singapore). Paris pools Friday 22-23, Saturday 00-03, Saturday 22-23 and Sunday 00-03 for the weekend, and the same hours around Tuesday and Wednesday for midweek. The Paris counts are estimates. They multiply daily validations by an hourly share from the day type profile. Singapore pools the WEEKENDS/HOLIDAY and WEEKDAY day types over 2026-08 to 2026-10 for hours 22, 23 and 0.
- Sydney has one window, tue_thu_sample_19_06. It is a three-day Tuesday-to-Thursday sample mean for 19:00-06:00, rounded to 10.
- Melbourne rows hold the mean hourly pedestrian count on window hours. The year field is the label 2017-19 or 2022 because the hourly sensor counts were not kept.
- Several services stop before 04:00. Taipei Metro effectively ends at 01:00. The Buenos Aires Subte has no service after midnight, so its 22-04 window is really 22:00 to 23:45. The hours field states the nominal window.
- Toronto bike and police counts use the same windows. Police hours come from OCC_HOUR and look local. Hour 0 holds a spike of default times, which inflates the weekend window in both periods alike.
- Los Angeles window B is 2022-23 for both records because LAPD counts decay month by month in 2024 after a records-system change. Its rows end in 2023 and its window_B label reads 2022-23.
- London Fire Brigade calls use call hours 22 to 03 and assign each call to the evening on which the night starts. Boroughs use the borough code. Wards come from a join of the 50 m incident cell (corner offset of 25 m, as in runs/london/analyze_lfb.py) to the 2018 ward polygons. Cells with no coordinate are dropped. Rows from before the Night Tube launch (2015 to 2016-08-18) are not in the panel.
- Austin police reports have no coordinates. Each report is placed by the centroid of its census block group, using the 2010 or 2020 vintage with the better id match in that year.
- Shock windows hold city-wide counts for a date and an hour in local clock time. Hours before 05:00 belong to the calendar date they fall on. The scripts that read them assign hours before 05:00 (Taipei, Buenos Aires and Toronto: before 04:00 or 06:00) to the night that started the day before. London rows are Monday-week sums. The window code F, S, T or W is a Friday, Saturday, Tuesday or Wednesday night 22:00 to 03:59 by night date. D is a Saturday and Sunday 10:00 to 16:00 control.

The excess for a unit in a period is log(weekend + 1) minus log(midweek + 1), minus the same quantity for the sum over all units of the city. The change is the 2022-24 excess minus the 2017-19 excess. Counts are summed over the years of each period. London Underground counts are averaged per survey year. A unit missing from one period gets a zero count there. The citywide term is the sum over every unit in the same partition (Boston neighbourhoods and municipalities form one partition). New York ride-hail has data only in 2019 and 2022-24, so its period A is 2019. The years_A and years_B fields give the years used.

## Variable dictionary

### panel_night_counts.csv

| variable | meaning |
|---|---|
| city | lower-case city key |
| unit_type | kind of spatial unit |
| unit_id | stable unit key. Matches unit_id in units/<city>.geojson (Seoul: in the held outline, see Held outlines) |
| unit_name | readable name |
| record | source measure (52 values, listed in INVENTORY.md) |
| year | calendar year, or a window label (Melbourne) |
| window | weekend_night, midweek_night, saturday_night, friday_night, weekend_pooled, midweek_pooled, weekday_pooled or tue_thu_sample_19_06 |
| hours | nominal hours of the window, such as 22-04, 21-04, 22-01 or 19-06 |
| count | total in the window (an estimate for Paris, a mean for Melbourne, a fractional apportionment for New York taxi and ride-hail) |
| source_note | one sentence on definition and caveats |
| licence_record | deposit record of the row: A, B, D or supplement (see Deposit plan). No row of a public file is hold. The same column ends panel_excess_change.csv, panel_viirs_annual.csv, panel_shock_windows.csv, shocks.csv, shock_tests.csv and panel_unit_covariates.csv |

### panel_excess_change.csv

| variable | meaning |
|---|---|
| city, unit_type, unit_id, record | as above |
| window_A, window_B | 2017-19 and 2022-24 (Melbourne 2017-19 and 2022) |
| excess_A, excess_B | citywide-normalised excess in each period |
| change | excess_B minus excess_A |
| citywide_normalised | always True. The citywide log ratio is subtracted |
| contrast | the pair of windows used, such as weekend_night/midweek_night |
| years_A, years_B | years with data in each period |
| n_A, n_B | window total of weekend plus midweek counts (blank for Melbourne) |
| kept_floor | True if n_A and n_B reach the floor used in the city analysis (Boston 300 bike and rail, 100 crime, 50 late-night offences. Buenos Aires 1000 Subte, 300 Ecobici, 100 incidents. DC and Philadelphia 300 bike, 100 crime. Taipei stations 300. Paris 3000. London Underground 1000 boroughs and 300 wards. London Fire Brigade all calls 100 boroughs and 30 wards, hospitality subset 30 and 10. Chicago police bar crime 50. Toronto 300 bike, 100 crime, 50 assault. Austin and Los Angeles 300 bike, 100 crime. Zero elsewhere) |

### panel_viirs_annual.csv

| variable | meaning |
|---|---|
| city, unit_type, unit_id | as above |
| year | 2014 to 2024 |
| mean_radiance | mean of the nightly unit mean radiance over kept nights (nW/cm2/sr) |
| log_share | mean over kept nights of log(unit radiance divided by that night's mean over units) |
| clear_nights | number of kept nights |
| licence_record | A for every city except Paris (B). The Seattle, Dallas, New Orleans, Baltimore and Seoul rows are A: they are our own aggregates of CC0 NASA data |
| outline_file | the outline file of the row's unit ids: units/<city>.geojson, or "not deposited (source in README.md, Held outlines)" for Seattle, Dallas, New Orleans, Baltimore and Seoul |

A night is kept if the unit has at least half of its maximum pixel count that night and positive radiance, the rule in runs/city2_analysis.py. Cities outside the counts panel use unit_type viirs_unit and the outlines in units/<city>.geojson, except the five cities whose outlines are not deposited. Washington DC, Chicago, New York, Philadelphia and San Francisco reuse the unit ids of the counts panel.

### panel_viirs_floor.csv

| variable | meaning |
|---|---|
| city, units | city key and number of units |
| floor_80, floor_50 | smallest one-year step in a unit's light share (percent) detected 80 and 50 percent of the time at a 5 percent false-alarm rate |
| null_sd | standard deviation of the zero-step change (log) |
| clear_nights | median kept nights per unit-year |
| persistence, persistence_p, persistence_n | Spearman rho, p and n between the 2014-16 to 2017-19 change and the 2017-19 to 2022-24 change |
| lag1_autocorr | median lag-1 autocorrelation of nightly residuals |
| licence_record, outline_file | as above |

The procedure is runs/viirs_cities/floor_city.py. Overlapping windows make the time-shifted placebo weak (floors.md).

### panel_shock_windows.csv

| variable | meaning |
|---|---|
| city, record | city key and a city-wide record name (20 values, listed in INVENTORY.md) |
| shock_id | one or more ids from shocks.csv, joined by a semicolon, for every shock whose kept date range holds the row |
| date | local calendar date (London: the Monday of the week) |
| hour | local hour 0 to 23. Blank for London weekly rows |
| window | London only: F, S, T, W or D (see Grain and windows). Blank elsewhere |
| count | trips, entries, pickups or pedestrians in that date and hour (Melbourne: the sum over the 47 sensors with at least 200 counts in every window of the test) |
| licence_record | A, D or supplement. The D rows are Indego. Supplement rows are the Lyft family (Citi Bike, Divvy, Bay Wheels, Capital Bikeshare, Bluebikes), Los Angeles Metro Bike Share, Nice Ride Minneapolis (Lyft agreement) and Chicago ride-hail (TNP) |

The kept hours are 18 to 09 for the US records (including the shocks_us2 records), 16 to 05 for Buenos Aires, 18 to 04 for Melbourne, and all hours for Taipei, Toronto and Seoul. Taipei dates are Metro service dates. The December 2017 to 2024 files stop on 31 December, so 1 January rows are absent.

### shocks.csv

| variable | meaning |
|---|---|
| shock_id, city, name | key, city key and a plain name |
| start, end | dates of the shock. Blank where the source read gave none |
| class | closing_hour_order (Massachusetts is class closing_hour_order), curfew (Paris included since 2026-11-11), stay_home_order (Toronto, California), service_change, gathering_limit, mourning_period, calendar_night, indoor_dining_halt, alert_level, night_restriction, holiday_peak, all_night_service, night_transit_launch, night_transit_suspension or night_transit_restoration |
| source_url | the page read for the date. Several URLs are joined by a semicolon |
| records | the records of panel_shock_windows.csv that the shock uses |
| kept_date_ranges | the date ranges kept in the panel: the study window, the same dates 364 or 728 days earlier, and the comparison windows |
| note | caveats. For the shocks_us2 rows it also holds the test, cut hour, dates and sources |
| test_record, expected_sign, effect, ci_low, ci_high | the one test of the row (shocks_us2 rows only, blank elsewhere). Effect is the change in the share of 18:00-04:00 trips that start at or after the cut hour, treated nights minus comparison nights, minus the same difference 364 days earlier. The interval is a night-cluster bootstrap with 2000 draws |
| detected | True when the interval excludes zero on the expected side |
| placebo_moved | True when any placebo interval of the row's source excludes zero (2019 only, dates moved 28 days, 05:00-07:00 morning share, the shifted band). Recomputed by build/b11_recount.py on 2026-11-11 and identical to shock_tests.csv. It can be True on a row that is not detected |
| clean_detected, placebo_moved_before_2026-11-11, clean_detected_before_2026-11-11 | added 2026-11-11 for the 11 shocks_us2 test rows. clean_detected is detected, no moved placebo and no operator closure. The two before columns hold the flags as they were |
| operator_closure | True when a treated night has no record or an exact zero after the cut hour. The fall on such a row is mechanical, not behavioural. Two rows carry it: Divvy Chicago and Nice Ride Minneapolis |
| counted_detected | detected and not operator_closure. Five of the 11 rows are True |
| label_before_2026-11-11 | the class the row carried before 2026-11-11. Filled for the Seoul rows only. The class itself did not change in shocks.csv, whose vocabulary became the vocabulary of shock_tests.csv for Seoul |

Thanksgiving Eve and New Year's Eve are demand peaks and not restrictions. Their class is holiday_peak. The New York closing order and the Chicago and San Francisco dates come from law-firm and trade summaries because the primary pages did not load. The note column says so.

### shock_tests.csv

One row per effect test. This repository holds the rows of Records A, B and D. Tests on sources whose terms bar a stand-alone dataset are not released.

| variable | meaning |
|---|---|
| shock_id | key. For the 48 rows of set shocks_world it is the shocks.csv event id, two underscores, and the record or table id of the test |
| city, record | city key and the record of panel_shock_windows.csv that the test uses. Paris uses rail_validations_night, the record of panel_night_counts.csv |
| class | the event class of shocks.csv (closing_hour_order, curfew, gathering_limit, service_change, calendar_night and the others). Since 2026-11-11 the Seoul rows use this vocabulary |
| expected_sign, effect, ci_low, ci_high, unit | the test as the results file states it. The interval is the file's own 95 percent interval |
| detected | the interval excludes zero on the expected side (one for ratios). The Paris, Taipei, Buenos Aires and Melbourne verdicts are the results files' own |
| placebo_moved | Recomputed on 2026-11-11 from the results files. True when any placebo or control interval that the row's own source carries excludes its null (0, or 1 for plain ratios), on either side. The rule, the controls per source and the sign convention are in the section Recount of 2026-11-11 below. It can be True on a row that is not detected |
| operator_closure, counted_detected | as in shocks.csv |
| source_url, licence_record, unit, set | source page, tier of the record (A, B, D or supplement), the unit string of the results file and the build set (shocks_us2, seoul or shocks_world) |
| paper_class | the class the paper counts the test under, five classes: curfew or stay-home order, closing-hour rule, recurring calendar night, service change and social-distancing measure. The social-distancing measure holds every row of the Seoul 9 pm stop, level 4 and the lifting of limits, public and held (the category of the official notices). "not counted" marks the three rows the paper drops (Chicago Divvy operator closure and the two Seoul mourning-week rows with the other label). The five classes and the total of 123 counted rows are the author's structure |
| class_source | who gave the paper_class: the results file ("source file label"), the author's assignment in runs/robust/meta_cities.py or research/44 section 3, or, for the Seoul social-distancing rows, "official notice category (Seoul), see seoul_rule_labels.csv" |
| clean_detected | detected, no moved placebo and no operator closure, with placebo_moved as recomputed on 2026-11-11. This is the paper's "clean". counted_detected is not the same |
| paper_class_before_2026-11-11 | the paper_class before the recount (the Seoul S3, S4 and S5 rows carried closing-hour rule) |
| closing_hour_set | filled for the Seoul social-distancing rows only, copied from official_notice_sets_closing_hour in seoul_rule_labels.csv: yes (9 pm stop, 21:00 closing), yes with gathering cap as lead rule (level 4: two-person cap after 18:00 and a 22:00 facility hour), lifted (18 April 2022) |
| placebo_moved_before_2026-11-11, clean_detected_before_2026-11-11 | the two flags as the file carried them before the recount. They followed the results file's verdict string |
| placebo_moved_by | the placebo or control intervals that excluded the null, with their bounds. Empty when none did |
| placebo_intervals_checked | the number of placebo or control intervals read for the row. Never zero on a counted row |
| clean_detected_narrow_sensitivity | clean under the narrow reading, which drops the extra control bands (Taipei 06:00-08:00 morning share, Buenos Aires 16:00-20:00 off-peak band). It differs from clean_detected on two rows (Taipei night share, Buenos Aires Subte S1) |
| effect_unit | the unit in words, as the results file states it: percentage points, log points x100, log points, ratio of entries, percent change in ratio, log ratio, or a share difference (a fraction, where 0.01 is one percentage point) |
| mc_source_key | the source_key of the row in runs/robust/meta_cities_results.json shock_tests.rows |
| label_before_2026-11-11 | the class before the Seoul relabel |
| paper_event_key | added 2026-11-11 by build/b12_event_key.py. It is the city and the shock text (cut at 60 characters) of the row in runs/robust/meta_cities_results.json, joined by ' \| ', and it is the key by which the paper counts 56 events (51 scored, 37 with the expected sign, 15 of 15 in the curfew or stay-home class). The column `event` of build/recount_2026-11-11.csv groups by shock id instead and gives 58 events and 16 of 16, because it splits the Paris curfew (two semester rows) and the Taipei New Year's Eve service (eight yearly rows) and merges the Seoul rule variants S1 to S4 (monthly and after-midnight rows). |

The 48 rows added on 2026-11-11 were rebuilt from the per-city result files, not copied from meta_cities_results.json, and compared with it. The comparison found no difference in effect, interval, verdict, placebo flag, operator-closure flag, expected sign or paper class (build/CHANGES-2026-11-11.md). Effects and intervals of the Taipei, Buenos Aires, Melbourne, Toronto, Paris and London rows come from the results files. They cannot be recomputed from the deposit, because the station, sensor and turnstile tables are not deposited and Paris has only semester profiles. The Melbourne share is the one exception, and validation check 9 recomputes it.

### panel_unit_covariates.csv

| variable | meaning |
|---|---|
| city, unit_type, unit_id | as above. Matches the counts panel |
| area_km2 | unit area |
| pop_density_YYYY, jobs_density_YYYY | residents and jobs per km2 (ACS, LODES) |
| allpoi_density_YYYY, retail_density_YYYY, business_density_YYYY, health_comm_density_YYYY, nonhosp_density_YYYY, nl_density_YYYY, rest_density_YYYY | Foursquare points of interest per km2 by category. nl is the bar, club and similar late-night venue categories. rest is restaurants |
| licence_record | A |

YYYY is 2018 or 2023. The Foursquare snapshots are 2018-07-01 and 2023-07-01. One San Francisco unit (Lincoln Park) has covariates and no counts rows.

