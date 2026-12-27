# 海岛池 holdout 复测第四轮 — 结算（2026-12-27，holdout-island-4-cont2，第二轮补抓后开赛）

任务：海岛候选 13 张对 holdout4 头部组（保留 head-1 千帆Ivan- + regrab 补抓 3 帖）按现行双盲协议全员复测、裁定最终 10 张。retired 2 张（wave65-c10/c24-bright）不参测。前序：holdout-island-4 首抓 4 帖中 3 帖为 wave52 旧帖、去重未过停赛（见 git 历史版报告）；本 cont2 完成 3 帖落盘、终核、开赛与结算。

## 头条

**双 PASS 2/13 —— 最终 10 张名单未成形、未成包。** 去重终核通过（4 帖除本轮登记行外零命中）；面板有效（积累模式、头部 ai 合并中位 9.1、adopt=original、最佳头部 overall 8.45 中带）。双 PASS 仅 i53-cove（9.02/+0.57）与 i54-v10（8.99/+0.54）两张早期存货；其余 11 张全死 margin（+0.39…+0.02，其中 7 张只死 margin、4 张叠死 votes），六轴全 ≥7、ai_gap 全部 ≤1.0（最大 +0.87）——本轮死因是 margin 单轴、非 ai/质感。闸一字未动、不递补、不降闸；名单与后续路线交父级裁（见 §六）。海岛候选维持 13 + retired 2，主线维持 16/20、缺口 4。

## 一、落盘与去重终核（先于开赛）

regrab 3 帖原图（~/workspace/browser_downloads/sess-2333679367/）已落盘 refs-2026-12-27-island-holdout4/：head-2 姚黑炭《Fulhadhoo·我好像闯进了一个蓝色的梦》（2,392 赞，1080×1920，青绿礁湖+白沙洲+小艇）/ head-3 Sansan《马尔代夫绝美晚霞美到失语｜交换晚霞》（5,196 赞，1080×1920，粉紫晚霞+椰叶框景+白沙滩）/ head-4 Zane的漫游版图《在Mathiveri坠入薄荷果冻》（1,515 赞，1080×1440，薄荷绿浅海渐变）；SOURCES.md 已补全（含内容亲验/尺寸/亮度中位）。

终核方法：4 帖 note ID 在 ~/workspace/wallpaper-factory/ 与 ~/workspace/instagram-setup/ 全部 *.md/*.json/*.txt/*.csv/*.py 中逐一全量 grep（*.md 共 1,468 个），对象 = 历轮全部已用头部。

| 帖 | 帖 ID | 命中 | 结论 |
|---|---|---|---|
| head-1 千帆Ivan- 1,334 | 6aeeff5c000000000e02444c | 仅本头部组自身文件（SOURCES/本报告/DISPATCH-LEDGER 登记行） | ✅ 保留真新 |
| head-2 姚黑炭 2,392 | 690648f80000000004023703 | 仅 DISPATCH-LEDGER 本轮 regrab/cont2 登记行 | ✅ 真新 |
| head-3 Sansan 5,196 | 6ac20a6b00000000180289d0 | 同上 | ✅ 真新 |
| head-4 Zane 1,515 | 69a2fc7500000000150320ba | 同上 | ✅ 真新 |

→ 除本轮登记行外零命中，终核通过，4 帖组成立。

## 二、赛制

候选 13 张（holdout3 的 12 张存货减 retired 2 张、加 wave260-c13/wave264-c11/wave264-c19）；评审副本全场统一裁底 6%、高 1570；三评委独立新会话、冻结盲赛 brief v1（BLIND-JUDGE-BRIEF-TEMPLATE）、单一场次 r1+swap 两轮、无单人成卷；三卷齐全（每卷 13 组×2 轮×5 张六轴+vote，组织者亲验在盘）。闸：单轮 PASS = votes ≥2/3 且六轴均值全 ≥7 且 margin ≥+0.5 且 ai_gap ≤1.0；双轮 PASS 才算过。

## 三、面板有效性（先于结算落盘）

积累模式（本头部组无历史面板）：头部 ai 读数 312 全齐（3 评委 × 2 轮 × 13 组 × 4 头），合并中位 **9.1** ∈ 灾难地板 [6.5, 9.8] → **面板有效、adopt=original、无重跑**（blind-panel-validity-holdout.json）。逐头 ai 中位：H1 9.2 / H2 9.1 / H3 9.1 / H4 9.1，只披露。逐评委头部 ai 中位 8.6 / 9.15 / 9.2（评委 1 对 head-3 给 ai 7.4 为单读离群、只记账不触发）。最佳头部 overall 8.45（逐组结算口径）。

## 四、逐张结算（r1/swap 双轮同值列合并；最佳头部 overall 8.45）

| 图 | overall | margin | votes | ai_gap | 六轴最低 | 判定 | 死因 |
|---|---|---|---|---|---|---|---|
| i53-cove | 9.02 | +0.57 | 3/3 | +0.07 | 8.77 | ✅ 双 PASS | — |
| i54-v10 | 8.99 | +0.54 | 2/3 | +0.10 | 8.73 | ✅ 双 PASS | — |
| i244-c03 | 8.84 | +0.39 | 2/3 | +0.43 | 8.43 | FAIL | 只死 margin（差 0.11） |
| i238-c08b | 8.82 | +0.37 | 2/3 | +0.50 | 8.57 | FAIL | 只死 margin |
| i264-c11 | 8.82 | +0.37 | 3/3 | +0.63 | 8.47 | FAIL | 只死 margin |
| i260-c13 | 8.79 | +0.34 | 2/3 | +0.53 | 8.57 | FAIL | 只死 margin |
| i236-c01 | 8.74 | +0.29 | 2/3 | +0.53 | 8.43 | FAIL | 只死 margin |
| i264-c19 | 8.68 | +0.23 | 2/3 | +0.60 | 8.50 | FAIL | 只死 margin |
| i238-c04b | 8.62 | +0.17 | 1/3 | +0.80 | 8.30 | FAIL | margin+votes |
| i238-c23b | 8.58 | +0.13 | 2/3 | +0.77 | 8.33 | FAIL | 只死 margin |
| i251-c22 | 8.48 | +0.03 | 1/3 | +0.80 | 8.07 | FAIL | margin+votes |
| i240-c18b | 8.47 | +0.02 | 1/3 | +0.87 | 8.17 | FAIL | margin+votes |
| i244-c12 | 8.47 | +0.02 | 1/3 | +0.87 | 8.23 | FAIL | margin+votes |

死因分布：margin 11/11 FAIL 全死；votes 4/11 叠死；ai_gap 超限 0/13、六轴破 7 为 0/13——与第三轮（ai_gap 超限 9/12）相反，本轮候选 ai 轴已与头部同带（ai_gap 全部 ≤0.87），绑定约束收敛为 margin 上尾单项：候选 overall 8.47–8.84 与最佳头部 8.45 同带竞争、普遍差闸 0.11–0.48。按 min-round overall 排名即上表序，此为冻结口径下的候选排序，但双 PASS 仅 2 张、排名不构成名单。

## 五、最终水位与成包资格

- **双 PASS 2/13 < 10 → 最终 10 张名单未成形**：不从 FAIL 张递补、不降闸，成包资格不成立，未成包、未上架、未推广（按任务书停在成包前）。
- 海岛池候选维持 13 张在池 + retired 2；主线维持 16/20、缺口 4。
- 记录板：waves/board-holdout-island4.jpg 已更新为赛果板（4 头部 + 13 候选按结算序、PASS/FAIL 已标注，2160×1920）。
- 赛件：factory/2026-12-27-holdout-island4-cont2/（prep/settle、blind-holdout/{judge1..3.json, sealed-mapping.json, verdict-holdout.json}、blind-panel-validity-holdout.json、settle 测试手动跑通 3/3、tracker 更新脚本+测试 4/4、make_board 脚本）。
- 总表：候选 13 行备注已追加 cont2 逐张结果（xlsx+CSV 双写、各更新 13 行、两边总行数同为 207 对齐；retired 2 行未动）。

## 六、下一步（交父级裁，本任务不自动续产/成包）

- **裁定项**：四轮 holdout 合格数轨迹 9/11（低带）→ 0/12（正常带）→ 本轮 2/13（中带 8.45）；本轮证据显示候选 ai 短板已修复（ai_gap 全过），缺口纯在 margin 上尾（需 overall ≥8.95 级别的图）。选项交父级：①继续补产攻 margin 上尾（配方不变、抽上尾，新入池图再并入下一轮 holdout）；②海岛暂搁、产能优先海洋（8/10、同为 margin 单轴收敛）；③存货 13 张去留复核（四轮均未过者是否退池）。本任务按任务书停在此处：闸不动、名单未成形口径如实保留。
- 头部消耗：holdout 线 head 组 +1 组（island-holdout4 组 4 头已参评，后续复测须换新头部组）。
