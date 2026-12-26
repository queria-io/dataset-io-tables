{# 部門ごとの係数。pipelines/prefecture.py が書いた data/prefecture/sector_multipliers.csv をそのまま読む。 #}

select *
from read_csv('data/prefecture/sector_multipliers.csv', header = true, quote = '"', all_varchar = true)
