# 步驟 11：產生英文版網站（website/en/），並在中英文每一頁的頁首加上語言切換。
# 中文頁是原稿；英文頁由中文頁複製後，依 tools/i18n_en.py 的對照表把文字換成英文。
# 用法：python3 tools/11_english.py（產生完中文網頁之後、9_cache_bust.sh 之前執行）
# 有中文沒有對應的英文時，會列出那些文字並停止，請到 i18n_en.py 補上翻譯後再執行。
import os, re, shutil, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from i18n_en import EN

SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "website")
OUT = os.path.join(SITE, "en")
CJK = re.compile(r"[㐀-鿿　-〿＀-￯]")
SWITCH = re.compile(r'\s*<a class="lang-switch"[^>]*>[^<]*</a>')


def pages():
    """中文頁：首頁（slug 為空）與各子頁。"""
    yield "", os.path.join(SITE, "index.html")
    for name in sorted(os.listdir(SITE)):
        f = os.path.join(SITE, name, "index.html")
        if name != "en" and os.path.isfile(f):
            yield name, f


def add_switch(html, href, label, lang, title):
    """頁首導覽列最後加上切換到另一個語言的連結（重複執行會先拿掉舊的）。"""
    html = SWITCH.sub("", html)
    link = f'<a class="lang-switch" href="{href}" hreflang="{lang}" lang="{lang}" title="{title}">{label}</a>'
    return re.sub(r'(<header class="site-header">.*?<nav class="nav">.*?)(\n\s*</nav>)',
                  lambda m: m.group(1) + "\n        " + link + m.group(2), html, count=1, flags=re.S)


missing = set()


def tr(text):
    key = text.strip()
    if not CJK.search(key):
        return text
    if key not in EN:
        missing.add(key)
        return text
    lead, trail = text[: len(text) - len(text.lstrip())], text[len(text.rstrip()):]
    return lead + EN[key] + trail


def to_english(html):
    html = html.replace('<html lang="zh-Hant">', '<html lang="en">')
    # 英文頁多一層資料夾：圖片與 CSS/JS 的路徑多加一個 ../（作品頁之間的連結不變，留在英文版裡）
    html = re.sub(r'((?:src|href|srcset)=")((?:\.\./)*)(images/|assets/)', r"\1../\2\3", html)
    html = re.sub(r'((?:alt|content|aria-label|title)=")([^"]*)(")',
                  lambda m: m.group(1) + tr(m.group(2)) + m.group(3), html)
    html = re.sub(r">([^<>]+)<", lambda m: ">" + tr(m.group(1)) + "<", html)
    return html


if os.path.isdir(OUT):
    shutil.rmtree(OUT)
for slug, f in pages():
    html = open(f, encoding="utf-8").read()
    depth = "../" if slug else ""
    # 中文頁 → 英文頁的連結；英文頁 → 中文頁的連結
    zh = add_switch(html, f"{depth}en/{slug + '/' if slug else ''}", "EN", "en", "English")
    open(f, "w", encoding="utf-8").write(zh)
    en = to_english(SWITCH.sub("", html))
    en = add_switch(en, f"../{depth}{slug + '/' if slug else ''}", "中文", "zh-Hant", "中文版")
    dest = os.path.join(OUT, slug, "index.html")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, "w", encoding="utf-8").write(en)
    print("en/" + (slug + "/" if slug else ""))

if missing:
    print("\n以下中文在 tools/i18n_en.py 沒有英文翻譯，請補上：", file=sys.stderr)
    for m in sorted(missing):
        print("  " + m, file=sys.stderr)
    sys.exit(1)
print("英文版已產生（website/en/）")
