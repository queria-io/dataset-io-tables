{# 都道府県の取引基本表のセル。pipelines/prefecture.py が書いた data/prefecture/transactions.csv をそのまま読む。 #}

select *
from read_csv('data/prefecture/transactions.csv', header = true, quote = '"', all_varchar = true)
