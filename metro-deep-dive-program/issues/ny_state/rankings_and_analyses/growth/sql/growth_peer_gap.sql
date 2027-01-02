-- national_growth is the result of growth_national_cbsa.sql for the analysis window.
-- Keep one row per NY metro and definition, including metros with no frame peers.
WITH ny_metros AS (
  SELECT n.*
  FROM national_growth AS n
  WHERE n.cbsa_type = 'metro'
    AND n.cbsa_code IN (
      SELECT cbsa_code FROM silver.xwalk_cbsa_county
      WHERE vintage = 2023 AND state_fips = '36'
    )
),
cross_frame AS (
  UNPIVOT mart_intelligence.intelligence_cross_frame
  ON COLUMNS('^top10_peer_[0-9]+_cbsa_code$')
  INTO NAME peer_slot VALUE peer_cbsa_code
),
character AS (
  UNPIVOT mart_intelligence.intelligence_character
  ON COLUMNS('^top10_peer_[0-9]+_cbsa_code$')
  INTO NAME peer_slot VALUE peer_cbsa_code
),
members AS (
  -- Use the assigned frame peers as published, including any micros in the
  -- peer lists. Only NY metros are subjects of the comparison.
  SELECT 'cross_frame' AS definition, f.cbsa_code, f.peer_cbsa_code
  FROM cross_frame AS f JOIN ny_metros USING (cbsa_code)
  UNION ALL
  SELECT 'character', f.cbsa_code, f.peer_cbsa_code
  FROM character AS f JOIN ny_metros USING (cbsa_code)
  UNION ALL
  -- Use the Census region from gold.dim_geo and exclude the subject itself.
  SELECT 'size_region', m.cbsa_code, p.cbsa_code
  FROM ny_metros AS m
  JOIN national_growth AS p
    ON p.cbsa_type = m.cbsa_type AND p.size_band = m.size_band
    AND p.census_region = m.census_region AND p.cbsa_code <> m.cbsa_code
),
medians AS (
  SELECT m.definition, m.cbsa_code,
    COUNT(*) AS assigned_count,
    COUNT(p.growth_rate) AS group_size,
    MEDIAN(p.growth_rate) AS peer_median
  FROM members AS m
  LEFT JOIN national_growth AS p ON p.cbsa_code = m.peer_cbsa_code
  GROUP BY m.definition, m.cbsa_code
)
SELECT d.definition, n.cbsa_code, n.cbsa_name, n.census_region, n.size_band,
  n.growth_rate AS own_growth, m.peer_median, n.growth_rate - m.peer_median AS gap,
  COALESCE(m.group_size, 0) AS group_size, COALESCE(m.assigned_count, 0) AS assigned_count
FROM ny_metros AS n
CROSS JOIN (VALUES ('cross_frame'), ('character'), ('size_region')) AS d(definition)
LEFT JOIN medians AS m USING (definition, cbsa_code)
ORDER BY d.definition, gap DESC NULLS LAST, n.cbsa_code
