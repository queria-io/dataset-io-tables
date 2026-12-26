{# 都道府県の表ごとの行部門と列部門。1 行が 1 表の 1 部門。 #}

with source as (
    select * from {{ ref('stg_prefecture_sectors') }}
),

marks as (
    select
        table_id,
        side,
        min(position) filter (where name = '内生部門計') as endogenous_total,
        -- 県内生産額・道内生産額・都内生産額など
        min(position) filter (where name like '%生産額') as output
    from source
    group by table_id, side
)

select
    source.table_id,
    source.side,
    source.position,
    source.code,
    source.name,
    case
        -- 東京都の表は、本社を除いた小計（財・サービス内生部門計）を内生部門計の前に置いている
        when source.name like '%内生部門計' then 'intermediate_total'
        when source.position < marks.endogenous_total then 'intermediate'
        when source.position = marks.output then 'output'
        when source.position > marks.output then 'reference'
        when source.side = 'col' then 'final_demand'
        else 'value_added'
    end as sector_type,
    source.name like '%計' or source.name like '%合計' as is_total,
    source.source_sha256,
    source.source_sheet,
    source.source_row
from source
join marks using (table_id, side)
