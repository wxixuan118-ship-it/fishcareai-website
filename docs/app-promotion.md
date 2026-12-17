# 官网 App 推广卡片

> 面向：维护 fishcareai.com 的开发者。说明站内 App 推广（卡片、浮动条、/app/ 人群区）怎么工作、怎么改。
> 相关文件：`assets/app-cta.js`、`assets/site-compliance.js`、`app/index.html`。

## 1. 三个位置

| 位置 | 代码 | 出现在哪 |
| --- | --- | --- |
| 正文软卡片 | `assets/app-cta.js` | 鱼病页、指南、混养页（配对页和物种汇总页）、物种页、tank-sizes / tanks、工具结果下方、首页推广条 |
| 浮动条 | `assets/site-compliance.js` 的 `setupAppBanner()` | 除 /app/、admin、删除账号等页面外的所有页面；可关闭，关闭后 7 天内不再出现 |
| /app/ 人群区 | `app/index.html` 的 `#who-its-for` | 每个人群一张卡片，锚点 `#for-...` 是软卡片在电脑端的跳转目标 |

## 2. 按人群写文案

`app-cta.js` 里 `audienceOf(path)` 按页面路径判断读者是哪类人，再从 `AUDIENCES` 取文案。判断顺序有意义，先命中先用：

| 人群 | 判断依据（路径包含） | /app/ 锚点 |
| --- | --- | --- |
| `sick` 鱼生病 | `/fish-health/`、`/aquarium-fish-diseases/`、symptom、treatment、disease、ich-、fin-rot | `#for-sick-fish` |
| `stock` 混养/选鱼 | `/compatibility/`、tank-mates、stocking；tank-size、`/tank-sizes/`、`/tanks/` | `#for-stocking` |
| `pond` 锦鲤池塘 | koi、pond | `#for-ponds` |
| `salt` 海水/礁石 | saltwater、reef、marine、tang、clownfish、grouper、goby 等 | `#for-saltwater` |
| `cycle` 新缸 | cycle、cycling、new-tank、set-up-a-fish-tank | `#for-new-tanks` |
| `water` 测水 | 独立词段 water、nitrate、ammonia、nitrite、cloudy、-ph、aquarium-log、algae 相关 | `#for-water-testing` |
| `feeding` / `plan` / `care` | feed/eat/food；equipment/heater/substrate/filter；其余 | `#for-daily-care` |

每个人群有 `heading`（读者的问题）、`body`（能解决它的功能）、`plus`（小字：哪些需要 FishCare Plus）、`anchor`。小字前面会自动加上"Free to download for <设备>."。

`site-compliance.js` 的 `barLine(path)` 用同一套顺序给浮动条选一句话。**改人群时两个文件一起改。**

## 3. 卡片放在哪

- **鱼病页**：页面里写死的 `[data-app-cta]` 免费测水框。手机上被换成"生病"卡片（直达商店），电脑上保留测水工具链接；长页面在 FAQ 前再加一张。
- **工具页**：`TOOLS` 表按 slug 配 `ready`（结果出现的选择器）和人群。`changed: true` 表示结果区一开始有占位内容，变化后才算出结果；`inside: true` 把卡片放进结果区内部（锦鲤工具的结果和表单在同一个网格里）。循环追踪、症状检查、用药计划、换水计划四个页面有自己的 `.app-next` 卡片和内联 `fcAppHook`，不走 `TOOLS`。
- **其他页面**：`placeAutoBox()` 放在 FAQ 前；h2 超过 10 个的长文再在第 4 个 h2 前放一张。`<article>` 里至少有 2 个 h2 才用它，否则用 `<main>`（tank-sizes 页用 `<article>` 做小卡片）。
- **首页推广条**：手写的 `[data-app-links="home-band"]`，脚本只改链接和埋点。

新页面要出现卡片，需要加载脚本：

```html
<script defer src="/assets/site-compliance.js?v=<版本>"></script>
<script defer src="/assets/app-cta.js?v=<版本>"></script>
```

## 4. 链接和埋点

- 1.4.0 起每个卡片属于五个来源之一（`SOURCES`：`health`、`freshwater`、`reef`、`koi`、`identify`，由 `sourceOf(人群)` 决定），来源决定按钮文案（Track My Fish’s Recovery / Manage My Aquarium / Track My Reef Tank / Protect My Koi / Identify My Fish）、旁边的 “First tank free” / “First pond free”，以及电脑端按钮的落地页（`/aquarium-app/`、`/saltwater-aquarium-app/`、`/koi-pond-app/`；health 去 `/app/#for-sick-fish`，identify 去 `/identify/`）。
- iOS → App Store，带 `pt`（provider token）和 `ct=<来源>`；安卓 → Google Play，带 `referrer=utm_source=website&utm_medium=web&utm_campaign=<来源>&utm_content=<位置>`；电脑 → 落地页按钮 + 二维码（二维码仍是通用的 `ct=fc_qr`）。商店专属页获批前都用通用商店页。
- 浮动条（`site-compliance.js` 的 `appSource()`）和四个工具页内联的 `fcAppHook` 用同一套来源。
- GA4 事件：`app_cta_view`、`app_cta_click`（旧名，保持历史连续）和 `app_promo_view`、`app_promo_click`、`app_store_click`、`google_play_click`。
- 参数：`source`、`cta_text`（1.4.0 起），`placement`（位置）、`variant`（软卡片为 `soft-<人群>-<app-store|play|qr>`；鱼病页电脑端的测水框为 `water-checker`）、`page_category`、`page_type`、`destination`。

## 5. 改文案的规矩

- **只写两个商店里都已上线的版本有的功能。** 安卓分阶段发布期间，大多数安卓用户还在旧版本上。
- 不写价格以外的承诺：不写 free trial、unlimited、评分、用户数、"diagnose"、"最准确"。
- 动手前对照 `../fishcare-ai-app/src` 里对应版本的代码，确认功能和免费范围。
- `/app/` 人群区、`AUDIENCES`、`barLine()` 三处保持一致。

## 6. 发布

1. 改完后，把全站 `app-cta.js` 和 `site-compliance.js` 的 `?v=` 换成新版本号（Cloudflare 缓存 /assets 4 小时）：
   ```bash
   grep -rlE '(app-cta|site-compliance)\.js\?v=<旧>' --include='*.html' . | xargs sed -i '' -E 's#(app-cta|site-compliance)\.js\?v=<旧>#\1.js?v=<新>#g'
   ```
   用 Prerender 生成的页面（首页等）也要在生成脚本里同步。
2. 本地 `python3 -m http.server` 预览，分别用 iPhone、安卓、电脑 UA 检查卡片位置、文案和链接。
3. main 推送后约 2 分钟自动上线。远端是 HTTPS 无凭据，推送用 SSH：`git push git@github.com:wxixuan118-ship-it/fishcareai-website.git main`。

## 7. 推广视频

视频源项目在 `fishcare-ai-app/marketing/promo-video/`（见那里的 README）。官网上用的是 1.2.0 版的压缩版，在分支 `release/app-1.2.0-video`，**1.2.0 在两个商店都上线后再合并**：

- 文件：`assets/video/fishcare-<片>-<landscape|portrait>-v120.mp4` 和同名 `.webp` 封面；720p、H.264 CRF 27、AAC 96k、faststart，每条 0.6–1.3 MB。片：`main`（30s）、`sick`、`newtank`、`pond`、`reef`（15s）。
- /app/ `#tour`：总片，接近视口才加载，可见时静音循环播放，有开声音按钮；减少动态效果的用户不自动播放，显示播放控件。
- /app/ 人群卡片（`#for-sick-fish`、`#for-new-tanks`、`#for-ponds`、`#for-saltwater`）的 "Watch the 15-second tour" 按钮：点开弹窗播放，点之前不加载。
- 宽度 ≤ 760px 用竖版，其余用横版。
- GA4：`app_video_play`、`app_video_complete`、`app_video_sound_on`，参数 `video`、`placement`（`app-tour` / `app-audience-card`）、`format`。
- 页面 `<head>` 有总片的 VideoObject 结构化数据；正式合并时把 `uploadDate` 改成上线日期。
- 换视频：文件名里的 `v120` 换成新版本号（Cloudflare 会缓存旧文件），同步改 HTML 和结构化数据。
- 背景音乐来自 HeyGen 曲库，合并前确认商用授权。
