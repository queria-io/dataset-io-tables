{# ICIO の最終需要の項目。 #}

select * from {{ ref('stg_oecd_final_demand_items') }}
