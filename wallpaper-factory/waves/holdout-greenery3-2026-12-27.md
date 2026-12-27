# 绿植池 holdout 复测第三轮 — 阻塞记账（2026-12-27 09:5x CST，未开赛）

任务：13 张未复测的赛内入池（wave194-c02/c07/c20/c30 + wave201-c01/c03/c04/c08/c13/c14 + wave208-c05/c07/c14）对一组全新头部按 holdout 既有口径全闸复测（冻结盲赛 brief v1 逐字、双轮 r1+swap 均须 votes ≥2/3、六轴均值全 ≥7、margin ≥+0.5、ai_gap ≤1.0、双 PASS 才算合格；面板有效性走积累模式灾难地板；无替补条款，同第二轮）；DISPATCH-LEDGER `holdout-greenery-3` 在跑（owner=parent）。

## 阻塞点（唯一）

**本地不存在第三组未参评的绿植 holdout 头部，且本执行端无 live browser 权限、无法自行在小红书抓图**（与第一、二轮同一阻塞形态：前两轮均是父级派浏览器线抓回后才开赛）。全盘核查（2026-12-27 本次执行）：

- `blind-test/` 下绿植头部组仅三组且均已消耗：`refs-2026-12-26-greenery`（赛内组、消耗 18）、`refs-2026-12-27-greenery-holdout`（第一轮已参评）、`refs-2026-12-27-greenery-holdout2`（第二轮已参评）。复用任一组 = 对已参评组重打，违反 holdout 防过拟合口径（每轮换全新头部）。
- `browser_downloads/` 最新会话 sess-914904087 为 2026-12-26 18:18 的其他题材下载，无更新的绿植帖图可挪用。

## 需要父级安排的浏览器动作（live browser，本执行端无权限）

云浏览器小红书只读抓取（无互动）新绿植特写头部 4 张，规格沿第一、二轮 SOURCES.md 口径：

- 实拍、竖版、无字无水印、绿植本体强主体（A 类）、写实无字（与候选同风格同文字状态）；赞数 ≥1,000、优先收藏率；4 张须来自 4 个不同帖；
- **排除此前三组用过的全部 12 帖**（帖 ID）：现组 69e9e43c000000001f030c00 / 6a1bcc8700000000370370d9 / 68b1c76a000000001d034d6e / 688990900000000025012aad；holdout1 组 6a28f68300000000060311a7 / 65ba1c730000000002013fc2 / 64198a8a000000001303612f / 6472c1b80000000013000366；holdout2 组 67a434c00000000018006f15 / 6abf82580000000014031ec3 / 6ac883be000000000a01e440 / 6a564be50000000016027b19；
- 落盘 `blind-test/refs-2026-12-27-greenery-holdout3/`（greenery-holdout3-head-1..4.jpg）+ SOURCES.md（作者/帖题/赞藏/帖链接/内容亲验/亮度标定 HEAD_MEDIAN）。

## 抓回后即可直接执行的已核备项（零重查，本轮已预置）

- 复测对象 13 张 finals 全在盘（2026-12-27 本次逐张核对）：`champion-pools/greenery/final_greenery_wave194-c02/c07/c20/c30、wave201-c01/c03/c04/c08/c13/c14、wave208-c05/c07/c14.jpg`。
- 赛件已预置并通过语法检查：`factory/2026-12-27-holdout-greenery3/{prep_blind_holdout3.py, settle_holdout3.py, test_holdout3_settle.py, make_board_holdout3.py}`（prep 已指向 holdout3 头部目录与本轮 13 张；settle 逻辑与第二轮逐字同构、panel_id=holdout-greenery3-2026-12-27、有效性 history=None 积累模式；test 的头部读数期望已按 13 张更新为 312；board 的 TOP 名单须按结算 overall 填入后再生）。
- 规程已读定：评审副本全场统一裁底 6%、高 1570；三评委独立、r1+swap 两轮；闸一字不动。
- 有效性口径明示：新 holdout3 四头无历史面板读数 → 积累模式（灾难地板：头部 ai 合并中位 <6.5 或 >9.8 判无效，其余全量披露），同第一、二轮。
- 头部消耗记账：holdout 线现 14；本轮开赛后 +1 → 15（绿植赛内组消耗另计 18）。

## 状态

- 复测未开赛、零结算；**复测合格水位维持 0/10**（本轮 13 张待复测）；主线维持 16/20、缺口 4。
- DISPATCH-LEDGER `holdout-greenery-3` 维持「在跑」（阻塞待头部组，与前两轮同处置），未改已结算；POOL-STATUS 未动（无结算可记）。
- 下一步：父级派浏览器线抓 holdout3 头部组 → 按上列已核备项直接开赛结算（prep → 三评委双轮 → settle → 记录板 → 回写 POOL-STATUS 与 LEDGER 已结算）。

---

# 复测结算（2026-12-27 09:5x CST，holdout3 头部组落盘后开赛）

头部组：refs-2026-12-27-greenery-holdout3（浏览器线抓回、父级转派落盘；4 帖均未参评、与已用 12 帖零重复：斑锦龟背竹 5,207 赞 / 芭蕉叶影 2,833 / 雨荷塘 2,468 / 芭蕉仰拍 1,548；SOURCES.md 含逐图亮度标定，**HEAD_MEDIAN = 118.5**，四图内容已逐张亲眼核对与帖题一致）。头部消耗 holdout 线 14 → 15。复测范围按父级对账更正为 **wave208 三张**（原预置 13 张中的 wave194/201 共 10 张已在第二轮 FAIL、不重复计；prep/test 已按 3 张更正后再跑）。评审副本全场统一裁底 6%、高 1570；冻结盲赛 brief v1 逐字；三评委独立、r1+swap 两轮；本轮无替补条款。

## 面板有效性（积累模式，明示口径）

新 holdout3 四头无历史面板读数，按协议修订四第 4 条走**积累模式**：只设灾难地板（头部 ai 合并中位 <6.5 或 >9.8 判无效），不启用逐头带。实测：头部 ai 合并中位 **8.55** ∈ [6.5, 9.8]、头部读数 72 全齐、adopt=original、无重跑（blind-panel-validity-holdout.json）。披露项：逐头 ai 中位 H1 5.4 / H2 9.2 / H3 9.3 / H4 7.3——H1（斑锦龟背竹帖图）被三位评委一致读为半透明插画感（ai 4.8–5.4），即该头部帖图本身偏渲染风；逐评委头部 ai 中位 8.3 / 7.8 / 8.55。按积累模式口径此为披露、不判无效；最佳头部 overall 8.78 由 H2/H3 实拍图产生，不受 H1 影响。

## 逐张结算（双轮读数完全相同、对调不翻转；最佳头部 overall 8.78）

| 图 | overall | margin | votes | ai_gap | 六轴最低 | 判定 | 死因 |
|---|---|---|---|---|---|---|---|
| wave208-c07 | 9.14 | +0.36 | 3/3 | −0.04 | 8.93 | **FAIL** | margin（差 0.14） |
| wave208-c14 | 9.08 | +0.30 | 3/3 | +0.10 | 8.87 | **FAIL** | margin（差 0.20） |
| wave208-c05 | 9.03 | +0.25 | 3/3 | 0.00 | 8.67 | **FAIL** | margin（差 0.25） |

**双 PASS 0/3。** 与前两轮的结构性差异：三张 **votes 双轮全 3/3、六轴全 ≥7、ai_gap −0.04…+0.10（≈0）**——改配方（wave205 起的 ai 质感条款）在 holdout 口径下同样兑现，ai 轴系统性落后（前两轮 +0.60…+0.83）已消除；唯一死因是 margin 一闸。三轮 holdout 最佳头部 overall 高度稳定（8.77 / 8.77 / 8.78），c07 的 +0.36 为三轮全部 23 张 finals 中最大的 holdout margin（第一轮最大 +0.29、第二轮 +0.28），缺口收窄至 0.14–0.25，但仍未达 +0.5。

## 最终水位与成包资格

- **本轮复测合格 0/3；绿植池复测合格水位维持 0/10**（finals 累计 23 张三轮 holdout 合计 **0/23**，池内已无未复测存货）。
- **不具备成包资格**：未成包、未上架、未推广。
- 主线维持 16/20、缺口 4。
- 记录板：waves/board-holdout-greenery3.jpg（左 4 holdout3 头部、右按结算 overall 序 c07/c14/c05，已亲验标签与图序无误）。
- 赛件：factory/2026-12-27-holdout-greenery3/（prep/settle 已按 3 张更正、blind-holdout/{judge1..3.json, sealed-mapping.json, verdict-holdout.json}、blind-panel-validity-holdout.json、test_holdout3_settle.py 2/2 手动跑通〔环境无 pytest 二进制〕、make_board_holdout3.py、board-holdout-greenery3.jpg）。
- 总表：wave208 三行备注已更新为 holdout 第三轮复测 FAIL。

## §末 缺口与续产建议（交父级裁）

- 缺口：复测合格 0/10，绿植池 23 张 finals 已三轮 holdout 全灭、无可递补存货；再产即新波。
- 证据更新：本轮证明改配方后 ai_gap 在 holdout 口径归零、votes 全满，剩余缺口是纯 overall 质量差（对 8.78 稳定带位差 0.14–0.25）。若续产，杠杆在整体成品质感（composition/premium/light 的头部级打磨）而非 ai 真实度；同配方扩量抽上尾对 0.14–0.25 缺口的期望收益交父级评估。绿植池续产新波 / 整池停泊、缺口 4 改由其他在产池补，交父级裁；本任务不自动续产。
- 头部抓取记账：H1 型「帖图本身偏渲染风」的头部在积累模式下只披露不判无效，本轮未影响最佳头部带位；后续抓头部时可优先实拍质感明确的帖（只记账，闸不动）。
