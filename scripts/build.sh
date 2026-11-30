#!/usr/bin/env bash
# 配布元から自動で取得できないファイルは data/assets に置く。fdl push がリポジトリに無いものを assets/<sha256> に上げる
mkdir -p data/assets
export FDL_ASSETS="${FDL_ASSETS:-$PWD/data/assets}"
exec "$(dirname "$0")/../shared/scripts/build-fdl.sh" "$@"
