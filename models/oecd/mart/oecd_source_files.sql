{# ICIO の元のファイル。 #}

select source_url, page_url, sha256, bytes, media_type, retrieved_at, etag, last_modified, asset_sha256, file
from {{ ref('stg_oecd_source_file') }}
order by file
