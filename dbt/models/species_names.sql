{{ config(materialized='table') }}

SELECT
    v.taxonID,
    n.genericName || ' ' || n.specificEpithet AS species_name,
    v.name AS vernacular_name
FROM
    {{ source('duckdb', 'col__name_usage') }} AS n
    INNER JOIN {{ source('duckdb', 'col__vernacular_name') }} AS v ON n.ID = v.taxonID
WHERE
    n.rank = 'species'
    AND n.genericName IS NOT NULL
    AND n.specificEpithet IS NOT NULL
    AND language = 'eng'
