select
    cast(url as varchar) as source_url,
    cast(page_url as varchar) as page_url,
    cast(sha256 as varchar) as sha256,
    cast(bytes as bigint) as bytes,
    cast(media_type as varchar) as media_type,
    cast(retrieved_at as timestamptz) as retrieved_at,
    cast(etag as varchar) as etag,
    cast(last_modified as varchar) as last_modified,
    cast(asset_sha256 as varchar) as asset_sha256
from {{ ref('raw_japan_source_file') }}
