# 内容相似度扫描：https://www.fishcareai.com

生成于 2026-12-10。950 个页面、450,775 个页面对。

## 口径

- 结构 / 提纲 / 用词 / 模板重合：见 SKILL.md。"无关页面基线"取不同页面族之间页面对的分位数：用词相似 p99.5 = 0.20，模板重合 p99 = 0.01。
- 神经语义：**没有跑**（Ollama 不可用或被跳过），只有用词层面的判断，抓不到换了说法的重复。
- Search Console：**没有数据**。下面的处理建议都只是初稿，合并或 noindex 前必须看曝光和排名。
- 处理原则：有排名的页面只加强、不合并；动任何页面前逐页确认它的关键词、外链和意图。

## 页面族

| 页面族 | 页数 | 词数中位 | 结构 | 提纲 | 用词 | 模板重合 | 神经 centered | 判断 |
|---|---|---|---|---|---|---|---|---|
| `/species/*` | 265 | 938 | 0.84 | 0.86 | 0.20 | 0.65 | – | 模板化明显 |
| `/fish-health/fish/*` | 252 | 1499 | 1.00 | 0.71 | 0.47 | 0.62 | – | 模板化明显 |
| `/compatibility/{species}` | 91 | 1938 | 1.00 | 1.00 | 0.73 | 0.72 | – | 模板化明显 |
| `/guides/*` | 43 | 1690 | 0.17 | 0.00 | 0.10 | 0.00 | – | 健康 |
| `/calculators/*-tank-size` | 33 | 986 | 0.48 | 0.18 | 0.37 | 0.19 | – | 健康 |
| `/guides/puffer-fish-care/*` | 20 | 991 | 0.40 | 0.08 | 0.17 | 0.00 | – | 健康 |
| `/identify/*` | 19 | 1474 | 0.59 | 0.00 | 0.22 | 0.03 | – | 健康 |
| `/tools/*` | 18 | 1333 | 0.09 | 0.00 | 0.10 | 0.00 | – | 健康 |
| `/guides/grouper-fish-care/*` | 11 | 1289 | 0.48 | 0.08 | 0.21 | 0.01 | – | 健康 |
| `/guides/snakehead-fish-care/*` | 10 | 1278 | 0.40 | 0.07 | 0.23 | 0.00 | – | 健康 |
| `/guides/tang-fish-care/*` | 10 | 1354 | 0.48 | 0.08 | 0.20 | 0.01 | – | 健康 |
| `/guides/parrot-fish-care/*` | 9 | 1145 | 0.42 | 0.08 | 0.15 | 0.00 | – | 健康 |
| `/tank-sizes/N-gallon-fish-tank` | 8 | 5424 | 0.97 | 0.48 | 0.54 | 0.17 | – | 健康 |
| `/aquarium-fish-diseases/*` | 7 | 1580 | 0.17 | 0.04 | 0.56 | 0.12 | – | 健康 |
| `/amphibians/axolotl/*` | 6 | 3236 | 0.97 | 0.04 | 0.37 | 0.04 | – | 健康 |
| `/guides/{x}-fish-care` | 5 | 2824 | 0.07 | 0.02 | 0.18 | 0.01 | – | 健康 |
| `/wiki/{x}` | 5 | 924 | 0.99 | 0.82 | 0.25 | 0.10 | – | 健康 |
| `/guides/{x}-care` | 4 | 2144 | 0.16 | 0.08 | 0.14 | 0.01 | – | 健康 |
| `/wiki/*` | 4 | 1520 | 0.06 | 0.00 | 0.03 | 0.00 | – | 健康 |

## 模板族逐页

这些族内页面对数量太多，不逐对列出，按页给建议。完整列表在 pages.csv。

### `/species/*`（265 页）

已经和兄弟页拉开差距（模板重合 < 0.3）：`/species/achilles-tang`、`/species/altum-angelfish`、`/species/angelfish`、`/species/archer-fish`、`/species/badis`、`/species/betta-fish`、`/species/black-neon-tetra`、`/species/blind-cave-tetra`、`/species/bolivian-ram`、`/species/bronze-cory`、`/species/bristlenose-pleco`、`/species/congo-tetra`、`/species/demasoni`、`/species/dwarf-gourami`、`/species/emerald-catfish`、`/species/fairy-cichlid`、`/species/flying-fox`、`/species/forktail-blue-eye`、`/species/four-eyed-fish`、`/species/giant-gourami`、`/species/goldfish`、`/species/golden-orfe`、`/species/guppy`、`/species/harlequin-rasbora`、`/species/honey-gourami`、`/species/iridescent-shark`、`/species/keyhole-cichlid`、`/species/kuhli-loach`、`/species/molly`、`/species/mudskipper`、`/species/motoro-stingray`、`/species/neon-tetra`、`/species/orange-chromide`、`/species/otocinclus`、`/species/peacock-spiny-eel`、`/species/platy`、`/species/pristella-tetra`、`/species/three-spot-gourami`、`/species/upside-down-catfish`、`/species/zebra-loach`、`/species/zebra-danio`。这些页的写法可以当作重写样板。

最像兄弟页的几页：`/species/tiger-barb` 0.87、`/species/white-cloud-mountain-minnow` 0.87、`/species/bala-shark` 0.86、`/species/cherry-barb` 0.86、`/species/celestial-pearl-danio` 0.85、`/species/rummy-nose-tetra` 0.85、`/species/blood-parrot-cichlid` 0.85、`/species/flowerhorn-cichlid` 0.85。

### `/fish-health/fish/*`（252 页）

最像兄弟页的几页：`/fish-health/fish/guppy` 0.97、`/fish-health/fish/molly` 0.97、`/fish-health/fish/betta-fish` 0.97、`/fish-health/fish/harlequin-rasbora` 0.97、`/fish-health/fish/discus` 0.96、`/fish-health/fish/neon-tetra` 0.96、`/fish-health/fish/honey-gourami` 0.96、`/fish-health/fish/blood-parrot-cichlid` 0.96。

### `/compatibility/{species}`（91 页）

已经和兄弟页拉开差距（模板重合 < 0.3）：`/compatibility/blue-tang`、`/compatibility/coral-beauty`、`/compatibility/firefish-goby`、`/compatibility/flame-angelfish`、`/compatibility/foxface-rabbitfish`、`/compatibility/lionfish`、`/compatibility/pajama-cardinalfish`、`/compatibility/percula-clownfish`、`/compatibility/royal-gramma`、`/compatibility/yellow-tang`、`/compatibility/watchman-goby`。这些页的写法可以当作重写样板。

最像兄弟页的几页：`/compatibility/harlequin-rasbora` 0.94、`/compatibility/otocinclus` 0.94、`/compatibility/sparkling-gourami` 0.94、`/compatibility/x-ray-tetra` 0.94、`/compatibility/black-neon-tetra` 0.93、`/compatibility/lemon-tetra` 0.93、`/compatibility/black-ruby-barb` 0.93、`/compatibility/glowlight-tetra` 0.92。

## 页面族之间的整体重合（14）

两个页面族之间命中的页面对太多时合并成一行；逐对明细在 pairs.csv（grouped = true）。

| 页面族 | 页面族 | 命中对数 | 类型 | 例子 |
|---|---|---|---|---|
| `/fish-health/fish/*` | `/species/*` | 213 | 话题重合 213 | `/fish-health/fish/blood-parrot-cichlid` ↔ `/species/blood-parrot-cichlid`；`/fish-health/fish/convict-cichlid` ↔ `/species/convict-cichlid`；`/fish-health/fish/firemouth-cichlid` ↔ `/species/firemouth-cichlid`；`/fish-health/fish/flowerhorn-cichlid` ↔ `/species/flowerhorn-cichlid` |
| `/calculators/*-tank-size` | `/calculators/*-tank-size` | 104 | 段落重复 30、话题重合 74 | `/calculators/otocinclus-tank-size` ↔ `/calculators/pygmy-corydoras-tank-size`；`/calculators/corydoras-tank-size` ↔ `/calculators/otocinclus-tank-size`；`/calculators/corydoras-tank-size` ↔ `/calculators/pygmy-corydoras-tank-size`；`/calculators/cherry-shrimp-tank-size` ↔ `/calculators/corydoras-tank-size` |
| `/compatibility/{species}` | `/tools/*` | 80 | 话题重合 80 | `/compatibility/goldfish` ↔ `/tools/fish-compatibility-checker`；`/compatibility/betta-fish` ↔ `/tools/fish-compatibility-checker`；`/compatibility/angelfish` ↔ `/tools/fish-compatibility-checker`；`/compatibility/black-ghost-knifefish` ↔ `/tools/fish-compatibility-checker` |
| `/calculators/*-tank-size` | `/tank-sizes/N-gallon-fish-tank` | 29 | 话题重合 29 | `/calculators/corydoras-tank-size` ↔ `/tank-sizes/20-gallon-fish-tank`；`/calculators/discus-fish-tank-size` ↔ `/tank-sizes/55-gallon-fish-tank`；`/calculators/pygmy-corydoras-tank-size` ↔ `/tank-sizes/20-gallon-fish-tank`；`/calculators/angelfish-tank-size` ↔ `/tank-sizes/29-gallon-fish-tank` |
| `/guides/*` | `/guides/*` | 19 | 段落重复 1、话题重合 18 | `/guides/how-to-prepare-water-for-fish-tank` ↔ `/guides/what-kind-of-water-for-fish-tank`；`/guides/cloudy-eye-treatment` ↔ `/guides/pop-eye-treatment`；`/guides/how-to-take-care-of-a-fish-in-a-bowl` ↔ `/guides/how-to-take-care-of-fish-without-oxygen`；`/guides/cloudy-eye-treatment` ↔ `/guides/fin-rot-treatment` |
| `/tank-sizes/N-gallon-fish-tank` | `/tools/*` | 13 | 话题重合 13 | `/tank-sizes/10-gallon-fish-tank` ↔ `/tools/fish-tank-stocking-calculator`；`/tank-sizes/20-gallon-fish-tank` ↔ `/tools/fish-tank-stocking-calculator`；`/tank-sizes/5-gallon-fish-tank` ↔ `/tools/fish-tank-stocking-calculator`；`/tank-sizes/100-gallon-fish-tank` ↔ `/tools/fish-tank-stocking-calculator` |
| `/compatibility/{species}` | `/species/*` | 12 | 段落重复 2、话题重合 10 | `/compatibility/green-terror-cichlid` ↔ `/species/green-terror-cichlid`；`/compatibility/black-ghost-knifefish` ↔ `/species/black-ghost-knifefish`；`/compatibility/electric-yellow-cichlid` ↔ `/species/electric-yellow-cichlid`；`/compatibility/senegal-bichir` ↔ `/species/senegal-bichir` |
| `/identify/*` | `/identify/*` | 12 | 话题重合 12 | `/identify/florida-fish-identification` ↔ `/identify/gulf-of-mexico-fish-identification`；`/identify/freshwater-fish-identification` ↔ `/identify/fish-identification-chart`；`/identify/caribbean-fish-identification` ↔ `/identify/reef-fish-identification`；`/identify/florida-fish-identification` ↔ `/identify/saltwater-fish-identification` |
| `/guides/*` | `/tools/*` | 12 | 话题重合 12 | `/guides/how-to-cycle-a-fish-tank` ↔ `/tools/aquarium-cycle-tracker`；`/guides/aquarium-heater` ↔ `/tools/aquarium-heater-calculator`；`/guides/ich-treatment` ↔ `/tools/fish-treatment-planner`；`/guides/fin-rot-treatment` ↔ `/tools/fish-treatment-planner` |
| `/guides/*` | `/guides/tang-fish-care/*` | 11 | 话题重合 11 | `/guides/saltwater-ich-treatment` ↔ `/guides/tang-fish-care/diseases`；`/guides/tang-fish-care` ↔ `/guides/tang-fish-care/tank-mates`；`/guides/saltwater-fish-quarantine` ↔ `/guides/tang-fish-care/diseases`；`/guides/tang-fish-care` ↔ `/guides/tang-fish-care/lifespan` |
| `/guides/*` | `/guides/grouper-fish-care/*` | 10 | 话题重合 10 | `/guides/grouper-fish-care` ↔ `/guides/grouper-fish-care/miniatus`；`/guides/grouper-fish-care` ↔ `/guides/grouper-fish-care/panther`；`/guides/grouper-fish-care` ↔ `/guides/grouper-fish-care/size-lifespan`；`/guides/grouper-fish-care` ↔ `/guides/grouper-fish-care/water-parameters` |
| `/guides/*` | `/guides/snakehead-fish-care/*` | 9 | 话题重合 9 | `/guides/snakehead-fish-care` ↔ `/guides/snakehead-fish-care/size-growth`；`/guides/snakehead-fish-care` ↔ `/guides/snakehead-fish-care/tank-mates`；`/guides/snakehead-fish-care` ↔ `/guides/snakehead-fish-care/breeding`；`/guides/snakehead-fish-care` ↔ `/guides/snakehead-fish-care/lifespan` |
| `/guides/*` | `/guides/puffer-fish-care/*` | 9 | 话题重合 9 | `/guides/puffer-fish-care` ↔ `/guides/puffer-fish-care/freshwater`；`/guides/puffer-fish-care` ↔ `/guides/puffer-fish-care/lifespan`；`/guides/puffer-fish-care` ↔ `/guides/puffer-fish-care/tank-size`；`/guides/puffer-fish-care` ↔ `/guides/puffer-fish-care/mbu-puffer` |
| `/guides/*` | `/tank-sizes/N-gallon-fish-tank` | 9 | 话题重合 9 | `/guides/best-freshwater-fish-for-beginners` ↔ `/tank-sizes/20-gallon-fish-tank`；`/guides/how-to-choose-an-aquarium` ↔ `/tank-sizes/20-gallon-fish-tank`；`/guides/how-to-choose-an-aquarium` ↔ `/tank-sizes/55-gallon-fish-tank`；`/guides/fish-care-for-beginners` ↔ `/tank-sizes/10-gallon-fish-tank` |

处理思路：先想清楚两族各自回答什么问题（比如一个按时薪、一个按年薪），把差异写进模板，而不是逐页修。

## 段落重复（6）

| 页面对 | 用词 | 模板 | 建议 |
|---|---|---|---|
| `/aquarium-fish-diseases/maroon-clownfish-diseases` ↔ `/aquarium-fish-diseases/tomato-clownfish-diseases` | 0.75 | 0.63 | 差异化重写其中一页；有 Search Console 数据后再定是否合并 |
| `/aquarium-fish-diseases/maroon-clownfish-diseases` ↔ `/aquarium-fish-diseases/percula-clownfish-diseases` | 0.79 | 0.63 | 差异化重写其中一页；有 Search Console 数据后再定是否合并 |
| `/aquarium-fish-diseases/percula-clownfish-diseases` ↔ `/aquarium-fish-diseases/tomato-clownfish-diseases` | 0.77 | 0.62 | 差异化重写其中一页；有 Search Console 数据后再定是否合并 |
| `/aquarium-fish-diseases/maroon-clownfish-diseases` ↔ `/aquarium-fish-diseases/ocellaris-clownfish-diseases` | 0.75 | 0.61 | 差异化重写其中一页；有 Search Console 数据后再定是否合并 |
| `/aquarium-fish-diseases/ocellaris-clownfish-diseases` ↔ `/aquarium-fish-diseases/tomato-clownfish-diseases` | 0.72 | 0.60 | 差异化重写其中一页；有 Search Console 数据后再定是否合并 |
| `/aquarium-fish-diseases/ocellaris-clownfish-diseases` ↔ `/aquarium-fish-diseases/percula-clownfish-diseases` | 0.78 | 0.60 | 差异化重写其中一页；有 Search Console 数据后再定是否合并 |

## 话题重合，文字不重复（457）

| 页面对 | 用词 | 模板 | 建议 |
|---|---|---|---|
| `/tank-sizes/29-gallon-fish-tank` ↔ `/tanks/75-gallon-fish-tank` | 0.59 | 0.21 | 待 Search Console：看两页是否在抢同一批查询词 |
| `/tank-sizes/29-gallon-fish-tank` ↔ `/tanks/125-gallon-fish-tank` | 0.53 | 0.20 | 待 Search Console：看两页是否在抢同一批查询词 |
| `/tank-sizes/40-gallon-fish-tank` ↔ `/tanks/75-gallon-fish-tank` | 0.57 | 0.20 | 待 Search Console：看两页是否在抢同一批查询词 |
| `/tank-sizes/50-gallon-fish-tank` ↔ `/tanks/75-gallon-fish-tank` | 0.58 | 0.20 | 待 Search Console：看两页是否在抢同一批查询词 |
| `/` ↔ `/guides/what-kind-of-water-for-fish-tank` | 0.48 | 0.20 | 待 Search Console：看两页是否在抢同一批查询词 |
| `/tank-sizes/5-gallon-fish-tank` ↔ `/tanks/75-gallon-fish-tank` | 0.43 | 0.19 | 待 Search Console：看两页是否在抢同一批查询词 |
| `/tank-sizes/5-gallon-fish-tank` ↔ `/tanks/125-gallon-fish-tank` | 0.41 | 0.19 | 待 Search Console：看两页是否在抢同一批查询词 |
| `/tank-sizes/50-gallon-fish-tank` ↔ `/tanks/125-gallon-fish-tank` | 0.51 | 0.18 | 待 Search Console：看两页是否在抢同一批查询词 |
| `/tank-sizes/40-gallon-fish-tank` ↔ `/tanks/125-gallon-fish-tank` | 0.52 | 0.18 | 待 Search Console：看两页是否在抢同一批查询词 |
| `/` ↔ `/guides/how-to-prepare-water-for-fish-tank` | 0.43 | 0.17 | 待 Search Console：看两页是否在抢同一批查询词 |
| `/tank-sizes/100-gallon-fish-tank` ↔ `/tanks/125-gallon-fish-tank` | 0.59 | 0.17 | 待 Search Console：看两页是否在抢同一批查询词 |
| `/tank-sizes/20-gallon-fish-tank` ↔ `/tanks/75-gallon-fish-tank` | 0.54 | 0.16 | 待 Search Console：看两页是否在抢同一批查询词 |
| `/guides/goldfish-care/bottom-sitting` ↔ `/guides/goldfish-care/gasping` | 0.27 | 0.16 | 待 Search Console：看两页是否在抢同一批查询词 |
| `/tank-sizes/20-gallon-fish-tank` ↔ `/tanks/125-gallon-fish-tank` | 0.50 | 0.16 | 待 Search Console：看两页是否在抢同一批查询词 |
| `/guides/goldfish-care/bloating-dropsy` ↔ `/guides/goldfish-care/injuries` | 0.27 | 0.15 | 待 Search Console：看两页是否在抢同一批查询词 |
| `/tank-sizes/100-gallon-fish-tank` ↔ `/tanks/75-gallon-fish-tank` | 0.60 | 0.15 | 待 Search Console：看两页是否在抢同一批查询词 |
| `/tank-sizes/10-gallon-fish-tank` ↔ `/tanks/75-gallon-fish-tank` | 0.49 | 0.14 | 待 Search Console：看两页是否在抢同一批查询词 |
| `/tank-sizes/10-gallon-fish-tank` ↔ `/tanks/125-gallon-fish-tank` | 0.46 | 0.14 | 待 Search Console：看两页是否在抢同一批查询词 |
| `/tank-sizes/55-gallon-fish-tank` ↔ `/tanks/125-gallon-fish-tank` | 0.56 | 0.14 | 待 Search Console：看两页是否在抢同一批查询词 |
| `/tank-sizes/55-gallon-fish-tank` ↔ `/tanks/75-gallon-fish-tank` | 0.61 | 0.14 | 待 Search Console：看两页是否在抢同一批查询词 |
| `/guides/goldfish-care/behaviour` ↔ `/guides/goldfish-care/not-eating` | 0.26 | 0.13 | 待 Search Console：看两页是否在抢同一批查询词 |
| `/guides/grouper-fish-care/miniatus` ↔ `/guides/grouper-fish-care/panther` | 0.47 | 0.10 | 待 Search Console：看两页是否在抢同一批查询词 |
| `/wiki/black-moor-goldfish` ↔ `/wiki/comet-goldfish` | 0.36 | 0.10 | 待 Search Console：看两页是否在抢同一批查询词 |
| `/guides/telescope-goldfish-care` ↔ `/guides/telescope-goldfish-care/tank-size` | 0.31 | 0.09 | 待 Search Console：看两页是否在抢同一批查询词 |
| `/guides/oscar-fish-care/swimming-problems` ↔ `/guides/puffer-fish-care/swimming-problems` | 0.38 | 0.09 | 待 Search Console：看两页是否在抢同一批查询词 |
| `/calculators/rainbow-fish-tank-size` ↔ `/tools/fish-tank-stocking-calculator` | 0.25 | 0.09 | 待 Search Console：看两页是否在抢同一批查询词 |
| `/calculators/discus-fish-tank-size` ↔ `/tools/fish-tank-stocking-calculator` | 0.30 | 0.08 | 待 Search Console：看两页是否在抢同一批查询词 |
| `/guides/goldfish-care/lifespan` ↔ `/guides/goldfish-care/size-growth` | 0.28 | 0.08 | 待 Search Console：看两页是否在抢同一批查询词 |
| `/guides/telescope-goldfish-care` ↔ `/guides/telescope-goldfish-care/tank-mates` | 0.28 | 0.08 | 待 Search Console：看两页是否在抢同一批查询词 |
| `/aquascaping` ↔ `/aquascaping/iwagumi` | 0.49 | 0.08 | 待 Search Console：看两页是否在抢同一批查询词 |

其余 427 对见 pairs.csv。

## 没覆盖到的

- 跳过 0 个 URL（非 200、跳转、正文太少），见 skipped.json。
- 只读服务器返回的 HTML，不执行 JavaScript；客户端渲染的内容需要改用预渲染的构建目录做来源。
- 没有外链数据。合并一个有外链的页面前，先在 Ahrefs 等工具里确认。
