{# 取得したファイルの記録。pipelines/prefecture.py が書いた data/prefecture/source_files.csv をそのまま読む。 #}

select *
from read_csv('data/prefecture/source_files.csv', header = true, quote = '"', all_varchar = true)
