-- 移輸入係数は 0〜1、県内の誘発は移輸入を除かない型 (closed) を超えない、民間消費支出の構成比は表ごとに合計 1、
-- 部門の数は tables.sector_count と同じ
select 'inflow' as problem, table_id, code
from {{ ref('prefecture_multipliers_by_sector') }}
where inflow_coefficient not between -0.001 and 1.001
union all
select 'open > closed', table_id, row_code || '-' || col_code
from {{ ref('prefecture_leontief_inverse_coefficients') }}
where "open" > closed + 0.001
union all
select 'consumption', table_id, null
from {{ ref('prefecture_multipliers_by_sector') }}
group by table_id
having abs(sum(household_consumption_share) - 1) > 1e-6
union all
select 'sector_count', table_id, null
from {{ ref('prefecture_multipliers_by_sector') }}
join {{ ref('prefecture_tables') }} as t using (table_id)
group by table_id, t.sector_count
having count(*) <> t.sector_count
