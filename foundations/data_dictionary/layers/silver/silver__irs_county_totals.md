# Data Dictionary: silver.irs_county_totals

One row per `(county_geoid, dest_year, direction, bucket)`. The [YAML contract](silver__irs_county_totals.yml) defines the output fields. IRS counts represent matched tax returns and exemptions. `series_start_dest_year` distinguishes the 2012–2022 matching series from the series beginning with the 2022–2023 filing pair.

The Silver build retains 239,713 unique rows. Suppressed values become null and keep an explicit flag. For 75,599 county/year/direction groups with all three usable buckets, the published US total differs from the published breakdown in 2,278 groups, all through destination year 2018. The IRS changed disclosure rules beginning with the 2018–2019 file pair. Use the US total as published.

The 2018–2022 reconciliation matched all 372 NY county/direction/bucket keys against Albany’s published extract, with zero differences in returns and exemptions. Every key had five annual observations and none was suppressed. On the published five-county Albany boundary, total domestic exemptions were 206,116 in and 213,573 out, or **−1,491.4 per year** net. [Albany reference extract](../../../../metro-deep-dive-program/issues/ny_state/metro_deep_dives/albany/data/irs_county_totals_2018_2022.csv)
