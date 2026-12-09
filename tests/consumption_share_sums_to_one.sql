-- 民間消費支出の構成比は、表ごとに合計すると 1 になる (経済波及効果の 2 次波及で消費の増加を部門に配る)
select table_id, sum(household_consumption_share) as total
from {{ ref('multipliers_by_sector') }}
where household_consumption_share is not null
group by table_id
having abs(sum(household_consumption_share) - 1) > 1e-6
