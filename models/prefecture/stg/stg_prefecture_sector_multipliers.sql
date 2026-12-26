select
    table_id,
    code,
    cast(output as double) as output,
    cast(import_coefficient as double) as import_coefficient,
    cast(value_added_ratio as double) as value_added_ratio,
    cast(output_multiplier as double) as output_multiplier,
    cast(value_added_multiplier as double) as value_added_multiplier,
    cast(nullif(compensation_ratio, '') as double) as compensation_ratio,
    cast(nullif(household_consumption_share, '') as double) as household_consumption_share
from {{ ref('raw_prefecture_sector_multipliers') }}
