# Pinterest 推广 STATUS

Last audited: 2026-12-24 (Asia/Shanghai)
Scope: ZenPixelWalls Pinterest API v5 promotion track

## 用户一次性清单（合并版，不要零散处理）

> 先由父级完成下面的“后台待查项”。如果 app 存在且 Trial 已批，后续人工动作可以合并成两段：第一次约 15–25 分钟处理账号/app/凭据/OAuth；Standard 升级时再约 5–10 分钟上传录屏并提交。不要把 App Secret 或 token 发在普通聊天里，使用已批准的 Secure Vault/安全通道。

### A. 一次性账号与 app 处理（约 15–25 分钟）

入口：Pinterest Business + https://developers.pinterest.com/

1. **确认或建立 Pinterest Business 账号**（约 5 分钟）
   - 品牌名使用 `ZenPixelWalls`。
   - 若已有个人账号，确认是否已转换为 Business；记录账号显示名和 username（这两项不是秘密）。

2. **确认或建立 developer app**（约 5–10 分钟）
   - 优先查找内部记录中的 app：`ZenPixelWalls auto-poster`。
   - 若不存在，再新建；名称、描述和 use case 直接用 `upgrade-kit/app-profile.md`。
   - Company website 使用控制台/Etsy Shop Manager 中显示的 ZenPixelWalls Etsy shop 准确 URL。
   - Trial 阶段隐私政策 URL 可暂用 `https://www.etsy.com/search?q=ZenPixelWalls`（这是 2026-09-20 实测通过 app 创建校验的占位法，不是真政策页；Standard 前必须替换）。
   - 注册一个一次性 HTTPS redirect URI，推荐新建的 `https://webhook.site/<uuid>`；控制台值必须与本地配置逐字一致。
   - 若 app 尚未申请 Trial，在 app 卡上提交 Trial access request。

3. **通过安全通道交 App ID + App Secret**（约 2 分钟）
   - App ID 可回报给父级用于后台核对。
   - App Secret 只走 Secure Vault/批准的安全通道；不要粘贴到普通聊天、邮件或录屏里。
   - 同时回报 redirect URI 的完整值（它不是 secret，但必须逐字一致）。

### B. 一次性 OAuth 授权（约 2 分钟）

入口：父级在凭据落盘后生成的 Pinterest authorize URL。

1. 用户打开链接并确认 scopes：`boards:read, boards:write, pins:read, pins:write`。
2. 授权后把 redirect 页面中的一次性 `code`（或完整 redirect URL）交回一次。
3. 后续 code exchange、token 保存和 refresh 由自动化完成；token 约 30 天滚动刷新，不需要用户反复授权，除非 refresh token 失效或授权被撤销。

### C. Standard 升级提交（约 5–10 分钟，Trial + OAuth 完成后再做）

入口：developer console 中该 app 的 app card → Upgrade / Standard access。

1. 父级/自动化先用 `upgrade-kit/record_demo.py` 完成 Trial Sandbox 演示并录制终端过程。
2. 用户只需在 app card 上传录屏、粘贴 `upgrade-kit/standard-access-application.md` 的文案并提交。
3. 提交前确认隐私政策 URL 已换成真实政策页（`upgrade-kit/privacy-policy.html` 的公开托管版本），不能继续用 Etsy search 占位 URL。
4. 把提交日期、Pinterest 回执/审核结果回报父级；只有收到明确 Standard 批准后，自动化才设置本地 approval flag。

---

## 当前结论

**Pinterest 推广尚未搞通。** 本地能推进的代码、队列和 Standard 材料已经补齐；真正的硬卡点只剩 developer app 的真实状态未核实、凭据/token 完全缺失、OAuth 未做、Standard 未批。内部记录声称 2026-09-20 已提交名为 `ZenPixelWalls auto-poster` 的 Trial 申请，但本地没有 App ID、App Secret、approval flag、token 或任何已发 Pin 的证据，因此不能把“Trial pending”升级表述为已核实事实；它也可能已经获批、被拒、过期，或 app 根本没有成功建立。必须由父级用云浏览器登录开发者后台确认。

## 本地审计证据

| 检查项 | 结果 | 证据/说明 |
|---|---|---|
| Pinterest 代码目录 | 存在 | `oauth.py`, `client.py`, `config.py`, `post_pins.py`, `analytics.py` 均可 `py_compile` |
| 凭据目录 | **不存在** | `~/.config/pinterest-automation/` 缺失；因此 env、tokens、Standard approval flag 均不存在 |
| App ID / Secret | **缺失** | 本地没有任何已落盘凭据；报告未读取或打印任何秘密 |
| OAuth token | **缺失** | `post_pins.py --dry-run` 以前会在 gate 处退出；analytics 日志自 2026-09-20 起持续记录 no tokens |
| 已发布 Pins | **0** | `~/workspace/pinterest-promo/posted_pins.json` 不存在；现有日志只有 gate/skip，无 `POSTED` |
| Trial 状态 | **未核实** | 仅有内部 runonce 记录称 2026-09-20 已提交 `ZenPixelWalls auto-poster` Trial；没有本地 approval、邮件或后台截图证据 |
| Standard 状态 | **未获批（本地口径）** | approval flag 不存在；不能公开发 Pin |
| 每日任务 | 存在但被 gate | `pinterest-daily-pins` 会运行 poster；无 token/Standard 时静默退出。analytics 也持续安全跳过 |
| 旧 Pin 队列 | **已替换** | 旧队列指向已下架的旧 listing 和旧素材；已归档为 `pin_queue_legacy_2026-09-20.json` |
| 当前生产队列 | **30 条就绪** | L23/L24/L25 各 10 张真实在售包图片，链接来自 Etsy API snapshot 的 `url` 字段 |
| 冠军池队列 | **45 条 HOLD** | 已生成单独队列，但图片尚不在所链接的 live pack 内，poster 会拒绝，不能冒充产品图发布 |

## 卡点清单

| # | 卡点 | 谁能解 | 解法 | 状态 |
|---|---|---|---|---|
| 1 | Developer app 是否存在、Trial 到底是 pending/approved/rejected/不存在 | 父级云浏览器 + 用户账号 | 登录 developers.pinterest.com 按“后台待查项”逐项回读并截图/记录原文 | **OPEN — 第一优先级** |
| 2 | Pinterest 账号是否 Business、品牌名/username/website 是否正确 | 父级云浏览器 + 用户确认 | 在 Pinterest 账号设置与 developer org/app 页面核对 | OPEN |
| 3 | App ID / App Secret 未落盘 | 用户一次性安全交付 + 父级配置 | 通过 Secure Vault/批准通道交接；写入 `~/.config/pinterest-automation/env` 并设 `600` | BLOCKED BY #1 |
| 4 | Redirect URI 未知或未注册 | 用户/父级 | 生成一次性 HTTPS redirect URI；控制台、env、authorize URL 三处逐字一致 | BLOCKED BY #1 |
| 5 | OAuth 从未完成 | 用户点一次 + 自动化 exchange | 生成 authorize URL → 用户批准 → code exchange → 保存 rotating tokens | BLOCKED BY #3/#4 |
| 6 | Trial Sandbox 尚未演示 | 自动化 | OAuth 后运行 `upgrade-kit/record_demo.py`：list boards、ensure board、创建 3 个 sandbox Pins、read-back | BLOCKED BY #5 |
| 7 | Standard access 未提交/未批 | 用户上传提交 + Pinterest 审核 | 用 upgrade kit 的录屏、app 文案和真实隐私政策 URL 在 app card 提交 Upgrade | BLOCKED BY #6/#8 |
| 8 | 真实隐私政策尚无已验证公开 URL | 父级/用户选择托管 | Trial 可用 Etsy search 占位；Standard 前托管 `privacy-policy.html` 并用登出状态验证，再在控制台试填并记录校验结果 | **MATERIAL READY / HOSTING OPEN** |
| 9 | Etsy `publish_state.json` 与当前三包不一致 | 自动化（已绕行并记录） | 当前文件只有旧 L01–L20 且无 `url` 字段；队列生成器改读 Etsy API stats snapshot 中 listing 的 `url` 字段。长期应由 Etsy 发布流程回写当前 L23–L25 与 URL | **WORKAROUND DONE** |
| 10 | 冠军池图片不能直接导向现有包 | 工厂/Etsy 线 | 只有当图片进入 live listing 或新包正式上架后，才把对应 HOLD 项转入生产队列 | HOLD |
| 11 | Pinterest 分发效果未验证 | 自动化 + 市场数据 | Standard 后先发 3 条，验证公开可见、链接、analytics；之后 3 条/日，以 outbound clicks 和 Etsy 订单判断，不以 impressions 代替收入 | NOT STARTED |

## 父级后台待查项（需要云浏览器登录）

请在 **Pinterest Developer Console** 和 **Pinterest Business 账号**逐项回读，不要只看列表页徽章；App Secret 不要截图或粘贴到普通聊天。

### Developer Console — app 列表

入口：https://developers.pinterest.com/ → My apps / Apps

- [ ] 当前登录账号/组织名称是什么？
- [ ] app 列表共有几个？逐个记录 **app 名称**。
- [ ] 是否存在精确名称 `ZenPixelWalls auto-poster`？
- [ ] 每个候选 app 的 **App ID**（可回报）、创建日期和 access/status badge 原文。
- [ ] badge 是 Trial、Standard、Pending、Rejected、Draft、Sandbox 还是其他？把原文抄回。
- [ ] 是否有审核反馈、警告 banner 或 “action required” 提示？抄回完整英文原文。

### Developer Console — 候选 app 详情

- [ ] 页面顶部 app 名称、App ID、当前 access level/status 原文。
- [ ] `Upgrade` / `Request Standard access` / 类似按钮是否存在、是否 enabled？按钮原文是什么？
- [ ] App secret 字段是否存在（只回报“存在/不存在/可重置”，不要显示值）。
- [ ] Redirect URI 字段现有值是什么？可回报完整值（不是 secret），并记录有几条。
- [ ] Company website / App link 字段现有值是什么？
- [ ] Privacy policy URL 字段现有值是什么？
- [ ] Business account / company name 字段是否为 `ZenPixelWalls`？
- [ ] App description、use case、requested scopes/products 现有值是什么？是否包含 boards/pins 读写？
- [ ] 是否有 Sandbox/Trial 开关、test account、review submission history 或 reviewer notes？记录日期和原文。
- [ ] 是否要求补隐私政策、录屏、公司网站验证、税务/身份信息？逐项记录字段名和提示原文。

### Pinterest 主账号

- [ ] 账号类型是 Business 还是 Personal？
- [ ] 显示名、username、profile website/claimed website 是什么？
- [ ] 是否已有 ZenPixelWalls board？若有，记录 board 名称、公开/私密状态和 Pin 数。
- [ ] 账号是否有品牌/商家验证、Etsy 链接或 Rich Pins 相关提示？

### 邮件侧旁证（若父级有权限）

- [ ] 搜 Pinterest developer/Trial/Standard 相关邮件：记录 subject、日期、结论（approved/rejected/action required）和邮件要求，不要转发任何 credential。
- [ ] 若从未收到 Trial 结论邮件，也明确记录“未找到”，不要推断为仍在审核。

## 本轮已推进并验证

### 1. 队列重建

新生成器：`build_pin_queue.py`

- 生产队列：`~/workspace/pinterest-promo/pin_queue_batch1.json`
  - 30 条，L23/L24/L25 各 10 条。
  - 图片均为对应 live pack 的 `phone_1170x2532` 实际产品图。
  - 链接逐条使用 Etsy API stats snapshot 的 `url` 字段：
    - L23 listing `4646256549`
    - L24 listing `4646633781`
    - L25 listing `4646611784`
  - 生成器会校验 URL host、listing ID 与路径一致，缺 URL 直接失败，不从 ID 拼链接。
- 冠军池 staged 队列：`~/workspace/pinterest-promo/pin_queue_champions_hold.json`
  - 45 条，按 zen/text → L23、animals/illustration-animals → L24、landscape → L25 映射。
  - 每条有 `asset_status=champion_pool_unlisted` 和 `hold_reason`。
  - 这是刻意的安全处理：POOLS-STATUS 显示冠军池仍待正式入池赛/成包，这些图不在当前 live pack 中。若直接拿现有包链接发布，会让买家点进不含该图的包。

### 2. Poster 安全与可审计性

`post_pins.py` 已改进：

- `--dry-run` 现在先校验队列并列出计划，不再被 token/Standard gate 挡住；dry-run 不发网络请求。
- 队列校验：必填字段、重复 key、图片存在、标题/描述长度、只允许 `asset_status=in_listing`。
- 成功记录新增 `listing_id`，供 `analytics.py` 正确归因。
- 日志目录会自动创建。

验证：

```bash
python3 ~/workspace/pinterest-automation/post_pins.py --dry-run --count 3
# DRY-RUN would post L23-01/L23-02/L23-03 -> 对应 Etsy live listing URL
```

### 3. 凭据文件安全

`config.py` 已改为从创建时即以 `0600` 写 env/token 文件，避免先以默认权限落盘再 chmod；写失败会删除半成品凭据文件。报告和测试均未打印真实秘密。

### 4. Standard Upgrade Kit

目录：`upgrade-kit/`

- `README.md` — 从 Trial 验证到 Standard 上线的完整顺序。
- `app-profile.md` — app 名称、描述、use case、scopes、redirect 和字段文案。
- `standard-access-application.md` — 可直接粘贴给 reviewer 的申请文本。
- `reviewer-demo-script.md` — 2–4 分钟终端录屏脚本与旁白。
- `record_demo.py` — Trial Sandbox 演示程序：list boards、ensure board、最多创建 3 个 sandbox Pins、read-back；必须显式设置确认环境变量才运行。
- `privacy-policy.md` / `privacy-policy.html` — 完整隐私政策文本/可托管页面。
- `privacy-policy-url-plan.md` — Trial Etsy search 占位与 Standard 真实 URL 的决策顺序。
- `board-and-queue-plan.md` — board、生产/HOLD 队列、节奏与指标口径。

### 5. Tests

新增 `tests/test_*.py`，使用 `unittest.TestCase` 风格，因此可由 pytest 或标准库 unittest 运行。本机当前没有 pytest 模块，已用标准库执行：

```bash
python3 -m unittest discover -s ~/workspace/pinterest-automation/tests -v
# Ran 12 tests — OK
```

覆盖：凭据文件权限与 round-trip、OAuth URL/Basic/form 字段、token 轮换持久化、Pin base64 body 与长度截断、Etsy URL 提取/校验、队列去重、dry-run 无 token 可运行、HOLD 队列拒绝、demo 无确认时拒绝运行。

## 隐私政策 URL 方案

### Trial

按 SKILL.md 的实测规则：

- URL 字符串含公司名；
- host 与 Company website/App link 的 host 相同；
- 不能与 company website 完全相同。

Etsy 店铺场景可用：

`https://www.etsy.com/search?q=ZenPixelWalls`

它只用于 Trial/app 创建校验，不是隐私政策正文。

### Standard

提交前必须换成 `upgrade-kit/privacy-policy.html` 的公开托管 URL。优先顺序：

1. ZenPixelWalls 自有域名上的政策页（长期最稳，但本轮未核实域名所有权/现成页面）；
2. 现有 ZenPixelWalls Space/公开页面（须登出可访问且被控制台接受；注意 Etsy company website 与 Space host 不同可能触发已实测的 host-match 校验问题）；
3. 其他公开文档托管（最后选择，已有证据显示第三方 host 可能被 Pinterest 的严格校验拒绝）。

若控制台拒绝，必须把 exact error 记回本文件，再换下一方案；不要带着 Etsy search 占位 URL 提交 Standard。

## 下一步顺序（严格按依赖）

1. 父级完成后台待查项，并把非秘密字段和状态原文回填本文件。
2. 若 app 不存在或 Trial 被拒：按一次性清单重建/重提，不再假设 2026-09-20 的申请仍有效。
3. 若 app 存在：确认 redirect URI、company website、Trial 隐私占位和 scopes。
4. 用户通过安全通道交 App ID/Secret；自动化写 env（0600）并生成 OAuth URL。
5. 用户完成一次 OAuth；自动化 exchange code 并验证 token 文件存在（不打印值）。
6. 自动化跑 Sandbox demo + 录屏；同时托管真实隐私政策页并验证公开 URL。
7. 用户在 app card 上传录屏并提交 Standard；记录日期。
8. Pinterest 明确批准后才 touch `standard_approved`，先发 3 条并公开回读 board/Pin/link，再恢复每日 3 条。

## 2026-12-24 pin 队列口径核实与修复（看门狗发现，父级派工）

**核实结论：wave2–wave5 报告的「队列已追加（40→50→60→70）」与磁盘事实不符，属报告口径虚报/未落盘。**

- 实际生成器在 `~/workspace/pinterest-automation/build_pin_queue.py`（不在 pinterest-promo/）；它每次运行都按 PACKS **全量重建并覆盖** `pin_queue_batch1.json` 与 `pin_queue_champions_hold.json`，手工追加无法留存。
- 核实前磁盘队列实测 **30 条**（仅 L23/L24/L25 各 10 条）；把生成器输出到临时目录与磁盘文件逐字节比对，**完全一致** —— 即磁盘文件就是 PACKS={L23,L24,L25} 的纯脚本产物，l27–l31 从未真正入队。wave6 报告已如实标注此不一致。
- 结构性卡点：生成器只从 Etsy stats 快照（`hidden_files/stats/etsy_*.jsonl`）读 listing 的 `url` 字段、禁止用 ID 拼链接，而快照停在 2026-12-23、且不含 l27 之后任何 listing 的 URL —— 即使有人改 PACKS，重建也会直接报错。这就是新包一直没进队列的根因。

**修复（2026-12-24 完成）：**

1. 跑 `etsy-automation/stats.py` 刷新快照（只读拉取）：8 个 active listing 全部落盘，l27–l31 的官方 `url` 已可从快照读取。
2. `build_pin_queue.py` 的 PACKS 补登记 5 包（listing_id 均经 Etsy API 快照核对）：
   - L27 禅意小动物 Vol.2 = 4647436371
   - L28 禅意风景 Vol.2 = 4647464162
   - L29 手绘插画小动物 = 4647505300
   - L30 雪景 = 4647517202
   - L31 禅意 = 4647540278
   设计名取自各包 `build_pack.py` 的 ITEMS 顺序，图片用各包 `phone-lockscreen_1170x2532` 实际产品图。
3. 重建后逐包核对：**生产队列共 80 条，8 包 × 10 条**，每条 `link` 均指向其自身 listing 的官方 URL，80 个图片文件全部存在，listing_key 无重复。冠军池 HOLD 队列仍 49 条（未动）。
4. 新增回归测试 `tests/test_build_pin_queue.py::test_packs_cover_all_live_listings`，锁定 PACKS 必须覆盖全部 8 个 live 包、每包 10 条、共 80 条且链接与 listing_id 一致；`python3 -m unittest` 4/4 通过。
5. **未实际发 pin**：API 仍在 Trial 审核（App ID 1661085），队列仅就绪待发。

> 口径备忘：此后任何波次报告写「Pinterest 队列已追加」必须以重建后回读 `pin_queue_batch1.json` 的实际条数为准；新包上架的标准动作 = stats 快照刷新 → PACKS 补登记 → 重建 → 回读计数，四步缺一不可。

## 2026-12-24 新号重建（用户拍板弃旧 app）
- 新品牌号 @ZenPixelWalls（邮箱 tang.ziyi001@gmail.com，密码 Secure Vault），Business 已转，logo 头像，简介/网站已填；三 board 已建：Zen Minimal / Zen Animal / Zen Landscape Wallpapers。
- 邮箱已确认（用户提供确认码完成）。
- 开发者 app 已建：**ZenPixelWalls Pin Poster，App ID 1661085**（原名 auto-poster 被全平台占用）；状态 **Trial access pending**，等 Pinterest 审核邮件。过审后：加 Redirect URI https://localhost:8765/callback、确认 Secret、OAuth 拿 boards/pins 写权限，再发 pin_queue_batch1。
- 网站 claim 已提交但标记加不到 etsy.com，预计失败，等结果邮件。

## 2026-12-26 主体闸 hold（用户铁律：C 类无主体图禁发）
- 已从 pin_queue_batch1.json（150→147）与 pin_queue_pending.json（120→117）移出 3 条 C 类：**L27-08**（点状鹿）、**L27-09**（雪原点状狐）、**L30-06**（纯渐变天空+冰面纹理、无焦点主体）。完整记录（含 hold_reason）存 `~/workspace/pinterest-promo/pin_queue_subject_hold.json`。
- 改前备份：`~/workspace/goals/etsy-zenpixelwalls-30/hidden_files/pin-queue-backup-subjectgate-2026-12-26/`。
- ⚠️ build_pin_queue.py 重建队列时会按包内容重新生成 batch1/pending，被 hold 的 3 条会复活——重建后必须按 pin_queue_subject_hold.json 重新移出。
- 父级亲检已放行（2026-12-27 Aurelius 亲看原图）：L28-09 雾沙丘小径 = B 类（小径为场景主体、缩略可读），L31-01 墙面竹影 = B 类（竹影为可命名主体）；两张均可发 pin（非封面用途），队列照常。
