# 步驟 13：把 tools/contact_info.py 的聯絡資料套用到所有頁面（中文版與英文版的 Contact 頁、每一頁的 footer）。
# 用法：python3 tools/13_contact.py（11_english.py 之後、9_cache_bust.sh 之前執行；重複執行也安全）
# 測試用：python3 tools/13_contact.py 網站資料夾 設定檔.py
import glob, html, importlib.util, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "website")
CONF = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "contact_info.py")
spec = importlib.util.spec_from_file_location("contact_info", CONF)
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)

esc = lambda s: html.escape(s.strip(), quote=True)
email, phone, line = C.EMAIL.strip(), C.PHONE.strip(), C.LINE.strip()
socials = {"Facebook": C.FACEBOOK.strip(), "Twitter": C.TWITTER.strip(), "Instagram": C.INSTAGRAM.strip()}

# 每一項的顯示方式：有資料 → 連結或文字；沒有 → 待補上
LINKS = {
    "email": f'<a href="mailto:{esc(email)}">{esc(email)}</a>' if email else "",
    "phone": f'<a href="tel:{re.sub(r"[^0-9+]", "", phone)}">{esc(phone)}</a>' if phone else "",
    "line": esc(line),
}
ANY = r'(?:<span class="pending">[^<]*</span>|<a [^>]*>[^<]*</a>|[^<]*)'   # 目前的內容（待補上、連結或文字）


def apply(page):
    s = open(page, encoding="utf-8").read()
    en = '<html lang="en">' in s
    pending = "Coming soon" if en else "待補上"
    ph = lambda key: LINKS[key] or f'<span class="pending">{pending}</span>'

    # footer：電話、Email
    s = re.sub(r'(<li>(?:電話：|Phone: ))' + ANY + '(</li>)', lambda m: m.group(1) + ph("phone") + m.group(2), s)
    s = re.sub(r'(<li>(?:Email：|Email: ))' + ANY + '(</li>)', lambda m: m.group(1) + ph("email") + m.group(2), s)

    # Contact 頁：Email、Phone、LINE
    for label, key in (("Email", "email"), ("Phone", "phone"), ("LINE", "line")):
        val = f"<p>{LINKS[key]}</p>" if LINKS[key] else f'<p class="pending">{pending}</p>'
        s = re.sub(r'(<span class="label">' + label + r'</span>)<p[^>]*>.*?</p>', lambda m: m.group(1) + val, s)

    # footer 社群圖示：有網址 → 可點的連結；沒有 → 只是圖示
    def icon(m):
        name, svg = m.group(1), m.group(2)
        url = socials[name]
        if url:
            return f'<a class="icon" href="{esc(url)}" target="_blank" rel="noopener" aria-label="{name}">{svg}</a>'
        return f'<span class="icon" aria-label="{name}">{svg}</span>'
    s = re.sub(r'<(?:span|a) class="icon"[^>]*aria-label="(Facebook|Twitter|Instagram)">(<svg.*?</svg>)</(?:span|a)>', icon, s, flags=re.S)
    title = "Social links coming soon" if en else "社群連結待補上"
    s = re.sub(r'<div class="social"[^>]*>', '<div class="social">' if any(socials.values()) else f'<div class="social" title="{title}">', s)

    open(page, "w", encoding="utf-8").write(s)


pages = glob.glob(os.path.join(SITE, "**", "index.html"), recursive=True)
for p in pages:
    apply(p)
filled = [k for k, v in (("Email", email), ("Phone", phone), ("LINE", line)) if v] + [k for k, v in socials.items() if v]
print(f"已更新 {len(pages)} 頁；已填寫：{'、'.join(filled) if filled else '（全部留空，顯示待補上）'}")
