{# 都道府県の産業連関表の一覧。1 行が 1 表。 #}

select * from {{ ref('stg_prefecture_tables') }}
order by table_id
