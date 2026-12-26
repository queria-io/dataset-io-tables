select
    url as source_url,
    page_url,
    sha256,
    cast(bytes as bigint) as bytes,
    media_type,
    cast(retrieved_at as timestamptz) as retrieved_at,
    nullif(etag, '') as etag,
    nullif(last_modified, '') as last_modified
from {{ ref('raw_prefecture_source_files') }}
