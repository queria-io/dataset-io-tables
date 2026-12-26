-- 表・部門・取引額の source_sha256 が、どれも source_files の sha256 を指す
{% for model in ['prefecture_tables', 'prefecture_sectors', 'prefecture_transactions'] %}
select distinct '{{ model }}' as part, source_sha256 from {{ ref(model) }}
where source_sha256 not in (select sha256 from {{ ref('prefecture_source_files') }})
{% if not loop.last %}union all{% endif %}
{% endfor %}
