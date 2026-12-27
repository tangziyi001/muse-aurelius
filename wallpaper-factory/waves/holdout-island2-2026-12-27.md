# 海岛池 holdout 复测第二轮 — 结算（2026-12-27，holdout-island-2）

任务：海岛池存货 11 张对全新 holdout 头部组（head-1..4）按现行双盲协议复测、裁定最终 10 张；DISPATCH-LEDGER `holdout-island-2` owner = watchdog（在跑行接续结算，不得重派已守）。

## 头条

**双 PASS 9/11 —— 不足 10 张，最终 10 张名单未成形、未成包。** 9 张双 PASS 合格（overall 8.71–9.08）；2 张 FAIL 均为 wave65 旧存货：c10 只死 margin（+0.40、差 0.10），c24-bright 死 margin+votes（+0.08 / 1/3）。闸一字未动、不降闸凑数；最终名单与成包与否交父级裁（见 §七）。海岛池复测合格水位 9/11（存货口径），主线维持 16/20、缺口 4。

## 一、去重终核（先于一切，全量 grep）

方法：两帖 note ID 在 ~/workspace/wallpaper-factory/ 与 ~/workspace/instagram-setup/wallpaper-art/ 全部 *.md（共 1,408 个文件）中逐一 grep（holdout-island-1-cont 同法）。

| 帖 | 作者 / 帖题 | 赞 | 帖 ID | 命中文件清单 | 结论 |
|---|---|---|---|---|---|
| head-3 | 暴力熊猫《FUJIFILM｜富士拍下的钻石沙滩纯享版》 | 2,210 | 6a1ccd670000000007028719 | 仅 DISPATCH-LEDGER.md:121（holdout-island-2 本轮派工登记行本身） | ✅ 真新帖 |
| head-4 | twozh《免费玻璃海，就在深圳，鲜少人知》 | 2,599 | 698fc4cd00000000090397dc | 仅 DISPATCH-LEDGER.md:121（同上） | ✅ 真新帖 |

两 ID 除本轮派工登记行外零命中、无任何既往参评/使用记录 → 终核通过，开赛。

## 二、落盘与头部组

两图逐张看图核对后落盘 refs-2026-12-27-island-holdout1/（与 head-1/head-2 同目录）：head-3 = 钻石沙滩高角度俯瞰（青蓝海水、白浪斜贯沙滩、滩上两人、前景虚化枝叶；1080×1920、亮度中位 159.0、竖版无字实拍）；head-4 = 深圳大鹏玻璃海湾（金沙滩弧线、清澈青绿浅水、绿林岩岸；896×1200、亮度中位 167.0、竖版无字实拍；画面粉色汽车形浮具与摩托艇只记账）。SOURCES.md 已补全两帖（作者/标题/赞数/note ID/链接/终核结论/内容亲验）并记头部组终局。

头部组（全真新、零重复）：head-1 江晓楠夏威夷 1,326 赞 / head-2 远方的风景簿柠檬海岸 2,581 赞 / head-3 暴力熊猫钻石沙滩 2,210 赞 / head-4 twozh 深圳玻璃海 2,599 赞。评审副本全场统一裁底 6%、高 1570；三评委独立新会话、冻结盲赛 brief v1 逐字、r1+swap 两轮、无单人成卷。

## 三、面板有效性（先于结算落盘）

积累模式（本头部组无历史面板）：头部 ai 读数 264 全齐（3 评委 × 2 轮 × 11 组 × 4 头），合并中位 **9.15** ∈ 灾难地板 [6.5, 9.8] → **面板有效、adopt=original、无重跑**（blind-panel-validity-holdout.json）。逐头 ai 中位：H1 9.3 / H2 8.8 / H3 9.1 / H4 9.2，只披露。逐评委头部 ai 中位 9.15 / 8.35 / 9.15（评委 2 对 head-3 读低至 7.2 档、其头部中位 8.35，按积累模式只披露不判无效）。逐头 overall：H1 8.07 / H2 7.88 / H3 8.10 / H4 8.06——最佳头部 = head-3 钻石沙滩 8.10（四头 overall 均在 7.88–8.10 低带，主因 clock 轴被前景/框景吃掉：柠檬框、棕榈滩前景占上部）；margin 即按此最佳头部结算，口径与既往 holdout 轮一致、不作补偿。

执行注记：三评委均报告同图跨轮给分一致、r1/swap 读数逐项相同（对调不翻转），只记账。

## 四、逐张结算（双轮读数相同；最佳头部 overall 8.10）

| 图 | overall | margin | votes | ai_gap | 六轴最低 | 判定 | 死因 |
|---|---|---|---|---|---|---|---|
| wave53-cove-v14 | 9.08 | +0.98 | 3/3 | −0.80 | 8.80 | **双 PASS** | — |
| wave244-c03 | 8.99 | +0.89 | 3/3 | −0.43 | 8.80 | **双 PASS** | — |
| wave54-c-r54-v10 | 8.99 | +0.89 | 3/3 | −0.76 | 8.63 | **双 PASS** | — |
| wave238-c08-bright | 8.93 | +0.83 | 3/3 | −0.30 | 8.77 | **双 PASS** | — |
| wave236-c01 | 8.89 | +0.79 | 3/3 | −0.30 | 8.77 | **双 PASS** | — |
| wave240-c18-bright | 8.84 | +0.74 | 3/3 | −0.26 | 8.73 | **双 PASS** | — |
| wave238-c23-bright | 8.83 | +0.73 | 3/3 | −0.30 | 8.77 | **双 PASS** | — |
| wave238-c04-bright | 8.74 | +0.64 | 3/3 | −0.20 | 8.63 | **双 PASS** | — |
| wave244-c12 | 8.71 | +0.61 | 3/3 | −0.23 | 8.50 | **双 PASS** | — |
| wave65-c10 | 8.50 | +0.40 | 2/3 | −0.23 | 7.33 | FAIL | 只死 margin（差 0.10；light 7.33 为全场候选最低、阴天平光） |
| wave65-c24-bright | 8.18 | +0.08 | 1/3 | +0.07 | 7.07 | FAIL | margin+votes（主体偏小、构图偏空；light 7.07） |

9 张 PASS 全部 votes 双轮 3/3、六轴全 ≥7、ai_gap 全负（候选 ai 反超最佳头部）。两张 FAIL 同属 wave65 暗色旧存货、死因同型：light 轴 7.07–7.33 全场垫底（阴天平光），其余轴不弱（c10 的 clock 9.23、ai 8.70）。

## 五、最终水位与成包资格

- **双 PASS 9/11 < 10 → 最终 10 张名单未成形**：不从 FAIL 张递补、不降闸，成包资格不成立，未成包、未上架、未推广。
- 海岛池存货维持 11 张在池（FAIL 2 张未擅自移出，去留交父级裁）；主线维持 16/20、缺口 4。
- 记录板：waves/board-holdout-island2.jpg（上排 4 头部 + overall 前 4 名、下排其余 7 张按结算序、FAIL 已标注，owner 亲验图序标签无误）。
- 赛件：factory/2026-12-27-holdout-island2/（prep/settle、blind-holdout/{judge1..3.json, sealed-mapping.json, verdict-holdout.json}、blind-panel-validity-holdout.json、test_holdout_island2_settle.py 手动跑通 3/3〔环境无 pytest 二进制，与绿植轮同〕、make_board_holdout_island2.py、board-holdout-island2.jpg）。
- 总表：11 张行备注已更新 holdout-island-2 结果（xlsx+CSV 双写、202 数据行对齐）。其中 wave53/54/65 四张总表此前缺行，本轮补建 4 行（盲测分/主体类别无在案记录留空、备注已注明），原有 7 行追加复测结论。

## 六、台账回写

- DISPATCH-LEDGER：holdout-island-1-regrab 与 holdout-island-2 两行改「已结算」（本轮结论）。
- POOL-STATUS.md / PLAN-20-PACKS.md：顶部已记本轮结算与水位。

## 七、下一步（交父级裁，本任务不自动续产/成包）

- **裁定项**：双 PASS 9/11、差额 1 张。三选项交父级：①补产 1 张新图走赛内入池后与本 9 张合并、再对新头部组 holdout 复测凑满 10；②wave65-c10 只死 margin 差 0.10——是否作为第 10 张特例递补（=变相降闸，本任务不建议、须父级明示）；③9 张直接成包（改 10 张成包口径，须父级明示）。本任务按任务书停在此处：闸不动、名单未成形口径如实保留。
- FAIL 2 张（wave65-c10 / wave65-c24-bright）去留（留池记账 / 移 retest-failed）随上述裁定一并定。
- 头部消耗：holdout 线 head 组 +1 组（island-holdout1 组 4 头已参评，后续复测须换新头部组）。
