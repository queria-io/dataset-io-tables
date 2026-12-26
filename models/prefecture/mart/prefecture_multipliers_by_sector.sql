{# 部門ごとの県内生産額・移輸入係数・粗付加価値率・誘発係数。1 行が 1 表の 1 部門。pipelines/prefecture.py が計算する（raw_prefecture_sector_multipliers）。 #}

with source as (
    select * from {{ ref('stg_prefecture_sector_multipliers') }}
)

select
    source.table_id,
    source.code,
    s.name,
    source.output,
    source.import_coefficient as inflow_coefficient,
    source.value_added_ratio,
    source.output_multiplier,
    source.value_added_multiplier,
    source.compensation_ratio,
    source.household_consumption_share
from source
join {{ ref('stg_prefecture_sectors') }} as s on s.table_id = source.table_id and s.side = 'col' and s.code = source.code
order by source.table_id, s.position
