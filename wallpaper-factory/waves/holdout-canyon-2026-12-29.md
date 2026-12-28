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
