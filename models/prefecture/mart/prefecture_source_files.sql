select * from {{ ref('stg_prefecture_source_files') }}
order by source_url
