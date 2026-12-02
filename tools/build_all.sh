#!/bin/zsh
# 從 PDF 重新產生整個網站（圖片與網頁）。用法：zsh tools/build_all.sh
set -e
cd "$(dirname "$0")"

PDF="../JanetPai_portfolio2026.pdf"
SITE="../website"
W="_work"   # 中間檔案（可隨時刪除）

# 準備 Python 套件（第一次會自動安裝）
if [ ! -x .venv/bin/python ]; then
  python3 -m venv .venv
  .venv/bin/pip install -q -r requirements.txt
fi
PY() { .venv/bin/python -I "$@"; }

mkdir -p "$W/pages" "$W/hidden" "$W/sections" "$SITE/images"

# 去背工具（macOS 內建主體去背）
[ -x "$W/lift" ] || swiftc -O -o "$W/lift" lift.swift

echo "1/6 PDF 轉圖片"
(cd "$W/pages" && swift ../../1_render_pages.swift "../../$PDF" 1.5)

echo "2/6 裁出 Logo、封面、主圖、照片"
PY 2_extract_assets.py "$W/pages" "$SITE/images"

echo "3/6 取出被多餘頁尾蓋住的圖"
PY 3_extract_hidden.py "$PDF" "$W/hidden"

echo "4/6 依段落切開作品內容"
PY 4_split_sections.py "$W/pages" "$W/hidden" "$W/sections"

echo "5/6 排成「圖在上、文字在下」"
PY 5_case_layout.py "$W/sections" "$SITE/images" "$W/case_html.json"

echo "6/6 產生網頁"
PY 6_build_pages.py "$SITE" "$W/case_html.json"

echo "改用原始素材圖（website/images 裡已有的 png）"
zsh 7_replace_images.sh

echo "平面設計作品（首頁 Graphic 分頁與作品頁）"
zsh 8_graphic_pages.sh

echo "得獎作品（首頁 Award 分頁與作品頁）"
zsh 10_award_pages.sh

echo "AMS 差勤管理系統作品頁（首頁 UI 分頁與作品頁）"
PY 12_ams_page.py

echo "英文版（website/en/）與語言切換"
PY 11_english.py

echo "聯絡資料（tools/contact_info.py）"
PY 13_contact.py

echo "CSS／JS 加上版本號（避免瀏覽器沿用舊檔）"
zsh 9_cache_bust.sh

echo "完成！"
