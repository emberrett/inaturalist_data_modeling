WITH ranked AS (
    SELECT
        stateProvince AS state,
        species AS most_common_id,
        count(*) AS observation_count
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
),
names AS (
    SELECT
        species_name,
        MIN(vernacular_name) AS vernacular_name
    FROM
        {{ ref('species_names') }}
    GROUP BY
        species_name
)
SELECT
    r.state,
    r.most_common_id,
    n.vernacular_name,
    r.observation_count
FROM
    ranked AS r
    LEFT JOIN names AS n ON r.most_common_id = n.species_name
ORDER BY
    r.state
