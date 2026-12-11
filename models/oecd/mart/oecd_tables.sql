{# 収録している ICIO の年の一覧。 #}

select * from {{ ref('stg_oecd_tables') }}
