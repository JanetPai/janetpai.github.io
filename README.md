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

## 網站的頁面與網址

| 頁面 | 路徑 |
|---|---|
| 首頁（6 張作品卡片，第 6 張預留給新作品） | `/` |
| 來嘉走走 | `/laijia/` |
| 繼茂橡膠2025新版 | `/jimao/` |
| 穩穩信用-投資人 | `/wenwen-investor/` |
| 穩穩信用-借款人 | `/wenwen-borrower/` |
| 春浪 | `/chunlang/` |
| About | `/about/` |
| Contact | `/contact/` |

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

需要一台 Mac（會用到內建的 Swift 和 Python 3）。在「終端機」執行：

```bash
cd "/Users/cannon928/Desktop/Janet Portfolio Claude" && zsh tools/build_all.sh
```

第一次執行會自動安裝需要的套件（`tools/requirements.txt`），大約 1～2 分鐘完成。
要改文字的話，先修改 `tools/6_build_pages.py` 或 `tools/5_case_layout.py`，再執行上面的指令。

## 在自己電腦上預覽

```bash
cd "/Users/cannon928/Desktop/Janet Portfolio Claude" && python3 -m http.server 8765 --directory website
```

執行後，用瀏覽器打開 http://localhost:8765 。

## 還沒完成的事

- [ ] 補上聯絡資料（Contact 頁和 footer 的電話、Email、LINE、LinkedIn、社群連結）
- [ ] 修正佔位文字：
  - 繼茂、投資人、借款人三頁的「About the project」
  - 春浪頁的副標與說明
  - 來嘉走走的「踐行者」
- [ ] 首頁第 6 張卡片換成新作品
- [ ] 有原始圖檔時，替換掉從 PDF 擷取的圖片
- [ ] 正式上線（GitHub Pages，免費）
