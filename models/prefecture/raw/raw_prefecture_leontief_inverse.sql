{# 逆行列係数。pipelines/prefecture.py が書いた data/prefecture/leontief_inverse.csv をそのまま読む。 #}

select *
from read_csv('data/prefecture/leontief_inverse.csv', header = true, quote = '"', all_varchar = true)
