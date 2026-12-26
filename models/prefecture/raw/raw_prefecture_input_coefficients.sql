{# 投入係数。pipelines/prefecture.py が書いた data/prefecture/input_coefficients.csv をそのまま読む。 #}

select *
from read_csv('data/prefecture/input_coefficients.csv', header = true, quote = '"', all_varchar = true)
