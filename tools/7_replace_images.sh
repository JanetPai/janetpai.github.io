#!/bin/zsh
# 步驟 7：用原始素材（去背 PNG）取代從 PDF 擷取的圖片。只用 macOS 內建工具（sips、osascript、perl）。
# 用法：zsh tools/7_replace_images.sh [素材資料夾]
#   有給素材資料夾（「作品集圖片_P7-60_去背PNG_完整版.zip」解壓縮後的資料夾）：重新產生 website/images/*.png，再更新網頁
#   沒給：只更新網頁，改用已經存在的 png（重新跑 6_build_pages.py 之後用）
set -e
cd "$(dirname "$0")"
SRC="$1"
SITE="../website"
IMG="$SITE/images"
TMP="_work/replace"
mkdir -p "$TMP"

# 網站圖片名稱｜素材（多張用 + 合併成一張）｜處理方式｜新的 alt（- 表示不改）
#   處理方式：caption=裁掉圖下方的說明文字（網頁上已有同樣文字）；row=多張左右並排（預設由上而下）；unwrap=兩排 Logo 改成一排
MAP=(
  "laijia-hero|P07-01|-|-"
  "laijia-partners|P07-合作單位Logo|unwrap|-"
  "laijia-partners-m|P07-合作單位Logo|-|-"
  "laijia-cs-01|P08-組合|-|-"
  "laijia-cs-02|P09-組合|-|-"
  "laijia-cs-01-1|P08-01|-|-"
  "laijia-cs-01-2|P08-02|-|-"
  "laijia-cs-01-3|P08-03|-|-"
  "laijia-cs-02-1|P09-01|-|-"
  "laijia-cs-02-2|P09-02|-|-"
  "laijia-cs-03|P11-組合|-|-"
  "laijia-cs-04|P13-01-Emphasize|caption|-"
  "laijia-cs-05|P13-02-Emphasize|caption|-"
  "laijia-cs-06|P14-01-ValueProposition|-|-"
  "laijia-cs-07|P15-01-CompetitiveAudit|caption|-"
  "laijia-cs-08|P15-02-Userflow|caption|-"
  "laijia-cs-09|P16-01-Wireframe|-|-"
  "laijia-cs-10|P16-字體規範+P16-02-UI色彩規範|-|-"
  "laijia-cs-11|P17-01|-|-"
  "laijia-cs-12|P18-01|-|-"
  "wenwen-investor-hero|P19-01|-|-"
  "wenwen-investor-partners|P19-Logo|-|-"
  "wenwen-investor-cs-01|P20-組合|-|-"
  "wenwen-investor-cs-02|P22-組合|-|-"
  "wenwen-investor-cs-03|P23-01-流程圖|-|-"
  "wenwen-investor-cs-04|P24-字體規範+P24-01-UI色彩規範|row|-"
  "wenwen-investor-cs-05|P25-01|-|-"
  "wenwen-investor-cs-06|P26-01|-|-"
  "wenwen-investor-cs-07|P27-01|-|-"
  "wenwen-investor-cs-08|P28-01|-|-"
  "wenwen-investor-cs-09|P29-01|-|-"
  "jimao-hero|P30-01|-|-"
  "jimao-partners|P30-Logo|-|-"
  "jimao-cs-01|P32-組合|-|-"
  "jimao-cs-02|P33-組合|-|-"
  "jimao-cs-03|P34-01-流程圖|-|-"
  "jimao-cs-04|P35-02|-|-"
  "jimao-cs-05|P35-01|-|-"
  "jimao-cs-06|P36-01-Userflow|caption|-"
  "jimao-cs-07|P36-02-Wireframe|-|-"
  "jimao-cs-08|P37-01|-|-"
  "jimao-cs-09|P38-01|-|-"
  "wenwen-borrower-hero|P39-01|-|-"
  "wenwen-borrower-partners|P39-Logo|-|-"
  "wenwen-borrower-cs-01|P41-組合|-|-"
  "wenwen-borrower-cs-02|P42-組合|-|-"
  "wenwen-borrower-cs-03|P43-01|-|-"
  "chunlang-hero|P44-01|-|-"
  "chunlang-partners|P44-Logo|-|Spring Wave"
  "chunlang-cs-01|P46-組合|-|-"
  "chunlang-cs-02|P47-01|-|-"
)

# 組合圖在手機上改成單張、由上到下排列（電腦版維持組合圖）：組合圖｜單張圖:顯示寬度（full=滿版）
SPLITS=(
  "laijia-cs-01|laijia-cs-01-1:900 laijia-cs-01-2:900 laijia-cs-01-3:900"
  "laijia-cs-02|laijia-cs-02-1:900 laijia-cs-02-2:full"
)
for row in $SPLITS; do
  IFS='|' read name parts <<< "$row"
  figs=()
  for part in ${(s: :)parts}; do
    n=${part%%:*}; dw=${part##*:}
    if [ "$dw" = full ]; then cls=" full"; dw=1280; else cls=""; fi
    figs+=("<figure class=\"cs-fig$cls only-narrow\"><img src=\"../images/$n.png\" alt=\"\" width=\"0\" height=\"0\" style=\"max-width:min(100%,${dw}px)\" loading=\"lazy\" decoding=\"async\" data-zoom></figure>")
  done
  # 組合圖加上 only-wide，後面接手機用的單張圖；已經有單張圖的網頁就跳過（重複執行也安全）
  NAME="$name" FIGS="${(pj:\n:)figs}" perl -0pi -e '
    next if m{images/\Q$ENV{NAME}\E-1\.png};
    s{<figure class="cs-fig([^"]*)"><img src="\.\./images/\Q$ENV{NAME}\E\.(?:webp|png)"([^>]*)></figure>}
     {<figure class="cs-fig$1 only-wide"><img src="../images/$ENV{NAME}.png"$2></figure>\n$ENV{FIGS}}g' "$SITE"/*/index.html
done

# 網頁上的顯示寬度（style 裡的 max-width），用來決定輸出尺寸（2 倍，給高解析度螢幕）
display_width() {
  perl -ne 'print "$1\n" if m{images/'"$1"'\.(?:webp|png)"[^>]*max-width:min\(100%,(\d+)px\)}' "$SITE"/*/index.html | head -1
}

px() { sips -g "pixel$2" "$1" | awk '/pixel/{print $2}'; }

if [ -n "$SRC" ]; then
  for row in $MAP; do
    IFS='|' read name spec flag alt <<< "$row"
    files=()
    for part in ${(s:+:)spec}; do
      f=$(find "$SRC" -name "$part.png" -not -path '*__MACOSX*' | head -1)
      [ -n "$f" ] || { echo "找不到素材：$part.png"; exit 1; }
      files+=("$f")
    done
    out="$TMP/$name.png"
    if (( ${#files} > 1 )); then
      osascript -l JavaScript imgtool.js $([ "$flag" = row ] && echo row || echo stack) "$out" "${files[@]}" > /dev/null
    elif [ "$flag" = caption ]; then
      osascript -l JavaScript imgtool.js dropcaption "${files[1]}" "$out" > /dev/null
    elif [ "$flag" = unwrap ]; then
      osascript -l JavaScript imgtool.js unwrap "${files[1]}" "$out" > /dev/null
    else
      cp "${files[1]}" "$out"
    fi
    # 輸出尺寸：Logo 高度 4 倍（網頁上 29px）、其他為顯示寬度的 2 倍、主圖最寬 2560
    if [[ $name == *-partners ]]; then
      (( $(px "$out" Height) > 116 )) && sips --resampleHeight 116 "$out" > /dev/null
    else
      dw=$(display_width "$name"); max=$(( ${dw:-1280} * 2 ))
      (( $(px "$out" Width) > max )) && sips --resampleWidth $max "$out" > /dev/null
    fi
    cp "$out" "$IMG/$name.png"
    echo "$name.png  $(px "$out" Width)x$(px "$out" Height)"
  done
fi

# 繼茂（GMORS）Logo：素材包的 P30-Logo 是兩個疊在一起的版本，改用設計師提供的 SVG（tools/source/gmors/）。
# SVG 是 40 週年版（含標語與 40 週年標誌），只取左上的 GMORS 字標；高度 116（網頁上 29px 的 4 倍）
GMORS="source/gmors/gmors-logo.svg"
if [ -f "$GMORS" ]; then
  osascript -l JavaScript svg2png.js "$GMORS" "$TMP/gmors-full.png" 464 > /dev/null
  osascript -l JavaScript imgtool.js crop "$TMP/gmors-full.png" "$IMG/jimao-partners.png" 0 0 1446 282 > /dev/null
  sips --resampleHeight 116 "$IMG/jimao-partners.png" > /dev/null
fi

# 來嘉走走的合作單位 Logo 一整排太寬：手機改用原本上下兩排的版本（laijia-partners-m）
if [ -f "$IMG/laijia-partners-m.png" ]; then
  W=$(px "$IMG/laijia-partners-m.png" Width) H=$(px "$IMG/laijia-partners-m.png" Height) perl -0pi -e '
    next if m{laijia-partners-m\.png};
    s{(<img src="\.\./images/laijia-partners\.(?:webp|png)"[^>]*>)}
     {<picture><source media="(max-width: 720px)" srcset="../images/laijia-partners-m.png" width="$ENV{W}" height="$ENV{H}">$1</picture>}' "$SITE"/laijia/index.html
fi

# 更新網頁：有 png 的就改用 png，並更新寬高與 alt
for row in $MAP; do
  IFS='|' read name spec flag alt <<< "$row"
  [ -f "$IMG/$name.png" ] || continue
  w=$(px "$IMG/$name.png" Width); h=$(px "$IMG/$name.png" Height)
  NAME="$name" W="$w" H="$h" ALT="$alt" perl -pi -e '
    s{(images/)\Q$ENV{NAME}\E\.(?:webp|png)"( alt=")([^"]*)(" width=")\d+(" height=")\d+}
     {$1$ENV{NAME}.png"$2@{[$ENV{ALT} eq "-" ? $3 : $ENV{ALT}]}${4}$ENV{W}${5}$ENV{H}}g' "$SITE"/*/index.html
done
echo "網頁已更新"

# 清掉已被 png 取代、網頁不再使用的 webp（前面的步驟產生網頁時還需要它們量尺寸，所以放在最後刪）
for f in "$IMG"/*.webp; do
  grep -qF "images/${f:t}" "$SITE"/index.html "$SITE"/*/index.html || rm "$f"
done
