"""步驟 5：把作品內頁的每個段落拆成「圖在上、文字在下」。
輸出：images/{slug}-cs-XX.webp 與 case_html.json"""
import sys, os, glob, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bgremove
import numpy as np
from PIL import Image

SRC = sys.argv[1]          # 步驟 4 切好的段落圖（png）
OUT = sys.argv[2]          # website/images
JSON_OUT = sys.argv[3]

# ---------- 文字內容 ----------
LAIJIA_BG = """<h3>發想背景</h3>
<p>我們有 5 人做嘉義縣以及旅遊 APP 相關資訊搜集，例如嘉義縣特色景點、美食、縣花……等，透過其更了解嘉義縣的特色。最初為以打造觀光 APP 為方向，而後因為打造 APP 投入金額、維護成本較高，評估打造 APP 不符合效應。</p>
<p>於是決定打造符合嘉義縣特色－登山，與現有登山資料的平台合作，製作登山活動網頁，並具以下特色：</p>
<ol><li>結合品牌與社群</li><li>活動形式推廣</li><li>複合文創 IP 三方綜效</li><li>長效期活動區間</li></ol>"""
LAIJIA_SUM = """<h3>概述</h3>
<p>我們與健行筆記合作，結合嘉義縣文化觀光局的「慢遊嘉義」計畫，以及可愛的 IP「黃阿瑪的後宮生活」，融合登山路徑與嘉義景點資訊，再搭配我們的設計專長，打造出兼具豐富內容與優質體驗的網站。使用者只要透過本網站完成指定的 10 條登山路徑，即可解鎖<strong>數位圖卡編輯功能</strong>，並獲得<strong>實體紙本證書</strong>。</p>"""
CAP_AUDIT = "研究競品的優勢和缺陷，使我對來嘉走走活動頁該如何發展以及我們的產品該如何讓使用者迅速上手，有了更清晰的雛形。"
CAP_FLOW = "我們預測使用者在使用產品時的旅程，並將它們全部串再一起，檢視是否有滿足所有關鍵需求、功能轉換是否順暢。"

STEPS = [
    ("Emphasize", ["Interview Method", "Empathy Map", "Personas", "User Story Maps"]),
    ("Define", ["Value Proposition"]),
    ("Ideate", ["Competitive Audit", "Story Board", "User Flow", "IA"]),
    ("Wireframe", ["Wireframe", "Lo-fi Prototype"]),
    ("Test", ["Usability test", "Affinity Map"]),
    ("UI Design", ["Visual Design System", "UI Kit"]),
    ("Prototype", ["Important Page Preview", "Mockup", "Hi-fi Prototype"]),
    ("Learn", ["Key takeaways"]),
]
PROCESS = '<ol class="steps">' + "".join(
    f'<li><span class="step-no">{i + 1}</span><b>{name}</b>' + "".join(f"<span>{it}</span>" for it in items) + "</li>"
    for i, (name, items) in enumerate(STEPS)) + "</ol>"

# 每個區塊：title、圖（檔名, 範圍 或 None=整張, 可加第三項去背方式 "key"/"lift"）、文字；pair=左右兩組
CASES = {
    "laijia": [
        dict(img=("laijia-01", None)),
        dict(img=("laijia-02", None)),
        dict(img=("laijia-03", (1040, 80, 1820, 1000), "key"), text=LAIJIA_BG + LAIJIA_SUM),
        dict(title="設計流程", html=PROCESS),
        dict(title="Emphasize", pair=[
            dict(img=("laijia-05", (100, 190, 940, 700)), text=f"<p>{CAP_AUDIT}</p>"),
            dict(img=("laijia-05", (990, 190, 1840, 700)), text=f"<p>{CAP_FLOW}</p>"),
        ]),
        dict(title="Define", img=("laijia-06", (500, 180, 1420, 780), "key"),
             text="<p>定義階段，透過問題陳述、假設，更好地去歸納出使用者的痛點和需求，並提出可能的解決方案。</p>"),
        dict(pair=[
            dict(title="Competitive Audit", img=("laijia-07", (100, 150, 940, 690)), text=f"<p>{CAP_AUDIT}</p>"),
            dict(title="User flow", img=("laijia-07", (990, 150, 1840, 690)), text=f"<p>{CAP_FLOW}</p>"),
        ]),
        dict(pair=[
            dict(title="Wireframe &amp; Test", img=("laijia-08", (100, 140, 940, 1000))),
            dict(title="User Interface Design", img=("laijia-08", (1000, 140, 1880, 1000))),
        ]),
        dict(img=("laijia-09", (60, 100, 1000, 980), "key"), text="<h3>特色定稿</h3>\n<p>於是" + LAIJIA_BG.split("<p>於是", 1)[1] + LAIJIA_SUM),
        dict(img=("laijia-10", None)),
    ],
    "jimao": [
        dict(title="原版本呈現", img=("jimao-01", (40, 190, 1880, 900))),
        dict(img=("jimao-02", (1060, 180, 1860, 1120)), text="""<h3>發想背景</h3>
<p>原版本的 CRM 是我們（麥思瀚特）的團隊所製作的，製作時間為十年前。而近期他們碰到了資安問題，原本的 APP 以及後台無法登入，希望我們加強資安問題。而此時我們也積極推動他們做 APP、後台的 UI 優化改善。透過我們以往的設計，我規劃了如下的優化方向。</p>
<p>優化方向為以下特點：</p>
<ol><li>功能整合</li><li>呈現順序優化</li><li>點擊邏輯化</li><li>視覺、操作更新</li></ol>
<h3>概述</h3>
<ol>
<li><strong>功能整合：</strong>以業務的角度去打造 APP。首頁提供整合功能，讓使用者感受到這是為自己打造的商品；呈現順序優化</li>
<li><strong>呈現順序優化：</strong>藉由「建立客戶 &gt; 拜訪 &gt; 作業 &gt; 紀錄 &gt; 達標」之流程，將重點功能撈出來，以呈現在 APP 可以快速點擊的區塊</li>
<li><strong>點擊邏輯化：</strong>讓整體操作及使用流程上更有邏輯性，使用者清楚知道自己的重點項目，點擊也可以很快速</li>
</ol>"""),
        dict(img=("jimao-03", (250, 120, 880, 840)), text="""<h3>流程與架構</h3>
<p>主要操作步驟：新建 → 實踐 → 追蹤</p>
<p class="muted">Sitemap</p>
<h3>概述</h3>
<p>原版本的 APP 在操作上不順手，功能規劃的使用邏輯性也不完整。我在新的版本上面凌亂打散在功能選單的內容整納在個別單元，像是『客戶』以及『申請』，讓使用者在操作上可以更快速找到自己想要的單元，並且可以直線型使用其功能。</p>"""),
        dict(pair=[
            dict(title="原版本APP優缺點分析", img=("jimao-04", (60, 170, 960, 1000))),
            dict(title="5w1h", img=("jimao-04", (980, 170, 1880, 1000))),
        ]),
        dict(pair=[
            dict(title="User flow", img=("jimao-05", (60, 140, 960, 750)),
                 text="<p>在樹狀圖規劃時，可以將原本的功能不合理的地方重新審視，並整納出更簡化、帶有邏輯性的功能整合的流程。</p>"),
            dict(title="Wireframe &amp; Test", img=("jimao-05", (980, 130, 1880, 1000))),
        ]),
        dict(img=("jimao-06", (150, 80, 1000, 960)), text="""<h3>首頁內容更新和資安加強</h3>
<ul><li>首頁內容呈現當日的工作行程</li><li>將原本分散在選單功能中的零散功能整納到底部導覽列</li><li>昔日的資安問題，透過登入步驟中增加『二階段驗證』來做加強</li></ul>"""),
        dict(img=("jimao-07", (150, 80, 1000, 1000)), text="""<h3>申請與客戶獨立單元</h3>
<ul><li>於『客戶』及『申請』將相關的功能整納其中</li><li>『申請』單元在高階層管理人員時，可透過左上方做申請和審批的切換</li><li>『客戶』單元內部將不需要帶往內層的頁面直接該頁呈現，令使用者可以更直觀的使用 APP</li></ul>"""),
    ],
    "wenwen-investor": [
        dict(img=("wenwen-investor-01", None)),
        dict(img=("wenwen-investor-02", (100, 60, 1000, 960)), text="""<h3>背景</h3>
<p>原先只有網站版本的『穩穩信用』，需求方提出需有 APP 版本。在 APP 版本上要有吸睛、方便的金流操作流程以及令人願意停留在 APP 再次進行投資等主要需求。</p>
<h3>發想過程</h3>
<ul><li>研究方法：問卷＋訪談＋競品分析</li><li>洞察：80% 對風險不安、70% 想快速看報酬</li><li>Persona + Journey Map</li></ul>
<p>在製作前期，我們進行了投資多案的經驗使用者們做 QA 詢問。獲得了他們投資意願決定關鍵、吸引他們的借款者本身條件等寶貴經驗而規劃了初版本的 APP，並陸續經由不同版本的升級，到了目前的版本。</p>"""),
        dict(img=("wenwen-investor-03", (250, 120, 880, 840)), text="""<h3>設計策略</h3>
<ol><li>視覺化風險與收益</li><li>情緒化設計語彙</li><li>流程引導設計</li></ol>
<h3>流程與架構</h3>
<p>主要操作步驟：探索 → 投資 → 追蹤</p>
<p class="muted">Sitemap</p>
<h3>概述</h3>
<p>透過投資者本身的使用重點順序，將首頁做重點功能的彙整呈現，並以『案件列表』、『投資明細』和『會員中心』做 Tab bar 的主功能呈現。讓投資者在觀看案件 → 投資下單 → 觀看借款人還款狀況 → 財報彙整等流程，可以簡單的一條線呈現。</p>"""),
        dict(title="User Interface Design", img=("wenwen-investor-04", (0, 150, 1920, 1011))),
        dict(img=("wenwen-investor-05", (150, 80, 1000, 980)), text="""<h3>會員專屬行動投資中心</h3>
<ul><li>投資會員待處理訂單、帳戶儀表、當期回收分配金額</li><li>最新案件上架通知，隨時掌握可投資案件</li><li>依投資人偏好提供不同主題類型，並可建立偏好投資屬性條件，由系統自動媒合案件，加速投資評估</li></ul>"""),
        dict(img=("wenwen-investor-06", (150, 80, 1000, 980)), text="""<h3>會員專屬行動投資中心</h3>
<ul><li>借貸人申請資訊（去識別化）完整揭露，會員能自主評估案件可靠度，謹慎評估投資風險</li><li>依照案件條件及預期投資金額，進行投資前報酬試算</li><li>可檢視借貸人還款計畫；進行中案件即時同步繳款及回收分配情況</li><li>分享案件資訊，邀請朋友共同參與認購投資</li></ul>"""),
        dict(img=("wenwen-investor-07", (150, 80, 1000, 980)), text="""<h3>投資案件進度追蹤</h3>
<ul><li>已投資生效案件繳款進度及分配明細</li><li>可查閱債權案件申貸原始資訊、每期分配報酬（包含遲繳天數記錄與滯納金計算）、合約相關文件（包含債權轉讓歷程）</li><li>當借款人遲繳、逾期時，將由專人進行催收程序，並揭露催收進度及明細</li></ul>"""),
        dict(img=("wenwen-investor-08", (150, 80, 1000, 980)), text="""<h3>投資成效數據及圖表</h3>
<ul><li>可依設定週期區間，完整呈現各期投資收益數據</li><li>依據案件進度分類：進行中、已結案，揭露回收分配投資金額結構、數據及案件明細查詢</li></ul>"""),
        dict(img=("wenwen-investor-09", None)),
    ],
    "wenwen-borrower": [
        dict(img=("wenwen-borrower-01", (100, 40, 1000, 1040)), text="""<h3>發想背景</h3>
<p>在初期發想階段，我發現借款人在流程中的操作行為相當單一，例如「借款試算 → 申請審核中 → 繳款中 → 繳款完成」，再回到試算頁面形成循環。基於這樣的使用特性，我設計了無頂部與底部導覽列的介面結構，讓<strong>操作更直覺，使用者能專注於當前階段的任務</strong>。</p>
<p>整體設計以借款人的使用情境為出發點，針對每個階段有限的操作狀態，加入階段性動畫引導，讓<strong>等待過程更具陪伴感與節奏性</strong>，減輕使用者的焦慮與無聊感。</p>
<p>在視覺呈現上，考量到借款人常因申請受阻而感到灰心，我選擇了<strong>積極正向的配色與友善的圖像語彙</strong>，營造出安心、充滿希望的介面氛圍，使整體體驗更溫暖且具信任感。</p>
<h3>目標</h3>
<p>以借款人視角出發，降低使用過程中的挫折與焦慮，並透過動態與色彩設計傳達「信任感與希望感」，提升整體使用體驗。</p>"""),
        dict(img=("wenwen-borrower-02", None)),
        dict(img=("wenwen-borrower-03", None)),
    ],
}


def crop(name, rect):
    im = Image.open(os.path.join(SRC, name + ".png")).convert("RGB")
    if rect is None:
        return im
    x0, y0, x1, y1 = rect
    y1 = min(y1, im.height)
    c = im.crop((x0, y0, x1, y1))
    # 自動裁掉四周空白（以角落顏色當背景），再留一點邊
    a = np.asarray(c).astype(int)
    bg = a[2, 2]
    m = np.abs(a - bg).sum(2) > 40
    ys, xs = np.where(m.any(1))[0], np.where(m.any(0))[0]
    if len(ys) and len(xs):
        P = 40
        c = c.crop((max(0, xs[0] - P), max(0, ys[0] - P), min(c.width, xs[-1] + 1 + P), min(c.height, ys[-1] + 1 + P)))
    return c


html = {}
for slug, blocks in CASES.items():
    for f in glob.glob(f"{OUT}/{slug}-[0-9][0-9].webp") + glob.glob(f"{OUT}/{slug}-cs-*.webp"):
        os.remove(f)
    n = 0
    title = CASES[slug]

    def fig(item, cls="cs-fig"):
        global n
        n += 1
        name, rect = item[0], item[1]
        im = crop(name, rect)
        if len(item) > 2:  # 去背
            im = getattr(bgremove, item[2])(im)
        fn = f"{slug}-cs-{n:02d}.webp"
        im.save(os.path.join(OUT, fn), quality=84, method=6)
        w, h = im.size
        return (f'<figure class="{cls}"><img src="../images/{fn}" alt="" width="{w}" height="{h}" '
                f'style="max-width:min(100%,{round(w / 1.5)}px)" loading="lazy" decoding="async" data-zoom></figure>')

    parts = []
    for b in blocks:
        out = ['<section class="cs">']
        if b.get("title"):
            out.append(f'<h2 class="cs-title">{b["title"]}</h2>')
        if b.get("img"):
            out.append(fig(b["img"], "cs-fig" + (" full" if b["img"][1] is None else "")))
        if b.get("html"):
            out.append(b["html"])
        if b.get("pair"):
            out.append('<div class="cs-pair">')
            for p in b["pair"]:
                out.append('<div class="cs-item">')
                if p.get("title"):
                    out.append(f'<h3 class="cs-sub">{p["title"]}</h3>')
                out.append(fig(p["img"]))
                if p.get("text"):
                    out.append(f'<div class="cs-text">{p["text"]}</div>')
                out.append("</div>")
            out.append("</div>")
        if b.get("text"):
            out.append(f'<div class="cs-text">{b["text"]}</div>')
        out.append("</section>")
        parts.append("\n".join(out))
    html[slug] = "\n".join(parts)
    print(slug, n, "images")

json.dump(html, open(JSON_OUT, "w"), ensure_ascii=False)
