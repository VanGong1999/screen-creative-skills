# 海外优质项目真实提示词来源

新增的 55 个 AI 成片 Skills，来自对海外公开项目与数据集的真实整理。完整底库 **1,556,933** 条提示词，规模远超上万条。技能本身不把百万级原文整包塞进仓库，而是把可复用的风格配方、镜头写法和避坑规则蒸馏进 `knowledge/` 与各 skill 的 `references/`。

需要对照样片、镜头和创作者时，打开配套知识库 [AI 影视创作手册](https://github.com/VanGong1999/ai-video-prompts-and-creators)。界面风格和 UI 提示词见 [AI 界面美学图鉴](https://github.com/VanGong1999/ai-ui-aesthetics-and-prompts)。

## 规模

| 来源类型 | 条数 | 说明 |
|---|---:|---|
| HuggingFace 等海外公开数据集 | 1,547,800 | VidProM、OpenVid-1M / OpenVidHD、Stable Diffusion Prompts、ShareGPT4Video、Midjourney prompts 等 |
| GitHub 海外优质 prompt 项目 | 5,970 | Seedance、Veo、Flux、电影感视频与广告 prompt 合集 |
| X 平台公开影视提示词 | 3,163 | 创作者公开发布的真实镜头 prompt |
| **合计** | **1,556,933** | 去重后的完整底库 |

按数据集归并后的主体规模：

| 数据集 | 条数 |
|---|---:|
| VidProM | 724,866 |
| OpenVid-1M / OpenVidHD | 394,905 |
| Stable Diffusion Prompts 2.47M | 314,000 |
| ShareGPT4Video | 45,406 |
| Gustavosta Stable Diffusion Prompts | 24,170 |
| Midjourney prompts | 19,877 |
| 其他 Flux / 镜头类公开集 | 24,576 |
| GitHub 优质 prompt 项目 | 5,970 |
| X 公开影视提示词 | 3,163 |

英文提示词可核验条目 909,799。其余大量条目来自海外数据集导出，语言字段未标注，但仍属同一批公开英文生产语料。

## GitHub 优质项目

| 项目 | 条数 |
|---|---:|
| `ai-boost/awesome-image-video-prompts` | 1,624 |
| `dayuwang401/VidRouteBench` | 1,264 |
| `Li-Evan/awesome-ai-video-prompts` | 820 |
| `LearnPrompt/awesome-seedance` | 678 |
| `yihui-dev/awesome-opus5-5-videos` | 500 |
| `freestylefly/awesome-gpt-image-2` | 298 |
| `jamez-bondos/awesome-gpt4o-images` | 229 |
| `YouMind-OpenLab/awesome-nano-banana-pro-prompts` | 114 |
| `YouMind-OpenLab/awesome-gpt-image-2` | 106 |
| `LichAmnesia/awesome-ad-video-prompts` | 104 |
| `songguoxs/awesome-video-prompts` | 91 |
| `ZeroLu/awesome-nanobanana-pro` | 63 |
| `liu-kaining/Awesome-Veo3-Prompts` | 56 |
| `Anil-matcha/awesome-flux-3-api-prompts` | 23 |

## HuggingFace 海外数据集（节选）

- `WenhaoWang/VidProM` 及后续未使用长 prompt 分卷
- `nkp37/OpenVid-1M` / OpenVidHD
- `FredZhang7/stable-diffusion-prompts-2.47M`
- `Gustavosta/Stable-Diffusion-Prompts`
- `ShareGPT4Video/ShareGPT4Video`
- `succinctly/midjourney-prompts`
- `k-mktr/improved-flux-prompts`
- `Aconexx/CivitAI-Flux-Prompts`

## 这些真实样本如何变成 Skills

1. 按镜头、风格、模型拆出 409 类 `sub_style`。
2. 每个风格家族保留配方、样例和适用模型，写入 `category/ai-styles/*/references/catalog.md`。
3. 把反复出现的生产铁律写成可执行技能：先锁首帧、单镜单运镜、正向描述、角色锁定、失败分诊。
4. 检索入口：`python3 scripts/search_knowledge.py "王家卫" --in styles`

样例只借结构、光影和运镜。人物身份、品牌和未授权肖像需要改写后再用。

---

# Real prompt sources from high-quality overseas projects

The 55 new AI production skills were distilled from public overseas projects and datasets. The full source corpus contains **1,556,933** prompts, well above ten thousand. This GitHub repo ships distilled recipes and samples, not the full million-scale dump.

Browse companion libraries: [AI Filmmaking Handbook](https://github.com/VanGong1999/ai-video-prompts-and-creators) and [AI UI Aesthetics Atlas](https://github.com/VanGong1999/ai-ui-aesthetics-and-prompts).

| Source | Count |
|---|---:|
| HuggingFace and other public datasets | 1,547,800 |
| GitHub prompt repositories | 5,970 |
| Public X filmmaking prompts | 3,163 |
| **Total** | **1,556,933** |
