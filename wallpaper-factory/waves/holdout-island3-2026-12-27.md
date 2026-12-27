# 海岛池 holdout 复测第三轮 — 结算（2026-12-27，holdout-island-3-cont 续行）

任务：海岛池存货 12 张对全新 holdout 头部组（holdout3 head-1..4）按现行双盲协议复测、裁定最终 10 张；原 holdout-island-3 owner 在三评委落盘后失联，cont owner 从结算阶段接续：零重评、零重生成，只跑既有 settle 脚本与回写。

## 头条

**双 PASS 0/12 —— 最终 10 张名单未成形、未成包。** 面板有效（积累模式、头部 ai 合并中位 9.3、adopt=original），但本轮头部组最佳头部 overall 8.79/8.80（H4 里里的小兔纸绿山海湾，正常带、远高于第二轮的 8.10 低带）；12 张全死 margin（最佳候选 i244-c03 仅 +0.16/+0.15、差闸 0.34），多数叠死 votes 与 ai_gap。闸一字未动、不递补、不降闸；名单与后续路线交父级裁（见 §七）。海岛池本轮复测合格水位 0/12（存货口径），主线维持 16/20、缺口 4。

## 一、去重终核（先于结算，全量 grep 复核）

方法：4 帖 note ID 在 ~/workspace/wallpaper-factory/ 与 ~/workspace/instagram-setup/wallpaper-art/ 全部 *.md（共 1,428 个文件）中逐一 grep（holdout-island-2 同法）。

| 帖 | 作者 | 赞 | 帖 ID | 命中 | 结论 |
|---|---|---|---|---|---|
| head-1 | 小马达阿豆 | 4,808 | 68469872000000000f039e96 | 仅 DISPATCH-LEDGER.md:131（本轮 grab 登记行）+ refs-2026-12-27-island-holdout3/SOURCES.md（本轮头部组文件本身） | ✅ 真新帖 |
| head-2 | 大喵的慢养日记 | 3,792 | 6a9a26fc00000000250341e3 | 同上两处（本轮文件） | ✅ 真新帖 |
| head-3 | 略略略 | 3,139 | 6a8709df0000000014026178 | 同上两处（本轮文件） | ✅ 真新帖 |
| head-4 | 里里的小兔纸 | 1,856 | 6a0604060000000035033dfe | 同上两处（本轮文件） | ✅ 真新帖 |

四 ID 除本轮派工登记行与本轮 SOURCES.md 外零命中、无任何既往参评/使用记录 → 终核通过。

## 二、落盘与头部组

头部组已落盘 refs-2026-12-27-island-holdout3/（SOURCES.md 含作者/赞数/帖 ID/内容亲验）：head-1 清澈青绿海湾高角度（泳客/橙色浮标/礁石前景）/ head-2 日落海滩咖啡座（场景内 BAMBOO HOUSE 伞面字样只记账）/ head-3 高角度俯瞰青蓝海水白浪斜贯金沙滩 / head-4 绿山海湾全景（青绿浅水、彩色伞与泳客）。评审副本全场统一裁底 6%、高 1570；三评委独立新会话、冻结盲赛 brief v1、r1+swap 两轮、无单人成卷；三卷互不相同、每卷含 12 组候选读数（cont owner 亲验在盘）。

## 三、面板有效性（先于结算落盘）

积累模式（本头部组无历史面板）：头部 ai 读数 288 全齐（3 评委 × 2 轮 × 12 组 × 4 头），合并中位 **9.3** ∈ 灾难地板 [6.5, 9.8] → **面板有效、adopt=original、无重跑**（blind-panel-validity-holdout.json）。逐头 ai 中位：H1 9.3 / H2 9.1 / H3 9.2 / H4 9.3，只披露。逐评委头部 ai 中位 9.2 / 9.25 / 9.3。逐头 overall（跨组池化）：H1 7.25 / H2 8.04 / H3 8.44 / H4 8.79——最佳头部 = head-4 里里的小兔纸 8.79/8.80（逐组结算口径）；margin 按逐组最佳头部结算、口径与既往 holdout 轮一致、不作补偿。与第二轮对比：第二轮最佳头部仅 8.10 低带（四头 clock 轴被前景/框景普遍吃掉），本轮 H4 为完整海湾全景、clock 8.43，头部带位正常——本轮 0 PASS 的首要背景是头部组变强，而非候选变弱（候选 overall 分布与第二轮大体同位，见 §四）。

## 四、逐张结算（r1/swap 双轮；最佳头部 overall 8.79/8.80；overall 取 r1、margin/ai_gap 列双轮）

| 图 | overall | margin r1/swap | votes r1/swap | ai_gap r1/swap | 六轴最低 r1/swap | 判定 | 死因 |
|---|---|---|---|---|---|---|---|
| i244-c03 | 8.95 | +0.16/+0.15 | 3/3 | +0.87/+0.87 | 8.43/8.40 | FAIL | 只死 margin（差 0.34） |
| i238-c08b | 8.83 | +0.04/+0.04 | 1/1 | +1.03/+1.03 | 8.27/8.30 | FAIL | margin+votes+ai_gap |
| i53-cove | 8.83 | +0.04/+0.04 | 1/1 | +0.73/+0.73 | 8.57/8.60 | FAIL | margin+votes |
| i236-c01 | 8.79 | +0.00/−0.01 | 1/1 | +1.10/+1.04 | 8.20/8.23 | FAIL | margin+votes+ai_gap |
| i54-v10 | 8.72 | −0.07/−0.08 | 1/1 | +1.23/+1.24 | 8.07/8.03 | FAIL | margin+votes+ai_gap |
| i238-c04b | 8.71 | −0.08/−0.08 | 1/1 | +1.13/+1.13 | 8.17/8.20 | FAIL | margin+votes+ai_gap |
| i238-c23b | 8.69 | −0.10/−0.10 | 0/0 | +1.23/+1.30 | 8.07/8.03 | FAIL | margin+votes+ai_gap |
| i240-c18b | 8.52 | −0.27/−0.27 | 0/0 | +1.43/+1.43 | 7.87/7.90 | FAIL | margin+votes+ai_gap |
| i244-c12 | 8.50 | −0.29/−0.29 | 0/0 | +1.27/+1.20 | 8.03/8.07 | FAIL | margin+votes+ai_gap |
| i251-c22 | 8.43 | −0.36/−0.36 | 0/0 | +1.53/+1.60 | 7.77/7.73 | FAIL | margin+votes+ai_gap |
| i65-c10 | 8.13 | −0.66/−0.67 | 0/0 | +1.70/+1.64 | 6.93/6.97 | FAIL | margin+votes+ai_gap+六轴 |
| i65-c24b | 7.73 | −1.06/−1.06 | 0/0 | +1.87/+1.93 | 6.50/6.47 | FAIL | margin+votes+ai_gap+六轴 |

死因分布：margin 12/12 全死（上尾 +0.16…−0.10 共 7 张贴近零轴、与头部同位竞争）；votes 11/12 死（仅 i244-c03 双轮满票）；ai_gap 9/12 超 1.0（头部 ai 中位 9.3 高位、候选 ai 7.7–8.6，差距系统性拉大——第二轮候选 ai_gap 全负系最佳头部 ai 仅约 8.9 且候选占优，本轮反转）；六轴仅 wave65 两张旧存货破 7（与前两轮同型：light/ai 垫底）。按 min-round overall 排名即上表序，此即冻结口径下的候选排序，但双 PASS 为 0、无任何一张具备入选资格，排名不构成名单。

## 五、最终水位与成包资格

- **双 PASS 0/12 < 10 → 最终 10 张名单未成形**：不从 FAIL 张递补、不降闸，成包资格不成立，未成包、未上架、未推广。
- 海岛池存货维持 12 张在池（FAIL 12 张未擅自移出，去留交父级裁）；主线维持 16/20、缺口 4。
- 记录板：waves/board-holdout-island3.jpg（上排 4 头部 + overall 前 4 名、下排其余 8 张按结算序、全 FAIL 已标注）。
- 赛件：factory/2026-12-27-holdout-island3/（prep/settle、blind-holdout/{judge1..3.json, sealed-mapping.json, verdict-holdout.json}、blind-panel-validity-holdout.json、test_holdout_island3_settle.py 手动跑通 3/3〔环境无 pytest 二进制，与前两轮同〕、make_board_holdout_island3.py、board-holdout-island3.jpg）。
- 总表：12 张行备注已追加 holdout-island-3 结果（xlsx+CSV 双写、两边总行数同为 204〔含表头〕、对齐）。

## 六、台账回写

- DISPATCH-LEDGER：holdout-island-3 与 holdout-island-3-cont 两行改「已结算」。
- POOL-STATUS.md / PLAN-20-PACKS.md：顶部已记本轮结算与水位。

## 七、下一步（交父级裁，本任务不自动续产/成包）

- **裁定项**：双 PASS 0/12、与第二轮 9/11 形成强反差，主因头部带位（最佳头部 8.10 低带 → 8.79 正常带）+ ai_gap 口径下头部 ai 高位（9.3）。选项交父级：①接受本轮口径、海岛池按 0/12 重新规划（补产新图须能在正常带头部下过闸，配方需针对 ai 轴与 margin 上尾）；②头部组代表性复核——H4 单头拉高最佳头部是否属头部组抽样问题，是否换组重测（=再耗一组新头部，须父级明示）；③维持存货、暂搁海岛成包，产能优先其他在产池。本任务按任务书停在此处：闸不动、名单未成形口径如实保留。
- FAIL 12 张去留（留池记账 / 移 retest-failed）随上述裁定一并定；wave65 两张已连续三轮垫底（六轴破 7），去留请父级优先裁。
- 头部消耗：holdout 线 head 组 +1 组（island-holdout3 组 4 头已参评，后续复测须换新头部组）。
