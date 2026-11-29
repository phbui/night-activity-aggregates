# Datasheet

This datasheet follows the questions of "Datasheets for Datasets" (Gebru and colleagues, 2021).

## Motivation

The dataset was built to test whether satellite night light can show changes in city activity on weekend nights. Philip Bui built it at New York University as part of a course project and a paper in preparation. No funder commissioned it.

## Composition

Each row is an aggregate. A count row gives the number of events of one record (for example subway entries or police incidents) in one spatial unit, one year and one night window. An excess row gives the weekend-night excess of a unit and its change between 2017-19 and 2022-24. A light row gives an annual summary of nightly radiance for a unit. A shock-window row gives a city-wide count for one date and one hour around a dated event. A shock-test row gives the estimated effect of one event on one record, with its interval and its placebo result.

The release holds 52,224 count rows, 3,770 excess rows, 20,647 light rows, 29 floor rows, 127,126 shock-window rows, 52 shock rows, 84 shock-test rows, 417 covariate rows and 24 outline files. It covers 29 cities on six continents. Count rows exist for 12 cities, and the other cities have light rows only.

The dataset holds no record of a person, a trip, a vehicle or an address. The smallest spatial unit is a station, a sensor or a district. The data are a selection, not a sample: they include the open records that the author could find and whose terms allow release.

## Collection process

The author downloaded each source from its public open-data portal between September and November 2026, without registration where the portal allowed it. Night light comes from the NASA Black Marble products VNP46A1, VNP46A2 and VJ146A2 through Google Earth Engine. No provider was contacted. The `NOTICE.md` of each record names every source.

## Preprocessing

Point records were assigned to spatial units by point-in-polygon. Events were counted in night windows of 22:00 to 03:59 by local clock time. A light night was kept when the unit had at least half of its maximum count of valid pixels and positive radiance. Outlines were simplified. The raw trip, incident and station tables are not part of the release. `docs/DATA-DICTIONARY.md` lists the exceptions for each city.

## Uses

The dataset suits comparisons of night light with ground records at the district level, studies of how weekend-night activity moved between districts, and tests of dated events such as curfews. It was used for the detection-floor study named in the README.

It does not suit estimates of the number of people in a place, comparisons of levels between cities or between records, or any use that needs individual events. Rows in Record D may not be used commercially.

## Distribution

The dataset is distributed through this GitHub repository and an archived copy on Zenodo (https://doi.org/10.5281/zenodo.24665629). Four licences apply by folder: CC BY 4.0, ODbL 1.0, CC BY-SA 4.0 and CC BY-NC 4.0. Rows from sources whose terms bar a stand-alone dataset are not distributed.

## Maintenance

Philip Bui maintains the dataset and answers at phi.bui@nyu.edu. Errors and licence concerns go through the issue templates. Each release has a version number and an entry in `CHANGELOG.md`, and earlier versions stay available through the release history.
