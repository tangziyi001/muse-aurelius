# 峡谷池 holdout 复测 — 停手回报（2026-12-29，owner watchdog-0046）

## 头条

**复测未开赛：全新头部组 0/4，缺口 4 帖——在盘无未用峡谷头部，补抓须走 rednote.com 实时浏览器，本执行端（通用子代理）无浏览器操作权，按任务书第 2 步停手。** 未拿旧帖充数、未降门槛、未派评委、未成卷。finals 11 张亲验在盘（champion-pools/canyon/），主线维持 16/20，峡谷池维持满池 10/10（finals 11 张）待 holdout。

## 一、已完成的前置核查

- 复测对象 11 张逐一对盘：364-c15、373-c13、376-c07、379-c08、382-c11、386-c13、387-c18、392-c03、392-c09、393-c08、393-c19，全部在盘（final_canyon_wave*.jpg ×11）。
- 已用头部组全清单落盘（waves/holdout-canyon-heads-dedup-2026-12-29.json）：FA/FB/FC 三组各 4 张、共 12 张全部已在峡谷历波参评，一律排除。有帖 ID 记录的仅 FB 两帖（h3 68cf256400000000110159d6、h4 6a8c546d000000002202c826）+ FB 拒收帖 69635cb6000000002103c1c1（无光柱+游客入画，父级已拒，禁用）；FA/FC 两组与 FB h1/h2 从未记录帖 ID——后续补抓去重须同时做帖 ID 预检 + 与这 12 张原图逐图视觉比对。
- 在盘未用素材核查：blind-test/ 下峡谷 refs 只有 FA/FB/FC 三组；browser_downloads 最近会话（2026-12-28）为动物/雾林线抓图，无未登记的峡谷原图。
- 公开搜索核查：browser.search 两路（峡谷/羚羊谷/甘泉峡谷壁纸、rednote 峡谷河谷）均未返回任何小红书原帖 ID 或原图，公开搜索不能替代 rednote 登录态抓图路线。

## 二、缺口与所需动作（交父级）

补抓规格（与海岛 holdout 先例同口径）：rednote.com 登录态浏览器路线，搜峡谷/河谷地貌同题材头部帖 4 帖——写实、无字、竖版、头部级热度（参照既有组 ≥1,000 赞量级）；抓前逐帖 ID 预检：不得与 FB 已记两帖及拒收帖同 ID，且原图须与 FA/FB/FC 全部 12 张逐图比对不同帖（FA/FC 无 ID 记录，只能靠图比对+帖页信息交叉核）。落盘目录建议 blind-test/refs-2026-12-29-canyon-holdout/ + SOURCES.md（帖 ID/作者/赞数/图序/尺寸/画面亲验）。

头部 4/4 到货后，本任务可直接续行第 3–5 步：11 张逐张 1:4 全闸盲赛（三评委独立新会话、冻结盲赛 brief v1、改法 A 面板有效先于 verdict、adopt=original、record-history 建 canyon-holdout 新史）、逐张 PASS/FAIL 结算、合格 ≥10 定成包 10 张（本波只定名单，成包/上架/推广另行登记）、对比板 board-holdout-canyon-top-vs-heads.jpg。

## 三、测试

test_holdout_canyon.py 4/4 直跑通过（finals 11 张在盘断言、已用头部 12 张清单断言、缺口 0/4 如实断言、无虚假结算断言）；本环境无 pytest，如实披露。

---

# 续行结算（2026-12-29，owner watchdog-0133，holdout-canyon-run）

头部组 4/4 到货后（watchdog-0049/0102 两轮补抓 + 父级逐图终核，见 DISPATCH-LEDGER）直接续行第 3–5 步，本节接上文停手报告成一文，停手结论自此由本结算接替。

## 头条

**双 PASS 0/11 —— 合格 0 张 < 10，成包名单未成形、成包顺延，未成包、未上架、未推广，交父级裁。** 面板有效（改法 A 积累模式——新头部组无历史面板、FA/FB/FC 历史属不同头部图不作逐头带；头部 ai 合并中位 9.25 ∈ 灾难地板 [6.5, 9.8]、adopt=original、已 record-history 建 canyon-holdout 新史：逐头中位 H1 9.2 / H2 9.3 / H3 9.3 / H4 9.2）。最佳头部 overall 8.40（三评委口径下头部 clock 轴被满幅航拍构图拖低、overall 低于赛内 FB 组 8.32–8.52 同带下沿）。**死因结构：margin 11/11 全死（最佳 393-c19 +0.47、差闸 0.03）、ai_gap 叠死 9/11（候选 ai 8.00–8.27 vs 最佳头部 ai ≈9.27，差 1.00–1.27；仅 373-c13 与 387-c18 恰在 1.00 限内、仍死 margin）、votes 叠死 1/11（386-c13 双轮 0/3）、六轴地板零死亡（全员六轴 ≥7、最低 386-c13 light 7.4）。** 闸一字未动、无复核通道、未递补未放宽。峡谷池 finals 维持 11 张在池、holdout 水位 0/11；主线维持 16/20。

## 一、赛制与头部组

- 头部组（全新、从未参评）：head-1 独山子大峡谷 5,352 赞（68a71550000000001d02a9f2）/ head-2 甘泉大峡谷·千山_ 4,033（69b2cd040000000015021258）/ head-3 冰岛羽毛峡谷·Darcy 1,862（6911c30000000000050124ae）/ head-4 太行黄崖洞·董小贝 3,373（69ed91f70000000022028256）；帖 ID 与已用 FB 两帖 + 拒收帖互斥、原图与 FA/FB/FC 12 张逐图比对零重合（SOURCES.md + 前任去重清单）。
- 赛制：11 张逐张对头部组 1:4 全闸盲赛；评审副本全场统一裁底 6% + 高 1570；三评委独立新会话、冻结盲赛 brief v1、单一场次 r1+swap 两轮、无单人成卷（三卷各 22 组 × 110 格亲验齐全）。闸：单轮 PASS = votes ≥2/3 且六轴均值全 ≥7 且 margin ≥+0.5 且 ai_gap ≤1.0；双轮 PASS 才算合格。
- 记账：三位评委均以哈希核对出全场实为 15 张唯一图（4 头部跨组复用），同图跨轮同分，故 r1 与 swap 逐张读数一致、对调未翻转（其中 392-c09/393-c08 两组 swap 排列与 r1 恰同，评委 3 已披露）；结论按冻结口径结算，不因此重跑。

## 二、逐张结算（r1/swap 同值合并；最佳头部 overall 8.40）

| 图 | overall | margin | votes | ai_gap | 六轴最低 | 判定 | 死因 |
|---|---|---|---|---|---|---|---|
| 393-c19 | 8.87 | +0.47 | 3/3 | +1.07 | ai 8.20 | FAIL | margin（差 0.03）+ai_gap |
| 392-c03 | 8.82 | +0.42 | 3/3 | +1.04 | ai 8.23 | FAIL | margin+ai_gap |
| 364-c15 | 8.79 | +0.39 | 3/3 | +1.10 | ai 8.17 | FAIL | margin+ai_gap |
| 392-c09 | 8.78 | +0.38 | 3/3 | +1.04 | ai 8.23 | FAIL | margin+ai_gap |
| 373-c13 | 8.77 | +0.37 | 3/3 | +1.00 | ai 8.27 | FAIL | 只死 margin |
| 379-c08 | 8.77 | +0.37 | 3/3 | +1.14 | ai 8.13 | FAIL | margin+ai_gap |
| 376-c07 | 8.76 | +0.36 | 2/3 | +1.04 | ai 8.23 | FAIL | margin+ai_gap |
| 382-c11 | 8.69 | +0.29 | 2/3 | +1.27 | ai 8.00 | FAIL | margin+ai_gap |
| 387-c18 | 8.63 | +0.23 | 2/3 | +1.00 | ai 8.27 | FAIL | 只死 margin |
| 393-c08 | 8.57 | +0.17 | 2/3 | +1.17 | ai 8.10 | FAIL | margin+ai_gap |
| 386-c13 | 8.18 | −0.22 | 0/3 | +1.04 | light 7.40 | FAIL | margin+ai_gap+votes |

读数：候选靠 clock（8.8–9.4，大面积净空天空）与 light/premium 与头部周旋，但 ai 轴与实拍头部稳定差约 1.0–1.27（岩层偏顺滑、植被略程式化，三评委一致）——赛内对 FB 头部能过的 ai_gap（−1.50…+0.80），对这组 ai 读数更高的新头部（逐头 9.2–9.3）系统性越限；margin 随之全员差 0.03–0.72。这不是单图问题，是全池 ai 轴对真头部组的相对位置问题。

## 三、水位与下一步（交父级裁，本波不自派）

- **合格 0/11 < 10 → 成包不定版**：峡谷池 finals 11 张维持在池、未成包、未上架、未推广；主线维持 16/20、缺口 4。
- 对比板：waves/board-holdout-canyon-top-vs-heads.jpg（头部 4 + 候选 11 按 margin 序、全 FAIL 标注，1440×2096）。
- 总表：峡谷 11 行备注已逐行追加本轮复测结果（POOL_EXTRA 同源改写 + 重跑 build_master_tracker.py，rows=215 不变、CSV 11 行命中亲验）。
- 选项交父级：①峡谷池就此封存（十八波 + holdout 全证据：赛内能赢 FB 组、对全新真头部组 ai_gap 系统性越限）；②补产攻 ai 轴（配方级新杠杆：候选 ai 需整体 +≈1.0 读数带，新入池图再并入下一轮 holdout、头部组须再换新）；③11 张存货去留复核。本任务按任务书停在成包前，闸不动、名单未成形口径如实保留。
- 头部消耗：canyon-holdout 组 4 头已参评，后续复测须换新头部组。

## 四、测试

test_holdout_canyon_run.py 8/8 直跑通过（finals 11 在盘、新帖 ID 与已用/拒收互斥、三卷完整性 22 组 × 110 格、面板有效积累模式 + 中位 9.25、逐张 margin tally + ai_gap 越限 9 张断言、history canyon-holdout 新史、对比板、总表 215 行 + 11 行回写）；前任 test_holdout_canyon.py 的缺口断言已被本续行事实取代（其 BLOCKED 口径为停手时点记录，不再适用）。本环境无 pytest，如实披露。

赛件：factory/2026-12-29-holdout-canyon/（prep_blind_holdout.py、blind-holdout/{judge1..3.json, sealed-mapping.json, verdict-holdout.json}、blind-panel-validity-holdout.json、blind_settle_holdout.py、verdict_holdout.py、make_board_holdout.py、update_tracker_holdout.py）。
