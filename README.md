# 産業連関表

日本の産業連関表・接続産業連関表・延長産業連関表、都道府県の産業連関表、OECD の国際産業連関表（ICIO）を、SQL で集計できるテーブルにしたデータセットです。取引基本表を 1 行が 1 セルの縦長のテーブルにし、投入係数・逆行列係数・部門ごとの誘発係数も計算して収録しています。

## 出典と利用条件

総務省ほか 10 府省庁が作成する「産業連関表」と「接続産業連関表」、経済産業省が作成する「延長産業連関表」の取引基本表を、e-Stat・総務省・経済産業省のサイトが配布する Excel から取り込んでいます。

- [産業連関表（総務省）](https://www.soumu.go.jp/toukei_toukatsu/data/io/index.htm)
- [e-Stat 産業連関表](https://www.e-stat.go.jp/stat-search/files?toukei=00200603)
- [延長産業連関表（経済産業省）](https://www.meti.go.jp/statistics/tyo/entyoio/index.html)
- [e-Stat 延長産業連関表](https://www.e-stat.go.jp/stat-search/files?toukei=00550425)

どちらも[政府標準利用規約（第2.0版）](https://www.digital.go.jp/resources/open_data/)に準拠した利用条件で提供されています。使うときは出典として表の名前を書き、Queria が加工したものであることを明記してください。

`prefecture` スキーマは、都道府県が公表している令和2年（2020年）の産業連関表の Excel から作っています（北海道は国土交通省北海道開発局の表）。二次利用の条件を確認できた次の 16 都道府県を収録しています。使うときは出典として表の名前と都道府県名を書き、Queria が加工したものであることを明記してください。

| 都道府県の表 | 利用条件 |
| --- | --- |
| [北海道（北海道開発局）](https://www.hkd.mlit.go.jp/ky/ki/keikaku/jtfkjs0000004nkx.html) | [公共データ利用規約（第1.0版）](https://www.hkd.mlit.go.jp/ky/ki/kouhou/ud49g7000000omnw.html) |
| [青森県](https://opendata.pref.aomori.lg.jp/dataset/2441.html) | [CC BY 4.0](https://opendata.pref.aomori.lg.jp/dataset/2441.html) |
| [宮城県](https://www.pref.miyagi.jp/soshiki/toukei/rennkann.html) | [CC BY 4.0](https://miyagi.dataeye.jp/datasets/1120) |
| [東京都](https://www.toukei.metro.tokyo.lg.jp/sanren/2020/sr20t1.htm) | [CC BY 4.0](https://catalog.data.metro.tokyo.lg.jp/dataset/t000003d2000001077) |
| [新潟県](https://www.pref.niigata.lg.jp/site/tokei/0806761.html) | [CC BY 4.0](https://www.pref.niigata.lg.jp/site/userguide/od-kiyaku.html) |
| [山梨県](https://www.pref.yamanashi.jp/toukei_2/HP/R2renkan.html) | [CC BY 4.0](https://www.pref.yamanashi.jp/opendata/statistics/toukei.html) |
| [長野県](https://tokei.pref.nagano.lg.jp/statistics/27789.html) | [CC BY 4.0](https://tokei.pref.nagano.lg.jp/terms-service) |
| [静岡県](https://toukei.pref.shizuoka.jp/bunsekihan/data/r02_002.html) | [CC BY 4.0](https://toukei.pref.shizuoka.jp/site/index.html) |
| [三重県](https://www.pref.mie.lg.jp/DATABOX/00006816699_000010001.htm) | [CC BY 2.1 JP](https://www.pref.mie.lg.jp/DATABOX/00006816699_000010001.htm) |
| [兵庫県](https://web.pref.hyogo.lg.jp/kk11/hyogoio/index.html) | [CC BY 2.1 JP](https://web.pref.hyogo.lg.jp/kk11/hyogoio/index.html) |
| [和歌山県](https://www.pref.wakayama.lg.jp/prefg/020300/sangyo/R2/d00220299.html) | [CC BY 4.0](https://www.pref.wakayama.lg.jp/prefg/000200/opendata/hpopendatakiyaku.html) |
| [岡山県](https://www.pref.okayama.jp/page/detail-16600.html) | [公共データ利用規約（第1.0版）](https://www.pref.okayama.lg.jp/page/detail-4318.html) |
| [愛媛県](https://www.pref.ehime.jp/toukeibox/datapage/sanren/sanren-p01.html) | [CC BY 4.0](https://www.pref.ehime.jp/opendata-catalog/dataset/3508.html) |
| [福岡県](https://data.bodik.jp/dataset/400009_sangyourenkanhyou_r2) | [CC BY 4.0](https://data.bodik.jp/dataset/400009_sangyourenkanhyou_r2) |
| [熊本県](https://www.pref.kumamoto.jp/soshiki/20/50333.html) | [CC BY 4.0](https://data.bodik.jp/dataset/430005_00137) |
| [鹿児島県](https://www.pref.kagoshima.jp/ac09/tokei/bunya/keizai/renkan/i-o.html) | [CC BY 4.0](https://data.bodik.jp/dataset/460001_2020_kagoshima_io_table) |

`oecd` スキーマは、OECD の [Inter-Country Input-Output (ICIO) Tables](https://www.oecd.org/en/data/datasets/inter-country-input-output-tables.html) 2025 年版（small version）から作っています。[OECD の利用条件](https://www.oecd.org/en/about/terms-conditions.html)に従い、商用を含めて利用できます。使うときは「OECD (2025), Inter-Country Input-Output Database, http://oe.cd/icio」と出典を書いてください。

経済産業省のサイトと OECD の配布サーバーは自動の取得を受け付けないため、配布されているファイルをそのままこのデータセットのアセットとして保存し、ビルドはそこから取得しています。どのファイルを保存しているかは `japan.source_file` と `oecd.source_file` の `asset_sha256` 列で確認でき、ファイルは `https://data.queria.io/datasets/queria/io_tables/assets/<sha256>` から取得できます。

### アセットにするファイルを追加する

1. 配布元のページからブラウザでファイルをダウンロードする
2. `shasum -a 256 <ファイル>` で sha256 を計算し、`data/assets/<sha256>.<拡張子>` に置く
3. `pipelines/assets.csv` に、配布元の URL・sha256・ダウンロードした日時（UTC）の行を追加し、`pipelines/japan.py` か `pipelines/oecd.py` にそのファイルを読む設定を追加する
4. 手元で `FDL_TOKEN=<データセットに書き込めるトークン> scripts/build.sh` を実行する。`fdl push` がリポジトリに無いファイルをアップロードする
5. 変更を PR にしてマージする。以後のビルドはアップロードしたファイルをリポジトリから取得する

## 収録範囲

| 種類 | 年 | 部門分類 |
| --- | --- | --- |
| 産業連関表（`kind = 'national'`） | 1995・2000・2005・2011・2015・2020 | 13 部門から 190 部門までの統合分類、2011 年以降は基本分類も |
| 接続産業連関表（`kind = 'linked'`） | 1985〜2020（6 つの接続表、それぞれ 3 時点） | 13 部門から 184 部門、平成23-27-令和2年接続表は基本分類だけ |
| 延長産業連関表（`kind = 'extended'`） | 1973〜2022 の毎年 | 1999 年以前は基本分類と、それを集計した統合大分類（43〜47 部門）・統合中分類（60〜103 部門）・統合小分類（160〜185 部門）。2000 年以降は 50〜54 部門と 71〜98 部門で、2000〜2003・2008（平成12年基準）・2012（平成17年基準）は簡易延長表 |
| 都道府県の産業連関表（`prefecture` スキーマ） | 2020（16 都道府県） | 統合大分類（37〜40 部門。都道府県によって違う） |

- 価格の評価は生産者価格評価と購入者価格評価の両方を収録しています（購入者価格評価は出典にある表だけ）
- 接続表の古い 2 時点には、名目の表と実質（最新時点の価格）の表があります
- 2000 年以降の延長表には名目の表と実質（基準年の価格）の表があります。1999 年以前は名目の表だけです。`series` が延長表の基準年で、同じ基準年の延長表は部門分類が同じです
- 1990 年以前の産業連関表は、総務省が報告書の PDF だけで公表しているため収録していません。1985 年と 1990 年は接続表で使えます
- 2008 年と 2012 年は、基準年の違う 2 つの延長表があります（`series` で区別します）
- 1999 年以前の延長表は、経済産業省が基本分類の表だけを公表しています。出典の Excel にある分類表（基本分類と経済産業省の統合分類の対応）で内生部門を統合分類に集計した表も作っています。最終需要と粗付加価値の部門は基本分類のまま残しています
- OECD ICIO は 1995〜2022 年の毎年、81 の国・地域（80 か国と Rest of the World）× 50 産業です。金額は百万米ドル（名目）です

## テーブル

| テーブル | 内容 |
| --- | --- |
| `japan.tables` | 表の一覧。1 行が 1 表 |
| `japan.sectors` | 表ごとの行部門と列部門 |
| `japan.transactions` | 取引基本表の値。1 行が 1 表の (行部門, 列部門) 1 つ。単位は百万円 |
| `japan.input_coefficients` | 投入係数 |
| `japan.leontief_inverse_coefficients` | 逆行列係数。`open` が [I-(I-M)A]^-1 型、`closed` が (I-A)^-1 型 |
| `japan.multipliers_by_sector` | 部門ごとの国内生産額・輸入係数・粗付加価値率・生産誘発係数・粗付加価値誘発係数と、経済波及効果の 2 次波及に使う雇用者所得率・民間消費支出の構成比 |
| `prefecture.tables` | 都道府県の表の一覧。1 行が 1 表。利用条件と掲載ページの URL もある |
| `prefecture.sectors` / `prefecture.transactions` | 都道府県の表の部門と、取引基本表の値。単位は百万円 |
| `prefecture.input_coefficients` / `prefecture.leontief_inverse_coefficients` | 都道府県の表の投入係数と逆行列係数 |
| `prefecture.multipliers_by_sector` | 都道府県の部門ごとの県内生産額・移輸入係数・誘発係数など |
| `oecd.tables` | ICIO の年の一覧 |
| `oecd.areas` / `oecd.industries` / `oecd.final_demand_items` | 国・地域、産業、最終需要の項目 |
| `oecd.transactions` | ICIO の取引額。1 行が 1 年の (行, 列) 1 つ。単位は百万米ドル |
| `oecd.multipliers_by_industry_annual` | 国×産業ごとの産出額・付加価値と、全世界の逆行列 (I-A)^-1 から計算した誘発係数（全世界と国内） |

係数と逆行列は、生産者価格評価で行と列の部門が同じ表（`tables.sector_count` がある表）だけ計算しています。ICIO の逆行列は 1 年 4,050 × 4,050 と大きいため収録せず、誘発係数だけを収録しています。

## 使い方

2020 年表（37 部門）で、飲食料品の最終需要が 100 億円（10,000 百万円）増えたときの生産の増加:

```sql
SELECT row_name, round(sum("open" * d.amount)) AS induced
FROM io_tables.japan.leontief_inverse_coefficients
JOIN (VALUES ('11', 10000.0)) AS d(code, amount) ON col_code = d.code
WHERE table_id = 'national_2020_37'
GROUP BY row_name
ORDER BY induced DESC;
```

取引基本表を横長の行列の形で見る（列は名前順に並びます）:

```sql
PIVOT (
    SELECT row_name, col_name, value
    FROM io_tables.japan.transactions
    WHERE table_id = 'national_2020_13'
)
ON col_name USING sum(value);
```

同じ部門分類で年を比べるときは、接続表か延長表（`series` が同じ表）を使います:

```sql
SELECT t.year, m.name, m.output_multiplier
FROM io_tables.japan.multipliers_by_sector AS m
JOIN io_tables.japan.tables AS t USING (table_id)
WHERE t.series = '2005-2011-2015' AND t.sector_count = 37 AND t.price = 'nominal'
ORDER BY m.name, t.year;
```

都道府県ごとに、宿泊・飲食などの対個人サービスの需要が 1 億円（100 百万円）増えたときの、県内の生産と粗付加価値の増加:

```sql
SELECT t.prefecture, round(100 * m.output_multiplier, 1) AS output, round(100 * m.value_added_multiplier, 1) AS value_added
FROM io_tables.prefecture.multipliers_by_sector AS m
JOIN io_tables.prefecture.tables AS t USING (table_id)
WHERE m.name = '対個人サービス'
ORDER BY output DESC;
```

日本の自動車産業の最終需要 1 単位が、どれだけの付加価値を国内と海外で生むか（ICIO）:

```sql
SELECT year, value_added_multiplier, domestic_value_added_multiplier,
       value_added_multiplier - domestic_value_added_multiplier AS foreign
FROM io_tables.oecd.multipliers_by_industry_annual
WHERE area = 'JPN' AND industry = 'C29'
ORDER BY year;
```

2022 年に日本の産業が中間投入に使った輸入品を、輸入元の国ごとに集計する:

```sql
SELECT a.name, round(sum(value)) AS million_usd
FROM io_tables.oecd.transactions AS t
JOIN io_tables.oecd.areas AS a ON a.code = t.row_area
WHERE year = 2022 AND col_area = 'JPN' AND row_area <> 'JPN'
  AND col_item IN (SELECT code FROM io_tables.oecd.industries)
GROUP BY a.name
ORDER BY million_usd DESC;
```

## 経済波及効果 API

このデータセットの逆行列係数と部門ごとの係数から経済波及効果（直接効果・1 次波及効果・2 次波及効果）を計算する API は [queria-io/economic-impact](https://github.com/queria-io/economic-impact) にあります。使い方・計算方法・セルフホストの手順もそこにあります。

## 注意

- 部門のコードは表ごとに違います。年をまたいで比べるときは接続表を使うか、部門名で確認してください
- 値の無いセルと 0 のセルは `transactions` に収録していません
- 輸入係数 M は 輸入計 ÷ (内生部門計 + 国内最終需要計) です。総務省の計算に合わせ、2011 年以降に作成された総務省の表（2011 年表と平成12-17-23年接続表以降）からは国内最終需要計から調整項を除いています。延長表は経済産業省の計算に合わせて調整項を含めています
- 計算した逆行列係数は、公表されている逆行列係数表と 1995〜2015 年の表で小数点以下 6 桁まで一致します。2020 年表は出典の取引額が 10 億円単位に丸められているため、最大で 0.002 ほど違います
- 延長表の逆行列係数は、出典の Excel にある逆行列と小数点以下 9 桁まで一致します（2012・2013 年の平成23年基準の実質の表など一部は最大 0.00006 違います）。ただし 2010 年の統合大分類（53 部門、名目）と、平成23年基準の 2012 年の統合大分類（54 部門、名目）は、出典の逆行列が同じ Excel の取引額から計算した値とそれぞれ最大 0.16 と 0.06 違います（2012 年の表には 2013 年の表の逆行列に近い値が載っています）。このデータセットは取引額から計算した値を収録しています
- 1999 年以前の延長表の統合小分類は、屑・副産物など行だけにある部門があり行と列の部門が違うため、基本分類と同じく係数・逆行列を計算していません
- 1977 年の延長表の分類表は、自家用旅客・貨物自動車輸送を「(部門設定しない)」としています。統合中分類と統合大分類では、この 2 つを「(部門設定しない)」という 1 つの部門にまとめています（そのため部門数が分類の名前より 1 つ多くなります）
- 1980 年基準の延長表（1982〜1985 年）は、出典の事業用火力発電などの列に粗付加価値と国内生産額がありません。行と列の国内生産額が合わないため、係数・逆行列を計算していません
- 1970・1975・1980 年基準の延長表には国内最終需要計や輸入計の列が無い表があります。輸入係数は、内生部門計の次から輸出の手前までの列を国内最終需要、「(控除)」で始まる列を輸入として計算しています
- 都道府県の表の移輸入係数は（移入 + 輸入）÷ 県内需要合計です。県外からの移入も除くので、誘発係数は県内に生まれる分だけを表します
- 都道府県の表は、農業や観光などの部門を分けている都道府県があり、部門の数とコードがそろっていません。比べるときは部門名を確認してください
- 都道府県の表から計算した逆行列係数は、各都道府県が公表している逆行列係数表と小数点以下 9 桁まで一致します。東京都は最大 0.0004、山梨県は最大 0.00001 違います
- 1995 年表の購入者価格評価表は、出典の国内生産額の列が生産者価格評価表と一致しません。出典のまま収録しています

## ライセンス

このリポジトリのコードのライセンスは [MIT](LICENSE.md) です。データには適用されません。データの利用条件は、出典の説明を確認してください。
