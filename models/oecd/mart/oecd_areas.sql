{# ICIO の国・地域。 #}

select * from {{ ref('stg_oecd_areas') }}
