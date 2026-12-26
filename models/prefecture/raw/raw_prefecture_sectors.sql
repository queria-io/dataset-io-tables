{# 都道府県の表の行部門と列部門。pipelines/prefecture.py が書いた data/prefecture/sectors.csv をそのまま読む。 #}

select *
from read_csv('data/prefecture/sectors.csv', header = true, quote = '"', all_varchar = true)
