"""都道府県が公表している産業連関表の取引基本表を縦長の CSV にし、係数を計算する。

対象の表は pipelines/prefectures.csv にある。二次利用の条件を確認できた都道府県だけを並べ、
都道府県ごとに、公表している最新の年の表を 1 つ読む。
部門分類は 34〜45 部門の統合大分類 (県によって農業や観光などの部門を分けている)。

1. 取引基本表のシートのセルを、そのまま _source.prefecture_sheets に入れる (shared.ingest)。
   取り込んだファイルは取得し直さない。配布元の URL が変わっても、取り込み済みの表は残る
2. シートの見出しをそろえてから、総務省の表と同じ parse_matrix で 1 セル = 1 行にする
3. 投入係数・逆行列係数・部門ごとの係数を計算する (pipelines/derive.py の solve)

県の表では、輸入に県外からの移入を加えた「移輸入」を輸入係数に使う。
  移輸入係数 M_i = 移輸入計_i / 県内需要合計_i (内生部門計 + 県内最終需要計)
移輸入計の列の書き方は県ごとに違うので、需要合計 - 県内生産額 で求める。

出力:
  data/prefecture/{tables,source_files,sectors,transactions}.csv
  data/prefecture/{input_coefficients,leontief_inverse,sector_multipliers}.csv
"""

import csv
import logging
import os
import re
import tempfile
from dataclasses import dataclass
from pathlib import Path
from urllib.error import URLError

import pandas as pd

from pipelines.derive import solve, write_csv
from pipelines.japan import CODE, NUMBER, USER_AGENT, find_unit, norm, parse_matrix, sector_count
from shared.fetch import fetch_file
from shared.ingest import ingest, working_catalog, write_rows

logger = logging.getLogger("pipelines")

LIST = Path(__file__).with_name("prefectures.csv")
OUTPUT_DIR = Path("data/prefecture")
TABLE = "io_tables._source.prefecture_sheets"
MAX_ROWS, MAX_COLUMNS = 110, 90  # 同じシートの右や下に別の表がある県があるので、取引基本表が入る範囲だけを読む
UNITS = {"千円": 0.001, "万円": 0.01, "百万円": 1.0, "100万円": 1.0}


@dataclass(frozen=True)
class Prefecture:
    code: str  # 都道府県コード
    name: str
    year: str
    classification: str
    sheet: str
    unit: str  # シートに単位が書かれていない表の単位
    url: str
    page_url: str
    license: str
    license_url: str  # 利用条件が書かれているページ


def prefectures() -> dict[str, Prefecture]:
    with LIST.open(encoding="utf-8", newline="") as f:
        return {row["code"]: Prefecture(**row) for row in csv.DictReader(f)}


def fetch_sheet(source: Prefecture, out: Path) -> list[dict]:
    """取引基本表のシートのセルを、1 行 = 1 セルで書く。"""
    import pyarrow as pa

    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "table.xlsx"
        pr = os.getenv("GITHUB_EVENT_NAME") == "pull_request"
        try:
            record = fetch_file(source.url, path, user_agent=USER_AGENT, timeout=120, **({"retries": 1} if pr else {}))
        except (TimeoutError, URLError) as error:
            if not pr or not isinstance(getattr(error, "reason", error), TimeoutError):
                raise
            from ci.previous import previous_sheet

            return previous_sheet(source, out)
        frame = pd.read_excel(path, sheet_name=source.sheet, header=None, dtype=object, nrows=MAX_ROWS)
    write_rows(
        (
            {"sheet": source.sheet, "row": i + 1, "col": j + 1, "value": str(value)}
            for i, line in enumerate(frame.iloc[:, :MAX_COLUMNS].itertuples(index=False))
            for j, value in enumerate(line)
            if not pd.isna(value)
        ),
        out,
        pa.schema([("sheet", pa.string()), ("row", pa.int32()), ("col", pa.int32()), ("value", pa.string())]),
    )
    return [{**record, "page_url": source.page_url}]


def read_sheets(codes: list[str]) -> tuple[dict[str, pd.DataFrame], dict[str, dict]]:
    """都道府県コードごとの (シート, 元のファイルの取得の記録)。"""
    with working_catalog("io_tables") as con:
        cells = con.execute(f'SELECT _unit, "row", col, value FROM {TABLE}').df()
        files = con.execute(
            "SELECT unit, url, page_url, sha256, bytes, media_type, CAST(retrieved_at AS VARCHAR) AS retrieved_at, etag, last_modified "
            "FROM io_tables._source._source_files WHERE contains(table_name, 'prefecture_sheets')"
        ).df()
    frames = {
        code: part.pivot(index="row", columns="col", values="value")
        .reindex(index=range(1, part["row"].max() + 1), columns=range(1, part["col"].max() + 1))
        .astype(object)
        for code, part in cells.groupby("_unit")
        if code in codes
    }
    return frames, {file.pop("unit"): file for file in files.to_dict("records")}


def text(value) -> str:
    """セルの文字。1.5e-05 のような書き方の数は、小数で書き直す。"""
    cell = norm(value)
    return f"{float(cell):.10f}" if re.fullmatch(r"-?[\d.]+[eE][-+]?\d+", cell) else cell


def clean(name: str) -> str:
    """部門の名前から、計算式の番号 (「県内需要合計3=1+2」「県内需要合計(C)=A+B」) と「内生部門(中間投入)計」のかっこを除く。"""
    return re.sub(r"(\d|\([A-I]\))(=[\dA-I+]+)?$", "", re.sub(r"^内生部門\(中間\w+\)計", "内生部門計", name))


def stitch(cells: list[list[str]]) -> list[list[str]]:
    """列部門が上下 2 段に分かれている表 (宮崎県) の下の段を、上の段の右につなげる。"""
    heads = [
        i for i, line in enumerate(cells[:-1])
        if sum(bool(CODE.match(a)) and bool(b) and not NUMBER.match(b) for a, b in zip(line[2:], cells[i + 1][2:])) >= 10
    ]
    if len(heads) != 2:
        return cells
    top, bottom = heads
    return [line + (cells[i + bottom - top][2:] if i >= top and i + bottom - top < len(cells) else []) for i, line in enumerate(cells[:bottom])]


def reshape(frame: pd.DataFrame) -> pd.DataFrame:
    """県ごとに違う見出しを、parse_matrix が読む「コードの行 → 名前の行 → 値の行」の形にそろえる。行の位置は変えない。"""
    cells = stitch([[text(v) for v in line] for line in frame.values.tolist()])
    width = max(map(len, cells))
    cells = [line + [""] * (width - len(line)) for line in cells]
    # 東京都の部門のコードは、行が A01、列が K01 (本社は B10 と L10)
    cells = [[re.sub(r"^[ABKL](\d\d)$", r"\1", v) for v in line] for line in cells]
    named = lambda i, j: any(v and not NUMBER.match(v) for v in (cells[k][j] for k in range(i + 1, min(i + 4, len(cells)))))  # noqa: E731
    head = max(range(min(30, len(cells))), key=lambda i: (sum(bool(CODE.match(cells[i][j])) and named(i, j) for j in range(2, width)), i))
    body = next(i for i in range(head + 1, len(cells)) if sum(bool(NUMBER.match(v)) for v in cells[i][2:]) >= 10)
    # 名前が何行かに分かれている見出し (北海道) を 1 行にまとめ、コードの行に名前がある列 (神奈川県) は、名前の行が空なら移す
    names = [clean("".join(cells[i][j] for i in range(head + 1, body))) for j in range(width)]
    codes = cells[head]
    cells[head + 1] = [n or (c if c and not CODE.match(c) else "") for n, c in zip(names, codes)]
    cells[head] = [c if CODE.match(c) else "" for c in codes]
    cells[head + 2 : body] = [[""] * width for _ in range(head + 2, body)]
    # 部門名と値の間の空の列 (富山県・北海道) を除く
    first = next(j for j in range(1, width) if CODE.match(cells[head][j]))
    empty = {j for j in range(first) if not any(line[j] for line in cells[body:])}
    cells = [[v for j, v in enumerate(line) if j not in empty] for line in cells]
    first -= len(empty)
    for line in cells[body:]:
        code, name = line[first - 2], line[first - 1]
        if not CODE.match(code):  # コードの列に名前がある行
            line[first - 2], line[first - 1] = "", clean(name if re.fullmatch(r"[A-Z]\d\d", code) else code or name)
        else:
            line[first - 1] = clean(name)
    return pd.DataFrame(cells, dtype=object)


def role(sectors: list[tuple[str, str]], pattern: str) -> str:
    """名前が pattern に合う部門のコード。"""
    return next(code for code, name in sectors if re.search(pattern, name))


def convert(source: Prefecture, frame: pd.DataFrame, sha256: str):
    """(表, 部門, 取引額, (投入係数, 逆行列係数, 部門ごとの係数)) を返す。"""
    unit = source.unit or next((u for u in UNITS if any(re.search(rf"単位[:：]?{u}", norm(v)) for v in frame.iloc[:12].values.ravel())), None)
    if not unit:
        raise SystemExit(f"{source.name}: 単位が読めない")
    rows, cols, data, lines, head = parse_matrix(reshape(frame))
    n = sector_count(rows, cols)
    if n is None:
        raise SystemExit(f"{source.name}: 行と列の内生部門が違う")
    tid = f"prefecture{source.code}_{source.year}_{n}"
    origin = {"source_sha256": sha256, "source_sheet": source.sheet}
    cells = {(r, c): round(v * UNITS[unit], 6) for r, c, v in data}
    get = lambda r, c: cells.get((r, c), 0.0)  # noqa: E731

    endo = [code for code, _ in rows[:n]]
    output_row, output_col = role(rows, "生産額$"), role(cols, "生産額$")
    tolerance = max(1.0, 3 * UNITS[unit])
    unbalanced = [r for r in endo if abs(get(r, output_col) - get(output_row, r)) > tolerance]
    if unbalanced:
        raise SystemExit(f"{source.name}: 行と列の生産額が合わない ({', '.join(unbalanced[:5])})")
    va_total = role(rows, "^粗付加価値部門計")
    order = [code for code, _ in rows]
    total_demand, domestic_demand = role(cols, "^需[要用]合計$"), role(cols, "^.内需[要用](合)?計$")
    coefficients = solve(
        tid, endo, order[order.index(role(rows, "^内生部門計$")) + 1 : order.index(va_total)], cells,
        output_row=output_row,
        va_total=va_total,
        compensation_row=role(rows, "^雇用者所得$"),
        consumption_col=role(cols, "^民間消費支出"),
        demand=[get(r, domestic_demand) for r in endo],
        imports=[get(r, total_demand) - get(r, output_col) for r in endo],
    )
    table = {
        "table_id": tid,
        "prefecture_code": source.code,
        "prefecture_name": source.name,
        "year": source.year,
        "classification": source.classification,
        "sector_count": n,
        "source_unit": unit,
        "source_url": source.url,
        "page_url": source.page_url,
        "license": source.license,
        "license_url": source.license_url,
        **origin,
    }
    sectors = [
        {"table_id": tid, "side": side, "position": k, "code": code, "name": name, **origin, "source_row": lines.get(code) if side == "row" else head}
        for side, seq in (("row", rows), ("col", cols))
        for k, (code, name) in enumerate(seq, 1)
    ]
    transactions = [{"table_id": tid, "row_code": r, "col_code": c, "value": v, **origin, "source_row": lines.get(r)} for (r, c), v in cells.items()]
    return table, sectors, transactions, coefficients


def download_prefectures(output_dir: Path = OUTPUT_DIR) -> None:
    sources = prefectures()
    # URL とシートが前回と同じ県は取得しない
    ingest(TABLE, {code: f"{s.url}#{s.sheet}" for code, s in sources.items()}, lambda code, out: fetch_sheet(sources[code], out),
           workers=6, batch=10, sample=len(sources), remove_missing=True,
           **({"max_failed": 0} if os.getenv("GITHUB_EVENT_NAME") == "pull_request" else {}))
    frames, files = read_sheets(list(sources))
    results = [convert(sources[code], frames[code], files[code]["sha256"]) for code in sorted(frames)]
    output_dir.mkdir(parents=True, exist_ok=True)
    write_csv(output_dir / "tables.csv", [r[0] for r in results])
    write_csv(output_dir / "source_files.csv", [files[code] for code in sorted(frames)])
    write_csv(output_dir / "sectors.csv", [x for r in results for x in r[1]])
    write_csv(output_dir / "transactions.csv", [x for r in results for x in r[2]])
    for i, name in enumerate(("input_coefficients", "leontief_inverse", "sector_multipliers")):
        write_csv(output_dir / f"{name}.csv", [x for r in results for x in r[3][i]])
    logger.info("  prefectures: %d / %d", len(results), len(sources))
