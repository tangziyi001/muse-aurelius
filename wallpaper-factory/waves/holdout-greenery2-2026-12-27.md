# 绿植池 holdout 复测第二轮 — 阻塞记账（2026-12-27 02:1x CST，未开赛）

任务：未复测赛内入池 10 张（wave194-c02/c07/c20/c30 + wave201-c01/c03/c04/c08/c13/c14）对全新 holdout 头部组按第一轮同口径复测（冻结 brief v1、积累模式逐头带口径、闸一字不动：双 PASS = votes≥2/3 + margin≥+0.5 + 六轴≥7 + ai_gap≤1.0）；DISPATCH-LEDGER `holdout-greenery-2` 在跑。

## 阻塞点（唯一）

**本地不存在第二组未参评的绿植 holdout 头部。** 全盘核查（2026-12-27 本次执行）：

- `blind-test/` 下绿植头部组仅两组且均已消耗：`refs-2026-12-26-greenery`（参评 16 波、消耗 16）与 `refs-2026-12-27-greenery-holdout`（第一轮 holdout 已参评、消耗 13 记账线）。任务明文禁止复用后者，前者更不可用。
- `browser_downloads/` 最新会话 sess-711094993（12-26 17:12）即第一轮 holdout 抓取原件，无更新的绿植帖下载。
- 本执行端为通用子代理、无 live browser 权限，无法自行在小红书只读抓图（与第一轮同一阻塞形态：第一轮亦是父级派浏览器线抓回后才开赛）。

## 需要父级安排的浏览器动作（live browser）

云浏览器小红书只读抓取（无互动）新绿植特写头部 4 张，规格沿第一轮 SOURCES.md 口径：

- 实拍、竖版、无字无水印、绿植本体强主体（A 类）、写实无字（与候选同风格同文字状态）；赞数 ≥1,000、优先收藏率；
- 4 张来自 4 个不同帖，且不得与已用 8 帖重复——已用帖 ID：现组 69e9e43c000000001f030c00 / 6a1bcc8700000000370370d9 / 68b1c76a000000001d034d6e / 688990900000000025012aad；holdout1 组 6a28f68300000000060311a7 / 65ba1c730000000002013fc2 / 64198a8a000000001303612f / 6472c1b80000000013000366；
- 落盘 `blind-test/refs-2026-12-27-greenery-holdout2/`（greenery-holdout2-head-1..4.jpg）+ SOURCES.md（作者/帖题/赞藏/帖链接/内容亲验/亮度标定 HEAD_MEDIAN）。

## 抓回后即可直接执行的已核备项（零重查）

- 复测对象 10 张 finals 全在盘（2026-12-27 本次核对）：`champion-pools/greenery/final_greenery_wave194-c02/c07/c20/c30、wave201-c01/c03/c04/c08/c13/c14.jpg`。
- 第一轮赛件可直接改路径复用：`factory/2026-12-27-holdout-greenery/{prep_blind_holdout.py, settle_holdout.py, test_holdout_settle.py, make_board_holdout.py}`（改 HEADS 指向 holdout2、SETS 换本轮 10 张、无替补条款——本轮任务书未设替补）。
- 有效性口径沿第一轮：新头组无历史面板读数 → 积累模式灾难地板（头部 ai 合并中位 <6.5 或 >9.8 判无效），结算报告明示。
- 头部消耗记账：holdout 线 13；本轮开赛后 +1 → 14（绿植赛内组消耗另计 16）。

## 状态

- 复测未开赛、零结算；复测合格水位维持 0/10（本轮 10 张待复测）；主线维持 16/20、缺口 4。
- DISPATCH-LEDGER `holdout-greenery-2` 维持「在跑」（阻塞待头部组，与第一轮同处置），未改已结算；POOL-STATUS / PLAN-20-PACKS 未动（无结算可记）。
- 下一步：父级派浏览器线抓 holdout2 头部组 → 本任务按上列已核备项直接开赛结算。
