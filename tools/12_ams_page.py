"""步驟 12：AMS 差勤管理系統作品頁（/ams/），並加到首頁 UI 分頁與每一頁 footer 的 Works。
來源圖在 tools/source/ams/（由 Figma「AMS差勤系統」設計檔匯出，畫面上的人名、員工編號、頭像已模糊處理，不放個資）。
用法：python3 tools/12_ams_page.py（6～10 步之後、11_english.py 之前執行；重複執行結果相同）
文字都寫在這個檔案裡；改了中文，記得一併修改 tools/i18n_en.py 的英文對照。"""
import os, re
from PIL import Image, ImageDraw, ImageFilter

TOOLS = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(TOOLS, "source", "ams")
SITE = os.path.join(TOOLS, "..", "website")
IMG = os.path.join(SITE, "images")

SLUG, TITLE, YEAR, TAG = "ams", "AMS 差勤管理系統", "2026", "UI Design | Web + RWD"
SUB = "為製造業集團打造的差勤系統，整合請假、加班、出勤證明與特殊假種額度的「申請 → 簽核 → 查詢」流程"
META = [
    ("角色", "UX Designer | UI Designer"),
    ("目的", "讓同仁快速送單、主管一次批完、人事單位少追人"),
    ("專案類型", "企業內部系統 / 差勤管理（Web + RWD）"),
]

# ---------- 圖片 ----------
def load(name):
    return Image.open(os.path.join(SRC, name)).convert("RGB")


def rounded(im, r):
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), r, fill=255)
    out = im.convert("RGBA")
    out.putalpha(m)
    return out


def shadow(canvas, box, r, blur=28, alpha=70):
    s = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(s).rounded_rectangle(box, r, fill=(0, 0, 0, alpha))
    canvas.alpha_composite(s.filter(ImageFilter.GaussianBlur(blur)))


def browser(shot, width):
    """螢幕畫面加上深色外框（像筆電／瀏覽器）。"""
    pad, bar = round(width * 0.012), round(width * 0.03)
    inner = shot.resize((width - pad * 2, round(shot.height * (width - pad * 2) / shot.width)), Image.LANCZOS)
    frame = Image.new("RGBA", (width, inner.height + pad + bar), (0, 0, 0, 0))
    d = ImageDraw.Draw(frame)
    d.rounded_rectangle((0, 0, frame.width - 1, frame.height - 1), round(width * 0.016), fill="#1f1f1f")
    for i, c in enumerate(("#ff5f57", "#febc2e", "#28c840")):
        cx, cy, rr = pad * 2 + i * round(bar * 0.6), bar // 2, round(bar * 0.16)
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=c)
    frame.paste(inner, (pad, bar))
    return frame


def phone(shot, width, crop_h=812):
    """手機畫面（取最上面一屏）加上黑色外框。"""
    shot = shot.crop((0, 0, shot.width, min(crop_h, shot.height)))
    bez = round(width * 0.045)
    inner = shot.resize((width - bez * 2, round(shot.height * (width - bez * 2) / shot.width)), Image.LANCZOS)
    frame = Image.new("RGBA", (width, inner.height + bez * 2), (0, 0, 0, 0))
    ImageDraw.Draw(frame).rounded_rectangle((0, 0, frame.width - 1, frame.height - 1), round(width * 0.14), fill="#111111")
    frame.alpha_composite(rounded(inner, round(width * 0.1)), (bez, bez))
    return frame


home, approve, overtime, rwd = load("home.png"), load("approve.png"), load("overtime.png"), load("rwd.png")

# 主圖：電腦版首頁＋手機版首頁（透明背景，和其他作品頁一樣）
web = browser(home, 2100)
mob = phone(rwd, 470)
hero = Image.new("RGBA", (2560, max(web.height + 120, mob.height + 40) + 40), (0, 0, 0, 0))
wx, wy = 60, 40
shadow(hero, (wx, wy + 20, wx + web.width, wy + web.height + 20), 30)
hero.alpha_composite(web, (wx, wy))
mx, my = hero.width - mob.width - 70, hero.height - mob.height - 30
shadow(hero, (mx, my + 20, mx + mob.width, my + mob.height + 20), 60)
hero.alpha_composite(mob, (mx, my))
hero.save(os.path.join(IMG, f"{SLUG}-hero.png"), optimize=True)

# 首頁卡片封面 900×900
cover = Image.new("RGBA", (900, 900), "#ffd400")
cw = browser(approve, 1100)
shadow(cover, (90, 150, 90 + cw.width, 150 + cw.height), 24, 20, 60)
cover.alpha_composite(cw, (90, 130))
cm = phone(rwd, 300)
shadow(cover, (560, 300, 560 + cm.width, 300 + cm.height), 40, 20, 80)
cover.alpha_composite(cm, (560, 280))
cover.convert("RGB").save(os.path.join(IMG, f"cover-{SLUG}.webp"), quality=88)

# 內容圖
figs = {
    "cs-01": load("ia.png"),
    "cs-02": load("flows.png"),
    "cs-03": home,
    "cs-04": approve,
    "cs-05": overtime,
}
for k, im in figs.items():
    im.save(os.path.join(IMG, f"{SLUG}-{k}.png"), optimize=True)
r = phone(rwd, 640, crop_h=rwd.height)
r.save(os.path.join(IMG, f"{SLUG}-cs-06.png"), optimize=True)


def fig(k, maxw, cls="cs-fig full"):
    w, h = Image.open(os.path.join(IMG, f"{SLUG}-{k}.png")).size
    return (f'<figure class="{cls}"><img src="../images/{SLUG}-{k}.png" alt="" width="{w}" height="{h}" '
            f'style="max-width:min(100%,{maxw}px)" loading="lazy" decoding="async" data-zoom></figure>')


# ---------- 作品頁內容 ----------
STEPS = [
    ("Define", ["角色與權限", "表單類型與狀態"]),
    ("Ideate", ["IA", "User Flow", "畫面編碼規則"]),
    ("Wireframe", ["Wireframe", "例外狀態"]),
    ("UI Design", ["Type Scale", "Visual Design System", "UI Kit"]),
    ("Prototype", ["Web 1920", "RWD 375", "切圖交付"]),
    ("Learn", ["Key takeaways"]),
]
steps = "".join(f'<li><span class="step-no">{i}</span><b>{t}</b>' + "".join(f"<span>{x}</span>" for x in xs) + "</li>"
                for i, (t, xs) in enumerate(STEPS, 1))

CASE = f"""<section class="cs">
<div class="cs-text"><h3>發想背景</h3>
<p>差勤表單牽涉申請人、主管單位、人事單位、管理員四種角色。每張單都有簽核期限（SLA），沒在期限內簽完就會作廢；加班單核准後，還要再拿打卡紀錄覆核實際工時。</p>
<h3>特色定稿</h3>
<ol><li>一個入口送出請假、加班、出勤證明、特殊假種額度</li><li>關卡簽核時限與剩餘簽核時間直接標在列表上</li><li>勾選多筆，一次核准或駁回</li><li>加班覆核時，申請時間與打卡時間並排比對</li></ol>
<h3>概述</h3>
<p>以 Ant Design 為基礎延伸，規劃 10 大模組，Web 240 張、RWD 120 張畫面。同仁從首頁就能看到當天班次與待辦，主管在「簽核執行」處理所有待簽單，人事單位另有統一指派、批次匯入，以及後台的 SLA、通知、申請阻擋設定。</p></div>
</section>
<section class="cs">
<h2 class="cs-title">設計流程</h2>
<ol class="steps">{steps}</ol>
</section>
<section class="cs">
<h2 class="cs-title">IA</h2>
{fig("cs-01", 1280)}
<div class="cs-text"><p>每個模組下方註明主要使用角色，在架構階段就講清楚「誰會看到這一頁」。畫面採「群組 X.Y＋字母」編碼，三百多張畫面，設計、PM、工程都能一秒找到同一張。</p></div>
</section>
<section class="cs">
<h2 class="cs-title">User flow</h2>
{fig("cs-02", 1280)}
<div class="cs-text"><p>把 6 條最常走的路線從頭串到尾：請假核准、加班覆核、特殊假種額度、批次匯入、取消簽核中申請、撤銷已通過申請，確認跨角色交接沒有斷點。</p></div>
</section>
<section class="cs">
<h2 class="cs-title">User Interface Design</h2>
{fig("cs-03", 1280)}
<div class="cs-text"><h3>首頁就是今天的差勤儀表板</h3>
<p>目前所在的上班時段以黃框亮起，班次、休息時間、打卡紀錄一眼看完；右側把「簽核中」與「遲到待處理」的單據排在最前面，處理截止時間用紅字提醒。</p></div>
</section>
<section class="cs">
{fig("cs-04", 1280)}
<div class="cs-text"><h3>待簽核 101 張，勾一勾一次批完</h3>
<p>列表直接帶出「關卡簽核時限」與「剩餘簽核時間」，快逾時的用色塊標示；勾選後底部浮出操作列，可以批量核准或駁回。頂部提示條提醒每月結算截止，避免單據被作廢。</p></div>
</section>
<section class="cs">
{fig("cs-05", 1280)}
<div class="cs-text"><h3>加班覆核，打卡時間就在旁邊</h3>
<p>「覆核實際工時」每個欄位旁邊以橘字標出對應的打卡時間，覆核的人不用另開報表比對；右側的簽核歷程與活動紀錄，誰在什麼時候簽了什麼一清二楚。</p></div>
</section>
<section class="cs">
{fig("cs-06", 400, "cs-fig")}
<div class="cs-text"><h3>RWD 行動版</h3>
<p>以 375 寬重新排版，首頁資訊改成單欄堆疊；送單、批量簽核、明細查詢都有對應畫面，不在座位上也能處理。</p></div>
</section>
<section class="cs">
<h2 class="cs-title">Learn</h2>
<div class="cs-text"><h3>先畫角色，再畫畫面</h3>
<p>同一張單在四種角色眼中是四種頁面，IA 階段就標好角色，後面少改一輪。</p>
<h3>狀態比畫面多</h3>
<p>簽核中、已駁回、撤銷中、逾時、空畫面、多語系多行……把例外狀態列齊，才是企業系統真正的工作量。</p>
<h3>命名也是設計</h3>
<p>統一的畫面編碼，讓 PM、工程、設計講的是同一張圖，交付和回頭修改都更快。</p></div>
</section>"""

meta = "\n".join(f"            <div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in META)
hw, hh = Image.open(os.path.join(IMG, f"{SLUG}-hero.png")).size
pw, ph = Image.open(os.path.join(IMG, "jimao-partners.png")).size
MAIN = f"""  <main>
    <section class="container">
      <a class="back" href="../"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5M12 19l-7-7 7-7"/></svg>Back to Works</a>
      <div class="project-head">
        <div class="project-title"><h1>{TITLE}</h1><span class="pill">{YEAR}</span></div>
        <p class="project-sub">{SUB}</p>
      </div>
      <div class="partners">
        <span class="label">合作對象</span>
        <img src="../images/jimao-partners.png" alt="繼茂橡膠 GMORS" width="{pw}" height="{ph}">
      </div>
      <div class="hero"><img src="../images/{SLUG}-hero.png" alt="{TITLE}" width="{hw}" height="{hh}" data-zoom></div>
    </section>
    <hr class="divider">
    <section class="container">
      <div class="project-info">
        <div class="meta">
          <dl>
{meta}
          </dl>
        </div>
        <div class="about-project">
          <h2>About the project</h2>
          <p>{SUB}</p>
        </div>
      </div>
    </section>
    <section class="container">
      <div class="case">
{CASE}
      </div>
    </section>
  </main>"""

# 以來嘉走走頁為外框（頁首、footer、CSS 版本號都一樣），換掉標題與 <main>
shell = open(os.path.join(SITE, "laijia", "index.html"), encoding="utf-8").read()
html = re.sub(r"<title>.*?</title>", f"<title>{TITLE} | Janet Pai Portfolio</title>", shell, count=1)
html = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*', lambda m: m.group(1) + SUB, html)
html = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + f"{TITLE} | Janet Pai Portfolio", html)
html = re.sub(r"  <main>.*?</main>", lambda m: MAIN, html, count=1, flags=re.S)
os.makedirs(os.path.join(SITE, SLUG), exist_ok=True)
open(os.path.join(SITE, SLUG, "index.html"), "w", encoding="utf-8").write(html)

# ---------- 首頁 UI 分頁：放第一張（最新），拿掉 Coming Soon 預留卡 ----------
CARD = f"""        <a class="card" href="{SLUG}/">
          <div class="card-img"><img src="images/cover-{SLUG}.webp" alt="{TITLE}" width="900" height="900"></div>
          <div class="card-title"><h2>{TITLE}</h2><span class="pill">{YEAR}</span></div>
          <p class="card-meta">{TAG}</p>
        </a>
"""
f = os.path.join(SITE, "index.html")
idx = open(f, encoding="utf-8").read()
if f'href="{SLUG}/"' not in idx:
    idx = idx.replace('<div class="grid" role="tabpanel" id="panel-ui" aria-labelledby="tab-ui">\n',
                      '<div class="grid" role="tabpanel" id="panel-ui" aria-labelledby="tab-ui">\n' + CARD, 1)
    idx = re.sub(r'(id="panel-ui".*?)\s*<div class="card empty" aria-hidden="true">\s*<div class="card-img">Coming Soon</div>\s*'
                 r'<div class="card-title"><h2>新作品即將推出</h2></div>\s*<p class="card-meta">&nbsp;</p>\s*</div>',
                 r"\1", idx, count=1, flags=re.S)
    open(f, "w", encoding="utf-8").write(idx)

# ---------- 每一頁 footer 的 Works：加在最前面 ----------
pages = [f] + [os.path.join(SITE, d, "index.html") for d in sorted(os.listdir(SITE))
               if d != "en" and os.path.isfile(os.path.join(SITE, d, "index.html"))]
for p in pages:
    s = open(p, encoding="utf-8").read()
    up = "" if p == f else "../"
    link = f'<a href="{up}{SLUG}/">{TITLE}</a>'
    if link in s:
        continue
    s2 = re.sub(r'(<div class="footer-col">\s*<h3>Works</h3>\n(\s*))', lambda m: m.group(1) + link + "\n" + m.group(2), s, count=1)
    if s2 != s:
        open(p, "w", encoding="utf-8").write(s2)
print("ams/ 完成")
