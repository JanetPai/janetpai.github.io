#!/bin/zsh
# 步驟 10：得獎作品（首頁 Award 分頁與各作品頁）。
# 來源圖在 tools/source/award/（作品集內頁截圖；第一張的設計者照片與姓名已遮掉，不放個資）。
# 之後有更清楚的圖，換掉來源圖並調整下方的裁切範圍即可。只用 macOS 內建工具（sips、osascript、perl）。
# 用法：zsh tools/10_award_pages.sh
set -e
cd "$(dirname "$0")"
SITE="../website"
IMG="$SITE/images"
SRC="source/award"

# 作品：網址名稱｜標題｜年份｜獎項｜來源圖｜獎項 Logo 範圍｜主圖範圍｜內容圖範圍（範圍為像素：x y 寬 高）
AWARDS=(
  "award-emergency-island|Emergency Island|2013|2013紅點入圍|emergency-island.png|410 150 120 180|1110 90 890 1290|29 567 880 146"
  "award-butterfly-light|蝶中蝶LIGHT|2014|2014新一代工藝設計 佳作|butterfly-light.png|385 165 180 160|1060 76 932 1318|40 584 870 393"
)
# 說明文字：網址名稱｜用途｜使用對象｜材質｜設計心得（段落之間用 / 分隔）
TEXTS=(
  "award-emergency-island|以往海上災難，由於海浪洶湧，救難人員難以看見遇難人民。因此設計小背包式的個人救難艇背包，以大型的面積紅色救難艇增加救援機會|海上活動人員、觀光客|充氣氣墊、海上渲染劑、雷射光|此案為大學競賽課程設計案。很幸運地入圍了紅點設計獎。與當時的同學們組了設計小隊，一同從尋找議題、找到適合發展的項目，進而解決討論及解決問題真的是很寶貴的經驗"
  "award-butterfly-light|燈飾設計。欲讓觀看者有驚奇的感覺，因為本燈飾設計為走近、走遠就會有不同的效果/在藝術方面，由於現代人生活忙碌，欲透過本設計達到藝術治療效果|一般消費者、藝術治療需求者|銅、塑膠片、燈泡、鐵鍊|運用錯視手法（scanimation），結合當觀者移動，圖案便也會有所變化的圖型以及與錯視圖案相輔相成之條狀紋的籠子/蝶中蝶透過翅膀的拍動，來做為錯視手法的中心。因此只要經過燈飾，就可以發現蝴蝶似飛舞的變化"
)

px() { sips -g "pixel$2" "$1" | awk '/pixel/{print $2}'; }
img_tag() {  # 檔名 alt 額外屬性
  echo "<img src=\"../images/$1.png\" alt=\"$2\" width=\"$(px "$IMG/$1.png" Width)\" height=\"$(px "$IMG/$1.png" Height)\"$3>"
}
crop() { osascript -l JavaScript imgtool.js crop "$SRC/$1" "$IMG/$2.png" ${=3} > /dev/null; }

TEMPLATE="$SITE/chunlang/index.html"   # 沿用作品頁的頁首與頁尾
BACK='<a class="back" href="../#award"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5M12 19l-7-7 7-7"/></svg>Back to Works</a>'
cards=()
for row in $AWARDS; do
  IFS='|' read slug title year award src logo hero extra <<< "$row"
  # 圖片
  crop "$src" "$slug-logo" "$logo"
  crop "$src" "$slug-hero" "$hero"
  crop "$src" "$slug-01" "$extra"
  osascript -l JavaScript imgtool.js cover "$IMG/$slug-hero.png" "$IMG/$slug-cover.png" 900 > /dev/null
  # 文字
  trow=${(M)TEXTS:#$slug\|*}
  IFS='|' read _ use target material notes <<< "$trow"
  use=${use//\//<br>}
  about=""
  for para in ${(s:/:)notes}; do about+="
          <p>$para</p>"; done
  body="    <section class=\"container\">
      $BACK
      <div class=\"project-head\">
        <div class=\"project-title\"><h1>$title</h1><span class=\"pill\">$year</span></div>
        <p class=\"project-sub\">$award</p>
      </div>
      <div class=\"partners\">
        <span class=\"label\">獎項</span>
        $(img_tag $slug-logo "$award" " class=\"award-logo\"")
      </div>
      <div class=\"hero\">$(img_tag $slug-hero "$title" " data-zoom")</div>
    </section>
    <hr class=\"divider\">
    <section class=\"container\">
      <div class=\"project-info\">
        <div class=\"meta\">
          <dl>
            <div><dt>用途</dt><dd>$use</dd></div>
            <div><dt>使用對象</dt><dd>$target</dd></div>
            <div><dt>材質</dt><dd>$material</dd></div>
          </dl>
        </div>
        <div class=\"about-project\">
          <h2>設計心得</h2>$about
        </div>
      </div>
    </section>
    <section class=\"container\">
      <div class=\"case\">
<section class=\"cs\">
<figure class=\"cs-fig\">$(img_tag $slug-01 "$title" " style=\"max-width:min(100%,$(px "$IMG/$slug-01.png" Width)px)\" loading=\"lazy\" decoding=\"async\" data-zoom")</figure>
</section>
      </div>
    </section>"
  mkdir -p "$SITE/$slug"
  TITLE="$title" DESC="$award" BODY="$body" perl -0ne '
    my ($head) = /\A(.*?<main>\n)/s; my ($foot) = /(  <\/main>.*)\z/s;
    for ($head) {
      s{<title>[^<]*</title>}{<title>$ENV{TITLE}（得獎作品） | Janet Pai Portfolio</title>};
      s{(<meta (?:name="description"|property="og:description") content=")[^"]*}{$1$ENV{DESC}}g;
      s{(<meta property="og:title" content=")[^"]*}{$1$ENV{TITLE}（得獎作品） | Janet Pai Portfolio};
    }
    print $head, $ENV{BODY}, "\n", $foot;' "$TEMPLATE" > "$SITE/$slug/index.html"
  echo "$slug/"
  cards+=("        <a class=\"card\" href=\"$slug/\">
          <div class=\"card-img\"><img src=\"images/$slug-cover.png\" alt=\"$title\" width=\"900\" height=\"900\"></div>
          <div class=\"card-title\"><h2>$title</h2><span class=\"pill\">$year</span></div>
          <p class=\"card-meta\">$award</p>
        </a>")
done

# ---------- 首頁 Award 分頁 ----------
CARDS="${(pj:\n:)cards}" perl -0pi -e '
  s{(<div class="grid" role="tabpanel" id="panel-award"[^>]*>\n).*?(\n      </div>\n)(?=      <div class="grid"|    </section>)}{$1$ENV{CARDS}$2}s' "$SITE/index.html"
echo "得獎作品頁與首頁已更新"
