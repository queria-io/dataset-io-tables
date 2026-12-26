-- 投入額の計 (内生部門計 + 粗付加価値部門計) が、部門ごとの県内生産額と等しい。出典の丸めがあるので、1 部門につき 3 百万円まで許す
with inputs as (
    select t.table_id, t.col_code as code, sum(t.value) as value
    from {{ ref('prefecture_transactions') }} as t
    join {{ ref('prefecture_sectors') }} as s on s.table_id = t.table_id and s.side = 'row' and s.code = t.row_code
    where s.sector_type = 'intermediate' or s.name = '粗付加価値部門計'
    group by all
)

select table_id, code, i.value as inputs, m.output
from {{ ref('prefecture_multipliers_by_sector') }} as m
join inputs as i using (table_id, code)
join {{ ref('prefecture_tables') }} as t using (table_id)
where abs(i.value - m.output) > 3 * t.sector_count
