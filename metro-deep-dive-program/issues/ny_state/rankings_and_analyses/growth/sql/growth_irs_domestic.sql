-- QS4 uses 2018–2022 to match Albany and keep one IRS matching methodology.
-- Sum both directions for each complete 2023 CBSA. Moves between counties in
-- the same CBSA cancel in the net, though they appear in the direction totals.
WITH membership AS (
  SELECT cbsa_code, cbsa_name, county_geoid, state_fips
  FROM silver.xwalk_cbsa_county
  WHERE vintage = 2023
), ny_cbsas AS (
  SELECT DISTINCT cbsa_code FROM membership WHERE state_fips = '36'
), county_periods AS (
  SELECT m.cbsa_code, m.cbsa_name, m.county_geoid, y.dest_year, b.bucket
  FROM membership m JOIN ny_cbsas n USING (cbsa_code)
  CROSS JOIN generate_series(2018, 2022) AS y(dest_year)
  CROSS JOIN (VALUES ('us'), ('same_state'), ('different_state')) AS b(bucket)
), coverage AS (
  SELECT c.cbsa_code, c.cbsa_name, c.bucket, count(*) AS expected_county_years,
    count(i.n_exemptions) AS usable_in_county_years,
    count(o.n_exemptions) AS usable_out_county_years,
    CASE WHEN count(i.n_exemptions) = count(*) THEN sum(i.n_exemptions) END AS in_exemptions,
    CASE WHEN count(o.n_exemptions) = count(*) THEN sum(o.n_exemptions) END AS out_exemptions
  FROM county_periods c
  LEFT JOIN silver.irs_county_totals i
    ON i.county_geoid = c.county_geoid AND i.dest_year = c.dest_year AND i.bucket = c.bucket AND i.direction = 'in'
  LEFT JOIN silver.irs_county_totals o
    ON o.county_geoid = c.county_geoid AND o.dest_year = c.dest_year AND o.bucket = c.bucket AND o.direction = 'out'
  GROUP BY c.cbsa_code, c.cbsa_name, c.bucket
)
SELECT *, in_exemptions - out_exemptions AS net_exemptions,
  (in_exemptions - out_exemptions) / 5.0 AS annual_average_net_exemptions
FROM coverage
ORDER BY cbsa_code, bucket
