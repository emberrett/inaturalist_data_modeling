SELECT
    stateProvince as state,
    species as most_common_id
FROM
    {{ source('duckdb', 'gbif__inaturalist_observations') }}
WHERE
    species IS NOT NULL
GROUP BY
    stateProvince,
    species qualify ROW_NUMBER() over (
        PARTITION BY stateProvince
        ORDER BY
            COUNT(*) DESC
    ) = 1
ORDER BY
    stateProvince
