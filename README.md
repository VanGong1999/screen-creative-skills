# 影视创作 Skills：从故事到成片

> **先把故事做对，再把镜头拍出来。**
>
> 86 个可直接装进 Claude Code / Cursor / Codex 的影视 Agent Skills  
> 31 个剧本策划评估技能 + 55 个 AI 成片技能
>
> 新增成片技能来自 **海外优质开源项目与公开数据集的真实提示词整理**：完整底库 **1,556,933** 条，远超上万条规模。主体来自 VidProM、OpenVid-1M、Stable Diffusion Prompts，以及 GitHub 上的 Seedance、Veo、Flux、电影感视频 prompt 仓库。配方、风格和避坑规则都从真实样本里抽出来，再写成可执行技能。
>
> 版本：3.0.0 | 更新日期：2027-01-03  
> 兼容：**Claude Code** · **Cursor** · **Codex**（Agent Skills 开放格式）

我在 [**X @huahua11022**](https://x.com/huahua11022) 分享 AI 前沿资讯、AI Agent 开发和 AI Infra 实践，也聊开源 Skills 和 AI 创作工具。欢迎关注！

[English](english-version/README.md) · [安装](#使用指南claude-code--cursor--codex) · [成片技能](#新增-55-个-ai-成片-skills) · [剧本来源](#skills-详细分类) · [提示词来源](docs/overseas-prompt-sources.md) · [配套知识库](#配套知识库)

---

## 这套仓库现在能做什么

一条内容可以从小说和 IP 评估开始，做到短剧/电影剧本，再继续做到分镜、提示词、选模型、锁脸、修片和交付。

```text
小说 / IP
  → 筛选评估 → 故事分析 → 人物小传 → 剧本策划
  → 分镜与视听语言 → 风格配方 → 首帧锁定 → 模型路由
  → 失败修复 → 后期混音 → 平台交付
```

| 你正在做的事 | 先用这些 Skills |
|---|---|
| 判断一部小说值不值得改 | `novel-evaluator` → `ip-evaluator` → `drama-evaluator` |
| 写竖屏短剧 | `drama-planner` → `drama-creator` → `producing-vertical-shortdrama` |
| 让 AI 真正出镜头 | `directing-ai-films` → 类型技能 → 风格技能 → `prompting-ai-video` |
| 角色 60 集不换脸 | `character-scene-consistency` → `locking-first-frames` |
| 片子翻车了 | `diagnosing-ai-video-failures` → `scoring-ai-video` |

### 为什么值得装

- **剧本线和成片线接在一起**：原来的 31 个技能负责筛选、评估、策划、写剧本；新增 55 个技能负责把剧本变成可拍镜头。
- **从海外优质项目真实整理**：提示词、风格配方、模型写法和翻车修复都来自公开可核验语料，覆盖上万条以上真实 prompt。
- **409 类细分风格可检索**：王家卫抽帧、国风武侠、赛博雨夜、美食微距、定格黏土都有独立配方目录。
- **三端即装即用**：Claude Code、Cursor、Codex 共用同一套 Agent Skills 目录。

---

## 配套知识库

Skills 负责把活干完。需要对照样片、镜头、布光、界面风格或提示词时，直接打开这两套公开知识库：

| 知识库 | 适合查什么 | 入口 |
|---|---|---|
| **[AI 影视创作手册](https://github.com/VanGong1999/ai-video-prompts-and-creators)** | 分镜、镜头、布光、失败修复、ComfyUI、创作者、成片样例。公开版可检索约 103 万条影像语料 | [在线浏览](https://vangong1999.github.io/ai-video-prompts-and-creators/) |
| **[AI 界面美学图鉴](https://github.com/VanGong1999/ai-ui-aesthetics-and-prompts)** | 360 种界面风格、100 套提示词、28 个交互演示、366 个案例、89 张实机截图 | [在线浏览](https://vangong1999.github.io/ai-ui-aesthetics-and-prompts/) |

做短剧、广告、分镜时，先用本仓库的 Skills 出方案，再去影视手册里核对镜头和样片。做产品页、工具站、演示界面时，去美学图鉴里选风格和提示词。

---

## 新增 55 个 AI 成片 Skills

> 这 55 个技能专门解决「剧本有了，片子出不来」：提示词发飘、角色换脸、模型选错、镜头越轴、成片闪烁。  
> 它们的风格目录和避坑规则，整理自海外优质项目的真实 prompt 与生产手册。来源清单见 [docs/overseas-prompt-sources.md](docs/overseas-prompt-sources.md)。

### 30 秒试用

对 Agent 说：

```text
做一集 75 秒竖屏霸总短剧，前 3 秒要有钩子，女主雨夜回头。
先按短剧节奏拆分镜，再给出首帧和 I2V 提示词，并推荐模型。
```

它应加载 `directing-ai-films` → `producing-vertical-shortdrama` → `style-cinematic-realism`，并给出可拍分镜，而不是一段空泛形容。

### 内容类型 16 个

| Skill | 适合做什么 |
|---|---|
| `producing-vertical-shortdrama` | 竖屏短剧 / 海外 micro-drama，黄金 3 秒和付费卡点 |
| `producing-ai-manga-drama` | 漫剧、动态漫、国漫连载 |
| `producing-tvc-commercials` | 15–90 秒品牌广告 |
| `producing-ecommerce-product-video` | 主图视频、卖点特写、开箱 |
| `producing-music-videos` | MV、踩点、舞台表演 |
| `producing-documentary-films` | 人物纪录、自然纪录、历史再现 |
| `producing-interactive-film-games` | 互动影游、分支选择 |
| `producing-game-cinematics` | 游戏 CG、过场、PV |
| `producing-social-hooks` | 抖音 / Reels / Shorts 前 3 秒 |
| `producing-educational-explainers` | 科普、课程、流程演示 |
| `producing-festival-shorts` | 电影节与作者短片 |
| `producing-heritage-culture-films` | 文博、非遗、工艺微距 |
| `producing-brand-films` | 企业形象片、城市品牌 |
| `producing-kids-animation` | 儿童动画、睡前故事 |
| `producing-virtual-humans` | 数字人口播、虚拟主播 |
| `producing-news-finance-explainers` | 新闻解读、财报可视化 |

### 风格家族 20 个，覆盖 409 类细分风格

| Skill | 你可能会搜的词 |
|---|---|
| `style-cinematic-realism` | 写实电影、剧情、公路、动作 |
| `style-auteur-cinema` | 王家卫、库布里克、韦斯·安德森、IMAX |
| `style-vintage-analog` | 35mm、VHS、Super 8、Y2K、蒸汽波 |
| `style-anime-donghua` | 日漫、吉卜力、新海诚、国漫 |
| `style-chinese-guofeng` | 水墨、武侠、敦煌、非遗、汉服 |
| `style-cyberpunk-scifi` | 赛博朋克、机甲、太空、霓虹雨夜 |
| `style-fantasy-myth` | 奇幻、龙、中世纪、神话 |
| `style-noir-horror` | 黑色电影、民俗恐怖、悬疑 |
| `style-stopmotion-handmade` | 定格、黏土、羊毛毡、微缩移轴 |
| `style-painting-illustration` | 油画、水彩、浮世绘、绘本 |
| `style-3d-cgi-motion` | UE5、Octane、C4D、动态设计 |
| `style-commercial-product` | 奢侈品、美妆、腕表、汽车广告 |
| `style-food-culinary` | 拉面热气、咖啡油脂、巧克力流心 |
| `style-fashion-portrait` | 时尚大片、美妆、秀场、肖像 |
| `style-architecture-travel` | 建筑、室内、旅行空镜、市集 |
| `style-nature-wildlife` | 风光、水下、极光、野生动物 |
| `style-aerial-sports-fpv` | 航拍、穿越机、极限运动 |
| `style-documentary-science` | 纪录片、显微、科学可视化 |
| `style-historical-period` | 古罗马、古埃及、二战、宫廷史诗 |
| `style-experimental-abstract` | 梦核、故障艺术、抽象流体 |

每个风格技能都带 `references/catalog.md`，里面有该家族全部 `sub_style`、配方和样例。

### 生产技能 19 个

| Skill | 解决什么 |
|---|---|
| `directing-ai-films` | 总导演：先拆类型、风格、生产阶段 |
| `writing-ai-screenplays` | 大纲、Story Bible、短剧分集、分镜脚本 |
| `prompting-ai-video` | 六层提示词，适配海螺 / 即梦 / 可灵 / Veo / Wan |
| `locking-first-frames` | 先锁定妆首帧，再图生视频 |
| `character-scene-consistency` | 锁脸、防串脸、换装不换脸、空景连续 |
| `cinematography-ai` | 焦段、光比、色温、伦勃朗光 |
| `audiovisual-language` | 轴线、正反打、场面调度、动作剪辑 |
| `selecting-video-models` | 按镜头任务给模型，而不是按品牌信仰 |
| `diagnosing-ai-video-failures` | 变脸、多指、口型、闪烁、穿模分诊 |
| `comfyui-film-workflows` | 按显存和任务选可运行工作流 |
| `blender-whitebox-previz` | 白模锁空间，导出 Depth 再精渲 |
| `lora-character-style` | 角色 / 画风 LoRA 数据与训练 |
| `postproduction-ai-film` | 统一帧率、调色、四轨混音、-14 LUFS |
| `scoring-ai-video` | 成片门禁，串脸和多指一票否决 |
| `producing-cost-efficient-ai-film` | 预算、抽卡倍率、API 与本地 GPU |
| `searching-prompt-corpus` | 检索风格配方和真实 prompt 样例 |
| `finding-ai-creators` | 查找影视向创作者与工作流作者 |
| `commercial-ai-video-delivery` | 商单验收、平台规格、合规 |
| `building-video-saas` | 视频产品、积分、队列、多模型路由 |

本地可先跑：

```bash
python3 scripts/search_knowledge.py "王家卫" --in styles
python3 scripts/route_model.py "竖屏短剧雨夜对白特写"
python3 scripts/lint_prompt.py "Medium close-up, 50mm, slow dolly in, warm 3000K key light"
```

---

## 原来的 31 个剧本策划评估 Skills

下面这部分保持原仓库能力：小说初筛、故事分析、人物小传、IP 评估、短剧策划与剧本创作。做完剧本后，再交给上面的成片技能。

## 支持的内容类型

```
┌──────────────────────────────────────────────────────────────────────┐
│                        影视内容全景图                                  │
├──────────────────────────────────────────────────────────────────────┤
│                                                                        │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐               │
│  │  竖屏短剧     │  │  中长剧       │  │  长剧/电视剧  │               │
│  │  1-3分钟/集  │  │  10-20分钟/集│  │  40-60分钟/集│               │
│  │  80-100集    │  │  20-40集     │  │  30-80集     │               │
│  └──────────────┘  └──────────────┘  └──────────────┘               │
│         │                  │                  │                       │
│         └──────────────────┼──────────────────┘                       │
│                            │                                          │
│                    ┌───────▼────────┐                                │
│                    │   电影剧本      │                                │
│                    │   90-120分钟   │                                │
│                    └────────────────┘                                │
│                            │                                          │
│                    ┌───────▼────────┐                                │
│                    │  其他内容      │                                │
│                    │  • 网络改编    │                                │
│                    │  • 动漫剧本    │                                │
│                    │  • 微短剧      │                                │
│                    └────────────────┘                                │
│                                                                        │
└──────────────────────────────────────────────────────────────────────┘
```

### 各类型内容的专业支持

| 内容类型 | 核心 Skills | 典型场景 |
|---------|------------|----------|
| **竖屏短剧** | drama-planner, drama-creator, drama-evaluator | 情绪价值策划、爽点密集创作、商业化卡点设计 |
| **中长剧** | story-five-elements, script-evaluator, drama-analyzer | 深度故事分析、剧本质量评估、情节点提炼 |
| **长剧/电视剧** | series-analyzer, script-evaluator, plot-workflow | 拉片分析、长线情节规划、多人物关系设计 |
| **电影剧本** | script-evaluator, story-outliner, character-profile | 三维度评估、完整大纲创作、人物小传 |
| **IP 改编** | ip-evaluator, novel-evaluator, story-outline-evaluator | IP价值评估、改编潜力分析、市场前景判断 |

---

## Skills 全景图

```
┌─────────────────────────────────────────────────────────────────┐
│                        影视创作工作流                              │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐       │
│  │  小说初筛类   │───>│  故事分析类   │───>│  人物分析类   │       │
│  │   (4个)      │    │   (8个)      │    │   (2个)      │       │
│  └──────────────┘    └──────────────┘    └──────────────┘       │
│         │                   │                   │               │
│         v                   v                   v               │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐       │
│  │  评估筛选类   │    │  创作策划类   │    │  剧集分析类   │       │
│  │   (4个)      │    │   (2个)      │    │   (1个)      │       │
│  └──────────────┘    └──────────────┘    └──────────────┘       │
│         │                   │                   │               │
│         v                   v                   v               │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │              工作流编排 + 结果处理 + 工具辅助 + 知识检索      │    │
│  │              (2+2+5+2 = 11个专业辅助 Skills)              │    │
│  └─────────────────────────────────────────────────────────┘    │
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
```

---

## Skills 详细分类

### 一、小说初筛类 (4个)

> 每天面对海量小说投稿？这些 Skills 帮你快速锁定优质内容

| Skill | 功能 | 核心能力 | 适用类型 |
|-------|------|----------|----------|
| **novel-summarizer**<br/>故事大纲生成专家 | 阅读理解小说文本，总结成流畅的故事大纲 | - 500-800字精准总结<br/>- 提炼人物关系<br/>- 保持叙事完整性 | 所有类型 |
| **novel-evaluator**<br/>资深故事评估专家 | 对故事文本进行严格细致的判断与评分 | - 多维度评分体系<br/>- 改编潜力评估<br/>- 专业评审报告 | 所有类型 |
| **score-analyzer**<br/>评分分析智能体 | 分析多轮评估结果中的评分数据并计算评级等级 | - 智能数据聚合<br/>- 评级等级计算<br/>- 评估结果可视化 | 所有类型 |
| **novel-truncator**<br/>文本截断工具 | 智能截断文本，保持内容的完整性 | - 语义完整性保持<br/>- 智能断点识别<br/>- 长文本友好 | 所有类型 |

**使用场景**：
- 网文平台每日筛选 100+ 部作品
- 影视公司 IP 库快速评估
- 个人创作者寻找优质改编素材

---

### 二、故事分析类 (8个)

> 深度解构故事，挖掘每一个创作可能性

| Skill | 功能 | 核心能力 | 适用类型 |
|-------|------|----------|----------|
| **story-five-elements**<br/>故事五元素分析专家 | 全面分析故事五元素并生成思维导图 | - 题材、人物、关系、情节、创意五维分析<br/>- 自动生成思维导图<br/>- 一键完成全分析 | 所有类型 |
| **drama-analyzer**<br/>剧本分析专家 | 分析故事文本，提炼情节点并分析戏剧功能 | - 精准提炼情节点<br/>- 戏剧功能分类<br/>- 节奏把控分析 | 中长剧、长剧 |
| **plot-keypoints**<br/>大情节点分析专家 | 梳理故事主要脉络，提炼主要情节点 | - 三幕式结构识别<br/>- 核心情节点提炼<br/>- 故事骨架构建 | 所有类型 |
| **detailed-plot-analyzer**<br/>详细情节点分析专家 | 对大情节点进行深入分析和扩展 | - 情节点细化拆解<br/>- 戏剧张力分析<br/>- 情感曲线绘制 | 中长剧、长剧 |
| **plot-points-analyzer**<br/>情节点分析专家 | 分析故事中的情节点，识别关键情节和转折点 | - 转折点识别<br/>- 悬念设置分析<br/>- 高潮定位 | 所有类型 |
| **story-type-analyzer**<br/>题材类型与创意提炼专家 | 分析故事题材类型，提炼创意元素 | - 题材精准分类<br/>- 创意元素提炼<br/>- 市场对标分析 | 所有类型 |
| **story-summarizer**<br/>故事梗概生成专家 | 提炼故事主要情节和要点 | - 200-500字精炼梗概<br/>- 核心要素保留<br/>- 完整性保证 | 所有类型 |
| **story-outliner**<br/>故事大纲生成专家 | 总结人物、人物关系、情节，整理成流畅大纲 | - 结构化大纲输出<br/>- 人物关系梳理<br/>- 情节脉络清晰 | 所有类型 |

**使用场景**：
- 改编前期深入理解原著
- 创作阶段自查故事结构
- 项目会议快速呈现故事要点
- 竞品学习与拆解

---

### 三、人物分析类 (2个)

> 让角色鲜活起来，打造深入人心的戏剧人物

| Skill | 功能 | 核心能力 | 适用类型 |
|-------|------|----------|----------|
| **character-profile**<br/>人物小传生成专家 | 生成详细的人物小传，包括性格、背景、关系 | - 多维度人物画像<br/>- 背景故事构建<br/>- 性格动机分析 | 所有类型 |
| **character-relationships**<br/>人物关系分析专家 | 分析人物关系类型、特点、发展过程 | - 关系网络梳理<br/>- 关系发展轨迹<br/>- 情感动力分析 | 所有类型 |

**使用场景**：
- 剧本创作前期人物设计
- 演员角色理解辅助
- 角色弧光设计与检查

---

### 四、评估筛选类 (4个)

> 专业评估体系，让每一个决策都有据可依

| Skill | 功能 | 核心能力 | 适用类型 |
|-------|------|----------|----------|
| **ip-evaluator**<br/>IP评估专家 | 梳理IP网络信息并进行多维度评估打分 | - 网络信息挖掘<br/>- 传播热度分析<br/>- 综合价值评估 | 所有 IP |
| **script-evaluator**<br/>影视剧本评估专家 | 从思想性、艺术性、观赏性评估剧本 | - 三维度专业评估<br/>- 优劣点明确标注<br/>- 改进建议输出 | 长剧、电影、中长剧 |
| **drama-evaluator**<br/>竖屏短剧评估专家 | 评估故事改编为竖屏短剧的潜力 | - 短剧适配度分析<br/>- 爽点密度评估<br/>- 改编难度预判 | 竖屏短剧 |
| **story-outline-evaluator**<br/>故事大纲评估专家 | 评估故事大纲的改编潜力 | - 大纲完整性检查<br/>- 改编可行性分析<br/>- 商业价值预判 | 所有类型 |

**使用场景**：
- IP 采购决策支持
- 项目立项评审
- 剧本版本对比选择
- 投资风险评估

---

### 五、创作策划类 (2个)

> AI 辅助创作，释放无限创意

| Skill | 功能 | 核心能力 | 适用类型 |
|-------|------|----------|----------|
| **drama-creator**<br/>竖屏短剧剧本创作大师 | 创作竖屏短剧剧本，支持宏观建构和精准优化 | - 全剧本自动生成<br/>- 对话精准把控<br/>- 爽点密集设置 | 竖屏短剧 |
| **drama-planner**<br/>竖屏短剧策划师 | 提供情绪价值分析、三幕式结构等专业策划 | - 情绪曲线设计<br/>- 结构专业规划<br/>- 目标受众定位 | 竖屏短剧 |

**使用场景**：
- 快速生成剧本初稿
- 创作瓶颈突破
- 多版本方案对比
- 创作思路拓展

---

### 六、剧集分析类 (1个)

> 向爆款学习，拆解成功密码

| Skill | 功能 | 核心能力 | 适用类型 |
|-------|------|----------|----------|
| **series-analyzer**<br/>已播剧集分析与拉片专家 | 全面分析已播剧集，包括拉片分析和五元素分析 | - 逐场拉片分析<br/>- 成功要素提取<br/>- 可复用模式总结 | 长剧/电视剧 |

**使用场景**：
- 学习爆款剧集成功经验
- 新项目对标参考
- 团队培训素材积累
- 行业趋势分析

---

### 七、工作流编排类 (2个)

> 让复杂的分析流程一键完成

| Skill | 功能 | 核心能力 | 适用类型 |
|-------|------|----------|----------|
| **drama-workflow**<br/>情节点戏剧功能分析工作流编排器 | 协调整个情节点分析流程 | - 自动文本分割<br/>- 并行分析调度<br/>- 结果智能整合 | 中长剧、长剧 |
| **plot-workflow**<br/>大情节点与详细情节点工作流编排专家 | 一键生成大情节点和详细情节点 | - 分层情节梳理<br/>- 深度自动扩展<br/>- 完整报告输出 | 所有类型 |

**使用场景**：
- 长文本深度分析
- 复杂项目一键处理
- 批量任务自动化

---

### 八、结果处理类 (2个)

> 专业输出，让分析结果一目了然

| Skill | 功能 | 核心能力 | 适用类型 |
|-------|------|----------|----------|
| **result-integrator**<br/>结果整合工具 | 整合多个分析结果成综合报告 | - 多源数据融合<br/>- 结构化报告生成<br/>- 格式统一规范 | 所有类型 |
| **output-formatter**<br/>输出整理专家 | 将结果整合为结构化输出，支持多格式 | - 多格式支持<br/>- 可视化输出<br/>- 自定义模板 | 所有类型 |

**使用场景**：
- 项目汇报材料制作
- 团队协作结果共享
- 客户提案文档生成

---

### 九、工具辅助类 (5个)

> 强力工具支撑，处理各种文本操作

| Skill | 功能 | 核心能力 | 适用类型 |
|-------|------|----------|----------|
| **text-truncator**<br/>文本截断工具 | 智能截断文本，保持语义完整性 | - 语义边界识别<br/>- 句子完整保持 | 所有类型 |
| **text-splitter**<br/>文本分割工具 | 将文本分割成指定大小的块 | - 智能分块<br/>- 上下文保持 | 所有类型 |
| **file-reference**<br/>文件引用解析专家 | 处理和分析用户上传的文件引用 | - 多格式支持<br/>- 内容智能提取 | 所有类型 |
| **mind-map-generator**<br/>思维导图生成专家 | 生成可视化思维导图 | - 自动结构识别<br/>- 多种格式导出 | 所有类型 |
| **(更多工具)** | 持续扩展中... | - | - |

**使用场景**：
- 长文本预处理
- 可视化展示制作
- 文件格式转换

---

### 十、知识检索类 (2个)

> 连接行业知识库，获取最新资讯

| Skill | 功能 | 核心能力 | 适用类型 |
|-------|------|----------|----------|
| **knowledge-query**<br/>竖屏短剧知识库查询专家 | 专业知识库查询和信息检索 | - 行业知识索引<br/>- 专业术语解释 | 所有类型 |
| **web-search**<br/>竖屏短剧网络检索专家 | 使用联网搜索获取市场信息和行业动态 | - 实时市场信息<br/>- 行业动态追踪 | 所有类型 |

**使用场景**：
- 行业数据查询
- 竞品信息收集
- 市场趋势研究

---

## 实战案例：完整工作流演示

### 场景一：从小说到竖屏短剧剧本

```
┌──────────────────────────────────────────────────────────────┐
│  输入：一部10万字的都市言情小说                               │
│  目标：改编为竖屏短剧（80-100集，每集1-2分钟）                │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  Step 1: novel-summarizer                                    │
│  ─────────────────────                                       │
│  → 生成 500-800 字故事大纲                                   │
│                                                               │
│  Step 2: drama-evaluator                                     │
│  ─────────────────────                                       │
│  → 评估短剧改编潜力（爽点、人物、情节）                      │
│                                                               │
│  Step 3: drama-planner                                       │
│  ─────────────────────                                       │
│  → 短剧专业策划（情绪曲线、黄金三秒、付费卡点）              │
│                                                               │
│  Step 4: drama-creator                                       │
│  ─────────────────────                                       │
│  → 完整短剧剧本生成（情绪弹簧理论应用）                      │
│                                                               │
│  Step 5: script-evaluator                                    │
│  ─────────────────────                                       │
│  → 剧本质量评估与优化建议                                    │
│                                                               │
│  ──────────────────────────────────────────────────────────  │
│  输出：80-100集竖屏短剧剧本 + 评估报告                       │
│                                                               │
└──────────────────────────────────────────────────────────────┘
```

### 场景二：从小说到中长剧剧本

```
┌──────────────────────────────────────────────────────────────┐
│  输入：一部20万字的古装玄幻小说                               │
│  目标：改编为中长剧（24集，每集15分钟）                       │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  Step 1: story-five-elements                                 │
│  ─────────────────────                                       │
│  → 五元素全面分析 + 思维导图                                 │
│                                                               │
│  Step 2: plot-keypoints                                      │
│  ─────────────────────                                       │
│  → 大情节点提炼（三幕式结构）                                │
│                                                               │
│  Step 3: detailed-plot-analyzer                              │
│  ─────────────────────                                       │
│  → 详细情节点分析（每集3-5个关键点）                         │
│                                                               │
│  Step 4: character-profile × 3                               │
│  ─────────────────────                                       │
│  → 主要人物小传生成（主角+2配角）                            │
│                                                               │
│  Step 5: story-outline-evaluator                             │
│  ─────────────────────                                       │
│  → 改编潜力评估与建议                                       │
│                                                               │
│  ──────────────────────────────────────────────────────────  │
│  输出：完整故事大纲 + 人物小传 + 详细情节点 + 评估报告       │
│                                                               │
└──────────────────────────────────────────────────────────────┘
```

### 场景三：长剧/电视剧拉片学习

```
┌──────────────────────────────────────────────────────────────┐
│  目标：学习某爆款电视剧（40集）的成功模式                     │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  Step 1: series-analyzer                                     │
│  ─────────────────────                                       │
│  → 完整拉片分析（剧集信息 + 五元素分析）                     │
│                                                               │
│  Step 2: drama-workflow                                      │
│  ─────────────────────                                       │
│  → 逐集情节点与戏剧功能分析                                 │
│                                                               │
│  Step 3: story-type-analyzer                                 │
│  ─────────────────────                                       │
│  → 题材类型与创意元素提炼                                   │
│                                                               │
│  → 输出：可复用的创作模式清单 + 学习报告                    │
│                                                               │
└──────────────────────────────────────────────────────────────┘
```

### 场景四：快速 IP 决策（批量处理）

```
┌──────────────────────────────────────────────────────────────┐
│  需求：每日筛选50部网络小说，找出改编潜力TOP 3              │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  批量处理流程：                                               │
│                                                               │
│  1. novel-summarizer  → 50部小说同时生成大纲                │
│  2. ip-evaluator       → 多维度评分打分                      │
│  3. score-analyzer     → 汇总排名，输出TOP 3                 │
│                                                               │
│  耗时：约15分钟（人工需要1-2天）                             │
│                                                               │
└──────────────────────────────────────────────────────────────┘
```

### 场景五：电影剧本质量评估

```
┌──────────────────────────────────────────────────────────────┐
│  输入：一部完成的电影剧本（120分钟）                         │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  Step 1: script-evaluator                                    │
│  ─────────────────────                                       │
│  → 思想性、艺术性、观赏性三维度评估                         │
│                                                               │
│  Step 2: story-summarizer                                    │
│  ─────────────────────                                       │
│  → 生成200-500字故事梗概                                     │
│                                                               │
│  → 输出：专业评估报告 + 优化建议                             │
│                                                               │
└──────────────────────────────────────────────────────────────┘
```

---

## 快速速查表

| 我想... | 推荐使用 | 适用类型 |
|---------|----------|----------|
| **快速了解小说内容** | `novel-summarizer` | 所有 |
| **深度分析故事结构** | `story-five-elements` | 所有 |
| **评估短剧改编潜力** | `drama-evaluator` | 短剧 |
| **评估剧本质量** | `script-evaluator` | 长剧、电影 |
| **创作短剧剧本** | `drama-planner` → `drama-creator` | 短剧 |
| **生成人物小传** | `character-profile` | 所有 |
| **学习爆款剧集** | `series-analyzer` | 长剧 |
| **批量筛选小说** | `novel-summarizer` → `ip-evaluator` → `score-analyzer` | 所有 |
| **分析情节点** | `plot-keypoints` → `detailed-plot-analyzer` | 中长剧、长剧 |
| **IP 综合评估** | `ip-evaluator` → `story-outline-evaluator` | 所有 |

---

## 不同内容类型的推荐工作流

### 竖屏短剧推荐流程

```
小说初筛 → 改编评估 → 短剧策划 → 剧本创作 → 质量评估
novel-evaluator → drama-evaluator → drama-planner → drama-creator → script-evaluator
```

### 中长剧推荐流程

```
故事分析 → 情节规划 → 人物设计 → 大纲评估
story-five-elements → plot-workflow → character-profile → story-outline-evaluator
```

### 长剧/电视剧推荐流程

```
拉片学习 → 故事分析 → 详细情节 → 人物关系
series-analyzer → story-five-elements → detailed-plot-analyzer → character-relationships
```

### 电影剧本推荐流程

```
剧本评估 → 故事梗概 → 人物小传 → 优化建议
script-evaluator → story-summarizer → character-profile → script-evaluator
```

---

## 从剧本到成片的一条龙示例

```text
输入：一部都市逆袭小说，目标是 80 集竖屏短剧成片方案

1. novel-summarizer / drama-evaluator     判断能不能改、爽点够不够
2. drama-planner / drama-creator          做出分集钩子和剧本
3. producing-vertical-shortdrama          按 9:16 安全区和 25-35 镜拆开
4. style-cinematic-realism                锁定写实都市影调
5. character-scene-consistency            男女主三视图和服装变体
6. locking-first-frames + prompting-ai-video
7. selecting-video-models                 文戏和对白走可灵 / 即梦 / 海螺
8. diagnosing-ai-video-failures           变脸、口型、闪烁当场分诊
9. postproduction-ai-film                 字幕、环境声、响度交付
```

---

## 使用指南（Claude Code / Cursor / Codex）

本仓库每个 skill 都是标准 Agent Skills 目录（`SKILL.md` + 可选 `references/`），三端可共用。用安装脚本一键软链到对应目录即可（推荐，升级仓库后自动生效）。

```bash
git clone https://github.com/VanGong1999/screen-creative-skills.git
cd screen-creative-skills

# 中文 skills（默认）
./scripts/install-skills.sh claude    # → ~/.claude/skills
./scripts/install-skills.sh cursor    # → ~/.cursor/skills
./scripts/install-skills.sh codex     # → ~/.agents/skills
./scripts/install-skills.sh all       # 三端一起装

# 英文 skills
./scripts/install-skills.sh cursor en
```

也可装到**当前项目**（团队共享）：

```bash
./scripts/install-skills.sh .claude/skills      # Claude Code 项目级
./scripts/install-skills.sh .cursor/skills      # Cursor 项目级
./scripts/install-skills.sh .agents/skills      # Codex 项目级
```

校验结构（frontmatter、链接、命名）：

```bash
python3 scripts/validate-skills.py
```

成片技能的检索和体检命令请在本仓库根目录运行。知识索引在 `knowledge/`。完整 155 万条提示词体积较大，默认不放进 GitHub；技能本身靠蒸馏索引即可工作。

### 各平台怎么用

| 平台 | 发现路径（常见） | 怎么调用 |
|------|------------------|----------|
| **Claude Code** | `~/.claude/skills/` 或项目 `.claude/skills/` | 对话提及 skill 名，或 `/directing-ai-films` |
| **Cursor** | `~/.cursor/skills/`、`.cursor/skills/`；也兼容 `.claude/skills/`、`.agents/skills/` | Agent 聊天输入 `/skill-name`，或让 Agent 按 description 自动选用 |
| **Codex** | `~/.agents/skills/` 或项目 `.agents/skills/` | `/skills` 选择，或 `$directing-ai-films`；也可由 description 隐式触发 |

示例：

```text
使用 story-five-elements 分析这个故事
先用 drama-evaluator 评估短剧改编潜力，再用 drama-planner 做策划
用 directing-ai-films 把这集短剧拆成分镜和提示词
/character-profile
$style-chinese-guofeng
```

### 选型提示

- **纯文本初筛** → `novel-evaluator`（不联网）
- **版权/立项尽调** → `ip-evaluator`（结合公开网络信息）
- **长文戏剧分析流水线** → `drama-workflow`（内部调用 `text-truncator` → `text-splitter` → `drama-analyzer` → `result-integrator`）
- **大情节点 + 细情节点** → `plot-workflow`
- **剧本已定、开始出片** → `directing-ai-films`
- **只要某种电影感** → 直接加载对应 `style-*`

更多组合见 [docs/skill-dependencies.md](docs/skill-dependencies.md) 与 [docs/workflow-examples.md](docs/workflow-examples.md)。

### 目录结构

```
screen-creative-skills/
├── category/                      # 中文 Skills（86）
│   ├── story-analysis/            # 故事分析 (8)
│   ├── character-analysis/        # 人物分析 (2)
│   ├── evaluation/                # 评估筛选 (4)
│   ├── creation/                  # 创作策划 (2)
│   ├── series-analysis/           # 剧集分析 (1)
│   ├── workflow/                  # 工作流编排 (2)
│   ├── result-processing/         # 结果处理 (2)
│   ├── tools/                     # 工具辅助 (4)
│   ├── knowledge-research/        # 知识检索 (2)
│   ├── novel-screening/           # 小说初筛 (4)
│   ├── ai-directing/              # AI 成片总导演 (1)
│   ├── ai-formats/                # AI 内容类型 (16)
│   ├── ai-styles/                 # AI 风格家族 (20)
│   └── ai-production/             # AI 生产技能 (18)
├── english-version/category/      # 英文 Skills（同步 86）
├── knowledge/                     # 海外真实 prompt 蒸馏索引与生产资产
├── scripts/
│   ├── install-skills.sh
│   ├── validate-skills.py
│   ├── search_knowledge.py
│   ├── lint_prompt.py
│   └── route_model.py
├── docs/
│   ├── skill-dependencies.md
│   ├── workflow-examples.md
│   └── overseas-prompt-sources.md
└── README.md
```

---

## 规范说明

遵循开放 **Agent Skills** 格式（Claude Code / Cursor / Codex 通用）：

- Frontmatter 仅保留 `name`、`description`、`license`（跨平台最小必要集）
- `description` 同时写清「做什么」与「何时用」，便于自动触发
- 硬性约束写在主 `SKILL.md`；细则与长示例放在 `references/`
- 编排类 skill 写明子 skill 调用链
- 命令式、可执行；避免无用的 changelog 噪音

---

## 更新日志

| 版本 | 日期 | 更新内容 |
|------|------|----------|
| 3.0.0 | 2027-01-03 | 新增 55 个 AI 成片 Skills；从海外优质项目真实整理上万条以上提示词，完整底库 1,556,933 条；补齐类型、风格、分镜、选模型、修片与交付链路 |
| 2.2.0 | 2026-10-12 | 三端安装说明与脚本；删除无用 changelog/版本历史；精简 frontmatter；强化 workflow 调用链、novel/ip 评估分工与硬约束；结构校验脚本 |
| 2.1.0 | 2026-01-11 | 维护者信息；README 扩展短剧/中长剧/长剧/电影场景与案例 |
| 2.0.0 | 2026-01-11 | 按官方规范重构 31 个 Skills |
| 1.0 | 2026-01-10 | 初始版本 |

---

## 相关项目

- AI 影视创作手册：https://github.com/VanGong1999/ai-video-prompts-and-creators
- AI 界面美学图鉴：https://github.com/VanGong1999/ai-ui-aesthetics-and-prompts
- 剧本知识库：https://github.com/VanGong1999/skills
- 影视创作 Skills：https://github.com/VanGong1999/screen-creative-skills
- 多智能体批量剧本策划评估：https://github.com/VanGong1999/juben
- 商业化写作多智能体：https://github.com/VanGong1999/ai-commerical-writing-personalagents

---

## 关注我们

<div align="center">

### 扫码关注公众号「AI应用开发」

<img src="qrcode.jpg" alt="AI应用开发公众号二维码" width="200"/>

**公众号名称**：AI应用开发
**微信号**：honorflower

获取更多 AI 应用开发技巧、Claude Code 使用教程和实战案例分享！

</div>

---

## 联系方式

**维护者：宫承瑞**

如有问题或建议，请通过项目仓库提交 Issue。

---

<div align="center">

**让 AI 成为你的创作伙伴**

**86 个专业 Skills：31 个把故事做对，55 个把镜头拍出来**

**支持竖屏短剧 · 漫剧 · TVC · 电影短片 · IP 改编 · 从剧本到成片**

</div>
