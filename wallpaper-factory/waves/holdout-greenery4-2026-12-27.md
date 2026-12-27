# 绿植池 holdout 复测第四轮 — 阻塞记账（2026-12-27 10:26 CST 看门狗派工，未开赛）

任务：未复测存货 3 张（wave211-c13、wave213-c06、wave213-c12，均为赛内双 PASS）对一组全新 holdout 头部按既有口径全闸复测（冻结盲赛 brief v1 逐字、双轮 r1+swap 均须 votes ≥2/3、六轴均值全 ≥7、margin ≥+0.5、ai_gap ≤1.0、双 PASS 才算合格；面板有效性走积累模式灾难地板；无替补条款，同第二、三轮）；DISPATCH-LEDGER `holdout-greenery-4` 在跑（owner=watchdog）。

## 阻塞点（唯一）

**本地不存在第四组未参评的绿植 holdout 头部，且本执行端无 live browser 权限、无法自行在小红书抓图**（与前三轮同一阻塞形态：前三轮均是父级派浏览器线抓回落盘后才开赛）。全盘核查（2026-12-27 本次执行）：

- `blind-test/` 下绿植头部组仅四组且均已消耗：`refs-2026-12-26-greenery`（赛内组）、`refs-2026-12-27-greenery-holdout`（第一轮）、`refs-2026-12-27-greenery-holdout2`（第二轮）、`refs-2026-12-27-greenery-holdout3`（第三轮）。复用任一组 = 对已参评组重打，违反 holdout 防过拟合口径（每轮换全新头部），本轮不复用、不开赛。
- `browser_downloads/` 最新会话仍为 2026-12-27 01:52 的 sess-1842690580（即 holdout3 抓取会话），10:26 派工后无新下载落盘，无可挪用的新绿植帖图。

## 需要父级安排的浏览器动作（live browser，本执行端无权限）

云浏览器小红书只读抓取（无互动）新绿植特写头部 4 张，规格沿前三轮 SOURCES.md 口径：

- 实拍、竖版、无字无水印、绿植本体强主体（A 类）、写实无字（与候选同风格同文字状态）；赞数 ≥1,000、优先收藏率与实拍质感明确的帖（第三轮记账：帖图本身偏渲染风的头部只披露不判无效，但优先避开）；4 张须来自 4 个不同帖；
- **排除此前四组用过的全部 16 帖**（帖 ID）：赛内组 69e9e43c000000001f030c00 / 6a1bcc8700000000370370d9 / 68b1c76a000000001d034d6e / 688990900000000025012aad；holdout1 组 6a28f68300000000060311a7 / 65ba1c730000000002013fc2 / 64198a8a000000001303612f / 6472c1b80000000013000366；holdout2 组 67a434c00000000018006f15 / 6abf82580000000014031ec3 / 6ac883be000000000a01e440 / 6a564be50000000016027b19；holdout3 组 6acb11ab00000000120344e5 / 681b4235000000002203714e / 6847f25600000000120003eb / 696a2de6000000000a02afd7；
- 落盘 `blind-test/refs-2026-12-27-greenery-holdout4/`（greenery-holdout4-head-1..4.jpg）+ SOURCES.md（作者/帖题/赞藏/帖链接/内容亲验/亮度标定 HEAD_MEDIAN）。

## 抓回后即可直接执行的已核备项（零重查，本轮已预置）

- 复测对象 3 张 finals 全在盘（2026-12-27 本次逐张核对）：`champion-pools/greenery/final_greenery_wave211-c13.jpg、final_greenery_wave213-c06.jpg、final_greenery_wave213-c12.jpg`。
- 赛件已预置并通过 py_compile：`factory/2026-12-27-holdout-greenery4/{prep_blind_holdout4.py, settle_holdout4.py, test_holdout4_settle.py}`（prep 已指向 holdout4 头部目录与本轮 3 张；settle 逻辑与第三轮逐字同构、panel_id=holdout-greenery4-2026-12-27、有效性 history=None 积累模式；test 头部读数期望 72 = 3 组 × 2 轮 × 3 评委 × 4 头；记录板脚本待头部落盘后按第三轮 make_board 模板补建）。
- 规程已读定：评审副本全场统一裁底 6%、高 1570；三评委独立、r1+swap 两轮；闸一字不动。
- 有效性口径明示：新 holdout4 四头无历史面板读数 → 积累模式（灾难地板：头部 ai 合并中位 <6.5 或 >9.8 判无效，其余全量披露），同前三轮。
- 头部消耗记账：绿植线总消耗现 20（赛内 20 口径，wave213 后）；holdout 线现 15；本轮开赛后 holdout 线 +1 → 16。

## 状态

- 复测未开赛、零结算；**复测合格水位维持 0/10**（存货 3 张待复测；此前三轮合计 0/23）；主线维持 16/20、缺口 4。
- DISPATCH-LEDGER `holdout-greenery-4` 维持「在跑」（阻塞待头部组，与前三轮同处置），未改已结算；POOL-STATUS、PLAN-20-PACKS、总表均未动（无结算可记）。
- 下一步：父级派浏览器线抓 holdout4 头部组 → 按上列已核备项直接开赛结算（prep → 三评委双轮 → settle → 记录板 → 回写 POOL-STATUS 与 LEDGER 已结算 + 总表 3 张 holdout 标注）。

---

# 复测结算（2026-12-27 10:4x CST，holdout4 头部组落盘后开赛）

头部组：refs-2026-12-27-greenery-holdout4（浏览器线 2026-12-27 10:28–10:45 抓回、看门狗接续落盘；4 帖均未参评、与已用 16 帖零重复：幸运草 1,068 赞 / 绿枫 20.4K / 荷叶 1,075 / 花烛叶 11.3K；SOURCES.md 含逐图亮度标定，**HEAD_MEDIAN = 81.25**，四图内容已逐张亲眼核对与帖题一致）。头部消耗 holdout 线 15 → 16。评审副本全场统一裁底 6%、高 1570；冻结盲赛 brief v1 逐字；三评委独立新会话、r1+swap 两轮；本轮无替补条款。

## 面板有效性（积累模式，明示口径）

新 holdout4 四头无历史面板读数，按协议走**积累模式**：只设灾难地板（头部 ai 合并中位 <6.5 或 >9.8 判无效），不启用逐头带。实测：头部 ai 合并中位 **9.2** ∈ [6.5, 9.8]、头部读数 72 全齐、adopt=original、无重跑（blind-panel-validity-holdout.json）。披露项：逐头 ai 中位 H1 7.3 / H2 9.2 / H3 9.2 / H4 9.3——H1（幸运草满幅帖图）被评委 1/3 读 ai 6.9/7.3（三叶草水滴均匀白点、饱和扁平），按积累模式只披露、不判无效；逐评委头部 ai 中位 8.8 / 9.25 / 9.2。

## 逐张结算（双轮读数完全相同、对调不翻转；最佳头部 overall 8.75）

| 图 | overall | margin | votes | ai_gap | 六轴最低 | 判定 | 死因 |
|---|---|---|---|---|---|---|---|
| wave211-c13 | 9.03 | +0.28 | 2/3 | +0.10 | 8.87 | **FAIL** | margin（差 0.22） |
| wave213-c12 | 8.81 | +0.06 | 1/3 | +0.20 | 8.57 | **FAIL** | margin（差 0.44）+ votes |
| wave213-c06 | 8.78 | +0.03 | 1/3 | +0.34 | 8.63 | **FAIL** | margin（差 0.47）+ votes |

**双 PASS 0/3。** 三张六轴全 ≥7、ai_gap +0.10…+0.34 全过——ai 轴系统性落后在 holdout 口径下继续保持收口（对比第一、二轮 +0.60…+0.83）；主死因仍是 margin：最佳头部 overall 四轮带位 8.77 / 8.77 / 8.78 / 8.75 高度稳定，c13 的 +0.28 为本轮最大、仍差 0.22。c06/c12 另叠死 votes（双轮均 1/3，三评委一致把票投给 H3 荷叶叠影头部图）。

## 最终水位与成包资格

- **本轮复测合格 0/3；绿植池复测合格水位维持 0/10**（finals 累计 26 张四轮 holdout 合计 **0/26**，池内已无未复测存货）。
- **不具备成包资格**：未成包、未上架、未推广。
- 主线维持 16/20、缺口 4。
- 记录板：waves/board-holdout-greenery4.jpg（左 4 holdout4 头部、右按结算 overall 序 c13/c12/c06，已亲验标签与图序无误）。
- 赛件：factory/2026-12-27-holdout-greenery4/（prep/settle、blind-holdout/{judge1..3.json, sealed-mapping.json, verdict-holdout.json}、blind-panel-validity-holdout.json、test_holdout4_settle.py 2/2 手动跑通〔环境无 pytest 二进制〕、make_board_holdout4.py、board-holdout-greenery4.jpg）。
- 总表：3 张行备注已更新为 holdout 第四轮复测 FAIL（csv+xlsx 同步）。

## §末 缺口与续产建议（交父级裁）

- 缺口：复测合格 0/10，绿植池 26 张 finals 已四轮 holdout 全灭、无可递补存货；再产即新波。
- 证据：四轮最佳头部带位稳定 8.75–8.78，候选 overall 上尾 9.03–9.14，margin 缺口收窄至 0.14–0.47 区间但四轮零突破 +0.5；ai_gap 已非绑定约束。POLISH 续行（wave211/213）赛内 margin +0.60 以上在 holdout 口径折算后仍不过闸，与第三轮 §末判断一致：杠杆在整体成品质感而非 ai 真实度。绿植池续产新波 / 整池停泊、缺口 4 改由其他在产池补，交父级裁；本任务不自动续产。
