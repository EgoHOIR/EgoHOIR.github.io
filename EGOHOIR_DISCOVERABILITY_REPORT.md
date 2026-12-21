# EgoHOIR 学术可发现性审计与优化报告

- 审计日期：2026-12-15（外部检查时间约为 2026-12-15 13:50–13:56 UTC）
- 审计范围：
  - 站点仓库：`/home/user/ws/ego_code/repositories/combined/web/EgoHOIR.github.io`
  - 公开工具包仓库：`/home/user/ws/ego_code/repositories/combined/EgoHOIR`
  - 正式 arXiv 记录与 PDF：`https://arxiv.org/abs/2612.20864`、`https://arxiv.org/pdf/2612.20864`
- 本轮未执行：commit、push、部署、外部平台提交、邮件发送、arXiv 分类修改或新版本发布。
- **重要约束更新**：根据后续要求，**网页可见内容（正文、标题文字、新增内容区块）已全部回退到本轮修改前的版本**。最终仅保留不改变页面内容的技术性/学术元数据优化（head metadata、结构化数据、robots、sitemap、favicon、图片 alt 文本），以及工具包仓库的引用元数据（README 顶部论文链接/BibTeX、CITATION.cff）。因此下文明确区分“已实施”与“因不改内容而未实施/待确认”。
- 说明：两个本地仓库在开始时已有未提交改动（站点仓库的 `DATA_LICENSES.md`、`README.md`、`assets/site.js`、`benchmark.html`、`datasets.html`、`index.html`、`leaderboard.html`、`qualitative.html`、`submit.html`）。本轮未回滚或覆盖这些既有改动。

---

## A. 当前状态

### A.1 项目公开资源清单

以下“发布状态”使用 2026-12-15 实际 HTTP/API 检查结果；本地可访问不等于公开可访问。

| 资源 | 本地路径 | 公开 URL | 发布状态 | 可索引性 | 存在的问题 |
|---|---|---|---|---|---|
| EgoHOIR Homepage | `index.html` | https://egohoir.github.io/ | **未上线**（HTTP 404，2026-12-15 13:50 UTC） | 上线后为静态 HTML，核心内容已在初始 HTML；本轮保留 head 元数据/robots/sitemap/canonical | 站点尚未部署或 GitHub Pages 未生效；当前无法抓取 |
| Benchmark 页面 | `benchmark.html` | https://egohoir.github.io/benchmark.html | 未上线（随站点） | 静态 HTML，原有公式、指标、协议内容完整保留 | 随站点未上线；正文按要求未改 |
| Leaderboard 页面 | `leaderboard.html` + `leaderboard-data.js` / `data/leaderboard.json` | https://egohoir.github.io/leaderboard.html | 未上线（随站点） | 静态骨架 + 数据驱动；首屏说明为静态文字 | 随站点未上线 |
| Submit 页面 | `submit.html` | https://egohoir.github.io/submit.html | 未上线（随站点） | 静态 HTML + 表单链接由 `benchmark_registry.json` 驱动 | 随站点未上线 |
| Qualitative 页面 | `qualitative.html` | https://egohoir.github.io/qualitative.html | 未上线（随站点） | 静态 HTML + iframe/媒体浏览 | 随站点未上线 |
| 数据集/旧地址重定向页 | `datasets.html`、`downloads.html`、`method.html`、`hot3d-*.html` | https://egohoir.github.io/datasets.html 等 | 未上线（随站点） | 0 秒 meta refresh；本轮加 `noindex, follow` + canonical | `datasets.html` 指向的 GitHub 文档当前 404（仓库未公开） |
| 工具包仓库 | `../../EgoHOIR` | https://github.com/EgoHOIR/EgoHOIR | **未公开**（HTTP 404；GitHub org `EgoHOIR` 存在但公开仓库列表为空，2026-12-15 13:50 UTC） | 公开后 README 可索引；本轮补充论文标题/链接/BibTeX/CITATION.cff | 当前站点 GitHub/Get started/数据集链接均 404；需先公开仓库 |
| 数据集文档 | `../../EgoHOIR/docs/datasets.md` | https://github.com/EgoHOIR/EgoHOIR/blob/main/docs/datasets.md | 未公开（随工具包仓库） | 公开后可索引 | 同上 |
| 论文 arXiv 摘要页 | 远端记录（无本地源文件） | https://arxiv.org/abs/2612.20864 | **已公开**（v1，2026-12-13 15:19:52 UTC） | arXiv 已提供完整 `citation_*` 元数据 | arXiv 页面未列项目链接/代码链接；DOI 为 DataCite pending registration；分类仅 cs.CV + cs.AI |
| 论文 PDF | 本轮审计临时下载于 `/tmp/egohoir_paper/paper.pdf`（未入库） | https://arxiv.org/pdf/2612.20864 | 已公开 | 可下载 | 无 |
| 数据与评测数据文件 | `data/benchmark_registry.json`、`data/methods.json`、`data/leaderboard/*.json`、`data/organizer/rows/*.json` | 随站点静态文件 | 未上线（随站点） | 数据供页面读取；不含 GT | `scripts/validate_leaderboard.py` 通过，未发现内部路径泄露 |

**结论：** 站点与工具包仓库目前均不能被外部检索系统访问；这是当前最优先的 P0 阻断项，需要 GitHub 端人工操作，无法用本地代码修复。

### A.2 搜索与索引现状（实际检查摘要）

- **arXiv**：`2612.20864` 存在且元数据完整；标题、9 位作者顺序、提交日期、摘要、PDF 链接与站点一致；无 Comments、Journal reference、DOI 字段（DOI 显示 pending registration）；分类为 `cs.CV`（primary）+ `cs.AI`。
- **Bing**：品牌查询 `EgoHOIR`、`EgoHOIR benchmark`、`EgoHOIR paper`、`EgoHOIR GitHub`、`EgoHOIR arXiv` 的 Top 1 均为 arXiv 摘要页。非品牌查询返回与检索词明显不相关的结果（如 3D 模型网站、招聘站点等），且未出现 EgoHOIR；这更像自动化访问/地域缓存异常，不能作为稳定基线。
- **Google Search**：自动抓取返回 JS 重定向/验证页，无法获得可解析结果。
- **Google Scholar**：自动访问返回 “Verifying your request...” 人机验证页，无法确认收录。
- **Semantic Scholar**：API 查询 `https://api.semanticscholar.org/graph/v1/paper/arXiv:2612.20864` 首次 429，重试返回 `Paper with id arXiv:2612.20864 not found`。
- **OpenAlex**：DOI 查询 Not Found；标题搜索 `EgoHOIR` 的 `meta.count = 0`。
- **Hugging Face Papers**：`/api/papers/2612.20864` 返回 404；返回信息说明需要至少一个 model/dataset/Space README 引用该 arXiv URL 才会生成论文页。
- **alphaXiv**：`https://www.alphaxiv.org/abs/2612.20864` 返回 200，页面 `<title>` 为正确论文标题。
- **CatalyzeX**：`https://www.catalyzex.com/paper/arxiv:2612.20864` 返回 403（Cloudflare 验证页），自动抓取无法确认。
- **GitHub Search / API**：org `EgoHOIR` 返回 200；`/users/EgoHOIR/repos` 返回空数组；`/repos/EgoHOIR/EgoHOIR` 返回 404。

### A.3 已有 SEO 基础与当前改动

- 站点是无构建步骤的纯静态站点；核心英文学术内容位于初始 HTML，不依赖客户端渲染即可读到大部分内容。
- 首页原有 title、description、语义化 heading、正文和部分图片 alt；本轮在这些基础上补全技术性 SEO 元数据。
- 站点原有页眉/导航由 `assets/site.js` 在客户端注入（未改）；`data-i18n` 提供中英文切换，初始 HTML 为英文。
- 本轮**已实施（非内容改动）**：canonical、Open Graph/Twitter Card、favicon、robots.txt、sitemap.xml；首页 Google Scholar `citation_*` 与 JSON-LD（`WebSite`、`ScholarlyArticle`、`SoftwareSourceCode`）；子页面 meta description；重定向页 `noindex, follow`；核心图片 alt 文本；工具包 README/CITATION.cff 的论文引用元数据。
- 本轮**未实施（因要求不改内容）**：首页正文文字修改、Benchmark 页新增 Datasets/Input Settings/Comparison/FAQ 等正文区块。这些仅作为后续可选建议记录在 B 节，需另行授权后再做。

### A.4 当前主要问题（概览）

1. **P0**：Homepage 与工具包仓库当前均为 404，公开资源不可访问、不可索引。
2. **P0（已修复）**：首页原句 “Relative hand–object pose, separation, and penetration.” 与论文交互指标不完全一致；已按明确授权仅修正这一句为 “Relative hand–object displacement and separation.”。
3. **P0（已修复）**：缺 robots.txt、sitemap.xml、有效 favicon、canonical；子页面缺 meta description。
4. **P1（已修复）**：缺学术 citation 元数据与结构化数据；图片 alt 过于简略；工具包 README/CITATION.cff 缺正式论文引用信息。
5. **P1/P2（未实施，内容类）**：初始 HTML 缺各数据集规模/输入设置差异/基准对比/FAQ 文字；如需补充属于内容修改，本轮未做。
6. **P2（残留）**：页眉导航为 JS 注入；OG 图片直接使用 teaser.jpg/method.jpg，非标准 1200×630；arXiv 无项目链接/无 `cs.RO` cross-list；外部平台尚未收录/提交。

---

## B. 问题清单

### P0：必须优先解决

#### P0-1. Homepage 当前不可公开访问

- **Priority**：P0
- **Problem**：`https://egohoir.github.io/` 返回 HTTP 404，站点尚未部署或 GitHub Pages 未启用。
- **Evidence**：`curl -I https://egohoir.github.io/` → HTTP 404（2026-12-15 13:50 UTC）；本地 `origin` 为 `git@github.com:EgoHOIR/EgoHOIR.github.io.git`。
- **Impact**：所有搜索引擎、学术平台和用户无法抓取/访问 Homepage；新增 metadata、robots、sitemap 在部署前不会生效。
- **Affected files**：无（仓库/Pages 配置）。
- **Proposed solution**：公开仓库并在 GitHub Settings → Pages 启用 `main` 分支根目录部署（保留 `.nojekyll`），部署后验证 `/`、`/robots.txt`、`/sitemap.xml` 均 200。需管理员授权，本轮未执行。

#### P0-2. 工具包 GitHub 仓库及被站点引用的链接当前 404

- **Priority**：P0
- **Problem**：站点的 GitHub/Get started/Submit 打包说明/数据集重定向均指向 `https://github.com/EgoHOIR/EgoHOIR`，但该仓库当前 404；GitHub org 存在，公开仓库列表为空。
- **Evidence**：`GET /api.github.com/repos/EgoHOIR/EgoHOIR` → 404；`GET /api.github.com/orgs/EgoHOIR` → 200；`GET /api.github.com/users/EgoHOIR/repos` → `[]`。
- **Impact**：站点上线后出现 broken links；工具包 README、CITATION.cff、数据集文档无法被检索或访问。
- **Affected files**：`index.html`、`submit.html`、`datasets.html`、`data/benchmark_registry.json`；远端仓库。
- **Proposed solution**：确认公开边界后公开本地工具包仓库，并填写 Description、Homepage、Topics；不公开 GT、内部评测记录等。本轮未 push。

#### P0-3. 首页交互指标表述与正式论文不一致（已修正）

- **Priority**：P0
- **Problem**：首页 “What the benchmark measures” 的 Interaction 文案原为 “Relative hand–object pose, separation, and penetration.”，但论文定义的交互指标只有相对位移 `D_HO,V` 与相对距离 `D_HO,L`，没有 penetration 指标。
- **Evidence**：`index.html` 原 Interaction 段落；论文 Sec. 3.3 Eq. 6–7、Table 2、Appendix B.2。
- **Impact**：可能让读者误以为存在穿透评估维度，属于指标表述不一致/扩张。
- **Affected files**：`index.html`。
- **Status / Proposed solution**：**已按明确授权修正**为 “Relative hand–object displacement and separation.”（中文：“手–物相对位移与分离。”）。仅修改这一句，未改其他正文内容。

#### P0-4. 缺少 robots.txt、sitemap.xml、有效 favicon 和 canonical URL

- **Priority**：P0
- **Problem**：站点原无 robots.txt、无 sitemap.xml；favicon 为空 `data:,`；无 canonical。
- **Evidence**：原仓库根目录与各 HTML `<head>`。
- **Impact**：搜索引擎无法通过 sitemap 发现全部规范页；重定向页可能被视为重复/软 404；社交预览和图标缺失。
- **Affected files**：新增 `robots.txt`、`sitemap.xml`、`assets/favicon.svg`；修改规范页与重定向页 `<head>`。
- **Status / Proposed solution**：**已修复**。`robots.txt` 允许全部爬虫并声明 sitemap（未改变 AI 训练爬虫政策）；`sitemap.xml` 列出 5 个规范页；5 页均加 canonical 与 SVG favicon；重定向页加 `noindex, follow` 与目标 canonical。

#### P0-5. 子页面缺少 meta description

- **Priority**：P0
- **Problem**：`benchmark.html`、`leaderboard.html`、`submit.html`、`qualitative.html` 原无 meta description。
- **Evidence**：原各页面 `<head>`。
- **Impact**：搜索结果摘要可能不准确或缺少关键术语。
- **Affected files**：上述 4 页。
- **Status / Proposed solution**：**已修复**。每页补充独立、准确的 description（约 155–184 字符）及 OG/Twitter 元数据；未改正文。

#### P0-6. 工具包 README 与 CITATION.cff 缺少正式论文信息

- **Priority**：P0（项目身份一致性）
- **Problem**：工具包 README 标题为 `egohoir-eval`，正文无正式论文标题、arXiv ID、项目主页链接、论文 BibTeX；`CITATION.cff` 仅记录软件标题与单一作者，无 `preferred-citation`/完整作者顺序/arXiv 标识。
- **Evidence**：原 `../../EgoHOIR/README.md`、`README_cn.md`、`CITATION.cff`。
- **Impact**：GitHub 仓库无法帮助研究者定位论文；机器可读引用与 arXiv 记录不一致。
- **Affected files**：`../../EgoHOIR/README.md`、`README_cn.md`、`CITATION.cff`。
- **Status / Proposed solution**：**已修复引用元数据**：README 顶部加入正式标题、arXiv/项目主页/基准页链接与 badges；文末加入论文 BibTeX；`CITATION.cff` 补齐 9 位作者顺序、单位、keywords、url/repository-code、arXiv URL identifier 与 `preferred-citation`（未填未分配 DOI）。保持原有命令、协议与正文技术说明不变。

#### P0-7. 站点与工具包对提交渠道表述不一致（未修改）

- **Priority**：P0（信息一致性）
- **Problem**：站点 `data/benchmark_registry.json` 两条正式赛道 `release_status: open`、`submission_enabled: true`，Submit 页会展示表单；工具包 README 仍写 “The submission channel is opened by the organizers; no address is claimed here until it exists”。
- **Evidence**：`data/benchmark_registry.json`、`submit.html` 脚本、`EgoHOIR/README.md:298-299`、`README_cn.md:245-246`。
- **Impact**：不同公开资源对是否可以提交评测给出矛盾信号。
- **Affected files**：`../../EgoHOIR/README.md`、`README_cn.md`。
- **Status / Proposed solution**：**本轮曾修改后又按要求回退到原文，未实施。** 后续建议确认站点发布状态后，再决定是否对齐 README 文案（或同步调整 registry），避免在未公开仓库前声称表单地址。

### P1：高价值优化

#### P1-1. 缺少学术 citation 元数据与 Schema.org 结构化数据

- **Priority**：P1
- **Problem**：首页原无 Google Scholar `citation_*`，无 Schema.org 结构化数据。
- **Evidence**：原 `index.html` `<head>`。
- **Impact**：学术搜索与 AI 检索难以把项目主页与 arXiv 记录关联。
- **Affected files**：`index.html`。
- **Status / Proposed solution**：**已修复**（只加 head 元数据，不改正文）：
  - `citation_title`（与 arXiv 一致）
  - 9 个 `citation_author`（顺序一致）
  - `citation_publication_date` = `2026/12/13`
  - `citation_pdf_url` = `https://arxiv.org/pdf/2612.20864`
  - `citation_arxiv_id` = `2612.20864`
  - JSON-LD：`WebSite`、`ScholarlyArticle`（标题、作者与单位、日期、arXiv 标识、摘要概述、图片、关键词）、`SoftwareSourceCode`（egohoir-eval、代码仓库、Python、MIT）
  - 未添加 `citation_doi`（pending registration，未分配 DOI）、未添加 `Dataset` 下载声明、未添加会议/期刊信息。

#### P1-2. 核心图片 alt text 过于简略

- **Priority**：P1
- **Problem**：Teaser 与 pipeline 图原 alt 文本过短，无法说明图片传达的任务/评测信息。
- **Evidence**：原 `index.html`、`benchmark.html` 的 `img` 标签。
- **Impact**：图片搜索与无障碍阅读无法获取图中信息。
- **Affected files**：`index.html`（teaser、method 图）、`benchmark.html`（method 图）。
- **Status / Proposed solution**：**已修复**（仅修改 alt 属性，不改变可见内容/布局）：描述输入（RGB + 物体名）、输出（21 手部关节、物体网格、逐帧位姿）、评测流程（尺度对齐 + ICP、几何门控、手/物/交互评分）及 522 片段四数据集概览。

#### P1-3. 关键学术信息在初始 HTML 中不完整（内容类，未实施）

- **Priority**：P1（如果允许改内容）
- **Problem**：首页数据集段落未列出各数据集名称/片段数；Benchmark 页未在正文中区分主端到端设置与 object-grounded 诊断，也缺少数据集规模/输入协议文字表格。
- **Evidence**：论文 Sec. 3.1–3.2、Table S5、工具包 `docs/datasets.md`；站点原有内容未列这些细节。
- **Impact**：不含 JS 的抓取器/AI 检索可能无法从初始 HTML 获取完整数据规模与输入协议差异。
- **Affected files**：`index.html`、`benchmark.html`（如获授权）。
- **Status / Proposed solution**：**未实施（按不改内容要求已回退）。** 若后续允许内容补充，建议仅在 `benchmark.html` 增加简洁 Datasets 表与 Task/Input Settings 说明（HOT3D 281/HOI4D 133/H2O 60/FPHA 48，共 522 clips、75,391 frames；e2e 仅 RGB+object name，无 mask/depth/内参/GT 模型；og 为诊断设置）。需作者确认后再做。

#### P1-4. 缺少与现有基准的 HTML 对比和 FAQ（内容类，未实施）

- **Priority**：P2（内容类）
- **Problem**：论文 Appendix A Table S1 与常见问题只存在于 PDF/非 HTML 形式；站点无对应 HTML 文本。
- **Evidence**：论文 Table S1；原 `benchmark.html` 无对比表/FAQ。
- **Impact**：AI 搜索/研究者难以从公开 HTML 直接获得“与现有 benchmark 区别”的可验证信息。
- **Affected files**：`benchmark.html`（如获授权）。
- **Status / Proposed solution**：**未实施（按不改内容要求已回退）。** 若后续授权，可按论文 Table S1 逐格转换对比表并添加简洁 FAQ（明确不是下游策略 benchmark、是否需要 CAD、输入协议等），不改论文任务定义与指标。

#### P1-5. Recovery / Reconstruction 术语桥接（仅元数据层面保留）

- **Priority**：P1（仅非内容层面）
- **Problem**：论文正式任务使用 “Recovery”，研究者检索也常用 “reconstruction”。
- **Evidence**：arXiv 标题/摘要；站点原正文主要使用 recovery。
- **Impact**：使用 reconstruction 检索的研究者可能更难命中项目主页。
- **Affected files**：`index.html`（meta description），正文未改。
- **Status / Proposed solution**：**正文未修改。** 仅在首页 meta description 中采用 “3D hand–object interaction recovery and reconstruction from egocentric RGB video” 表述（元数据，不改变页面可见内容）；正式任务名仍为 recovery。首页正文中的重建语义桥接已按要求回退。

#### P1-6. 工具包 README 与 `CITATION.cff` 引用信息

- **Priority**：P1
- **Problem**：工具包 README 无完整论文引用；CITATION.cff 原本仅列单一作者。
- **Evidence**：原 `CITATION.cff`。
- **Impact**：GitHub “Cite this repository” 与第三方引用工具生成不完整记录。
- **Affected files**：`../../EgoHOIR/CITATION.cff`、`README.md`、`README_cn.md`。
- **Status / Proposed solution**：**已修复**；YAML 解析与本地相对链接检查通过。未填写 DOI。

### P2：可选优化 / 残留项

#### P2-1. 页眉导航由 JS 注入，初始 HTML 没有导航链接

- **Priority**：P2
- **Problem**：`assets/site.js` 的 `chrome.mount()` 用 `innerHTML` 注入导航；虽然首页正文已有部分页面链接，但 Submit 等导航链接只在 JS 执行后存在。
- **Evidence**：各页 `<header id="site-header"></header>` 为空；`assets/site.js`。
- **Impact**：不执行 JS 的抓取器看不到统一导航；主流搜索引擎通常执行 JS，影响有限。
- **Affected files**：`assets/site.js` 调用页（本轮未改，控制范围）。
- **Proposed solution**：后续可加 `<noscript>` 静态导航或改为静态导航 + JS 绑定事件；属于结构改动，需单独评估视觉回归。

#### P2-2. 社交预览图比例非标准 1200×630

- **Priority**：P2
- **Problem**：OG/Twitter 图片使用 `teaser.jpg`（1800×686，约 2.62:1）或 `method.jpg`（1800×571），`summary_large_image` 下可能裁切。
- **Evidence**：`file paper_media/teaser.jpg paper_media/method.jpg`。
- **Impact**：社交预览可能被裁切，但不影响搜索索引。
- **Affected files**：可新增专用 1200×630 图片（本轮未新增媒体资产）。
- **Proposed solution**：后续从现有 teaser 生成 1200×630 预览图并替换 `og:image`/`twitter:image`。

#### P2-3. 项目主页与 arXiv 记录尚未双向链接完整

- **Priority**：P2
- **Problem**：arXiv 摘要页无项目主页/代码链接（无 Comments 字段）；站点已链接 arXiv 与（待公开的）GitHub。
- **Evidence**：arXiv abs 元数据；`index.html` 的 arXiv 按钮/引用块。
- **Impact**：从 arXiv 到项目主页/工具包路径缺失。
- **Affected files**：arXiv 端（需作者操作）。
- **Proposed solution**：作者后续可在 arXiv metadata/comments 或项目链接位置补充主页；是否发新版本由作者按 arXiv 规则与宣传节奏决定，本轮不修改。

#### P2-4. arXiv 分类覆盖

- **Priority**：P2
- **Problem**：当前 `cs.CV`（primary）+ `cs.AI`；论文面向机器人学习/real-to-sim 群体，但 `cs.RO` 研究者可能不会在默认分类列表发现。
- **Evidence**：arXiv Subjects；摘要/引言/结论多次强调 dexterous robot learning、real-to-sim。
- **Impact**：可能降低机器人/具身智能社区通过分类浏览发现论文的概率。
- **Affected files**：arXiv 端。
- **Proposed solution**：建议作者考虑 `cs.RO` cross-list（需符合 arXiv cross-list/endorsement 规则）；属学术判断，本轮未执行，也不建议仅为曝光重复发版本。

#### P2-5. 外部 Awesome Lists / 聚合平台尚未提交

- **Priority**：P2
- **Problem**：EgoHOIR 尚未出现在相关 awesome lists、Hugging Face Papers、CatalyzeX 等入口（详见 E 节）。
- **Evidence**：平台实际查询结果见 E 节。
- **Impact**：降低社区列表与聚合平台发现概率。
- **Affected files**：无（外部平台）。
- **Proposed solution**：见 E 节候选列表与人工步骤；未自动创建 PR 或发布内容。

---

## C. 优化内容（最终保留的非内容改动）

### C.1 站点仓库（`/home/user/ws/ego_code/repositories/combined/web/EgoHOIR.github.io`）

| 文件 | 保留的改动（非页面内容） | 说明 |
|---|---|---|
| `index.html` | `<head>`：新 title、meta description、canonical、favicon、OG/Twitter、`citation_*`、JSON-LD（WebSite/ScholarlyArticle/SoftwareSourceCode）；两张主图 alt 文本详细化 | 正文除按授权修正的 Interaction 一句（penetration → displacement and separation）外，其余全部保持修改前内容 |
| `benchmark.html` | `<head>`：title、meta description、canonical、favicon、OG/Twitter；pipeline 图 alt 文本详细化 | **页面正文与原有区块完全未改**；原 Representation/Metrics/Score 等全部保留 |
| `leaderboard.html` | `<head>`：title、meta description、canonical、favicon、OG/Twitter | 正文、数据逻辑未改 |
| `submit.html` | `<head>`：title、meta description、canonical、favicon、OG/Twitter | 正文、表单逻辑未改 |
| `qualitative.html` | `<head>`：title、meta description、canonical、favicon、OG/Twitter | 正文、媒体浏览未改 |
| `datasets.html`、`downloads.html`、`method.html`、`hot3d-home.html`、`hot3d-home-recovered.html`、`hot3d-leaderboard.html` | `<head>` 增加 `noindex, follow` 与目标 canonical | 可见跳转内容未改 |
| `robots.txt` | 新增：`User-agent: * / Allow: /` + sitemap | 不改动 AI 训练爬虫策略 |
| `sitemap.xml` | 新增：5 个规范页面 URL | `/`、`/benchmark.html`、`/leaderboard.html`、`/submit.html`、`/qualitative.html` |
| `assets/favicon.svg` | 新增：简单品牌 monogram SVG（深色圆角方块 + E） | 替换原空 `data:,` favicon |
| `README.md` | 补充 `robots.txt`/`sitemap.xml`/favicon 布局行与 “Discovery metadata” 维护说明 | 站点仓库文档；不涉及公开页面内容 |

### C.2 工具包仓库（`/home/user/ws/ego_code/repositories/combined/EgoHOIR`）

| 文件 | 保留的改动 | 说明 |
|---|---|---|
| `README.md` | 顶部加入正式论文标题、arXiv/项目主页/基准页链接与 badges；文末加入论文 BibTeX 与 CITATION.cff 指引入口 | 原有命令、协议和正文技术说明未改；提交渠道原句已回退 |
| `README_cn.md` | 与英文 README 同步的论文标题/链接/badges 与 BibTeX | 同上 |
| `CITATION.cff` | 保持软件条目，补齐 9 位作者与单位、keywords、url/repository-code、arXiv URL identifier、`preferred-citation`（论文标题、9 位作者、year 2026、arXiv URL） | 未填未分配 DOI；YAML 解析通过 |

### C.3 明确回退/未修改的内容

- **已回退**：`index.html` 的 Why 段落、数据集数量段落、Interaction 文案；`benchmark.html` 曾新增的 Task and Input Settings、Datasets、Comparison、FAQ 四个区块及对应局部 CSS；工具包 README 的提交渠道文案。
- **保持未动**：论文标题/作者/实验数值/指标定义/数据协议/评测逻辑/leaderboard 数据/registry；站点原有视觉布局；首页 TL;DR、Findings、Authors、Citation BibTeX；其余页面正文。
- **未执行**：commit、push、部署、外部 PR/Issue/邮件/社交发布、arXiv 修改。

---

## D. 学术语义检查

### D.1 保留的表述（仅元数据/alt，不改可见内容）

| 表述 | 使用位置 | 论文依据 | 判定 |
|---|---|---|---|
| EgoHOIR: A Benchmark for Hand-Object Interaction Recovery from Egocentric Video | citation_title、JSON-LD、BibTeX、CITATION.cff | arXiv 标题 | 完全一致 |
| system-level benchmark; complete hand-object interaction recovery from egocentric RGB video | 首页 meta/OG/Twitter、JSON-LD | arXiv Abstract | 与论文原口径一致 |
| 3D hand–object interaction recovery and reconstruction | 首页 meta description（仅元数据；页面正文未改） | arXiv 标题/摘要/正文；reconstruction 作为检索桥接 | 未改变正式任务名 recovery；不涉及页面内容 |
| 21-joint hand pose; object geometry and motion; spatial relationships; availability of valid outputs | 首页 JSON-LD description、FAQ 未添加 | arXiv Abstract、Sec. 3.3 | 准确，未新增指标 |
| 522 clips from four public datasets | 首页 JSON-LD description | 论文 Sec. 3.2、Table S5 | 一致 |
| real-to-sim robot learning | 首页 meta description | 论文 Abstract/Intro/Appendix A | 应用背景；未把 EgoHOIR 说成策略 benchmark |
| 9 位作者与单位、日期 2026-12-13、arXiv:2612.20864 | citation_*、JSON-LD、BibTeX、CITATION.cff | arXiv 元数据 | 完全一致 |
| 图片 alt 中的输入/输出/ICP/门控/评分描述 | index/benchmark 图片 alt | 论文 Figure 1/2、Sec. 3.3 | 与图示一致，未新增 claim |

### D.2 明确未做/未使用

- **未修改正文**，因此未新增任何页面内容 claim；未添加 FAQ/对比表/数据集表正文。
- 未生成 DOI；未写会议/期刊名称、投稿状态、审稿信息、录用信息。
- 未将 benchmark 描述为可直接从站点下载的数据集；未公开 GT、内部评测数据/路径。
- 未将 EgoHOIR 描述为 Robot policy benchmark、Robot manipulation success benchmark、Human-to-robot retargeting benchmark 或 Physical simulation benchmark。
- **已修正**：首页 Interaction 原句中的 “penetration”（论文没有该指标）已按明确授权替换为 “Relative hand–object displacement and separation.”。

### D.3 与 arXiv 正式记录一致性核对

| 项目 | arXiv 记录 | 站点/工具包元数据 | 结果 |
|---|---|---|---|
| 标题 | EgoHOIR: A Benchmark for Hand-Object Interaction Recovery from Egocentric Video | citation_title/JSON-LD/BibTeX/CITATION.cff 均一致；页面 title 使用短标题，正文标题不变 | 一致 |
| 作者顺序（9 位） | Wu, Junzhe; Yu, Mingrui; Tan, Tiao; Li, Zheng; Sun, Jiaqi; Chen, Bokui; Zuo, Xingxing; Cui, Hanqing; Jia, Yufei | 站点作者区、BibTeX、JSON-LD、citation_author、CITATION.cff 顺序一致 | 一致 |
| 日期 | 2026-12-13（v1） | citation_publication_date 2026/12/13；JSON-LD datePublished 2026-12-13 | 一致 |
| arXiv ID / PDF | 2612.20864 / https://arxiv.org/pdf/2612.20864 | 站点链接、citation_arxiv_id、citation_pdf_url、BibTeX、CITATION.cff | 一致 |
| 数据规模 | 522 clips；HOT3D 281 / HOI4D 133 / H2O 60 / FPHA 48；75,391 frames | 仅出现在 JSON-LD description 的 “522 clips from four public datasets”；正文未改 | 无冲突 |
| 指标与阈值 | MPJPE_glob, MPJPE_rr, D_N, D_V, D_L, D_HO,V, D_HO,L；300/100/450/200/50/400/350 mm | 原 benchmark 页表格未改；首页 Interaction 已修正为 displacement and separation | 一致 |
| DOI/会议 | 无正式 DOI，无会议信息 | 未生成 DOI/会议信息 | 未伪造 |

---

## E. 外部平台检查

检查时间：2026-12-15 约 13:50–13:56 UTC。搜索引擎结果受地域、缓存、个性化、反爬验证影响；以下仅记录本次实际响应。

### E.1 平台收录状态

| 平台 | 实际查询 URL | 时间 (UTC) | 检查结果 | 状态 | 下一步操作 | 登录/人工确认 |
|---|---|---|---|---|---|---|
| arXiv | https://arxiv.org/abs/2612.20864 、https://export.arxiv.org/api/query?id_list=2612.20864 | 13:50 | 200；标题/9 作者/摘要/日期/分类/PDF 正确；Subjects: cs.CV primary, cs.AI；无 Comments/Journal ref；DOI pending | 已收录 | 无需补收录；作者可评估补项目主页与 `cs.RO` cross-list | 修改 metadata 需作者登录 |
| Google Search | https://www.google.com/search?q=EgoHOIR+benchmark 等 | 13:51 | 返回 JS 重定向/验证页，无可解析结果 | 无法验证 | 部署后用 Search Console 提交 sitemap，人工查询 | Search Console 需 Google 账号 |
| Bing | https://www.bing.com/search?q=EgoHOIR（品牌）；及非品牌查询 | 13:51–13:56 | 品牌词 Top 1 为 arXiv 摘要页；非品牌词返回明显无关结果且无 EgoHOIR（自动化/地域异常，不能作为稳定基线） | 品牌词已检索到 arXiv；非品牌基线不可靠 | 部署后配置 Bing Webmaster Tools 并人工记录稳定基线 | Bing Webmaster 需账号 |
| Google Scholar | https://scholar.google.com/scholar?q=%22EgoHOIR%22 | 13:51 | “Verifying your request...” 验证页 | 无法验证 | 等待索引，人工浏览器检查论文/作者归属；不伪造 citation/DOI | 人工浏览/可能需账号 |
| Semantic Scholar | https://api.semanticscholar.org/graph/v1/paper/arXiv:2612.20864?fields=title,authors,year,externalIds,url,venue,publicationDate | 13:51 | 首次 429；重试 `Paper with id arXiv:2612.20864 not found` | 尚未收录 | 1–2 周后复查；仍缺失则通过其页面/API 反馈或认领 | 认领/反馈需账号 |
| OpenAlex | https://api.openalex.org/works/https://doi.org/10.48550/arXiv.2612.20864 ；https://api.openalex.org/works?search=EgoHOIR | 13:51 | DOI Not Found；标题搜索 count 0 | 尚未收录 | 等待索引；持续缺失则走 OpenAlex 更新渠道 | 查询无需登录；修正需人工流程 |
| Hugging Face Papers | https://huggingface.co/papers/2612.20864 、https://huggingface.co/api/papers/2612.20864 | 13:51 | 404；API 说明需要至少一个 model/dataset/Space README 引用该 arXiv URL | 尚未收录 | 有真实 HF 资产时在 README 引用 arXiv URL；由 HF 账号提交/认领 | 需要 HF 账号/人工 |
| alphaXiv | https://www.alphaxiv.org/abs/2612.20864 | 13:51 | 200；`<title>` 含正确论文标题 | 已收录 | 可用账号补充项目/代码链接或认领（如支持） | 认领/编辑需账号 |
| CatalyzeX | https://www.catalyzex.com/paper/arxiv:2612.20864 | 13:51 | 403（Cloudflare 验证页） | 无法验证 | 公开部署后人工浏览器检查；按平台流程关联代码/项目页 | 需要人工 |
| GitHub Search / API | https://api.github.com/orgs/EgoHOIR 、https://api.github.com/repos/EgoHOIR/EgoHOIR 、https://api.github.com/users/EgoHOIR/repos | 13:50 | org 200；repos 空数组；仓库 404 | 尚未公开 | 公开工具包/站点仓库；设置 Description/Homepage/Topics；验证 GitHub 搜索 | 需管理员 |

### E.2 arXiv 分类专项检查

- 当前：`cs.CV`（primary）+ `cs.AI`。
- **建议**：`cs.RO` cross-list 具有学术依据（real-to-sim、dexterous robot learning、评测基准），可帮助机器人群体发现；需符合 arXiv cross-list/endorsement 规则，属作者决定。**本轮未修改分类，不建议仅为曝光重复发版本。**
- arXiv 摘要页当前无项目主页链接；作者后续可按 arXiv 规则在 metadata/comments 中补充，是否新版本由作者结合评审/宣传政策决定。

### E.3 Awesome Lists / 社区入口候选（未提交）

这些仓库通过 GitHub Search API 于 2026-12-15 查询确认存在且近期有更新；是否收录需按各自贡献规范与维护者判断。**本轮未创建任何 PR、Issue 或外部页面。**

| 候选仓库 | 相关性 | 维护信号（API 查询） | 贡献规范检查 | 建议动作 |
|---|---|---|---|---|
| [Sid2697/awesome-egocentric-vision](https://github.com/Sid2697/awesome-egocentric-vision) | 第一人称视觉/数据集/benchmark | 353 stars，updated 2026-12-11，未归档 | README 含 `## Contribute` | 仓库/主页公开后按贡献格式提交 PR |
| [player0718/awesome-ego-video-datasets](https://github.com/player0718/awesome-ego-video-datasets) | 第一人称视频数据集/benchmark | 243 stars，updated 2026-12-14，未归档 | README 含 `## 🤝 Contributing` | 适合提交；提供论文+项目页+数据获取说明 |
| [Zhenhao-Zhang/awesome-hand-object-interaction-learning](https://github.com/Zhenhao-Zhang/awesome-hand-object-interaction-learning) | 手–物交互学习 | 26 stars，updated 2026-11-03，未归档 | 有 PR 相关说明，需读具体格式 | 主页/论文稳定后按格式提交 |
| [faccoco/awesome-hand-object-interaction](https://github.com/faccoco/awesome-hand-object-interaction) | 3D HOI reconstruction 论文/数据/benchmark | 1 star，updated 2026-06-29，未归档 | README 含 `## Contributing` | 高度贴合但维护活跃度低；先人工确认 |
| [yuechen0614/Awesome-work-on-Hand-Object-Interaction](https://github.com/yuechen0614/Awesome-work-on-Hand-Object-Interaction) | HOI synthesis/reconstruction | 5 stars，updated 2026-04-08，未归档 | README 较短，有 PR 相关说明 | 相关但规模小；非优先 |
| [chang-xinhai/Awesome-Dexterous-Manipulation](https://github.com/chang-xinhai/Awesome-Dexterous-Manipulation) | 灵巧操作/机器人学习 | 40 stars，updated 2026-12-07，未归档 | README 含 Contribut 章节 | 偏机器人操作；与 human video→robot learning 相关时可提交，勿错标为策略 benchmark |
| [sun254667/Awesome-Real2Sim2Real](https://github.com/sun254667/Awesome-Real2Sim2Real) | Real-to-Sim / Sim-to-Real | 110 stars，updated 2026-12-15，未归档 | README 有 PR 相关说明 | 贴合 real-to-sim 定位；需明确是恢复评测基准而非策略/仿真器 benchmark |

> 正式提交前应逐个人工阅读贡献指南和目标条目格式。

---

## F. 验证结果（回退后重新检查）

### F.1 构建结果

- 站点为静态站点，无构建命令；本地 `python3 -m http.server` 检查：
  - `/`、`/benchmark.html`、`/leaderboard.html`、`/submit.html`、`/qualitative.html`、`/robots.txt`、`/sitemap.xml` 均 **200**。
- `python3 scripts/validate_leaderboard.py`：**182 checks, 0 failed — ALL CHECKS PASSED**；无内部 home 路径泄露。
- 工具包仅文档/引用元数据变更，未改代码逻辑。

### F.2 HTML metadata 验证

- 5 个规范页面均有 title、meta description、canonical、favicon、Open Graph/Twitter Card。
- 首页 `citation_title` 1 条、`citation_author` 9 条（顺序与 arXiv 一致）、`citation_publication_date` 2026/12/13、`citation_pdf_url` 正确、`citation_arxiv_id` 2612.20864。
- JSON-LD `json.loads` 通过：`WebSite`、`ScholarlyArticle`、`SoftwareSourceCode`。
- `sitemap.xml` XML 解析通过（5 个 URL）；`robots.txt` 允许抓取并声明 sitemap。
- 重定向页均有 `noindex, follow` + 目标 canonical。
- Python HTMLParser 检查：无未闭合标签/结构错误；规范页面无重复 `id`（本轮检查通过）。

### F.3 链接验证

- 站点规范页本地 `href`/`src` 均指向存在文件（忽略 JS 模板字符串）。
- 外部官方链接检查：
  - arXiv abs/pdf → 200
  - HOT3D / HOI4D / H2O / FPHA 官方页 → 200
  - `https://github.com/EgoHOIR/EgoHOIR` → **404（已知未公开）**
  - `https://egohoir.github.io/` → **404（已知未上线）**
- 工具包 README 本地相对链接存在；`CITATION.cff` YAML 解析通过。

### F.4 Indexability 检查

- 初始 HTML 不依赖 JS 即可读到首页标题/副标题/TLDR/Why/方法/发现/作者/引用；benchmark 页原有公式、指标、评分内容完整保留（已回退后验证四个 `<section>` 均存在）；leaderboard 页面骨架与静态文字存在。
- 规范页无意外 `noindex`；仅 legacy 重定向页设为 `noindex, follow`。
- robots/sitemap 已就绪，但站点部署前无法被爬虫实际访问。

### F.5 Visual regression check

- 回退后检查静态 HTML 结构与本地页面响应正常；新增内容区块已全部移除，页面恢复为本轮前的正文和布局（保留原有 CSS 与组件）。
- 此前截图验证确认 head/元数据改动不影响视觉；回退后未引入新布局或样式（benchmark 新增局部 CSS 已删除）。

### F.6 学术内容一致性

- 逐项核对 arXiv abs 页/PDF：标题、9 位作者顺序、日期、arXiv ID、PDF URL 与站点的 citation/BibTeX/CITATION.cff 一致；论文指标与阈值未改。
- **未新增正文内容**；未新增论文不支持的 claim；未伪造 DOI/会议/投稿状态。
- **已修正**：首页 Interaction 文案已由 `"Relative hand–object pose, separation, and penetration."` 改为 `"Relative hand–object displacement and separation."`，与论文的 `D_HO,V` / `D_HO,L` 指标一致；除这一句外未改其他正文内容。

### F.7 隐私、匿名与宣传合规检查

- 未公开 GT 几何、mask、内参、深度、评测内部记录或未发布评测服务细节；未把未开放数据标为可下载 Dataset。
- 站点/工具包未出现会议名称、投稿状态、审稿信息、录用状态或匿名评审关联信息。
- 未修改数据协议/评测逻辑；未新增公开页面。
- 未执行 commit/push/deploy、外部 PR/Issue/邮件/社交发布；未改变 AI 训练爬虫 robots 授权策略。
- 目标会议的匿名与宣传政策仍需作者结合投稿安排人工核对；本轮不假设任何会议关联。

---

## G. 后续行动

### G.1 可以立即执行（本地/授权后）

1. 审阅两个仓库 `git diff`，确认仅保留非内容类优化与引用元数据后再 commit/push。
2. 首页 “penetration” 文案已按授权单独修正（P0-3）；commit 前确认 diff 仅包含这一句及既有非内容优化。
3. 若期望进一步补充 Datasets/Input Settings/Comparison/FAQ 文字，需明确授权“允许内容新增”后再实施；否则保持现状。
4. 可选：`<noscript>` 静态导航、1200×630 专用社交预览图。

### G.2 Homepage 部署后执行

1. 公开 `EgoHOIR/EgoHOIR.github.io`，GitHub Pages 启用 `main` 根目录（保留 `.nojekyll`）。
2. 验证 `https://egohoir.github.io/`、5 个规范页、`/robots.txt`、`/sitemap.xml`、`/assets/favicon.svg` 均 200 + HTTPS；view-source 检查初始 HTML 元数据/正文。
3. Schema.org Validator / Rich Results 测试 JSON-LD；社交调试器检查 OG/Twitter 预览。
4. Google Search Console（URL-prefix `https://egohoir.github.io/`）：站点验证 → 提交 sitemap → URL Inspection → 观察 indexing / impressions / clicks / 非品牌查询。
5. Bing Webmaster Tools：验证站点、提交 sitemap、检查索引与关键词报告。
6. 部署后 1–2 周检查 Google Scholar / Semantic Scholar / OpenAlex 收录情况。

### G.3 Benchmark / 工具包正式发布后执行

1. 公开 `EgoHOIR/EgoHOIR`，验证站点 GitHub/Get started/datasets 链接全部 200。
2. GitHub 仓库 Settings：
   - Description：`Public toolkit of the EgoHOIR benchmark for 3D hand-object interaction recovery from egocentric RGB video (arXiv:2612.20864)`
   - Homepage：`https://egohoir.github.io/`
   - Topics（按实际内容选择，最多 20 个）：`egohoir`, `benchmark`, `egocentric-vision`, `hand-object-interaction`, `hand-reconstruction`, `3d-reconstruction`, `object-pose-estimation`, `real-to-sim`, `robot-learning`, `dexterous-manipulation`, `embodied-ai`, `computer-vision`, `evaluation`, `robotics`
3. 确认 `datasets.html` 目标文档与 Submit 页面链接可用；核对 `benchmark_registry.json` 与 README 提交说明是否一致（P0-7）。
4. Hugging Face Papers：如有真实 HF dataset/model/Space，在 README 引用 `https://arxiv.org/abs/2612.20864` 后由 HF 账号提交/认领；不创建虚假资产。
5. alphaXiv：账号检查/补充项目与代码链接；CatalyzeX：人工浏览器检查并按流程关联；Semantic Scholar/OpenAlex：复查，仍缺失则走人工反馈。
6. arXiv：作者评估是否补充项目主页链接、是否申请 `cs.RO` cross-list；遵循 arXiv 规则，不为 SEO 重复发版本。
7. Awesome Lists：按 E 节候选表逐一阅读贡献指南，公开稳定后人工提交合理 PR，不批量/不投递无关列表。

### G.4 论文评审结束后再考虑执行

1. 核对目标会议/期刊匿名、宣传与版本发布政策；评审期间不公开投稿状态。
2. 评审结束后如有录用：更新 venue、pages、正式 DOI 到站点 BibTeX、CITATION.cff、JSON-LD/arXiv 记录；此前继续不填写未分配 DOI。
3. 可更新实验室/机构 Publications 页面正式条目与项目链接。
4. 复盘非品牌检索与 AI 搜索表现，再决定是否需要内容层面的补充（而非新增泛化 SEO 页面）。

### G.5 轻量 Discoverability 基线表

建议站点/仓库公开后，每周用人工浏览器在 Google、Bing 及常用 AI 搜索入口记录；不要高频自动请求绕过搜索引擎限制。

| Date | Engine/AI | Query | EgoHOIR found (Y/N) | Rank (if available) | Found URL | Description accuracy | Notes |
|---|---|---|---|---|---|---|---|
| 2026-12-15 | Bing | EgoHOIR | Y | 1 | https://arxiv.org/abs/2612.20864 | 标题/摘要准确 | 品牌基线；主页尚未上线 |
| 2026-12-15 | Bing | EgoHOIR benchmark / paper / GitHub / arXiv | Y | 1 | https://arxiv.org/abs/2612.20864 | 标题/摘要准确 | 同上 |
| 2026-12-15 | Bing | 3D hand-object reconstruction benchmark | N | — | — | — | 返回结果明显不相关，自动化环境不可靠 |
| 2026-12-15 | Bing | egocentric hand-object interaction benchmark | N | — | — | — | 同上 |
| 2026-12-15 | Bing | CAD-free hand-object reconstruction benchmark | N | — | — | — | 同上 |
| 2026-12-15 | Bing | real-to-sim hand object reconstruction benchmark | N | — | — | — | 同上 |
| 2026-12-15 | Google / Google Scholar | EgoHOIR | 无法验证 | — | — | — | JS/验证页拦截 |
| 2026-12-15 | Semantic Scholar API | arXiv:2612.20864 | N | — | — | — | not found |
| 2026-12-15 | OpenAlex API | EgoHOIR / DOI | N | — | — | — | count 0 / not found |
| 2026-12-15 | Hugging Face Papers API | 2612.20864 | N | — | — | — | 404，缺 HF 资产引用 |
| 2026-12-15 | alphaXiv | 2612.20864 | Y | — | https://www.alphaxiv.org/abs/2612.20864 | 标题准确 | 已可访问 |
| 部署后 | 待填 | 品牌/非品牌词列表 | — | — | — | — | 站点上线后重新记录 |

非品牌关键词建议覆盖：

- Hand object reconstruction benchmark
- Egocentric hand object interaction benchmark
- 3D hand object reconstruction benchmark
- Hand object recovery benchmark
- CAD-free hand object reconstruction benchmark
- System-level HOI reconstruction benchmark
- Real-to-sim reconstruction benchmark
- Human video robot learning benchmark
- Dexterous manipulation human video benchmark

---

## 附：人工操作 Checklist（简洁版）

- [ ] 审阅两个仓库 diff，确认仅保留非内容类改动（本轮未 commit/push）。
- [x] 首页 `penetration` 文案已按授权单独修正；其余正文保持不改（如需内容补充另行确认）。
- [ ] 确认工具包公开边界（无 GT、内部评测记录、内部路径）。
- [ ] 公开 `EgoHOIR/EgoHOIR.github.io`，启用 GitHub Pages（main / root），验证 HTTPS 200。
- [ ] 公开 `EgoHOIR/EgoHOIR`；验证站点所有 GitHub/Get started/datasets 链接 200。
- [ ] 设置工具包仓库 Description、Homepage、Topics。
- [ ] 验证 `https://egohoir.github.io/robots.txt`、`/sitemap.xml`、5 个规范页与 favicon 均 200。
- [ ] Google Search Console：验证站点 → 提交 sitemap → URL Inspection → 观察 indexing / 非品牌查询。
- [ ] Bing Webmaster Tools：验证站点 → 提交 sitemap → 检查索引。
- [ ] Schema.org/Rich Results 测试 JSON-LD；社交调试器检查 OG/Twitter 预览。
- [ ] 人工浏览器确认 Google/Google Scholar 收录（等待 1–2 周）。
- [ ] Hugging Face Papers：有真实 HF 资产时在 README 引用 arXiv URL，并由人工账号提交/认领。
- [ ] alphaXiv：登录后检查/补充项目与代码链接。
- [ ] Semantic Scholar / OpenAlex：1–2 周后复查；仍缺失则走人工反馈。
- [ ] CatalyzeX：人工浏览器检查并按平台流程关联代码/项目页。
- [ ] arXiv：作者评估是否补充项目主页链接与 `cs.RO` cross-list；不因 SEO 重复发版本。
- [ ] 按 Awesome Lists 各自贡献指南，由人工账号提交相关候选条目（不提交无关列表）。
- [ ] 核对目标会议匿名/宣传政策；评审期间不公开投稿状态；结束后再更新 venue/DOI 等正式引用信息。
- [ ] 记录后续 Discoverability 基线（品牌 + 非品牌查询）。
