# Film Creation Skills: From Story to Picture

> **Get the story right, then make the shot.**
>
> 86 Agent Skills for Claude Code, Cursor, and Codex  
> 31 screenwriting and evaluation skills + 55 AI production skills
>
> The new production skills were distilled from **real prompts in high-quality overseas open-source projects and public datasets**. The source corpus has **1,556,933** prompts, well above ten thousand. Core sources include VidProM, OpenVid-1M, Stable Diffusion Prompts, and GitHub collections for Seedance, Veo, Flux, and cinematic video prompts.
>
> Version: 3.0.0 | Update Date: 2027-01-03 | Maintainer: Gong Fan  
> Compatible with **Claude Code** · **Cursor** · **Codex**

[中文 README](../README.md) · [Prompt sources](../docs/overseas-prompt-sources.md) · [Knowledge bases](#companion-knowledge-bases)

---

## What this repo can do now

A project can start from novel or IP evaluation, move through outlining and script writing, then continue into storyboards, prompts, model routing, face lock, repair, and delivery.

| Job | Start here |
|---|---|
| Decide whether a novel is worth adapting | `novel-evaluator` → `ip-evaluator` → `drama-evaluator` |
| Write a vertical short drama | `drama-planner` → `drama-creator` → `producing-vertical-shortdrama` |
| Turn a script into shootable shots | `directing-ai-films` → format skill → style skill → `prompting-ai-video` |
| Keep a face stable for 60 episodes | `character-scene-consistency` → `locking-first-frames` |
| Repair a failed take | `diagnosing-ai-video-failures` → `scoring-ai-video` |

### Why install it

- The original 31 skills still handle screening, evaluation, planning, and script writing. The new 55 skills turn that script into camera-ready shots.
- Production recipes were distilled from real overseas prompts, not invented style lists.
- 20 style families cover 409 corpus `sub_styles`, from Wong Kar-wai step printing to guofeng wuxia, cyber rain, food macro, and claymation.
- One Agent Skills layout works across Claude Code, Cursor, and Codex.

---

## Companion knowledge bases

Skills execute the job. When you need shot references, lighting, UI styles, or prompt examples, open these two public libraries:

| Library | What to look up | Open |
|---|---|---|
| **[AI Filmmaking Handbook](https://github.com/VanGong1999/ai-video-prompts-and-creators)** | Storyboards, camera, lighting, failure repair, ComfyUI, creators, and sample clips. The public edition can search about 1.03 million image/video texts | [Browse online](https://vangong1999.github.io/ai-video-prompts-and-creators/) |
| **[AI UI Aesthetics Atlas](https://github.com/VanGong1999/ai-ui-aesthetics-and-prompts)** | 360 UI styles, 100 prompt sets, 28 interactive demos, 366 cases, and 89 live screenshots | [Browse online](https://vangong1999.github.io/ai-ui-aesthetics-and-prompts/) |

For short dramas, ads, and storyboards, use this repo's skills first, then check shots and samples in the filmmaking handbook. For product pages, tool sites, and demo UIs, pick a style and prompt from the aesthetics atlas.

---

## 55 new AI production skills

These skills address the gap after the script exists: drifting prompts, face swaps, wrong model choice, broken screen direction, and flicker. Source notes: [docs/overseas-prompt-sources.md](../docs/overseas-prompt-sources.md).

Try:

```text
Make a 75-second vertical CEO short-drama episode. Open with a 3-second hook: the heroine turns back in the rain.
Break it into shots, then write first-frame and I2V prompts and recommend a model.
```

### Formats
`producing-vertical-shortdrama`, `producing-ai-manga-drama`, `producing-tvc-commercials`, `producing-ecommerce-product-video`, `producing-music-videos`, `producing-documentary-films`, `producing-interactive-film-games`, `producing-game-cinematics`, `producing-social-hooks`, `producing-educational-explainers`, `producing-festival-shorts`, `producing-heritage-culture-films`, `producing-brand-films`, `producing-kids-animation`, `producing-virtual-humans`, `producing-news-finance-explainers`

### Style families
`style-cinematic-realism`, `style-auteur-cinema`, `style-vintage-analog`, `style-anime-donghua`, `style-chinese-guofeng`, `style-cyberpunk-scifi`, `style-fantasy-myth`, `style-noir-horror`, `style-stopmotion-handmade`, `style-painting-illustration`, `style-3d-cgi-motion`, `style-commercial-product`, `style-food-culinary`, `style-fashion-portrait`, `style-architecture-travel`, `style-nature-wildlife`, `style-aerial-sports-fpv`, `style-documentary-science`, `style-historical-period`, `style-experimental-abstract`

### Production
`directing-ai-films`, `writing-ai-screenplays`, `prompting-ai-video`, `locking-first-frames`, `character-scene-consistency`, `cinematography-ai`, `audiovisual-language`, `selecting-video-models`, `diagnosing-ai-video-failures`, `comfyui-film-workflows`, `blender-whitebox-previz`, `lora-character-style`, `postproduction-ai-film`, `scoring-ai-video`, `producing-cost-efficient-ai-film`, `searching-prompt-corpus`, `finding-ai-creators`, `commercial-ai-video-delivery`, `building-video-saas`

```bash
python3 scripts/search_knowledge.py "wong kar wai" --in styles
python3 scripts/route_model.py "vertical drama rain dialogue close-up"
python3 scripts/lint_prompt.py "Medium close-up, 50mm, slow dolly in, warm 3000K key light"
```

---

## Original 31 screenwriting and evaluation skills

The original catalog below still covers novel screening, story analysis, character bios, IP evaluation, and script planning. After the script is locked, continue with the AI production skills above.

## Supported Content Types

```
┌──────────────────────────────────────────────────────────────────────┐
│                        Film and TV Content Panorama                   │
├──────────────────────────────────────────────────────────────────────┤
│                                                                        │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐               │
│  │ Vertical     │  │ Medium-Length│  │ Long Drama/  │               │
│  │ Short Drama  │  │ Drama        │  │ TV Series    │               │
│  │  1-3 min/ep  │  │  10-20 min/ep│  │  40-60 min/ep│               │
│  │  80-100 eps  │  │  20-40 eps   │  │  30-80 eps   │               │
│  └──────────────┘  └──────────────┘  └──────────────┘               │
│         │                  │                  │                       │
│         └──────────────────┼──────────────────┘                       │
│                            │                                          │
│                    ┌───────▼────────┐                                │
│                    │   Film Script  │                                │
│                    │   90-120 min   │                                │
│                    └────────────────┘                                │
│                            │                                          │
│                    ┌───────▼────────┐                                │
│                    │  Other Content │                                │
│                    │  • Web Novel   │                                │
│                    │  • Anime Script│                                │
│                    │  • Micro Short │                                │
│                    └────────────────┘                                │
│                                                                        │
└──────────────────────────────────────────────────────────────────────┘
```

### Professional Support for Each Content Type

| Content Type | Core Skills | Typical Scenarios |
|--------------|-------------|-------------------|
| **Vertical Short Drama** | drama-planner, drama-creator, drama-evaluator | Emotional value planning, intensive climax creation, commercial breakpoint design |
| **Medium-Length Drama** | story-five-elements, script-evaluator, drama-analyzer | Deep story analysis, script quality evaluation, plot point extraction |
| **Long Drama/TV Series** | series-analyzer, script-evaluator, plot-workflow | Scene-by-scene analysis, long-term plot planning, multi-character relationship design |
| **Film Script** | script-evaluator, story-outliner, character-profile | Three-dimensional evaluation, complete outline creation, character biographies |
| **IP Adaptation** | ip-evaluator, novel-evaluator, story-outline-evaluator | IP value evaluation, adaptation potential analysis, market prospect assessment |

---

## Skills Panorama

```
┌─────────────────────────────────────────────────────────────────┐
│                        Film and TV Creation Workflow              │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐       │
│  │  Novel       │───>│  Story       │───>│  Character  │       │
│  │  Screening   │    │  Analysis    │    │  Analysis   │       │
│  │   (4 skills) │    │   (8 skills) │    │   (2 skills)│       │
│  └──────────────┘    └──────────────┘    └──────────────┘       │
│         │                   │                   │               │
│         v                   v                   v               │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐       │
│  │  Evaluation  │    │  Creation    │    │  Series      │       │
│  │  & Selection │    │  & Planning  │    │  Analysis    │       │
│  │   (4 skills) │    │   (2 skills) │    │   (1 skill)  │       │
│  └──────────────┘    └──────────────┘    └──────────────┘       │
│         │                   │                   │               │
│         v                   v                   v               │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │     Workflow Orchestration + Result Processing +        │    │
│  │     Tool Support + Knowledge Research (11 Skills)       │    │
│  └─────────────────────────────────────────────────────────┘    │
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
```

---

## Detailed Skills Classification

### 1. Novel Screening (4 skills)

> Facing massive novel submissions every day? These Skills help you quickly lock in quality content

| Skill | Function | Core Capabilities | Applicable Types |
|-------|----------|-------------------|------------------|
| **novel-summarizer**<br/>Story Outline Generation Expert | Read and comprehend novel text, summarize into fluent story outline | - 500-800 word precise summary<br/>- Extract character relationships<br/>- Maintain narrative integrity | All types |
| **novel-evaluator**<br/>Senior Story Evaluation Expert | Make rigorous and detailed judgments and scoring on story text | - Multi-dimensional scoring system<br/>- Adaptation potential evaluation<br/>- Professional review report | All types |
| **score-analyzer**<br/>Score Analysis Agent | Analyze scoring data from multiple evaluation rounds and calculate rating levels | - Intelligent data aggregation<br/>- Rating level calculation<br/>- Evaluation result visualization | All types |
| **novel-truncator**<br/>Text Truncation Tool | Intelligently truncate text while maintaining content integrity | - Semantic integrity preservation<br/>- Intelligent breakpoint recognition<br/>- Long text friendly | All types |

**Use Cases**:
- Daily screening of 100+ works on web novel platforms
- Rapid evaluation of IP libraries for film and TV companies
- Individual creators finding quality adaptation materials

---

### 2. Story Analysis (8 skills)

> Deeply deconstruct stories, explore every creative possibility

| Skill | Function | Core Capabilities | Applicable Types |
|-------|----------|-------------------|------------------|
| **story-five-elements**<br/>Story Five Elements Analysis Expert | Comprehensively analyze story five elements and generate mind maps | - Five-dimensional analysis: genre, characters, relationships, plot, creativity<br/>- Auto-generate mind maps<br/>- One-click complete analysis | All types |
| **drama-analyzer**<br/>Script Analysis Expert | Analyze story text, extract plot points and analyze dramatic functions | - Precise plot point extraction<br/>- Dramatic function classification<br/>- Pacing control analysis | Medium-length dramas, long dramas |
| **plot-keypoints**<br/>Major Plot Point Analysis Expert | Organize story main脉络, extract major plot points | - Three-act structure recognition<br/>- Core plot point extraction<br/>- Story framework construction | All types |
| **detailed-plot-analyzer**<br/>Detailed Plot Point Analysis Expert | Deeply analyze and expand major plot points | - Plot point refinement and breakdown<br/>- Dramatic tension analysis<br/>- Emotional curve plotting | Medium-length dramas, long dramas |
| **plot-points-analyzer**<br/>Plot Point Analysis Expert | Analyze plot points in stories, identify key plots and turning points | - Turning point identification<br/>- Suspense setup analysis<br/>- Climax positioning | All types |
| **story-type-analyzer**<br/>Genre Type and Creative Element Extraction Expert | Analyze story genre types, extract creative elements | - Precise genre classification<br/>- Creative element extraction<br/>- Market benchmarking analysis | All types |
| **story-summarizer**<br/>Story Synopsis Generation Expert | Extract story main plots and key points | - 200-500 word refined synopsis<br/>- Core element retention<br/>- Integrity guarantee | All types |
| **story-outliner**<br/>Story Outline Generation Expert | Summarize characters, character relationships, plots, organize into fluent outline | - Structured outline output<br/>- Character relationship organization<br/>- Clear plot脉络 | All types |

**Use Cases**:
- Deep understanding of original work before adaptation
- Story structure self-check during creation phase
- Quick presentation of story points in project meetings
- Competitive learning and breakdown

---

### 3. Character Analysis (2 skills)

> Bring characters to life, create memorable dramatic characters

| Skill | Function | Core Capabilities | Applicable Types |
|-------|----------|-------------------|------------------|
| **character-profile**<br/>Character Biography Generation Expert | Generate detailed character biographies, including personality, background, relationships | - Multi-dimensional character profiling<br/>- Background story construction<br/>- Personality and motivation analysis | All types |
| **character-relationships**<br/>Character Relationship Analysis Expert | Analyze character relationship types, characteristics, development process | - Relationship network organization<br/>- Relationship development trajectory<br/>- Emotional dynamics analysis | All types |

**Use Cases**:
- Character design in pre-script creation phase
- Actor character understanding assistance
- Character arc design and verification

---

### 4. Evaluation and Selection (4 skills)

> Professional evaluation systems, make every decision evidence-based

| Skill | Function | Core Capabilities | Applicable Types |
|-------|----------|-------------------|------------------|
| **ip-evaluator**<br/>IP Evaluation Expert | Organize IP network information and conduct multi-dimensional evaluation scoring | - Network information mining<br/>- Spread popularity analysis<br/>- Comprehensive value evaluation | All IPs |
| **script-evaluator**<br/>Film and TV Script Evaluation Expert | Evaluate scripts from ideological, artistic, and entertainment dimensions | - Three-dimensional professional evaluation<br/>- Clear annotation of pros and cons<br/>- Improvement suggestion output | Long dramas, films, medium-length dramas |
| **drama-evaluator**<br/>Vertical Short Drama Evaluation Expert | Evaluate potential of story adaptation into vertical short drama | - Short drama compatibility analysis<br/>- Climax density evaluation<br/>- Adaptation difficulty prediction | Vertical short dramas |
| **story-outline-evaluator**<br/>Story Outline Evaluation Expert | Evaluate adaptation potential of story outlines | - Outline completeness check<br/>- Adaptation feasibility analysis<br/>- Commercial value prediction | All types |

**Use Cases**:
- IP procurement decision support
- Project proposal review
- Script version comparison and selection
- Investment risk assessment

---

### 5. Creation and Planning (2 skills)

> AI-assisted creation, unleash infinite creativity

| Skill | Function | Core Capabilities | Applicable Types |
|-------|----------|-------------------|------------------|
| **drama-creator**<br/>Vertical Short Drama Script Creation Master | Create vertical short drama scripts, supporting macro construction and precise optimization | - Full script auto-generation<br/>- Precise dialogue control<br/>- Intensive climax setup | Vertical short dramas |
| **drama-planner**<br/>Vertical Short Drama Planner | Provide emotional value analysis, three-act structure, and other professional planning | - Emotional curve design<br/>- Professional structure planning<br/>- Target audience positioning | Vertical short dramas |

**Use Cases**:
- Rapid script draft generation
- Creative bottleneck breakthrough
- Multi-version plan comparison
- Creative idea expansion

---

### 6. Series Analysis (1 skill)

> Learn from hits, deconstruct success codes

| Skill | Function | Core Capabilities | Applicable Types |
|-------|----------|-------------------|------------------|
| **series-analyzer**<br/>Aired Series Analysis and Scene-by-Scene Breakdown Expert | Comprehensively analyze aired series, including scene-by-scene analysis and five elements analysis | - Scene-by-scene breakdown analysis<br/>- Success factor extraction<br/>- Reusable pattern summary | Long dramas/TV series |

**Use Cases**:
- Learn from hit series success experiences
- New project benchmarking reference
- Team training material accumulation
- Industry trend analysis

---

### 7. Workflow Orchestration (2 skills)

> One-click completion of complex analysis processes

| Skill | Function | Core Capabilities | Applicable Types |
|-------|----------|-------------------|------------------|
| **drama-workflow**<br/>Plot Point Dramatic Function Analysis Workflow Orchestrator | Coordinate entire plot point analysis process | - Automatic text splitting<br/>- Parallel analysis scheduling<br/>- Intelligent result integration | Medium-length dramas, long dramas |
| **plot-workflow**<br/>Major Plot Point and Detailed Plot Point Workflow Orchestrator | One-click generation of major plot points and detailed plot points | - Hierarchical plot organization<br/>- Deep automatic expansion<br/>- Complete report output | All types |

**Use Cases**:
- Deep analysis of long texts
- One-click processing of complex projects
- Batch task automation

---

### 8. Result Processing (2 skills)

> Professional output, make analysis results clear at a glance

| Skill | Function | Core Capabilities | Applicable Types |
|-------|----------|-------------------|------------------|
| **result-integrator**<br/>Result Integration Tool | Integrate multiple analysis results into comprehensive reports | - Multi-source data fusion<br/>- Structured report generation<br/>- Unified format standards | All types |
| **output-formatter**<br/>Output Formatting Expert | Format results into structured output, support multiple formats | - Multi-format support<br/>- Visualized output<br/>- Custom templates | All types |

**Use Cases**:
- Project presentation material creation
- Team collaboration result sharing
- Client proposal document generation

---

### 9. Tool Support (5 skills)

> Powerful tool support, handle various text operations

| Skill | Function | Core Capabilities | Applicable Types |
|-------|----------|-------------------|------------------|
| **text-truncator**<br/>Text Truncation Tool | Intelligently truncate text while maintaining semantic integrity | - Semantic boundary recognition<br/>- Complete sentence preservation | All types |
| **text-splitter**<br/>Text Splitting Tool | Split text into specified size chunks | - Intelligent chunking<br/>- Context preservation | All types |
| **file-reference**<br/>File Reference Parsing Expert | Process and analyze user-uploaded file references | - Multi-format support<br/>- Intelligent content extraction | All types |
| **mind-map-generator**<br/>Mind Map Generation Expert | Generate visualized mind maps | - Automatic structure recognition<br/>- Multiple format export | All types |
| **(more tools)** | Continuously expanding... | - | - |

**Use Cases**:
- Long text preprocessing
- Visualized presentation creation
- File format conversion

---

### 10. Knowledge Research (2 skills)

> Connect to industry knowledge bases, get latest information

| Skill | Function | Core Capabilities | Applicable Types |
|-------|----------|-------------------|------------------|
| **knowledge-query**<br/>Vertical Short Drama Knowledge Base Query Expert | Professional knowledge base query and information retrieval | - Industry knowledge indexing<br/>- Professional term explanation | All types |
| **web-search**<br/>Vertical Short Drama Web Search Expert | Use web search to get market information and industry trends | - Real-time market information<br/>- Industry trend tracking | All types |

**Use Cases**:
- Industry data query
- Competitive intelligence collection
- Market trend research

---

## Real-World Cases: Complete Workflow Demonstration

### Case 1: From Novel to Vertical Short Drama Script

```
┌──────────────────────────────────────────────────────────────┐
│  Input: A 100,000-word urban romance novel                    │
│  Target: Adapt into vertical short drama (80-100 eps, 1-2 min/ep)│
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  Step 1: novel-summarizer                                    │
│  ─────────────────────                                       │
│  → Generate 500-800 word story outline                       │
│                                                               │
│  Step 2: drama-evaluator                                     │
│  ─────────────────────                                       │
│  → Evaluate short drama adaptation potential (climax, characters, plot)│
│                                                               │
│  Step 3: drama-planner                                       │
│  ─────────────────────                                       │
│  → Short drama professional planning (emotional curve, golden three seconds, payment breakpoints)│
│                                                               │
│  Step 4: drama-creator                                       │
│  ─────────────────────                                       │
│  → Complete short drama script generation (emotional spring theory application)│
│                                                               │
│  Step 5: script-evaluator                                    │
│  ─────────────────────                                       │
│  → Script quality evaluation and optimization suggestions    │
│                                                               │
│  ──────────────────────────────────────────────────────────  │
│  Output: 80-100 episode vertical short drama script + evaluation report│
│                                                               │
└──────────────────────────────────────────────────────────────┘
```

### Case 2: From Novel to Medium-Length Drama Script

```
┌──────────────────────────────────────────────────────────────┐
│  Input: A 200,000-word ancient fantasy novel                 │
│  Target: Adapt into medium-length drama (24 eps, 15 min/ep)  │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  Step 1: story-five-elements                                 │
│  ─────────────────────                                       │
│  → Five elements comprehensive analysis + mind map           │
│                                                               │
│  Step 2: plot-keypoints                                      │
│  ─────────────────────                                       │
│  → Major plot point extraction (three-act structure)         │
│                                                               │
│  Step 3: detailed-plot-analyzer                              │
│  ─────────────────────                                       │
│  → Detailed plot point analysis (3-5 key points per episode) │
│                                                               │
│  Step 4: character-profile × 3                               │
│  ─────────────────────                                       │
│  → Main character biography generation (protagonist + 2 supporting)│
│                                                               │
│  Step 5: story-outline-evaluator                             │
│  ─────────────────────                                       │
│  → Adaptation potential evaluation and suggestions           │
│                                                               │
│  ──────────────────────────────────────────────────────────  │
│  Output: Complete story outline + character biographies + detailed plot points + evaluation report│
│                                                               │
└──────────────────────────────────────────────────────────────┘
```

### Case 3: Long Drama/TV Series Scene-by-Scene Learning

```
┌──────────────────────────────────────────────────────────────┐
│  Target: Learn success patterns from a hit TV series (40 eps)│
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  Step 1: series-analyzer                                     │
│  ─────────────────────                                       │
│  → Complete scene-by-scene analysis (series info + five elements analysis)│
│                                                               │
│  Step 2: drama-workflow                                      │
│  ─────────────────────                                       │
│  → Episode-by-episode plot point and dramatic function analysis│
│                                                               │
│  Step 3: story-type-analyzer                                 │
│  ─────────────────────                                       │
│  → Genre type and creative element extraction                │
│                                                               │
│  → Output: Reusable creative pattern list + learning report  │
│                                                               │
└──────────────────────────────────────────────────────────────┘
```

### Case 4: Rapid IP Decision (Batch Processing)

```
┌──────────────────────────────────────────────────────────────┐
│  Requirement: Daily screening of 50 web novels, find TOP 3 adaptation potential│
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  Batch processing workflow:                                   │
│                                                               │
│  1. novel-summarizer  → Generate outlines for 50 novels simultaneously│
│  2. ip-evaluator       → Multi-dimensional scoring            │
│  3. score-analyzer     → Aggregate rankings, output TOP 3     │
│                                                               │
│  Time: ~15 minutes (manual: 1-2 days)                        │
│                                                               │
└──────────────────────────────────────────────────────────────┘
```

### Case 5: Film Script Quality Evaluation

```
┌──────────────────────────────────────────────────────────────┐
│  Input: A completed film script (120 minutes)                │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  Step 1: script-evaluator                                    │
│  ─────────────────────                                       │
│  → Three-dimensional evaluation: ideological, artistic, entertainment│
│                                                               │
│  Step 2: story-summarizer                                    │
│  ─────────────────────                                       │
│  → Generate 200-500 word story synopsis                      │
│                                                               │
│  → Output: Professional evaluation report + optimization suggestions│
│                                                               │
└──────────────────────────────────────────────────────────────┘
```

---

## Quick Reference Table

| I want to... | Recommended Use | Applicable Types |
|--------------|----------------|------------------|
| **Quickly understand novel content** | `novel-summarizer` | All |
| **Deeply analyze story structure** | `story-five-elements` | All |
| **Evaluate short drama adaptation potential** | `drama-evaluator` | Short dramas |
| **Evaluate script quality** | `script-evaluator` | Long dramas, films |
| **Create short drama scripts** | `drama-planner` → `drama-creator` | Short dramas |
| **Generate character biographies** | `character-profile` | All |
| **Learn from hit series** | `series-analyzer` | Long dramas |
| **Batch screen novels** | `novel-summarizer` → `ip-evaluator` → `score-analyzer` | All |
| **Analyze plot points** | `plot-keypoints` → `detailed-plot-analyzer` | Medium-length dramas, long dramas |
| **IP comprehensive evaluation** | `ip-evaluator` → `story-outline-evaluator` | All |

---

## Recommended Workflows for Different Content Types

### Vertical Short Drama Recommended Process

```
Novel Screening → Adaptation Evaluation → Short Drama Planning → Script Creation → Quality Evaluation
novel-evaluator → drama-evaluator → drama-planner → drama-creator → script-evaluator
```

### Medium-Length Drama Recommended Process

```
Story Analysis → Plot Planning → Character Design → Outline Evaluation
story-five-elements → plot-workflow → character-profile → story-outline-evaluator
```

### Long Drama/TV Series Recommended Process

```
Scene-by-Scene Learning → Story Analysis → Detailed Plot → Character Relationships
series-analyzer → story-five-elements → detailed-plot-analyzer → character-relationships
```

### Film Script Recommended Process

```
Script Evaluation → Story Synopsis → Character Biography → Optimization Suggestions
script-evaluator → story-summarizer → character-profile → script-evaluator
```

---

## From script to picture

```text
1. novel-summarizer / drama-evaluator
2. drama-planner / drama-creator
3. producing-vertical-shortdrama
4. style-cinematic-realism
5. character-scene-consistency
6. locking-first-frames + prompting-ai-video
7. selecting-video-models
8. diagnosing-ai-video-failures
9. postproduction-ai-film
```

---

## Usage Guide (Claude Code / Cursor / Codex)

Each skill is a standard Agent Skills folder (`SKILL.md` + optional `references/`).

```bash
git clone https://github.com/VanGong1999/screen-creative-skills.git
cd screen-creative-skills
./scripts/install-skills.sh claude en
./scripts/install-skills.sh cursor en
./scripts/install-skills.sh codex en
./scripts/install-skills.sh all en
python3 scripts/validate-skills.py
```

Run search and lint commands from the repository root. Distilled indexes live in `knowledge/`. The full 1.55M prompt corpus is not bundled.

---

## Changelog

| Version | Date | Updates |
|---------|------|---------|
| 3.0.0 | 2027-01-03 | Added 55 AI production skills distilled from real overseas prompts; source corpus 1,556,933 entries |
| 2.2.0 | 2026-10-12 | Cross-platform install docs/scripts; slim frontmatter; stronger workflows |
| 2.1.0 | 2026-01-11 | Maintainer info; expanded README scenarios |
| 2.0.0 | 2026-01-11 | Refactored 31 Skills to official format |
| 1.0 | 2026-01-10 | Initial release |

---

## Related projects

- AI Filmmaking Handbook: https://github.com/VanGong1999/ai-video-prompts-and-creators
- AI UI Aesthetics Atlas: https://github.com/VanGong1999/ai-ui-aesthetics-and-prompts
- Screenwriting skills: https://github.com/VanGong1999/skills
- This repo: https://github.com/VanGong1999/screen-creative-skills

---

## Contact

**Maintainer: Gong Fan**

For questions or suggestions, please submit an Issue through the project repository.

---

<div align="center">

**Let AI Be Your Creative Partner**

**86 Skills: 31 to get the story right, 55 to make the shot**

**Vertical shorts · motion comics · TVC · festival shorts · IP adaptation · script to picture**

</div>
