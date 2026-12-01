# 北海道沉浸式旅遊 Hokkaido Immersive Travel

**線上版：[https://ctsqadepart-cyber.github.io/hokkaido-immersive/](https://ctsqadepart-cyber.github.io/hokkaido-immersive/)**（上傳 GitHub 後生效；手機也能開啟）

類似 Google Immersive View 的**日本北海道 3D 互動旅遊網站**，依北海道傳統的四大區域——道央、道南、道北、道東——各收錄 10 個景點，共 40 個。

**不使用任何付費 API，也不需要任何金鑰**（Mapillary 街景為選用，見下方說明）。

## 功能

| # | 功能 | 說明 |
| --- | --- | --- |
| 1 | 3D 地圖視圖 | CesiumJS 3D 地球；國土地理院約 10 m 解析度高程＋航空照片，景點周邊有 OpenStreetMap 3D 建築 |
| 2 | 自由飛行 | 桌機 W/A/S/D、Q/E、滑鼠拖曳轉向、Shift 加速；手機虛擬搖桿＋升降鈕；自動防撞地 |
| 3 | 景點標記 | 40 個景點，依類別（湖泊、岬角、花田、溫泉、山岳、城郭、老街、動物園等）顯示圖示、光柱與名稱；可依地區篩選、三語搜尋 |
| 4 | 沉浸模式 | 點景點後以電影運鏡飛入並自動環繞，可隨時拖曳改變角度 |
| 5 | 街景照片 | 精選 Wikimedia Commons 照片輪播＋即時查詢附近照片；燈箱支援縮放、滑動；Three.js 環景照片；Mapillary 街景 |
| 6 | 模擬旅遊路線 | 6 條路線，無人機沿空中弧線飛行、鏡頭追蹤，每站自動環繞並朗讀介紹 |
| 7 | 景點歷史資訊 | 每個景點有簡介、歷史、旅遊提示與維基百科連結 |
| 8 | 語音導覽 | 瀏覽器內建語音合成（Web Speech API），依語言自動選擇聲音 |
| 9 | 多語言 | 繁體中文／日本語／English，介面與景點內容皆完整翻譯 |
| 10 | 夜景模式 | 底圖轉為夜色、建築亮燈、光柱發光；時間滑桿可調整太陽位置與陰影 |
| 11 | 全螢幕模式 | Fullscreen API；iPhone 改為隱藏介面，並可「加入主畫面」以 App 形式全螢幕開啟 |
| 12 | 支援手機 | 底部抽屜式面板、觸控手勢、依裝置效能自動調整畫質 |
| 13 | JSON 資料 | 景點、路線、介面文字、設定、建築皆為 `data/` 下的 JSON |

## 景點（四區）

| 區域 | 範圍（振興局） | 景點 |
| --- | --- | --- |
| 道央 | 石狩・空知・後志・膽振・日高 | 札幌大通公園・電視塔、札幌藻岩山夜景、小樽運河、積丹神威岬、羊蹄山與二世谷、支笏湖、洞爺湖與昭和新山、登別溫泉・地獄谷、烏波波伊（民族共生象徵空間）、襟裳岬 |
| 道南 | 渡島・檜山 | 函館山夜景、五稜郭、函館元町・八幡坂、立待岬、湯之川溫泉、惠山、大沼國定公園、燈塔聖母特拉普派修道院、松前城、奧尻島 |
| 道北 | 上川・留萌・宗谷 | 富良野富田農場、美瑛青池、美瑛四季彩之丘、旭山動物園、大雪山旭岳、層雲峽、稚內港北防波堤穹頂、宗谷岬、利尻島、禮文島 |
| 道東 | 鄂霍次克・十勝・釧路・根室 | 知床五湖、摩周湖、屈斜路湖、阿寒湖與愛奴村、釧路濕原、陶修別川橋梁（十勝）、納沙布岬、野付半島・椴原、網走流冰、能取湖珊瑚草 |

> 富良野、美瑛、旭川在行政區劃上屬於上川地方，因此歸入道北。

路線：道央（札幌・小樽與溫泉）、道南（函館與開港歷史）、道北（花田・大雪山到日本最北端）、道東（濕原・火山湖與知床）、北海道夜景之旅、北海道四區縱貫大旅行。

## 快速開始

```powershell
py -3 tools/serve.py
```

開啟 <http://127.0.0.1:9000/>。Windows 也可以直接雙擊 `啟動網站.cmd`。詳細的安裝、部署到 GitHub Pages、手機測試與資料更新方式請見 **[INSTALL.md](INSTALL.md)**。

> 網站使用 ES 模組與 `fetch()` 讀取 JSON，直接雙擊 `index.html`（`file://`）無法執行，必須透過 HTTP 開啟。

## 專案結構

```text
hokkaido-immersive/
├─ index.html               網頁主體（工具列、清單、詳細面板、各種 HUD）
├─ manifest.webmanifest     PWA 設定（加入主畫面後全螢幕開啟）
├─ css/style.css            全站樣式（桌機＋手機）
├─ js/
│  ├─ main.js               進入點：讀取資料、建立模組、綁定按鈕
│  ├─ viewer.js             建立 Cesium 場景、底圖、道界
│  ├─ terrain.js            國土地理院高程 → Cesium 地形（免 ion）
│  ├─ markers.js            景點圖釘、光柱、名稱標籤
│  ├─ buildings.js          OSM 3D 建築（靠近時才載入，夜晚亮燈）
│  ├─ immersive.js          沉浸模式：飛入、環繞、展望台視角
│  ├─ flight.js             自由飛行（鍵盤、滑鼠、觸控搖桿）
│  ├─ tour.js               模擬旅遊路線（弧線飛行、追蹤鏡頭、語音）
│  ├─ gallery.js            照片輪播、附近照片、燈箱、Mapillary
│  ├─ panorama.js           Three.js 環景照片檢視
│  ├─ daynight.js           時間與夜景模式
│  ├─ speech.js             語音導覽（Web Speech API）
│  ├─ i18n.js               多語言
│  ├─ ui.js                 清單、篩選、面板內容
│  └─ util.js               共用工具與事件匯流排
├─ data/
│  ├─ config.json           網站設定（圖資網址、起始視角、Mapillary Token）
│  ├─ places.json           景點（座標、三語文字、照片、鏡頭角度）
│  ├─ routes.json           旅遊路線
│  ├─ i18n.json             介面文字
│  ├─ hokkaido-outline.json    北海道界
│  └─ buildings/            各區域 3D 建築（index.json＋每區一檔）
├─ assets/icons/            網站與主畫面圖示
├─ tools/                   Python 工具（全部只用標準函式庫）
│  ├─ serve.py              本機預覽伺服器（大檔案以 chunked 傳輸）
│  ├─ check.py              資料檢查（部署前自動執行）
│  ├─ fetch_buildings.py    從 OSM 下載建築＋計算地面高度
│  ├─ fetch_outline.py      下載北海道界
│  ├─ make_credits.py       依 places.json 產生 CREDITS.md
│  └─ make_icons.py         產生 PNG 圖示
├─ .github/workflows/pages.yml   自動部署到 GitHub Pages
├─ CREDITS.md               資料來源與照片授權
├─ INSTALL.md               安裝與部署說明
└─ 啟動網站.cmd              Windows 一鍵預覽
```

## 新增或修改景點

1. 在 `data/places.json` 的 `places` 加入一筆資料（可複製現有景點修改）：
   - `coords`：`[經度, 緯度]`；`elevation`：地面標高（公尺）
   - `camera`：沉浸模式的鏡頭方位 `heading`（度，北＝0）、俯角 `pitch`（負值往下看）、距離 `range`（公尺）
   - `name`／`summary`／`history`／`tips`：三種語言的文字
   - `photos`：Wikimedia Commons 檔名、作者、授權
   - 選用：`panorama`（寬幅全景照片）、`viewpoint`（展望台座標）、`buildings`（建築區域 id）、`wiki`
2. 要加到路線，在 `data/routes.json` 的 `stops` 加上景點 `id`。
3. 執行 `py -3 tools/make_credits.py` 更新授權清單，再執行 `py -3 tools/check.py` 檢查。

## 使用的技術與為何不需要付費 API

- **CesiumJS**：只用開源引擎本身，不連 Cesium ion（ion 的地形、建築、地名搜尋需要帳號）。
- **地形**：`terrain.js` 把國土地理院的 PNG 高程磚即時轉成 Cesium 地形；日本以外改用 AWS Open Data 的 Terrain Tiles。
- **3D 建築**：事先用 Overpass API 下載 OSM 建築輪廓並算好地面高度，存成 JSON 隨網站發佈。
- **照片**：直接顯示 Wikimedia Commons 的圖片並標示作者與授權；附近照片用 Commons 公開 API 即時查詢。
- **語音**：瀏覽器內建的語音合成，不經過任何雲端服務。
- **Mapillary**：官方 API 需要（免費的）存取權杖。未設定時網站提供「在 Mapillary 開啟」連結；設定後會直接嵌入互動街景（見 INSTALL.md）。

## 授權

程式碼可依需要自行選擇授權後發佈；照片與圖資的授權請見 [CREDITS.md](CREDITS.md)。使用 OpenStreetMap 圖磚時請遵守其 [Tile Usage Policy](https://operations.osmfoundation.org/policies/tiles/)，流量大時應改用自架或其他圖磚服務。
