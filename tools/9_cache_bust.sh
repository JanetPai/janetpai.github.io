#!/bin/zsh
# 步驟 9：在所有網頁引用 CSS／JS 的地方加上版本號（檔案內容的雜湊），
# 檔案一改版本號就變，瀏覽器（包含手機）會自動抓新檔，不會沿用舊的快取。
# 用法：zsh tools/9_cache_bust.sh（每次改完 website/assets 裡的檔案後執行）
set -e
cd "$(dirname "$0")"
SITE="../website"
for f in "$SITE"/assets/*.(css|js); do
  name=${f:t}
  v=$(md5 -q "$f" | cut -c1-8)
  NAME="$name" V="$v" perl -pi -e 's{(assets/\Q$ENV{NAME}\E)(?:\?v=\w+)?"}{$1?v=$ENV{V}"}g' "$SITE"/index.html "$SITE"/*/index.html "$SITE"/en/*/index.html
  echo "$name?v=$v"
done
