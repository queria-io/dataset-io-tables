select
    url as source_url,
    page_url,
    sha256,
    bytes,
    media_type,
    cast(retrieved_at as timestamptz) as retrieved_at,
    etag,
    last_modified,
    asset_sha256,
    file
from {{ ref('raw_oecd_source_file') }}
