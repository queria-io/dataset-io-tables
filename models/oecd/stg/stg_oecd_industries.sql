select code, name, isic as isic_code, source_sha256
from {{ ref('raw_oecd_industries') }}
