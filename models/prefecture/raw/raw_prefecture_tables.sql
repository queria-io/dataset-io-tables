{# 都道府県の表の一覧。pipelines/prefecture.py が書いた data/prefecture/tables.csv をそのまま読む。 #}

select *
from read_csv('data/prefecture/tables.csv', header = true, quote = '"', all_varchar = true)
