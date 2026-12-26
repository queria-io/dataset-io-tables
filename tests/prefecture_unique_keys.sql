-- 部門と取引額の行が重ならない。部門表に無いコードは join で落ちるので、元の CSV と行数を比べる
select 'sectors' as problem, table_id, side as key1, code as key2
from {{ ref('prefecture_sectors') }}
group by all
having count(*) > 1
union all
select 'transactions', table_id, row_code, col_code
from {{ ref('prefecture_transactions') }}
group by all
having count(*) > 1
union all
select 'dropped', null, null, null
where (select count(*) from {{ ref('prefecture_transactions') }})
    <> (select count(*) from read_csv('data/prefecture/transactions.csv', header = true, all_varchar = true))
