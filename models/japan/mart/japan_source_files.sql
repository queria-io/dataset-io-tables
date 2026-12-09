select source_url, page_url, sha256, bytes, media_type, retrieved_at, etag, last_modified, asset_sha256
from {{ ref('stg_japan_source_file') }}
order by source_url, retrieved_at
