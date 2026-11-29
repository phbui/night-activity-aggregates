# NOTICE for Record A (CC BY 4.0)

The compilation in this folder is licensed under the Creative Commons Attribution 4.0 International licence (see `LICENSE.txt`). Every table holds aggregates that the author computed from the sources below. The author changed the source data by aggregating it to spatial units, years and night windows. Four sources keep their own attribution licence inside this record and are not relicensed. The table at the end names them.

## Attribution lines

- New York: "Source: NYC Open Data (NYC 311, NYPD, NYC DOT), aggregated by the authors." "Source: NYC Taxi and Limousine Commission trip record data, aggregated by the authors." "Source: Metropolitan Transportation Authority via data.ny.gov." "Community district boundaries: NYC Department of City Planning (DCP)."
- Washington DC: "Crime Incidents: Metropolitan Police Department. Neighborhood Clusters: DC Office of Planning. Taxi Trips: Department of For-Hire Vehicles. Data retrieved from Open Data DC catalog (https://opendata.dc.gov), CC BY 4.0."
- San Francisco: "Source: San Francisco Bay Area Rapid Transit District (BART) ridership reports, Creative Commons Attribution." "Source: DataSF, City and County of San Francisco (311 Cases, Analysis Neighborhoods), PDDL 1.0."
- Boston: "Source: Boston Police Department and BPDA via Analyze Boston, PDDL." "Source: MBTA Gated Station Entries, CC0."
- Philadelphia: "Philadelphia Neighborhoods by Robert Cheetham, via OpenDataPhilly, CC BY 4.0."
- Austin: "Source: City of Austin, Texas - data.austintexas.gov, public domain."
- Los Angeles: "Source: Los Angeles Police Department via data.lacity.org, CC0 1.0." "Neighborhood Councils (Certified), City of Los Angeles GeoHub, CC BY 4.0."
- Baltimore: "Source: City of Baltimore, Baltimore City Police Department (BPD), via Open Baltimore." The Baltimore outline is not released. The line credits the post ids that the light rows carry.
- Toronto: "Contains information licensed under the Open Government Licence – Toronto." "Contains information licensed under the Open Government Licence – Ontario. Source: Toronto Police Service."
- London: "Powered by TfL Open Data. Contains OS data © Crown copyright and database rights 2016 and Geomni UK Map data © and database rights [2019]." "Contains National Statistics data © Crown copyright and database right [2015]. Contains Ordnance Survey data © Crown copyright and database right [2015]." "Source: Office for National Statistics licensed under the Open Government Licence v.3.0. Contains OS data © Crown copyright and database right 2026." "Source: London Fire Brigade via the London Datastore. Contains public sector information licensed under the Open Government Licence v2.0."
- Buenos Aires: "Fuente: Gobierno de la Ciudad de Buenos Aires (data.buenosaires.gob.ar), Subterráneos Buenos Aires (SBASE), Secretaría de Transporte y Obras Públicas, Ministerio de Seguridad. CC BY 2.5 AR, http://creativecommons.org/licenses/by/2.5/ar/legalcode."
- Taipei: "Taipei Rapid Transit Corporation 2026 臺北捷運各站分時進出量統計 and 臺北捷運車站出入口座標. Taipei City Police Department 2026 臺北市住宅竊盜點位資訊. The Open Data is made available to the public under the Open Government Data License, User can make use of it when complying to the condition and obligation of its terms. Open Government Data License: https://data.gov.tw/license"
- Seoul: "Seoul Metropolitan Government (서울특별시)'s public work is used according to KOGL type 1. Source: Seoul Open Data Plaza, https://data.seoul.go.kr" The line covers living population by gu (OA-15439), Ttareungi rental history and station lists (OA-15182, OA-13252) and subway monthly boardings for all operators (OA-12252).
- Melbourne: "Source: City of Melbourne, Pedestrian Counting System (counts per hour) and Sensor Locations, CC BY 4.0."
- Outlines from geoBoundaries: "geoBoundaries gbOpen. AUS ADM2: Australian Bureau of Statistics, CC BY 4.0. KEN ADM3: Benedict Aboki Omare and George Omare, CC BY 4.0. NGA ADM2: GRID3, CC BY 4.0. ZAF ADM4: OCHA ROSEA and the South African Municipal Demarcation Board, CC BY 3.0 IGO (this file stays under CC BY 3.0 IGO)."
- Jakarta: "Indonesia Subnational Administrative Boundaries (COD-AB). Source: Badan Pusat Statistik (BPS) via OCHA and HDX. CC BY 3.0 IGO (this file stays under CC BY 3.0 IGO)."
- Delhi: "India Assembly Constituencies by DataMeet India community, https://github.com/datameet/maps, CC BY 2.5 India (this file stays under CC BY 2.5 India)."
- Helsinki: "Source: District division of the City of Helsinki. The maintainer of the dataset is Helsingin kaupunkiympäristön toimiala / Kaupunkimittauspalvelut. CC BY 4.0."
- Zurich: "Source: Stadt Zürich, Statistische Quartiere, CC0."
- Night lights: "NASA Black Marble VNP46A1 (doi:10.5067/VIIRS/VNP46A1.002), VNP46A2 (doi:10.5067/VIIRS/VNP46A2.002) and VJ146A2 (doi:10.5067/VIIRS/VJ146A2.002), CC0."
- Covariates: "This product uses the Census Bureau Data API but is not endorsed or certified by the Census Bureau." "Source: U.S. Census Bureau (ACS, LODES, TIGER/Line)." "Foursquare Open Source Places, Copyright 2024 Foursquare Labs, Inc., licensed under the Apache License, Version 2.0."

## Sources that keep their own licence

| File or rows | Licence that applies | Notice |
|---|---|---|
| `units/capetown.geojson` (116 features) | CC BY 3.0 IGO | geoBoundaries gbOpen ZAF ADM4. Source: OCHA ROSEA, South African Municipal Demarcation Board. |
| `units/jakarta.geojson` (44 features) | CC BY 3.0 IGO | Indonesia Subnational Administrative Boundaries (COD-AB). Source: Badan Pusat Statistik (BPS) via OCHA and HDX. |
| `units/delhi.geojson` (70 features) | CC BY 2.5 India | India Assembly Constituencies by DataMeet India community. |
| `units/buenosaires.geojson` (111 features) and every row with city `buenosaires` | CC BY 2.5 AR | Fuente: Gobierno de la Ciudad de Buenos Aires (data.buenosaires.gob.ar). |

Each outline file above also carries its notice in the `licence_note` field of every feature.
