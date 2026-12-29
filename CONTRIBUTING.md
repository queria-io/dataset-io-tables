# ビルドと更新

データセットの概要は [README.md](README.md) にあります。ここにはこのリポジトリでデータセットをビルド・更新する手順を書きます。

## ビルド

```bash
git clone https://github.com/queria-io/dataset-shared.git shared  # 更新は git -C shared pull
uv sync
scripts/build.sh   # fdl checkout → python main.py → fdl commit
```

産業連関表は 5 年ごとに出るため、定期実行はしません。main への push と手動の実行（workflow_dispatch）で Sync が実行されます。

## 都道府県の表を追加する

`pipelines/prefectures.csv` に 1 行追加します。二次利用の条件が掲載ページ・サイトの規約・オープンデータカタログで確認できる表だけを追加し、`license` と `license_url` に書きます。シートに単位が書かれていない表は `unit` に書きます。

見出しの形が違う表は `pipelines/prefecture.py` の `reshape` でそろえます。行と列の生産額が合わない表は取り込みが止まります。追加したら、計算した逆行列係数を都道府県が公表している表と比べてください。`README.md` と `datapackage.json` の出典にも追加します。
