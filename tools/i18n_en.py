# 英文版對照表：中文（與網頁上的文字完全相同）→ 英文。
# 由 tools/11_english.py 使用。中文網頁的文字改了，這裡的中文也要跟著改，否則執行時會列出「沒有翻譯」的文字。
# 同一句被 <strong> 等標籤切開時，每一段分開翻譯，接起來要是通順的英文。

EN = {
    # ---------- 共用：頁首、頁尾、作品名稱 ----------
    "作品分類": "Work categories",
    "Hello，我是 Janet，UI 經驗逾 10 年的設計師，": "Hello, I'm Janet, a UI designer with over 10 years of experience,",
    "擅長把複雜步驟變簡單，打造貼近人心的使用體驗。": "turning complex steps into simple, human-centered experiences.",
    "電話：": "Phone: ",
    "Email：": "Email: ",
    "待補上": "Coming soon",
    "社群連結待補上": "Social links coming soon",
    "新作品即將推出": "New work coming soon",
    "來嘉走走": "Let's Go Chiayi",
    "繼茂橡膠2025新版": "Jimao Rubber CRM 2025",
    "穩穩信用-投資人": "WenWen Credit – Investor",
    "穩穩信用-借款人": "WenWen Credit – Borrower",
    "春浪": "Spring Wave",
    "嘉義縣-鄒遊季主視覺": "Chiayi County – Tsou Journey Festival Key Visual",
    "嘉義縣美食展2025": "Chiayi County Food Expo 2025",
    "LINE原創市集-我是小小太空人": "LINE Creators Market – I'm a Little Astronaut",
    "蠟筆小新-路跑海報": "Crayon Shin-chan – Fun Run Poster",
    "冰雪奇緣-集章冊": "Frozen – Stamp Rally Booklet",
    "蝶中蝶LIGHT": "Butterfly in Butterfly LIGHT",
    "2013紅點入圍": "Red Dot Award 2013 – Shortlisted",
    "2014新一代工藝設計 佳作": "Young Designers' Exhibition 2014 – Craft Design, Honorable Mention",

    # ---------- 網頁標題與描述 ----------
    "Janet Pai — UI / Visual Designer based in Taiwan. UI 經驗逾 10 年的設計師作品集。":
        "Janet Pai — UI / Visual Designer based in Taiwan, with over 10 years of UI experience.",
    "來嘉走走 | Janet Pai Portfolio": "Let's Go Chiayi | Janet Pai Portfolio",
    "繼茂橡膠2025新版 | Janet Pai Portfolio": "Jimao Rubber CRM 2025 | Janet Pai Portfolio",
    "穩穩信用-投資人 | Janet Pai Portfolio": "WenWen Credit – Investor | Janet Pai Portfolio",
    "穩穩信用-借款人 | Janet Pai Portfolio": "WenWen Credit – Borrower | Janet Pai Portfolio",
    "春浪 | Janet Pai Portfolio": "Spring Wave | Janet Pai Portfolio",
    "嘉義縣-鄒遊季主視覺（平面設計） | Janet Pai Portfolio": "Chiayi County – Tsou Journey Festival Key Visual (Graphic Design) | Janet Pai Portfolio",
    "來嘉走走（平面設計） | Janet Pai Portfolio": "Let's Go Chiayi (Graphic Design) | Janet Pai Portfolio",
    "嘉義縣美食展2025（平面設計） | Janet Pai Portfolio": "Chiayi County Food Expo 2025 (Graphic Design) | Janet Pai Portfolio",
    "LINE原創市集-我是小小太空人（平面設計） | Janet Pai Portfolio": "LINE Creators Market – I'm a Little Astronaut (Graphic Design) | Janet Pai Portfolio",
    "蠟筆小新-路跑海報（平面設計） | Janet Pai Portfolio": "Crayon Shin-chan – Fun Run Poster (Graphic Design) | Janet Pai Portfolio",
    "冰雪奇緣-集章冊（平面設計） | Janet Pai Portfolio": "Frozen – Stamp Rally Booklet (Graphic Design) | Janet Pai Portfolio",
    "Emergency Island（得獎作品） | Janet Pai Portfolio": "Emergency Island (Award) | Janet Pai Portfolio",
    "蝶中蝶LIGHT（得獎作品） | Janet Pai Portfolio": "Butterfly in Butterfly LIGHT (Award) | Janet Pai Portfolio",
    "與 Janet Pai 聯絡：APP、網站 UI/UX 設計合作。": "Contact Janet Pai for app and website UI/UX design collaborations.",

    # ---------- 首頁 ----------
    "我是Janet，一名UI設計師。": "I'm Janet, a UI designer.",
    "UI 經驗逾 10 年，追求感性科技與人性設計的設計思考": "Over 10 years in UI design, blending emotional technology with human-centered design thinking —",
    "是一名擅長把複雜步驟變簡單的設計師": "a designer who makes complex steps simple.",

    # ---------- About ----------
    "Hello，我是 Janet，UI 經驗逾 10 年的設計師。": "Hello, I'm Janet, a UI designer with over 10 years of experience.",
    "Hello，我是Janet": "Hello, I'm Janet",
    "我是一名 UI 經驗逾 10 年的設計師": "A UI designer with over 10 years of experience",
    "於2014年開始從事UI設計工作，迄今從事超過十年以上；任職期間獨立負責許多APP專案規劃與UI/UX設計，主要服務客戶有全家便利商店、裕隆汽車、工研院、遊戲橘子…等國內知名品牌，其心思細膩、設計風格獨特且切合品牌形象，深得客戶信任。":
        "I started working in UI design in 2014 and have more than ten years of experience. I have independently led the planning and UI/UX design of many app projects for well-known Taiwanese brands such as FamilyMart, Yulon Motor, ITRI and Gamania. My attention to detail and distinctive style that stays true to each brand have earned clients' trust.",
    "由於多年經歷跨足開發代工產業、研發與產品設計領域，優秀的設計能力與跨技術、部門及公司協調溝通是其身為APP設計師最具競爭力的強項，能同時達成「用戶體驗與開發順暢」的雙向目標，降低從企劃、設計執行到開發階段中，常見的跨部門對立問題。":
        "Having worked across outsourced development, R&D and product design, my greatest strengths as an app designer are strong design skills and the ability to communicate across technologies, departments and companies. I deliver both a great user experience and a smooth development process, reducing the friction that often arises between teams from planning and design through to development.",
    "除此之外，更主動精進相關技能，從以AI做為主要工具，多方嘗試各項設計工具、流程的導入評估，旨在精進設計品質與產出效率。":
        "I also actively sharpen my skills, using AI as a core tool and evaluating new design tools and workflows to raise both design quality and efficiency.",

    # ---------- Contact ----------
    "歡迎與我聯繫": "Get in touch",
    "如果你對我的作品有興趣，或有 APP、網站的 UI/UX 設計需求，": "If you're interested in my work or need UI/UX design for an app or website,",
    "歡迎透過以下方式與我聯絡，我會盡快回覆你。": "feel free to reach me below. I'll get back to you as soon as I can.",

    # ---------- 作品頁共用欄位 ----------
    "合作對象": "Partners",
    "角色": "Role",
    "團隊": "Team",
    "目的": "Goal",
    "專案類型": "Project type",
    "時程": "Timeline",
    "發想背景": "Background",
    "概述": "Overview",
    "流程與架構": "Flow & Structure",
    "設計流程": "Design Process",
    "目標": "Objective",
    "背景": "Background",
    "發想過程": "Ideation",
    "設計策略": "Design Strategy",
    "6 人": "6 people",
    "9 人": "9 people",
    "。": ".",
    "P2P的投資APP": "P2P investment app",
    "FinTech / 投資平台": "FinTech / Investment platform",
    "與嘉義縣文觀局合作、健行筆記和黃阿瑪的後宮生活合作的健行登山活動頁":
        "A hiking campaign website in partnership with the Chiayi County Cultural Affairs and Tourism Bureau, Hiking Biji and Fumeancats",

    # ---------- 來嘉走走 ----------
    "嘉義縣政府、嘉義縣文化觀光局、健行筆記、黃阿瑪的後宮生活":
        "Chiayi County Government, Chiayi County Cultural Affairs and Tourism Bureau, Hiking Biji, Fumeancats",
    "團隊總時程 6 週 | UX 執行 3 週 | UI執行 2 週": "6 weeks in total | UX 3 weeks | UI 2 weeks",
    "打造一個踐行者友善的活動網站": "Build a campaign website that's friendly to hikers",
    "我們有 5 人做嘉義縣以及旅遊 APP 相關資訊搜集，例如嘉義縣特色景點、美食、縣花……等，透過其更了解嘉義縣的特色。最初為以打造觀光 APP 為方向，而後因為打造 APP 投入金額、維護成本較高，評估打造 APP 不符合效應。":
        "Five of us researched Chiayi County and travel apps — local attractions, food, the county flower and more — to better understand what makes Chiayi special. We first set out to build a tourism app, but the high development and maintenance costs meant an app wasn't cost-effective.",
    "特色定稿": "Final Concept",
    "於是決定打造符合嘉義縣特色－登山，與現有登山資料的平台合作，製作登山活動網頁，並具以下特色：":
        "We decided to focus on one of Chiayi's highlights — hiking — and partner with an existing hiking platform to build a hiking campaign website with these features:",
    "結合品牌與社群": "Combines brands and communities",
    "活動形式推廣": "Promotion through a campaign",
    "複合文創 IP 三方綜效": "Three-way synergy with a creative IP",
    "長效期活動區間": "A long campaign period",
    "我們與健行筆記合作，結合嘉義縣文化觀光局的「慢遊嘉義」計畫，以及可愛的 IP「黃阿瑪的後宮生活」，融合登山路徑與嘉義景點資訊，再搭配我們的設計專長，打造出兼具豐富內容與優質體驗的網站。使用者只要透過本網站完成指定的 10 條登山路徑，即可解鎖":
        "Partnering with Hiking Biji, we combined the Chiayi County Cultural Affairs and Tourism Bureau's \"Slow Travel Chiayi\" program and the beloved IP Fumeancats, merging hiking trails with Chiayi travel information. With our design expertise, we built a website rich in content and pleasant to use. Users who complete the 10 designated trails through the site unlock ",
    "數位圖卡編輯功能": "a digital card editor",
    "，並獲得": " and receive ",
    "實體紙本證書": "a printed certificate",
    "研究競品的優勢和缺陷，使我對來嘉走走活動頁該如何發展以及我們的產品該如何讓使用者迅速上手，有了更清晰的雛形。":
        "Studying competitors' strengths and weaknesses gave me a clearer picture of how the campaign site should evolve and how to help users get started quickly.",
    "我們預測使用者在使用產品時的旅程，並將它們全部串再一起，檢視是否有滿足所有關鍵需求、功能轉換是否順暢。":
        "We mapped out the user journey end to end to check that every key need is met and that moving between features feels smooth.",
    "定義階段，透過問題陳述、假設，更好地去歸納出使用者的痛點和需求，並提出可能的解決方案。":
        "In the define phase, problem statements and hypotheses helped us pin down users' pain points and needs, and propose possible solutions.",

    # ---------- 繼茂橡膠 ----------
    "繼茂橡膠 GMORS": "Jimao Rubber GMORS",
    "將橡膠業務為使用對象的CRM APP做更新改版": "Redesign the CRM app used by Jimao Rubber's sales team",
    "提供繼茂橡膠公司的業務們進行客戶拜訪，並使其主管們可以追蹤最新消息":
        "Helps Jimao Rubber's sales reps manage client visits and lets their managers follow the latest updates",
    "原版本呈現": "The Original Version",
    "原版本的 CRM 是我們（麥思瀚特）的團隊所製作的，製作時間為十年前。而近期他們碰到了資安問題，原本的 APP 以及後台無法登入，希望我們加強資安問題。而此時我們也積極推動他們做 APP、後台的 UI 優化改善。透過我們以往的設計，我規劃了如下的優化方向。":
        "Our team built the original CRM ten years ago. Recently the client ran into a security issue that locked users out of the app and the admin system, and asked us to strengthen security. We also took the chance to propose a UI refresh for both the app and the admin system. Building on our previous design, I planned the following improvements.",
    "優化方向為以下特點：": "The improvements focus on:",
    "功能整合": "Feature integration",
    "呈現順序優化": "Better content order",
    "點擊邏輯化": "Logical tap flow",
    "視覺、操作更新": "Refreshed visuals and interactions",
    "功能整合：": "Feature integration: ",
    "以業務的角度去打造 APP。首頁提供整合功能，讓使用者感受到這是為自己打造的商品；呈現順序優化":
        "The app is designed from the sales rep's point of view. The home screen brings key features together so users feel it was made for them.",
    "呈現順序優化：": "Better content order: ",
    "藉由「建立客戶 &gt; 拜訪 &gt; 作業 &gt; 紀錄 &gt; 達標」之流程，將重點功能撈出來，以呈現在 APP 可以快速點擊的區塊":
        "Following the flow \"Add client &gt; Visit &gt; Task &gt; Record &gt; Goal\", key features are pulled out into areas of the app that are quick to tap.",
    "點擊邏輯化：": "Logical tap flow: ",
    "讓整體操作及使用流程上更有邏輯性，使用者清楚知道自己的重點項目，點擊也可以很快速":
        "The overall flow is more logical, so users know their priorities and can get there in just a few taps.",
    "主要操作步驟：新建 → 實踐 → 追蹤": "Main steps: Create → Act → Track",
    "原版本的 APP 在操作上不順手，功能規劃的使用邏輯性也不完整。我在新的版本上面凌亂打散在功能選單的內容整納在個別單元，像是『客戶』以及『申請』，讓使用者在操作上可以更快速找到自己想要的單元，並且可以直線型使用其功能。":
        "The original app was awkward to use and its features lacked a clear logic. In the new version, I gathered the features scattered across the menu into dedicated sections such as \"Clients\" and \"Requests\", so users can find what they need faster and complete tasks in a straight line.",
    "原版本APP優缺點分析": "Pros and cons of the original app",
    "在樹狀圖規劃時，可以將原本的功能不合理的地方重新審視，並整納出更簡化、帶有邏輯性的功能整合的流程。":
        "Mapping the site tree let me revisit what didn't make sense in the original features and arrive at a simpler, more logical structure.",
    "首頁內容更新和資安加強": "Updated home screen and stronger security",
    "首頁內容呈現當日的工作行程": "The home screen shows the day's schedule",
    "將原本分散在選單功能中的零散功能整納到底部導覽列": "Scattered menu features are gathered into the bottom navigation bar",
    "昔日的資安問題，透過登入步驟中增加『二階段驗證』來做加強": "Past security issues are addressed with two-factor authentication at sign-in",
    "申請與客戶獨立單元": "Dedicated Requests and Clients sections",
    "於『客戶』及『申請』將相關的功能整納其中": "Related features are grouped under \"Clients\" and \"Requests\"",
    "『申請』單元在高階層管理人員時，可透過左上方做申請和審批的切換": "Managers can switch between submitting and approving requests from the top-left of the \"Requests\" section",
    "『客戶』單元內部將不需要帶往內層的頁面直接該頁呈現，令使用者可以更直觀的使用 APP":
        "In \"Clients\", content that doesn't need its own page is shown in place, making the app more intuitive",

    # ---------- 穩穩信用-投資人 ----------
    "「讓新手也能輕鬆上手的投資體驗」": "A P2P investment app built around",
    "為核心理念打造的 P2P 投資 APP": "\"an investing experience even beginners can pick up easily\"",
    "原先只有網站版本的『穩穩信用』，需求方提出需有 APP 版本。在 APP 版本上要有吸睛、方便的金流操作流程以及令人願意停留在 APP 再次進行投資等主要需求。":
        "WenWen Credit originally existed only as a website, and the client asked for an app. The main requirements were an eye-catching, convenient payment flow and an experience that makes users want to stay and invest again.",
    "研究方法：問卷＋訪談＋競品分析": "Methods: surveys + interviews + competitive analysis",
    "洞察：80% 對風險不安、70% 想快速看報酬": "Insights: 80% feel uneasy about risk; 70% want to see returns quickly",
    "在製作前期，我們進行了投資多案的經驗使用者們做 QA 詢問。獲得了他們投資意願決定關鍵、吸引他們的借款者本身條件等寶貴經驗而規劃了初版本的 APP，並陸續經由不同版本的升級，到了目前的版本。":
        "Early on, we interviewed experienced investors who had backed many loans. Learning what drives their decisions and which borrower qualities appeal to them shaped the first version of the app, which has since evolved through several updates into the current one.",
    "視覺化風險與收益": "Visualized risk and returns",
    "情緒化設計語彙": "Emotional design language",
    "流程引導設計": "Guided flows",
    "主要操作步驟：探索 → 投資 → 追蹤": "Main steps: Explore → Invest → Track",
    "透過投資者本身的使用重點順序，將首頁做重點功能的彙整呈現，並以『案件列表』、『投資明細』和『會員中心』做 Tab bar 的主功能呈現。讓投資者在觀看案件 → 投資下單 → 觀看借款人還款狀況 → 財報彙整等流程，可以簡單的一條線呈現。":
        "Following investors' own priorities, the home screen gathers the key features, and the tab bar is built around \"Loans\", \"My Investments\" and \"Account\". Browsing loans → investing → tracking repayments → reviewing reports becomes one simple, straight path.",
    "會員專屬行動投資中心": "A mobile investment hub for members",
    "投資會員待處理訂單、帳戶儀表、當期回收分配金額": "Pending orders, account dashboard and this period's distributions",
    "最新案件上架通知，隨時掌握可投資案件": "Alerts for newly listed loans, so investors never miss an opportunity",
    "依投資人偏好提供不同主題類型，並可建立偏好投資屬性條件，由系統自動媒合案件，加速投資評估":
        "Themed collections based on investor preferences, plus saved criteria that let the system auto-match loans and speed up evaluation",
    "借貸人申請資訊（去識別化）完整揭露，會員能自主評估案件可靠度，謹慎評估投資風險":
        "Full (de-identified) borrower information, so members can judge reliability and assess risk carefully",
    "依照案件條件及預期投資金額，進行投資前報酬試算": "Pre-investment return calculator based on loan terms and the planned amount",
    "可檢視借貸人還款計畫；進行中案件即時同步繳款及回收分配情況": "Borrower repayment plans, with live payment and distribution updates for active loans",
    "分享案件資訊，邀請朋友共同參與認購投資": "Share loans and invite friends to invest together",
    "投資案件進度追蹤": "Investment progress tracking",
    "已投資生效案件繳款進度及分配明細": "Repayment progress and distribution details for active investments",
    "可查閱債權案件申貸原始資訊、每期分配報酬（包含遲繳天數記錄與滯納金計算）、合約相關文件（包含債權轉讓歷程）":
        "Original loan details, returns for each period (including late days and late fees) and contract documents (including transfer history)",
    "當借款人遲繳、逾期時，將由專人進行催收程序，並揭露催收進度及明細": "If a borrower pays late, a dedicated team handles collection, with progress and details disclosed",
    "投資成效數據及圖表": "Performance data and charts",
    "可依設定週期區間，完整呈現各期投資收益數據": "Returns for every period, shown over any chosen date range",
    "依據案件進度分類：進行中、已結案，揭露回收分配投資金額結構、數據及案件明細查詢":
        "Loans grouped by status (active or closed), with distribution breakdowns, data and loan details",

    # ---------- 穩穩信用-借款人 ----------
    "打造借款人輕鬆借款的好工具：": "A tool that makes borrowing easy:",
    "借貸試算容易、還款內容一目瞭然等": "simple loan calculations and repayments that are clear at a glance",
    "在初期發想階段，我發現借款人在流程中的操作行為相當單一，例如「借款試算 → 申請審核中 → 繳款中 → 繳款完成」，再回到試算頁面形成循環。基於這樣的使用特性，我設計了無頂部與底部導覽列的介面結構，讓":
        "Early in ideation, I noticed that borrowers follow a very linear flow — \"Loan estimate → Under review → Repaying → Paid off\" — and then loop back to the estimate. Based on this, I designed an interface without top or bottom navigation bars, ",
    "操作更直覺，使用者能專注於當前階段的任務": "making it more intuitive and letting users focus on the task at hand",
    "整體設計以借款人的使用情境為出發點，針對每個階段有限的操作狀態，加入階段性動畫引導，讓":
        "The design starts from the borrower's situation. Since each stage offers only a few actions, I added animated guidance for each stage, ",
    "等待過程更具陪伴感與節奏性": "so waiting feels accompanied and well-paced",
    "，減輕使用者的焦慮與無聊感。": " and users feel less anxious or bored.",
    "在視覺呈現上，考量到借款人常因申請受阻而感到灰心，我選擇了":
        "Visually, since borrowers are often discouraged by rejected applications, I chose ",
    "積極正向的配色與友善的圖像語彙": "positive colors and friendly imagery",
    "，營造出安心、充滿希望的介面氛圍，使整體體驗更溫暖且具信任感。":
        " to create a reassuring, hopeful atmosphere that makes the whole experience warmer and more trustworthy.",
    "以借款人視角出發，降低使用過程中的挫折與焦慮，並透過動態與色彩設計傳達「信任感與希望感」，提升整體使用體驗。":
        "Design from the borrower's perspective to reduce frustration and anxiety, using motion and color to convey trust and hope and improve the overall experience.",

    # ---------- 春浪 ----------
    "方便觀看藝人的表演時刻表": "An app for checking artists' set times",
    "以及表演舞台的APP": "and festival stages",
    "以操作的使用優先順序，設計畫面的亮點及使用順序。": "Screen highlights and flow are designed around users' priorities.",
    "像是該次春浪的主視覺 → 購票 → 表演日期 → 舞台 → 表演藝人": "For example: this year's key visual → Tickets → Dates → Stages → Artists",

    # ---------- 平面設計 ----------
    "主視覺設計 | banner設計 | LINE圖卡設計": "Key visual | Banner design | LINE card design",
    "Logo設計 | 紙本證書設計 | 插畫設計": "Logo design | Certificate design | Illustration",
    "展場設計 | 贈品設計 | 紀念品設計": "Booth design | Giveaway design | Souvenir design",
    "主視覺設計 | logo設計 | 海報設計": "Key visual | Logo design | Poster design",
    "集章冊編排": "Stamp booklet layout",
    "紙本證書": "Printed Certificate",
    "插畫設計": "Illustration",
    "贈品設計": "Giveaway Design",
    "紀念品設計": "Souvenir Design",
    "山豬鑰匙圈": "Wild boar keyring",
    "毛氈袋": "Felt bag",
    "行李束帶": "Luggage strap",
    "LINE圖卡設計": "LINE Card Design",
    "banner設計": "Banner Design",

    # ---------- 得獎作品 ----------
    "獎項": "Award",
    "用途": "Purpose",
    "使用對象": "Users",
    "材質": "Materials",
    "設計心得": "Reflections",
    "以往海上災難，由於海浪洶湧，救難人員難以看見遇難人民。因此設計小背包式的個人救難艇背包，以大型的面積紅色救難艇增加救援機會":
        "In past disasters at sea, rough waves made it hard for rescuers to spot people in the water. This compact backpack holds a personal life raft whose large red surface makes survivors easier to find.",
    "海上活動人員、觀光客": "People working at sea and tourists",
    "充氣氣墊、海上渲染劑、雷射光": "Inflatable raft, sea dye marker, laser light",
    "此案為大學競賽課程設計案。很幸運地入圍了紅點設計獎。與當時的同學們組了設計小隊，一同從尋找議題、找到適合發展的項目，進而解決討論及解決問題真的是很寶貴的經驗":
        "This was a competition project from a university design course, and we were lucky to be shortlisted for the Red Dot Award. Working as a team with classmates — finding the issue, choosing what to develop, then discussing and solving problems together — was a truly valuable experience.",
    "燈飾設計。欲讓觀看者有驚奇的感覺，因為本燈飾設計為走近、走遠就會有不同的效果":
        "A lighting design meant to surprise viewers: the effect changes as you walk closer or farther away.",
    "在藝術方面，由於現代人生活忙碌，欲透過本設計達到藝術治療效果":
        "Artistically, it aims to offer a moment of art therapy for people with busy modern lives.",
    "一般消費者、藝術治療需求者": "General consumers and people seeking art therapy",
    "銅、塑膠片、燈泡、鐵鍊": "Copper, plastic sheets, light bulb, iron chain",
    "運用錯視手法（scanimation），結合當觀者移動，圖案便也會有所變化的圖型以及與錯視圖案相輔相成之條狀紋的籠子":
        "It uses scanimation: a pattern that changes as the viewer moves, paired with a striped cage that works with the optical illusion.",
    "蝶中蝶透過翅膀的拍動，來做為錯視手法的中心。因此只要經過燈飾，就可以發現蝴蝶似飛舞的變化":
        "The flapping wings are at the heart of the illusion, so anyone walking past sees the butterflies seem to fly.",

    # ---------- AMS 差勤管理系統（tools/12_ams_page.py） ----------
    "AMS 差勤管理系統": "AMS Attendance Management System",
    "AMS 差勤管理系統 | Janet Pai Portfolio": "AMS Attendance Management System | Janet Pai Portfolio",
    "為製造業集團打造的差勤系統，整合請假、加班、出勤證明與特殊假種額度的「申請 → 簽核 → 查詢」流程":
        "An attendance system for a manufacturing group, bringing leave, overtime, attendance proof and special leave quotas into one “apply → approve → track” flow",
    "繼茂橡膠 GMORS": "GMORS (Jimao Rubber)",
    "讓同仁快速送單、主管一次批完、人事單位少追人":
        "Let staff submit fast, let managers approve in one go, and let HR stop chasing people",
    "企業內部系統 / 差勤管理（Web + RWD）": "Internal enterprise system / Attendance management (Web + RWD)",
    "差勤表單牽涉申請人、主管單位、人事單位、管理員四種角色。每張單都有簽核期限（SLA），沒在期限內簽完就會作廢；加班單核准後，還要再拿打卡紀錄覆核實際工時。":
        "Attendance forms involve four roles: applicants, managers, HR and admins. Every form has an approval deadline (SLA) and is voided if it isn't signed in time; approved overtime must then be checked against clock-in records.",
    "一個入口送出請假、加班、出勤證明、特殊假種額度": "One entry point for leave, overtime, attendance proof and special leave quotas",
    "關卡簽核時限與剩餘簽核時間直接標在列表上": "Approval deadlines and time left shown right in the list",
    "勾選多筆，一次核准或駁回": "Select several forms and approve or reject them at once",
    "加班覆核時，申請時間與打卡時間並排比對": "Overtime review puts requested hours next to clock-in times",
    "以 Ant Design 為基礎延伸，規劃 10 大模組，Web 240 張、RWD 120 張畫面。同仁從首頁就能看到當天班次與待辦，主管在「簽核執行」處理所有待簽單，人事單位另有統一指派、批次匯入，以及後台的 SLA、通知、申請阻擋設定。":
        "Built on Ant Design, the system spans 10 modules, with 240 web and 120 RWD screens. Staff see today's shift and to-dos on the home page, managers handle every pending form in Approvals, and HR gets bulk assignment, batch import, and back-office settings for SLA, notifications and request blocking.",
    "角色與權限": "Roles & permissions",
    "表單類型與狀態": "Form types & states",
    "畫面編碼規則": "Screen numbering",
    "例外狀態": "Edge states",
    "切圖交付": "Asset handoff",
    "每個模組下方註明主要使用角色，在架構階段就講清楚「誰會看到這一頁」。畫面採「群組 X.Y＋字母」編碼，三百多張畫面，設計、PM、工程都能一秒找到同一張。":
        "Each module lists its main roles, so “who sees this page” is settled at the architecture stage. Screens are numbered “group X.Y + letter”, so design, PM and engineering can find the same one of 300+ screens in a second.",
    "把 6 條最常走的路線從頭串到尾：請假核准、加班覆核、特殊假種額度、批次匯入、取消簽核中申請、撤銷已通過申請，確認跨角色交接沒有斷點。":
        "The 6 most common journeys are mapped end to end: leave approval, overtime review, special leave quotas, batch import, withdrawing a pending form and revoking an approved one, to make sure no hand-off between roles breaks.",
    "首頁就是今天的差勤儀表板": "The home page is today's attendance dashboard",
    "目前所在的上班時段以黃框亮起，班次、休息時間、打卡紀錄一眼看完；右側把「簽核中」與「遲到待處理」的單據排在最前面，處理截止時間用紅字提醒。":
        "The current work period lights up in a yellow frame, so shift, breaks and clock-ins read at a glance; on the right, pending forms and late arrivals to resolve come first, with deadlines in red.",
    "待簽核 101 張，勾一勾一次批完": "101 forms to approve? Tick and clear them in one go",
    "列表直接帶出「關卡簽核時限」與「剩餘簽核時間」，快逾時的用色塊標示；勾選後底部浮出操作列，可以批量核准或駁回。頂部提示條提醒每月結算截止，避免單據被作廢。":
        "The list shows each step's deadline and the time left, with color tags on forms about to expire; selecting forms brings up an action bar to approve or reject in bulk. A banner on top reminds approvers of the monthly cut-off so forms aren't voided.",
    "加班覆核，打卡時間就在旁邊": "Overtime review, with clock-in times right beside it",
    "「覆核實際工時」每個欄位旁邊以橘字標出對應的打卡時間，覆核的人不用另開報表比對；右側的簽核歷程與活動紀錄，誰在什麼時候簽了什麼一清二楚。":
        "Each field under “Actual hours” shows the matching clock-in time in orange, so reviewers don't need a separate report; the approval history and activity log on the right show who signed what, and when.",
    "RWD 行動版": "RWD mobile version",
    "以 375 寬重新排版，首頁資訊改成單欄堆疊；送單、批量簽核、明細查詢都有對應畫面，不在座位上也能處理。":
        "Re-laid out at 375 px wide with the home page in a single column; submitting, bulk approval and form details all have mobile screens, so work gets done away from the desk.",
    "先畫角色，再畫畫面": "Map the roles before the screens",
    "同一張單在四種角色眼中是四種頁面，IA 階段就標好角色，後面少改一輪。":
        "One form is four different pages to four roles; tagging roles in the IA saves a round of rework later.",
    "狀態比畫面多": "There are more states than screens",
    "簽核中、已駁回、撤銷中、逾時、空畫面、多語系多行……把例外狀態列齊，才是企業系統真正的工作量。":
        "Pending, rejected, revoking, overdue, empty, multilingual multi-line… listing every edge state is the real work of an enterprise system.",
    "命名也是設計": "Naming is design too",
    "統一的畫面編碼，讓 PM、工程、設計講的是同一張圖，交付和回頭修改都更快。":
        "Consistent screen numbers keep PM, engineering and design talking about the same screen, so handoff and revisions move faster.",
}

# 燈箱按鈕等介面文字在 assets/lightbox.js 裡，依 <html lang> 自動切換，不在這裡。
