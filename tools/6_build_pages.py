"""步驟 6：產生所有網頁（首頁、作品頁、About、Contact）。文字內容都在這個檔案裡。
用法：python 6_build_pages.py <website 資料夾> <case_html.json>"""
import os, sys, json
from PIL import Image

ROOT = sys.argv[1]
IMG = os.path.join(ROOT, "images")
CASE_HTML = json.load(open(sys.argv[2], encoding="utf-8"))

ROLE = "UX Researcher | UX Designer | UI Designer | Graphic Designer"
LAIJIA_ABOUT = ["與嘉義縣文觀局合作、健行筆記和黃阿瑪的後宮生活合作的健行登山活動頁"]
BIO = [
    "於2014年開始從事UI設計工作，迄今從事超過十年以上；任職期間獨立負責許多APP專案規劃與UI/UX設計，主要服務客戶有全家便利商店、裕隆汽車、工研院、遊戲橘子…等國內知名品牌，其心思細膩、設計風格獨特且切合品牌形象，深得客戶信任。",
    "由於多年經歷跨足開發代工產業、研發與產品設計領域，優秀的設計能力與跨技術、部門及公司協調溝通是其身為APP設計師最具競爭力的強項，能同時達成「用戶體驗與開發順暢」的雙向目標，降低從企劃、設計執行到開發階段中，常見的跨部門對立問題。",
    "除此之外，更主動精進相關技能，從以AI做為主要工具，多方嘗試各項設計工具、流程的導入評估，旨在精進設計品質與產出效率。",
]

PROJECTS = [
    dict(slug="laijia", title="來嘉走走", year="2024", tag="UI Design | Web",
         sub="與嘉義縣文觀局合作、健行筆記和黃阿瑪的後宮生活合作的健行登山活動頁",
         partners="嘉義縣政府、嘉義縣文化觀光局、健行筆記、黃阿瑪的後宮生活",
         meta=[("角色", ROLE), ("團隊", "6 人"), ("時程", "團隊總時程 6 週 | UX 執行 3 週 | UI執行 2 週"),
               ("目的", "打造一個踐行者友善的活動網站")],
         about=LAIJIA_ABOUT),
    dict(slug="jimao", title="繼茂橡膠2025新版", year="2025", tag="UI Design | APP",
         sub="提供繼茂橡膠公司的業務們進行客戶拜訪，並使其主管們可以追蹤最新消息",
         partners="繼茂橡膠 GMORS",
         meta=[("角色", ROLE), ("團隊", "9 人"), ("目的", "將橡膠業務為使用對象的CRM APP做更新改版"),
               ("專案類型", "CRM APP")],
         about=LAIJIA_ABOUT),
    dict(slug="wenwen-investor", title="穩穩信用-投資人", year="2023", tag="UI Design | APP",
         sub="P2P的投資APP", partners="OK",
         meta=[("角色", ROLE), ("團隊", "9 人"),
               ("目的", "「讓新手也能輕鬆上手的投資體驗」<br>為核心理念打造的 P2P 投資 APP"),
               ("專案類型", "FinTech / 投資平台")],
         about=LAIJIA_ABOUT),
    dict(slug="wenwen-borrower", title="穩穩信用-借款人", year="2023", tag="UI Design | APP",
         sub="P2P的投資APP", partners="OK",
         meta=[("角色", ROLE), ("目的", "打造借款人輕鬆借款的好工具：<br>借貸試算容易、還款內容一目瞭然等"),
               ("專案類型", "FinTech / 投資平台")],
         about=LAIJIA_ABOUT),
    dict(slug="chunlang", title="春浪", year="2023", tag="UI Design | APP",
         sub="P2P的投資APP", partners="Spring Wave",
         meta=[("角色", ROLE), ("目的", "方便觀看藝人的表演時刻表<br>以及表演舞台的APP")],
         about=[]),
]

# 春浪的內容圖（PDF 第 6 頁沒有，依 2026 作品集 PDF 第 46～47 頁；圖由 7_replace_images.sh 產生）
EXTRA_CASE = {
    "chunlang": """<section class="cs">
<figure class="cs-fig"><img src="../images/chunlang-cs-01.png" alt="" width="1200" height="1627" style="max-width:min(100%,600px)" loading="lazy" decoding="async" data-zoom></figure>
<div class="cs-text"><h3>發想背景</h3>
<p>以操作的使用優先順序，設計畫面的亮點及使用順序。<br>像是該次春浪的主視覺 → 購票 → 表演日期 → 舞台 → 表演藝人</p></div>
</section>
<section class="cs">
<figure class="cs-fig full"><img src="../images/chunlang-cs-02.png" alt="" width="2560" height="1440" style="max-width:min(100%,1280px)" loading="lazy" decoding="async" data-zoom></figure>
</section>""",
}


def size(name):
    w, h = Image.open(os.path.join(IMG, name)).size
    return w, h


# 社群圖示（照 PDF：Facebook、Twitter、Instagram），之後有帳號再加上連結
SOCIAL = "\n          ".join([
    '<span class="icon" aria-label="Facebook"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M14 8V6.2c0-.8.2-1.2 1.4-1.2H17V2h-2.6C11.5 2 10.5 3.5 10.5 6v2H8v3h2.5v11H14V11h2.6l.4-3z"/></svg></span>',
    '<span class="icon" aria-label="Twitter"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M23 4.6a9 9 0 0 1-2.6.7 4.5 4.5 0 0 0 2-2.5 9 9 0 0 1-2.9 1.1A4.5 4.5 0 0 0 11.8 8 12.8 12.8 0 0 1 2.5 3.3a4.5 4.5 0 0 0 1.4 6 4.5 4.5 0 0 1-2-.6v.1a4.5 4.5 0 0 0 3.6 4.4 4.5 4.5 0 0 1-2 .1 4.5 4.5 0 0 0 4.2 3.1A9 9 0 0 1 1 18.3 12.8 12.8 0 0 0 7.9 20.3c8.3 0 12.8-6.9 12.8-12.8v-.6A9 9 0 0 0 23 4.6z"/></svg></span>',
    '<span class="icon" aria-label="Instagram"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg></span>',
])


def footer_works(up):
    return "\n        ".join(f'<a href="{up}{p["slug"]}/">{p["title"]}</a>' for p in PROJECTS)


def page(title, desc, active, body, depth):
    up = "../" * depth
    def nav_link(key, href, label):
        cls = ' class="active"' if key == active else ""
        return f'<a href="{up}{href}"{cls}>{label}</a>'
    nav = "\n        ".join([nav_link("works", "", "Works"), nav_link("about", "about/", "About"),
                            nav_link("contact", "contact/", "Contact")])
    return f"""<!doctype html>
<html lang="zh-Hant">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <link rel="icon" type="image/png" href="{up}images/favicon.png">
  <link rel="apple-touch-icon" href="{up}images/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Noto+Sans+TC:wght@400;500;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{up}assets/style.css">
</head>
<body>
  <header class="site-header">
    <div class="container">
      <a class="brand" href="{up}"><img src="{up}images/logo.webp" alt=""><b>Janet Pai</b><span>Portfolio</span></a>
      <nav class="nav">
        {nav}
      </nav>
    </div>
  </header>

  <main>
{body}
  </main>

  <footer class="site-footer">
    <div class="container footer-main">
      <a class="brand footer-brand" href="{up}"><img src="{up}images/logo.webp" alt=""><b>Janet Pai</b><span>Portfolio</span></a>
      <div class="footer-about">
        <p>Hello，我是 Janet，UI 經驗逾 10 年的設計師，<br>擅長把複雜步驟變簡單，打造貼近人心的使用體驗。</p>
        <ul class="footer-contact">
          <li>電話：<span class="pending">待補上</span></li>
          <li>Email：<span class="pending">待補上</span></li>
        </ul>
        <div class="social" title="社群連結待補上">
          {SOCIAL}
        </div>
      </div>
      <div class="footer-col">
        <h3>Works</h3>
        {footer_works(up)}
      </div>
      <div class="footer-col">
        <h3>Explore</h3>
        <a href="{up}about/">About</a>
        <a href="{up}contact/">Contact</a>
      </div>
    </div>
    <div class="footer-bottom">
      <div class="container">
        <small>&reg;2026 Janet Pai. All rights reserved.</small>
        <nav class="nav">
        {nav}
        </nav>
      </div>
    </div>
  </footer>
  <script src="{up}assets/lightbox.js" defer></script>
</body>
</html>
"""


BACK = """      <a class="back" href="{up}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5M12 19l-7-7 7-7"/></svg>Back to Works</a>"""


def write(path, html):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)


# ---------- 首頁 ----------
cards = []
for p in PROJECTS:
    cards.append(f"""        <a class="card" href="{p['slug']}/">
          <div class="card-img"><img src="images/cover-{p['slug']}.webp" alt="{p['title']}" width="900" height="900"></div>
          <div class="card-title"><h2>{p['title']}</h2><span class="pill">{p['year']}</span></div>
          <p class="card-meta">{p['tag']}</p>
        </a>""")
# 第 6 張：預留給之後的新作品
cards.append("""        <div class="card empty" aria-hidden="true">
          <div class="card-img">Coming Soon</div>
          <div class="card-title"><h2>新作品即將推出</h2></div>
          <p class="card-meta">&nbsp;</p>
        </div>""")
home = f"""    <section class="container intro">
      <h1>Hello, there</h1>
      <p>我是Janet，一名UI設計師。<br>UI 經驗逾 10 年，追求感性科技與人性設計的設計思考<br>是一名擅長把複雜步驟變簡單的設計師</p>
    </section>
    <section class="container">
      <div class="tabs" role="tablist" aria-label="作品分類">
        <button class="tab" type="button" role="tab" id="tab-ui" aria-controls="panel-ui" aria-selected="true"><svg class="tab-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M9 9v11"/></svg>UI</button>
        <button class="tab" type="button" role="tab" id="tab-graphic" aria-controls="panel-graphic" aria-selected="false" tabindex="-1"><svg class="tab-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 2C6.5 2 2 6.5 2 12s4.5 10 10 10c.93 0 1.65-.75 1.65-1.69 0-.44-.18-.84-.44-1.13-.29-.29-.44-.65-.44-1.13a1.64 1.64 0 0 1 1.67-1.67h2c3.05 0 5.56-2.5 5.56-5.55C21.97 6.01 17.46 2 12 2z"/><circle cx="13.5" cy="6.5" r="1" fill="currentColor"/><circle cx="17.5" cy="10.5" r="1" fill="currentColor"/><circle cx="8.5" cy="7.5" r="1" fill="currentColor"/><circle cx="6.5" cy="12.5" r="1" fill="currentColor"/></svg>Graphic</button>
        <button class="tab" type="button" role="tab" id="tab-award" aria-controls="panel-award" aria-selected="false" tabindex="-1"><svg class="tab-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="9" r="6"/><path d="M8.5 14.2L7 22l5-3 5 3-1.5-7.8"/></svg>Award</button>
      </div>
      <div class="grid" role="tabpanel" id="panel-ui" aria-labelledby="tab-ui">
{chr(10).join(cards)}
      </div>
      <div class="grid" role="tabpanel" id="panel-graphic" aria-labelledby="tab-graphic" hidden>
        <div class="card empty" aria-hidden="true">
          <div class="card-img">Coming Soon</div>
          <div class="card-title"><h2>平面設計作品即將推出</h2></div>
          <p class="card-meta">&nbsp;</p>
        </div>
      </div>
      <div class="grid" role="tabpanel" id="panel-award" aria-labelledby="tab-award" hidden>
        <div class="card empty" aria-hidden="true">
          <div class="card-img">Coming Soon</div>
          <div class="card-title"><h2>得獎作品即將推出</h2></div>
          <p class="card-meta">&nbsp;</p>
        </div>
      </div>
    </section>"""
write(os.path.join(ROOT, "index.html"),
      page("Janet Pai Portfolio", "Janet Pai — UI / Visual Designer based in Taiwan. UI 經驗逾 10 年的設計師作品集。",
           "works", home, 0).replace(
          '  <script src="assets/lightbox.js" defer></script>\n',
          '  <script src="assets/lightbox.js" defer></script>\n  <script src="assets/tabs.js" defer></script>\n'))

# ---------- 作品頁 ----------
for p in PROJECTS:
    s = p["slug"]
    slices = sorted(f for f in os.listdir(IMG) if f.startswith(s + "-") and f[len(s) + 1:len(s) + 3].isdigit())
    pw, ph = size(f"{s}-partners.webp")
    hw, hh = size(f"{s}-hero.webp")
    meta = "\n".join(f"""            <div><dt>{k}</dt><dd>{v}</dd></div>""" for k, v in p["meta"])
    about = ""
    if p["about"]:
        about = "\n        <div class=\"about-project\">\n          <h2>About the project</h2>\n" + \
            "\n".join(f"          <p>{t}</p>" for t in p["about"]) + "\n        </div>"
    case = ""
    if s in CASE_HTML or s in EXTRA_CASE:
        # 圖在上、文字在下的段落（由 case.py 產生）
        case = '\n    <section class="container">\n      <div class="case">\n' + (CASE_HTML.get(s) or EXTRA_CASE[s]) + "\n      </div>\n    </section>"
    body = f"""    <section class="container">
{BACK.format(up="../")}
      <div class="project-head">
        <div class="project-title"><h1>{p['title']}</h1><span class="pill">{p['year']}</span></div>
        <p class="project-sub">{p['sub']}</p>
      </div>
      <div class="partners">
        <span class="label">合作對象</span>
        <img src="../images/{s}-partners.webp" alt="{p['partners']}" width="{round(pw / 1.5)}" height="{round(ph / 1.5)}">
      </div>
      <div class="hero"><img src="../images/{s}-hero.webp" alt="{p['title']}" width="{hw}" height="{hh}" data-zoom></div>
    </section>
    <hr class="divider">
    <section class="container">
      <div class="project-info">
        <div class="meta">
          <dl>
{meta}
          </dl>
        </div>{about}
      </div>
    </section>{case}"""
    write(os.path.join(ROOT, s, "index.html"),
          page(f"{p['title']} | Janet Pai Portfolio", p["sub"], "works", body, 1))

# ---------- About / Contact ----------
pw, ph = size("about-photo.webp")
bio = "\n".join(f"          <p>{t}</p>" for t in BIO)
profile = f"""    <section class="container">
{BACK.format(up="../")}
      <div class="profile">
        <img src="../images/about-photo.webp" alt="Janet Pai" width="{pw}" height="{ph}">
        <div class="profile-text">
          <h1>Hello，我是Janet</h1>
          <p class="tagline">UI / Visual Designer based in Taiwan.</p>
          <h2>我是一名 UI 經驗逾 10 年的設計師</h2>
{bio}
        </div>
      </div>
    </section>"""
write(os.path.join(ROOT, "about", "index.html"),
      page("About | Janet Pai Portfolio", "Hello，我是 Janet，UI 經驗逾 10 年的設計師。", "about", profile, 1))

# Contact：這裡只產生「待補上」的欄位，實際資料填在 tools/contact_info.py，由 13_contact.py 套用
CONTACTS = [
    ("Email", "待補上"),
    ("Phone", "待補上"),
    ("LINE", "待補上"),
]
items = "\n".join(f"""          <div class="contact-item"><span class="label">{k}</span><p class="pending">{v}</p></div>"""
                  for k, v in CONTACTS)
contact = f"""    <section class="container">
{BACK.format(up="../")}
      <div class="contact">
        <div class="contact-text">
          <h1>Let’s work together</h1>
          <p class="tagline">UI / Visual Designer based in Taiwan.</p>
          <h2>歡迎與我聯繫</h2>
          <p>如果你對我的作品有興趣，或有 APP、網站的 UI/UX 設計需求，<br>歡迎透過以下方式與我聯絡，我會盡快回覆你。</p>
        </div>
        <div class="contact-list">
{items}
        </div>
      </div>
    </section>"""
write(os.path.join(ROOT, "contact", "index.html"),
      page("Contact | Janet Pai Portfolio", "與 Janet Pai 聯絡：APP、網站 UI/UX 設計合作。", "contact", contact, 1))

# 404 頁導回首頁
write(os.path.join(ROOT, "404.html"),
      '<!doctype html><meta charset="utf-8"><title>Janet Pai Portfolio</title>'
      '<meta http-equiv="refresh" content="0; url=/"><a href="/">Janet Pai Portfolio</a>')
print("done")
