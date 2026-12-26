select
    table_id,
    prefecture_code,
    prefecture_name as prefecture,
    cast(year as integer) as year,
    prefecture_name || ' ' || year || '年 産業連関表 ' || classification || '（' || sector_count || '部門）' as title,
    classification,
    cast(sector_count as integer) as sector_count,
    source_unit,
    source_url,
    page_url,
    license,
    license_url,
    source_sheet,
    source_sha256
from {{ ref('raw_prefecture_tables') }}
