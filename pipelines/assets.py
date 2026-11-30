"""配布元から自動で取得できないファイルを、このデータセットのアセットとして持つ。

経済産業省のサイトと OECD の配布サーバーはプログラムからの取得を受け付けない。
そこで配布されているファイルをそのまま FDL のアセット (assets/<sha256>) に入れ、
ビルドはデータセットのリポジトリから名前で取得する。

- pipelines/assets.csv: アセットにしたファイルの元の URL・sha256・取り込んだ日時
- data/assets/<sha256>.<拡張子>: 手元のファイル。build-fdl.sh の FDL_ASSETS がこのフォルダを指し、
  fdl push がリポジトリに無いものだけをアップロードする
- 手元に無いファイルは <FDL_REMOTE>assets/<sha256> から取得し、sha256 を確認してから使う

新しいファイルを入れる手順は README.md の「アセットにするファイルを追加する」にある。
"""

import csv
import hashlib
import logging
import os
from pathlib import Path

from shared.fetch import download

logger = logging.getLogger("pipelines")

LIST = Path(__file__).with_name("assets.csv")
ASSETS_DIR = Path("data/assets")
REMOTE = os.environ.get("FDL_REMOTE", "https://data.queria.io/datasets/queria/io_tables/")
USER_AGENT = "dataset-io-tables (+https://github.com/queria-io/dataset-io-tables)"
MEDIA_TYPES = {
    ".xls": "application/vnd.ms-excel",
    ".xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    ".zip": "application/zip",
}


def held() -> dict[str, dict]:
    """assets.csv を元の URL ごとに返す。"""
    with LIST.open(encoding="utf-8", newline="") as f:
        return {row["url"]: row for row in csv.DictReader(f)}


def sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as f:
        while block := f.read(1 << 20):
            digest.update(block)
    return digest.hexdigest()


def asset_path(url: str, sha256: str) -> Path:
    return ASSETS_DIR / f"{sha256}{Path(url).suffix.lower()}"


def fetch_asset(url: str, row: dict) -> tuple[Path, dict]:
    """アセットにしたファイルのパスと source_file の 1 行を返す。手元に無ければリポジトリから取得する。"""
    sha256 = row["sha256"]
    path = asset_path(url, sha256)
    downloaded = not path.exists()
    if downloaded:
        source = f"{REMOTE.rstrip('/')}/assets/{sha256}"
        logger.info("  %s", source)
        # scripts/build.sh を通さない実行 (Build のワークフロー) では data/assets がまだ無い
        path.parent.mkdir(parents=True, exist_ok=True)
        download(source, path, user_agent=USER_AGENT, timeout=600)
    if sha256_of(path) != sha256:
        # 手で置いたファイルは消さない (ブラウザでダウンロードし直すのは手間がかかる)
        if downloaded:
            path.unlink()
        raise SystemExit(f"{url}: {path} の中身が sha256 と合わない")
    record = {
        "url": url,
        "sha256": sha256,
        "bytes": path.stat().st_size,
        "media_type": MEDIA_TYPES[path.suffix],
        "retrieved_at": row["retrieved_at"],
        "etag": None,
        "last_modified": None,
        "asset_sha256": sha256,
    }
    return path, record
