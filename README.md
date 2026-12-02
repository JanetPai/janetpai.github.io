# Janet Pai 作品集網站：製作步驟備份

這個資料夾保存了作品集網站的完整內容，以及從 PDF 做出網站的每一個步驟。
就算其他檔案都不見了，只要有這個資料夾，就能重新做出一模一樣的網站。

## 資料夾裡有什麼

| 位置 | 內容 |
|---|---|
| `JanetPai_portfolio2026.pdf` | 原始設計稿（所有圖片與文字的來源） |
| `website/` | **網站本身**。上線時發布的就是這個資料夾 |
| `website/assets/style.css` | 網站的外觀（顏色、字體、電腦版／手機版排版） |
| `website/assets/lightbox.js` | 點圖片放大、縮小、拖曳、切換的功能 |
| `website/images/` | 網站用到的所有圖片（由 `tools/` 自動產生） |
| `tools/` | 從 PDF 做出網站的步驟工具 |
| `tools/6_build_pages.py` | **網站上的文字大多在這裡**（作品標題、說明、About、Contact、footer） |
| `tools/5_case_layout.py` | 作品內頁「圖在上、文字在下」各段的文字與圖片範圍（哪些圖要去背也在這裡設定） |
| `tools/bgremove.py` | 去背工具 |
| `tools/contact_info.py` | **聯絡資料**（Email、電話、LINE、社群連結），填好後執行 `python3 tools/13_contact.py` |
| `tools/i18n_en.py` | **英文版的文字**（中文 → 英文對照表） |
| `website/en/` | 英文版網站（由 `tools/11_english.py` 自動產生，不要直接改） |

## 網站的頁面與網址

| 頁面 | 路徑 |
|---|---|
| 首頁（UI 分頁 6 張作品卡片） | `/` |
| AMS 差勤管理系統 | `/ams/` |
| 來嘉走走 | `/laijia/` |
| 繼茂橡膠2025新版 | `/jimao/` |
| 穩穩信用-投資人 | `/wenwen-investor/` |
| 穩穩信用-借款人 | `/wenwen-borrower/` |
| 春浪 | `/chunlang/` |
| About | `/about/` |
| Contact | `/contact/` |
| 平面設計：來嘉走走、嘉義縣美食展2025、鄒遊季主視覺、我是小小太空人、蠟筆小新路跑海報、冰雪奇緣集章冊 | `/graphic-laijia/`、`/graphic-food-expo/`、`/graphic-zou/`、`/graphic-astronaut/`、`/graphic-shinchan/`、`/graphic-frozen/` |
| 得獎作品：Emergency Island、蝶中蝶LIGHT | `/award-emergency-island/`、`/award-butterfly-light/` |
| 英文版 | 每一頁前面加 `/en`，例如 `/en/`、`/en/laijia/`、`/en/about/` |

## 製作過程紀錄

1. **規劃**：讀取 PDF 全部 9 頁。第 1 頁是首頁，第 2～6 頁是 5 個作品，第 7 頁是 About，第 8 頁是 Contact，第 9 頁是 footer 範本。
2. **確認需求**：
   - 首頁第 6 張卡片先留空（Coming Soon）。
   - 作品名稱用「春浪」。
   - 各頁複製過來的佔位文字先照原樣，之後再改。
   - 聯絡資料先留空，之後補上。
   - 圖片先從 PDF 擷取，之後有原圖再換。
3. **PDF 轉圖片**：以 1.5 倍解析度輸出每一頁（`tools/1_render_pages.swift`）。
4. **裁出素材**：Logo、首頁 5 張封面、各作品主圖、合作對象 Logo、About 照片（`tools/2_extract_assets.py`）。
5. **修正 PDF 的問題**：第 2～4 頁中段有一條多出來的頁尾，蓋住了部分內容。直接從 PDF 取出被蓋住的原圖補回去（`tools/3_extract_hidden.py`）。
6. **製作網頁**：照 PDF 風格做出首頁、作品頁、About，電腦版和手機版各自排版。
7. **Contact 頁**：改成獨立的聯絡頁，有 Email、Phone、LINE、LinkedIn 欄位，目前寫「待補上」。
8. **Footer**：依照 PDF 最後一頁加上 footer，內容有 Logo、自我介紹、電話、Email、社群圖示、Works 和 Explore 連結。
9. **圖片放大檢視**：作品頁的圖片點了會跳出大圖，可以縮放、拖曳、左右切換。手機上可以兩指縮放。
10. **圖在上、文字在下**：作品內容依段落切開（`tools/4_split_sections.py`）。用 macOS 文字辨識（`tools/ocr.swift`）取出圖上的文字，經人工校對後改成網頁文字放在圖片下方（`tools/5_case_layout.py`）。
11. **產生網頁**：`tools/6_build_pages.py`。
12. **來嘉走走頁去背**（`tools/bgremove.py`、`tools/lift.swift`）：
    - 主圖：用 macOS 內建「主體去背」把電腦和手機從插畫背景中取出，再依黑色外框修整邊緣，並裁掉多餘的透明空白。
    - 四個圓形圖示、步道資訊表格、三支手機：把綠色底色去掉；原本在綠底上的白色小字改成深灰色，避免看不見。
    - 其他圖片原本就是網站的米白底色，所以不需處理。其他作品頁沒有去背。
13. **備份**：所有步驟整理到 `tools/`，並用 Git 版本紀錄保存每一次的變更。也驗證過：從 PDF 重新跑一次，可以得到完全相同的網站。
14. **換成原始素材圖**（`tools/7_replace_images.sh`、`tools/imgtool.js`）：用「作品集圖片_P7-60_去背PNG_完整版.zip」裡的去背 PNG，取代 5 個作品頁的主圖、合作單位 Logo 與內容圖（共 43 張，存成 `website/images/*.png`）。對應表寫在腳本開頭。
    - 圖片下方印有說明文字、而網頁上已有同一段文字的，自動裁掉圖上的說明。
    - 來嘉走走的前兩張組合圖（P08、P09）：電腦版維持組合圖，手機版（寬度 720px 以下）改用單張圖由上到下排列（腳本裡的 SPLITS，樣式為 only-wide／only-narrow）。
    - 字體規範與色彩規範兩張合併成一張；來嘉走走的合作單位 Logo 從兩排改成一排。
    - 只用 macOS 內建工具，不需要 Xcode。重新換圖：把 zip 解壓縮後執行 `zsh tools/7_replace_images.sh 解壓縮後的資料夾`。
    - 春浪頁依 2026 作品集 PDF 第 44～47 頁排版：基本介紹、發想背景＋APP 畫面（P46）、Mockup（P47），文字與版面寫在 `tools/6_build_pages.py`。
    - 首頁封面、About 照片沒有對應的素材，維持原樣。
15. **首頁作品分類分頁**：作品上方有「UI」「Graphic」「Award」三個膠囊狀分頁（`website/assets/tabs.js`，產生程式在 `tools/6_build_pages.py`）。網址會記住目前分頁（`#ui`、`#graphic`、`#award`），可用左右鍵切換。Graphic 分頁的作品見第 16 點；Award 分頁的作品見第 18 點。
16. **平面設計作品**（`tools/8_graphic_pages.sh`）：依 2026 作品集 PDF 第 48～60 頁，做出 6 個平面作品頁（`/graphic-*/`），卡片放在首頁 Graphic 分頁。圖片取自素材包（`website/images/graphic-*.png`），作品標題、副標、段落與圖片的對應都寫在腳本開頭。重新換圖：`zsh tools/8_graphic_pages.sh 素材資料夾`。
    - PDF 轉圖片與取文字可用 `tools/pdfpages.js`（macOS 內建，不需要 Xcode）。
17. **CSS／JS 版本號**（`tools/9_cache_bust.sh`）：網頁引用 `style.css`、`lightbox.js`、`tabs.js` 時加上 `?v=檔案雜湊`，檔案改了瀏覽器（含手機）就會抓新檔。改完 `website/assets` 裡的檔案後執行 `zsh tools/9_cache_bust.sh`。
18. **得獎作品**（`tools/10_award_pages.sh`）：Emergency Island（2013 紅點入圍）、蝶中蝶LIGHT（2014 新一代工藝設計 佳作），卡片放在首頁 Award 分頁。來源圖是作品集內頁截圖，存在 `tools/source/award/`；第一張的設計者照片與姓名已遮掉，不放個資。之後有更清楚的圖，換掉來源圖並調整腳本開頭的裁切範圍即可。
19. **中英文版本**（`tools/11_english.py`、`tools/i18n_en.py`）：每一頁頁首右上角有語言切換（中文頁顯示「EN」、英文頁顯示「中文」），切換後停在同一頁；首頁也會停在同一個分頁。
    - 中文頁是原稿，英文頁（`website/en/`）是複製中文頁後，依 `tools/i18n_en.py` 把文字換成英文。
    - **改英文**：修改 `tools/i18n_en.py` 裡的英文，再執行 `python3 tools/11_english.py` 和 `zsh tools/9_cache_bust.sh`。
    - **改了中文**：中文一改，對照表裡的中文也要改成一樣；漏掉的話，執行 `11_english.py` 會列出沒有翻譯的文字並停止。
    - 圖片上的文字（例如 APP 畫面、海報）沒有翻譯，英文版用的是同一張圖。
    - 圖片放大檢視的按鈕說明會依網頁語言自動切換。

20. **AMS 差勤管理系統**（`tools/12_ams_page.py`）：新增 `/ams/` 作品頁，排版沿用來嘉走走（發想背景、特色定稿、概述、設計流程、IA、User flow、UI、Learn），放在首頁 UI 分頁第一張（取代 Coming Soon 預留卡），並加到每一頁 footer 的 Works。
    - 來源圖在 `tools/source/ams/`，由 Figma「AMS差勤系統」設計檔匯出；畫面上的人名、員工編號、頭像已模糊處理，不放個資。
    - 主圖、首頁封面（電腦＋手機外框）由腳本自動合成；文字寫在腳本裡，英文在 `tools/i18n_en.py`。
    - 改完執行 `python3 tools/12_ams_page.py`、`python3 tools/11_english.py`。
- **聯絡資料**（`tools/contact_info.py`、`tools/13_contact.py`）：聯絡資料只要填在一個地方，就會套用到中英文的 Contact 頁和每一頁的 footer。
  - 用文字編輯器打開 `tools/contact_info.py`，在引號裡填上資料後存檔，例如 `EMAIL = "name@example.com"`。
  - 執行 `python3 tools/13_contact.py`，再用 GitHub Desktop Commit、Push。
  - Email 點了會開啟寄信、電話在手機上點了會撥號；社群圖示填了網址才會變成可以點的連結。留空的項目顯示「待補上」。

## 文字辨識後修正過的錯字

| 辨識結果 | 修正為 |
|---|---|
| 更好弟去歸納 | 更好地去歸納 |
| 結台嘉義縣 | 結合嘉義縣 |
| 將首真做重點功能 | 將首頁做重點功能 |
| 僅慎評估投資風險 | 謹慎評估投資風險 |
| 點擊選輯化 | 點擊邏輯化 |
| 加速投資評（原稿被截斷） | 加速投資評估 |

## 怎麼重新產生整個網站

需要一台 Mac（會用到內建的 Swift 和 Python 3）。打開「終端機」，先輸入 `cd `（cd 加一個空格），把這個資料夾拖進終端機視窗會自動貼上路徑，按 Enter 進入資料夾後，再執行：

```bash
zsh tools/build_all.sh
```

第一次執行會自動安裝需要的套件（`tools/requirements.txt`），大約 1～2 分鐘完成。
要改文字的話，先修改 `tools/6_build_pages.py` 或 `tools/5_case_layout.py`，再執行上面的指令。

## 在自己電腦上預覽

同樣先在終端機進入這個資料夾，再執行：

```bash
python3 -m http.server 8765 --directory website
```

執行後，用瀏覽器打開 http://localhost:8765 。
（如果出現 `Operation not permitted`，是 macOS 不讓終端機讀取「桌面」：到「系統設定 → 隱私權與安全性 → 檔案與資料夾」允許即可。）

## 放上網路（GitHub Pages，免費）

推送到 GitHub 後，`.github/workflows/pages.yml` 會自動把 `website/` 資料夾發布成網站（PDF 和 tools 不會出現在網站上）。

**第一次設定**
1. 到 https://github.com 註冊帳號。帳號名稱會出現在網址裡，建議用英文名字。
2. 安裝 GitHub Desktop（https://desktop.github.com ），用剛註冊的帳號登入。
3. GitHub Desktop：File → Add Local Repository → 選這個資料夾。
4. 按「Publish repository」，名稱**一定要填「帳號.github.io」**（例如帳號是 janetpai，就填 `janetpai.github.io`），並**取消勾選「Keep this code private」**（免費版的 GitHub Pages 需要公開）。名稱這樣取，網址才會是 `https://帳號.github.io/`，網站裡的連結也才會正確。
5. 到 GitHub 網頁上這個 repository 的 Settings → Pages → Build and deployment → Source，選「GitHub Actions」。
6. 到 Actions 分頁等「發布網站」跑完（約 1～2 分鐘），打開 `https://帳號.github.io/` 就是你的作品集。

**之後更新**：改完網站後，在 GitHub Desktop 寫一句說明按「Commit to main」，再按「Push origin」，1～2 分鐘後網站就會更新。

**注意**：repository 是公開的，裡面所有檔案（包含根目錄的作品集 PDF）和每一次 commit 的作者名稱、Email 都看得到。

## 還沒完成的事

- [ ] 補上聯絡資料（填在 `tools/contact_info.py`，執行 `python3 tools/13_contact.py`）
- [ ] 修正佔位文字：
  - 繼茂、投資人、借款人三頁的「About the project」
  - 春浪頁的副標與說明
  - 來嘉走走的「踐行者」
- [x] 首頁第 6 張卡片換成新作品（AMS 差勤管理系統）
- [ ] AMS 頁補上團隊人數、時程與上線成效
- [ ] 檢查英文版的翻譯（作品名稱的英文是暫定的，例如「來嘉走走」→ Let's Go Chiayi）
- [x] 有原始圖檔時，替換掉從 PDF 擷取的圖片（作品頁已完成；首頁封面、About 照片尚未有原圖）
- [ ] 正式上線（GitHub Pages，免費；發布設定已完成，步驟見上方「放上網路」）
