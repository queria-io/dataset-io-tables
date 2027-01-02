"""PR の通信障害時だけ、同じ出典・シートの公開済みセルで変換と dbt を検査する。"""

import duckdb
import pyarrow.parquet as pq


def previous_sheet(source, out):
    with duckdb.connect() as con:
        con.execute("ATTACH 'ducklake:https://data.queria.io/datasets/queria/io_tables/metadata.db' AS published (READ_ONLY)")
        files = con.execute(
            """SELECT url, page_url, sha256, bytes, media_type, CAST(retrieved_at AS VARCHAR) AS retrieved_at,
                      etag, last_modified
                 FROM published._source._source_files
                WHERE replace(table_name, '"', '') = 'io_tables._source.prefecture_sheets'
                  AND unit = ? AND url = ? AND page_url = ? AND bytes > 0 AND length(sha256) = 64""",
            [source.code, source.url, source.page_url],
        )
        [record] = files.fetchall()
        metadata = dict(zip([col[0] for col in files.description], record, strict=True))
        cells = con.execute(
            'SELECT sheet, "row", col, value FROM published._source.prefecture_sheets WHERE _unit = ? AND sheet = ?',
            [source.code, source.sheet],
        ).to_arrow_table()
        if not cells.num_rows:
            raise ValueError(f"{source.code}: 公開済みのシートがありません")
        pq.write_table(cells, out / "rows.parquet", compression="zstd")
        print(f"::warning::{source.code} の取得がタイムアウト。公開済みの {cells.num_rows} セルを使用 ({metadata['sha256']})")
        return [metadata]
