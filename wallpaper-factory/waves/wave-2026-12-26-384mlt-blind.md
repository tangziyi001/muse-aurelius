# wave384mlt-blind — 雾林变体池 ML+LT 合并盲赛续行 · 已结算

**头条：参赛 88（ML 38 / LT 50）/ 双 PASS 0 / 入池 +0 / 雾林变体池维持 0/10 / 主线 16/20。**
漏斗：wave360/363/366/369/372/375/378/381/383 九波悬置入赛候选，ML 与 LT 两子格头部组双双 4/4 齐后，各自对本格头部组合并开赛 → 双 PASS 0。
死因：**margin 全灭（88/88）**——ML margin 区间 −0.59…+0.14（最佳 x378-c02 +0.14，差闸 0.36）、LT 区间 −0.77…+0.06（最佳 x375-c20 +0.06，差闸 0.44）。88 张六轴均值全 ≥7（轴地板死亡 0）、ai_gap 全 ≤1.0（ML 最大 0.70 / LT 最大 0.83，超限 0）；次级死因 votes：双轮均 ≥2/3 者 ML 仅 5 张、LT 仅 3 张。候选 overall 量级（ML 最高 9.03 / LT 最高 8.93）已贴近最佳头部（ML 8.89–9.00 / LT 8.87–8.95，随批次），但无一张能拉开 +0.5 的带位差——与 WF 续行（0/35）同型：雾林变体三子格至此全部结算、全灭 margin，池水位 0/10 为三格共同结论。无复核通道、就此结算；ML/LT 九波入赛资格全部消费完毕。

对比板：`~/workspace/instagram-setup/wallpaper-art/factory/2026-12-28-mistvariants-mlt-blind/board-ml-blind-top-vs-heads.jpg`（38 参赛带 margin 标签 + ML 头部 4 张）、`board-lt-blind-top-vs-heads.jpg`（50 参赛 + LT 头部 4 张）。
工作区：`~/workspace/instagram-setup/wallpaper-art/factory/2026-12-28-mistvariants-mlt-blind/`（prep/head_calibration/companion/settle/verdict/make_board/test 全套 + blindml/ 与 blindlt/ 赛件与 18 份评委文件）。

## 一、参赛核对（在盘 + 资格）
88 张逐张核对 candidates/ 原文件在盘、prescreen-verdict 中 race_eligible=true，与各波报告 ML/LT 入赛名单一致：ML 38（360:4 / 363:4 / 366:6 / 369:5 / 372:3 / 375:2 / 378:5 / 381:5 / 383:4）、LT 50（360:5 / 363:5 / 366:6 / 369:7 / 372:7 / 375:3 / 378:6 / 381:5 / 383:6）。账面口径（ML 约 38 / LT 约 50 / 合计约 88）与逐波核对实数**完全一致、无出入**。

## 二、反同质头部侧补跑（ML 候选对 ML 头部、LT 候选对 LT 头部）
owner 亲看两格头部板 + 两格候选总板逐张四项（主体/机位/构图/前景）比对：**88 张 0 拒、最高 2/4**。ML 头部为湖中有人篷船+塔影（H1/H2）或金色蒸汽逆光小舟（H3/H4），候选全为岸边空船近景，无塔、无人、无金色蒸汽场；最接近 x360-c08/x369-c01/x369-c08/x363-c08（主体船 + 日出光 2 项）。LT 头部为雾凇特异形态（H1 雾中针叶剪影 / H2 雾凇枝条蓝天特写 / H3 雪原雾凇孤树 / H4 雾凇林道有人），候选全为雾草原非雾凇孤树，共享至多孤树主体 + 居中构图 2 项。明细 anti-clone-headside-ml.json / anti-clone-headside-lt.json。头部去重终核：ML head-4（wave387 新补泸沽湖晨雾帖 693f7db7）与 head-3（693fed7a）不同帖，SOURCES.md 已亲验，本续行照用。

## 三、明暗轴（HEAD_MEDIAN 两格首标定，只记账）
- **HEAD_MEDIAN ML = 154.7**（头部均亮 H1 156.2 / H2 192.1 / H3 153.2 / H4 113.8）。
- **HEAD_MEDIAN LT = 156.9**（头部均亮 H1 166.8 / H2 145.7 / H3 190.4 / H4 146.9）。
- **提亮臂退役照行**：两格变体均 0（父级裁定、wave376 起执行，WF 续行同口径），候选原图单张参赛。明细 head-calibration-ml.json / head-calibration-lt.json（含逐张 gap）。

## 四、头部陪跑补测回填（anchor 只记账）
- ML：912 个头部 ai 读数合并中位 **anchor_median 9.1**，逐头中位 H1 9.3 / H2 9.2 / H3 8.7 / H4 8.9；38 张候选 ai_anchor_gap = 预筛 ai 均值 − 9.1 = **−0.60…−0.20**。
- LT：1200 个头部 ai 读数合并中位 **anchor_median 9.2**，逐头中位 H1 9.1 / H2 9.2 / H3 9.2 / H4 9.3；50 张候选 ai_anchor_gap = **−0.70…−0.30**。
只记账、不入任何闸。回填文件 head-companion-ml.json / head-companion-lt.json（逐张落盘）；各波 prescreen-verdict 原记账不改（同 WF 先例）。

## 五、盲赛面板有效性（先于 verdict 落盘，改法 A）
- 六个批次面板（ML-A: 360/363/366/369 共 19 组；ML-B: 372/375/378 共 10 组；ML-C: 381/383 共 9 组；LT-A: 360/363/366/369 共 23 组；LT-B: 372/375 共 10 组；LT-C: 378/381/383 共 17 组）**全部有效、adopt=original**（blind-panel-validity-{ml,lt}-{a,b,c}.json 先于 verdict-{ml,lt}.json 落盘，blind-panel-adopt-mlt.json）。
- mistvariants-ml 与 mistvariants-lt 均为新头部组、历史面板 0 个 → **积累模式**（改法 A §4）：逐头中位 ML-A 9.3/9.2/9.0/9.1、ML-B 9.1/9.2/8.4/8.8、ML-C 9.3/9.2/8.0/7.8、LT 三面板均为 9.1/9.2/9.2/9.3，无灾难地板触发。
- record-history：**mistvariants-ml 新史已建 3 面板**（mistvariants-ml-blind-{a,b,c}）、**mistvariants-lt 新史已建 3 面板**（mistvariants-lt-blind-{a,b,c}），已写入 blind_panel_history.json；各池攒满 4 个面板后启用逐头带。
- 执行披露（场次结构）：88 组总量下按子格×波次分 6 个批次面板、每批一组三评委独立新会话单场评完本批两轮（冻结模板规则 4 的「当波全部组」按批次口径执行、如实披露）；18 位评委均自报以哈希/同图识别重复图、同图同分，全部候选 r1 与 swap 的 margin 逐值一致（最大差 0.0）、无对调翻转（与 WF 续行同形态）。

## 六、盲赛结算（3 评委/批 × r1+swap，冻结 BLIND-JUDGE-BRIEF-TEMPLATE v1）
ML（最佳头部 overall 随批次 8.89–9.00），margin 前五：

| 参赛 | votes 双轮 | overall | margin | ai_gap | 判定 |
|---|---|---|---|---|---|
| x378-c02 | 2/3 | 9.03 | **+0.14** | −0.07 | 只死 margin（差 0.36） |
| x378-c04 | 2/3 | 8.99 | +0.10 | −0.03 | 只死 margin |
| x375-c06 | 2/3 | 8.95 | +0.06 | 0.03 | 只死 margin |
| x369-c08 | 2/3 | 8.99 | −0.01 | 0.47 | margin |
| x360-c08 | 2/3 | 8.96 | −0.04 | 0.50 | margin |

其余 33 张 margin −0.02…−0.59，其中 28 张另叠 votes 不足。ML margin 中位 −0.18。

LT（最佳头部 overall 随批次 8.87–8.95），margin 前五：

| 参赛 | votes 双轮 | overall | margin | ai_gap | 判定 |
|---|---|---|---|---|---|
| x375-c20 | 3/3 | 8.93 | **+0.06** | 0.37 | 只死 margin（差 0.44） |
| x381-c21 | 0/3·1/3 | 8.85 | −0.04 | 0.43 | margin+votes |
| x360-c19 | 2/3 | 8.88 | −0.07 | 0.50 | margin |
| x372-c20 | 1/3 | 8.80 | −0.07 | 0.43 | margin+votes |
| x360-c17 | 2/3 | 8.86 | −0.09 | 0.43 | margin |

其余 45 张 margin −0.09…−0.77，绝大多数另叠 votes 不足。LT margin 中位 −0.28。两格六轴地板全过（88/88 最低轴 ≥7）、ai_gap 超限 0 张。

## 七、入池结算
- finals 新增 0；champion-pools/mistvariants/ 维持空池 **0/10**；总表 POOL_EXTRA 新增 0 行（无入池图、不建行，build_master_tracker.py 未改）。
- 雾林变体池三子格（WF 35 + ML 38 + LT 50 = 123 张悬置入赛候选）至此全部盲赛结算完毕、合计双 PASS 0；满 10 与 holdout 义务未触发。主线维持 16/20。

## 八、下一步（交父级）
1. 雾林变体池三格同型 margin 墙（最佳 margin：WF +0.02 / ML +0.14 / LT +0.06，均距闸 ≥0.36）：候选 overall 已贴头部带位、差距是量级而非单轴——续产若再开，杠杆在候选 overall 整体量级（ML 的湖面光路戏剧性与在船/离岸形态、LT 的雾凇级特异形态），不是构图/clock。是否续产本池或就此封池，交父级裁。
2. ML-C 面板头部逐头中位 H3 8.0 / H4 7.8 明显低于其余面板（同格 A/B 面板 H3 9.0/8.4、H4 9.1/8.8）——积累模式下只披露不触发；mistvariants-ml 攒满 4 面板启用逐头带时，此面板读数将进标定样本，届时须留意。

## 九、执行注记
- 评委全部独立新会话、无单人成卷：共 18 个评委会话（2 子格 × 3 批次 × 3），brief 逐字套用冻结模板（占位符除外）。
- 回写：POOL-STATUS 顶部、PLAN-20-PACKS 顶部、DISPATCH-LEDGER mistvariants-mlt-blind 行改「已结算」。
- 测试：test_mlt_blind.py 7/7 直跑断言通过（本环境无 pytest，如实披露）。
