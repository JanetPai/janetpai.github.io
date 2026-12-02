#!/bin/zsh
# 步驟 8：平面設計作品（首頁 Graphic 分頁與各作品頁）。依 2026 作品集 PDF 第 48～60 頁，圖片取自「作品集圖片_P7-60_去背PNG_完整版」。
# 只用 macOS 內建工具（sips、osascript、perl）。
# 用法：zsh tools/8_graphic_pages.sh [素材資料夾]
#   有給素材資料夾：重新產生 website/images/graphic-*.png，再產生網頁
#   沒給：只產生網頁（用已經存在的圖片；重新跑 6_build_pages.py 之後用）
set -e
cd "$(dirname "$0")"
SRC="$1"
SITE="../website"
IMG="$SITE/images"
TMP="_work/graphic"
mkdir -p "$TMP"

# 作品：網址名稱｜標題｜年份（空白=不顯示）｜副標（PDF 上的項目），項目之間用 / 分隔｜封面素材｜封面取法（center/top）｜主圖素材
PROJECTS=(
  "graphic-zou|嘉義縣-鄒遊季主視覺||主視覺設計/banner設計/LINE圖卡設計|P55-01|top|P55-01"
  "graphic-laijia|來嘉走走||Logo設計/紙本證書設計/插畫設計|P51-01|center|P49-01-Logo"
  "graphic-food-expo|嘉義縣美食展2025|2025|展場設計/贈品設計/紀念品設計|P52-01|center|P52-01"
  "graphic-astronaut|LINE原創市集-我是小小太空人||主視覺設計/logo設計/海報設計|P57-01|top|P57-01"
  "graphic-shinchan|蠟筆小新-路跑海報||主視覺設計/logo設計/海報設計|P58-01|center|P58-01"
  "graphic-frozen|冰雪奇緣-集章冊||集章冊編排|P60-02|center|P59-01"
)

# 內容區塊：網址名稱｜段落標題｜排法｜圖片
#   排法：pair=兩欄並排（手機一欄）、fig:寬度=置中單欄、full=滿版
#   圖片：素材名稱，可加 =小標題；加 ! 表示裁掉圖下方印的說明文字（已改用小標題），! 後可接數字＝說明上方空白的比例（預設 0.025）
SECTIONS=(
  "graphic-laijia|紙本證書|fig:1000|P50-01"
  "graphic-laijia|插畫設計|pair|P51-01 P51-02 P51-03 P51-04 P51-05 P51-06"
  "graphic-food-expo|贈品設計|pair|P53-01-贈品設計-山豬!=山豬鑰匙圈 P53-02-贈品設計-毛氈袋!=毛氈袋"
  "graphic-food-expo|紀念品設計|fig:1100|P54-01-行李束帶!0.006=行李束帶"
  "graphic-zou|LINE圖卡設計|pair|P56-01 P56-02"
  "graphic-zou|banner設計|full|P56-03 P56-04"
  "graphic-frozen|插畫設計|pair|P60-01 P60-02 P60-03 P60-04 P60-05 P60-06"
)

# 要遮掉的範圍：素材名稱 → 左 上 右 下（寬高的比例 0～1），用周圍底色蓋掉
typeset -A MASKS
MASKS=(
  P53-01-贈品設計-山豬 "0.58 0.529 0.93 0.667"   # 卡片背面的製造商、地址、電話、統一編號
)

px() { sips -g "pixel$2" "$1" | awk '/pixel/{print $2}'; }
find_src() {
  local f=$(find "$SRC" -name "$1.png" -not -path '*__MACOSX*' | head -1)
  [ -n "$f" ] || { echo "找不到素材：$1.png" >&2; exit 1; }
  echo "$f"
}
# 輸出圖片：最寬 $3 像素（不放大）
make_img() {
  local name=${1%%!*} gap=""; [[ $1 == *!* ]] && gap=${1#*!}
  local src=$(find_src "$name") out="$TMP/$2.png"
  if [ -n "${MASKS[$name]}" ]; then
    osascript -l JavaScript imgtool.js mask "$src" "$TMP/$2-masked.png" ${=MASKS[$name]} > /dev/null
    src="$TMP/$2-masked.png"
  fi
  if [[ $1 == *!* ]]; then
    osascript -l JavaScript imgtool.js dropcaption "$src" "$out" $gap > /dev/null
  else
    cp "$src" "$out"
  fi
  (( $(px "$out" Width) > $3 )) && sips --resampleWidth $3 "$out" > /dev/null
  cp "$out" "$IMG/$2.png"
  echo "$2.png  $(px "$out" Width)x$(px "$out" Height)"
}
img_tag() {  # 檔名 alt 額外屬性
  echo "<img src=\"../images/$1.png\" alt=\"$2\" width=\"$(px "$IMG/$1.png" Width)\" height=\"$(px "$IMG/$1.png" Height)\"$3>"
}

# ---------- 圖片 ----------
if [ -n "$SRC" ]; then
  for row in $PROJECTS; do
    IFS='|' read slug title year sub cover anchor hero <<< "$row"
    osascript -l JavaScript imgtool.js cover "$(find_src $cover)" "$IMG/$slug-cover.png" 900 $anchor > /dev/null
    echo "$slug-cover.png  900x900"
    make_img "$hero" "$slug-hero" 2560
  done
  typeset -A count
  for row in $SECTIONS; do
    IFS='|' read slug stitle layout items <<< "$row"
    case $layout in pair) max=1200 ;; full) max=2560 ;; fig:*) max=$(( ${layout#fig:} * 2 )) ;; esac
    for item in ${(s: :)items}; do
      count[$slug]=$(( ${count[$slug]:-0} + 1 ))
      make_img "${item%%=*}" "$slug-$(printf %02d ${count[$slug]})" $max
    done
  done
fi

# ---------- 作品頁 ----------
TEMPLATE="$SITE/chunlang/index.html"   # 沿用作品頁的頁首與頁尾
BACK='<a class="back" href="../#graphic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5M12 19l-7-7 7-7"/></svg>Back to Works</a>'
cards=()
for row in $PROJECTS; do
  IFS='|' read slug title year sub cover anchor hero <<< "$row"
  sub=${sub//\// | }
  pill=""; [ -n "$year" ] && pill="<span class=\"pill\">$year</span>"
  partners=""
  if [ "$slug" = graphic-laijia ]; then   # PDF 第 49 頁有合作單位 Logo，與 UI 的來嘉走走相同
    partners=$(perl -0ne 'print $1 if m{(      <div class="partners">.*?</div>\n)}s' "$SITE/laijia/index.html")
  fi
  body="    <section class=\"container\">
      $BACK
      <div class=\"project-head\">
        <div class=\"project-title\"><h1>$title</h1>$pill</div>
        <p class=\"project-sub\">$sub</p>
      </div>
${partners}      <div class=\"hero\">$(img_tag $slug-hero "$title" " data-zoom")</div>
    </section>"
  # 內容區塊
  n=0; cs=""
  for srow in $SECTIONS; do
    IFS='|' read s stitle layout items <<< "$srow"
    [ "$s" = "$slug" ] || continue
    cs+="<section class=\"cs\">
<h2 class=\"cs-title\">$stitle</h2>
"
    [ "$layout" = pair ] && cs+="<div class=\"cs-pair\">
"
    for item in ${(s: :)items}; do
      n=$(( n + 1 )); f="$slug-$(printf %02d $n)"; subt=""; [[ $item == *=* ]] && subt="${item#*=}"
      case $layout in
        pair)  dw=600;  cls="" ;;
        full)  dw=1280; cls=" full" ;;
        fig:*) dw=${layout#fig:}; cls="" ;;
      esac
      fig="<figure class=\"cs-fig$cls\">$(img_tag $f "$subt" " style=\"max-width:min(100%,${dw}px)\" loading=\"lazy\" decoding=\"async\" data-zoom")</figure>"
      if [ "$layout" = pair ]; then
        cs+="<div class=\"cs-item\">
${subt:+<h3 class=\"cs-sub\">$subt</h3>
}$fig
</div>
"
      else
        cs+="${subt:+<h3 class=\"cs-sub\" style=\"text-align:center\">$subt</h3>
}$fig
"
      fi
    done
    [ "$layout" = pair ] && cs+="</div>
"
    cs+="</section>
"
  done
  [ -n "$cs" ] && body+="
    <hr class=\"divider\">
    <section class=\"container\">
      <div class=\"case\">
${cs%$'\n'}
      </div>
    </section>"
  mkdir -p "$SITE/$slug"
  TITLE="$title" DESC="$sub" BODY="$body" perl -0ne '
    my ($head) = /\A(.*?<main>\n)/s; my ($foot) = /(  <\/main>.*)\z/s;
    for ($head) {
      s{<title>[^<]*</title>}{<title>$ENV{TITLE}（平面設計） | Janet Pai Portfolio</title>};
      s{(<meta (?:name="description"|property="og:description") content=")[^"]*}{$1$ENV{DESC}}g;
      s{(<meta property="og:title" content=")[^"]*}{$1$ENV{TITLE}（平面設計） | Janet Pai Portfolio};
    }
    print $head, $ENV{BODY}, "\n", $foot;' "$TEMPLATE" > "$SITE/$slug/index.html"
  # 首頁卡片
  cards+=("        <a class=\"card\" href=\"$slug/\">
          <div class=\"card-img\"><img src=\"images/$slug-cover.png\" alt=\"$title\" width=\"900\" height=\"900\"></div>
          <div class=\"card-title\"><h2>$title</h2>$pill</div>
          <p class=\"card-meta\">$sub</p>
        </a>")
done

# ---------- 首頁 Graphic 分頁 ----------
CARDS="${(pj:\n:)cards}" perl -0pi -e '
  s{(<div class="grid" role="tabpanel" id="panel-graphic"[^>]*>\n).*?(\n      </div>\n)(?=      <div class="grid"|    </section>)}{$1$ENV{CARDS}$2}s' "$SITE/index.html"
echo "平面作品頁與首頁已更新"
