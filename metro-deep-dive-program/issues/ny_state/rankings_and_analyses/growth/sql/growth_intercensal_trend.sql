-- Use the published NY and U.S. stocks, including the Census benchmark
-- that ends the workbook's series on April 1, 2020.
SELECT geography, observation_date, population
FROM silver.pep_intercensal_population
WHERE geography IN ('New York', 'United States')
    AND observation_date BETWEEN DATE '2012-07-01' AND DATE '2020-04-01'
ORDER BY geography, observation_date
