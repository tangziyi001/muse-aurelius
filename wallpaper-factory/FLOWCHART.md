# ZenPixelWalls 壁纸工厂流程图

> Space 版（可视化）：Muse Space「壁纸工厂流程图」(bi-zhi-gong-han-liu-cheng-tu)
> 本文件是源码版，随产线仓库每小时同步 GitHub。规则以 BLIND-TEST-PROTOCOL.md 为准。

```mermaid
flowchart TD
    A["小红书学习<br/>每天 3 次只读扫描<br/>爆款壁纸/文案/题材"] --> B["审美 Playbook<br/>local-image-aesthetics-playbook<br/>头部公式/封面规律/题材热度"]
    B --> C["生成<br/>只用 Muse image（禁 fal）<br/>每张 ≥3 候选选优<br/>放大 QC + 纸纹颗粒去 AI 味<br/>五维 diversity 轮换<br/>励志题材取消"]
    C --> D{"分组闸门<br/>两条前提"}
    D -->|"同风格"| D1["写实只比写实<br/>插画只比插画"]
    D -->|"同文字状态"| D2["有字只比有字<br/>无字只比无字"]
    D1 --> E["双盲入池赛 v3.2<br/>我们 1 张 vs 小红书 4 张头部<br/>三评委盲选投票 ≥2/3 投我们<br/>五项任一项均分 ≥7<br/>margin vs 最高头部 ≥0.5<br/>对调复测不翻转"]
    D2 --> E
    E -->|"有字组加试"| E1["文字轴单列评分<br/>字体契合/排版位置<br/>文案质量/画面融合<br/>文字项 <7 一票否决"]
    E1 --> E
    E -->|"不过"| C
    E -->|"过赛"| F["冠军池<br/>禅意 / 小动物 / 风景<br/>文字 / 插画动物"]
    F --> G{"换代赛<br/>vs 存量冠军<br/>单独记，不混入池赛"}
    G --> F
    F -->|"满 10 张（只计过入池赛）"| H["Etsy 成包上架<br/>单一主题 $6.99<br/>封面无字满幅整图竖版<br/>锁屏样机只作内页<br/>13 tags / taxonomy 2078"]
    F --> I["静态 Reel 队列<br/>慢推近有声版（动态已停）<br/>音乐烘入免版税曲库<br/>署名逐字对表"]
    I --> J["IG 每日一条<br/>纽约傍晚发<br/>Comment calm 引导"]
    F --> K["小红书 feedback 帖<br/>中文文案 / 壁纸字保持英文<br/>不营收 / 要原图免费发"]
    H --> L["数据回灌<br/>播放/收藏/评论/订单<br/>淘汰原因改下一轮 prompt"]
    J --> L
    K --> L
    L --> C
    M["节奏与看门狗<br/>每日 06:00 自动跑<br/>马拉松无限生成填池<br/>看门狗每 2h 查<br/>断线 >90min 自动接续"] -.-> C
    N["美国推广<br/>Pinterest API 专线<br/>YouTube Shorts / TikTok 手动<br/>X / Threads / FB Page<br/>Reddit 养号（r/iWallpaper）"] -.-> H
```

## 关键门槛数字

| 项 | 值 |
|---|---|
| 对比规格 | 1 : 4（我们 1 张 vs 小红书 4 张头部） |
| 投票门槛 | 3 评委 ≥2/3 投我们 |
| 五项均分 | 任一项 ≥7.0（构图/质感/AI味/时钟区/高级感） |
| margin | vs 最高头部 ≥0.5 |
| 文字轴（有字组） | 均分 ≥7，否则一票否决 |
| 成包 | 单池满 10 张（过入池赛口径） |
| 售价 | $6.99 / 包 |
