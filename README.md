# Markdown Reader Comprehensive Rendering Test Corpus

一套面向 **Markdown 阅读器 / 渲染引擎 / 编辑器预览层** 的全景测试文档库，结合了**官方公开标准测试数据集（914+ 规范与回归用例）**以及**针对真实渲染故障高发区手工编排的 21 份专题压力测试文档**，目标覆盖 **95% 以上**的日常、学术、工程、国际化、安全与极端性能渲染场景。

---

## 目录结构

```text
.
├── README.md                                  # 本总索引、覆盖率矩阵与使用指南
├── scripts/
│   ├── fetch_public_datasets.py               # 一键拉取/更新 16 份上游公开标准数据集
│   ├── convert_specs_to_md.py                 # 将 JSON/TXT 规范数据集转为可直接打开的 .md 测试文档
│   └── generate_stress_tests.py               # 生成编码边界、病态解析攻击、布局溢出与大文档压测集
│
├── 01_public_standards/                       # 【公开标准数据集】（直接来自上游官方仓库）
│   ├── commonmark-0.31.2-spec.json            # CommonMark 0.31.2 官方全量 652 条规范测试集（JSON）
│   ├── cmark-gfm-spec.txt                     # GitHub Flavored Markdown 官方完整规范（含扩展）
│   ├── cmark-gfm-extensions.txt               # cmark-gfm 扩展测试集（表格/删除线/自动链接/任务/脚注/TagFilter）
│   ├── cmark-gfm-regression.txt               # GitHub 线上真实历史 Bug 回归测试集
│   ├── cmark-gfm-pathological_tests.py        # GitHub 官方病态输入 / ReDoS 复杂度防退化测试脚本
│   ├── markdown-it-*.txt                      # markdown-it 官方 6 组边界夹具（182 条）
│   ├── cjk-friendly-specification.md          # tats-u/markdown-cjk-friendly 中日韩强调扩展规范
│   ├── cjk-friendly-implementers-tips.md      # CJK 强调起止条件对照矩阵
│   ├── mxstbr-TEST.md                         # 社区经典通用测试文档
│   ├── adamschwartz-github-markdown-kitchen-sink.md # GitHub 经典 Kitchen Sink
│   ├── cujanovic-Markdown-XSS-Payloads.txt    # Markdown 专用 XSS 攻击向量集
│   ├── manifest.json                          # 所有已下载上游数据集的来源 URL 与字节数清单
│   └── rendered_docs/                         # 由脚本自动转换出的可直接打开渲染的 .md 版本
│       ├── commonmark-0.31.2-visual-suite.md  # CommonMark 652 条可视化对照集（带折叠预期 HTML）
│       ├── cmark-gfm-extensions-and-regressions.md # GFM 80 条扩展与回归可视化对照集
│       ├── markdown-it-edge-fixtures.md       # markdown-it 182 条边界夹具可视化对照集
│       └── isolated_spec_cases/               # 187 份含未闭合围栏或危险 HTML 的独立隔离用例
│
├── 02_core_commonmark_pitfalls/               # 【01~06】CommonMark 核心语法高频雷区
├── 03_gfm_and_extensions/                     # 【07~13】GFM、公式、图表、Alerts、脚注与 XSS 安全
├── 04_i18n_layout_and_realworld/              # 【14~17】CJK、BiDi/Unicode、二进制编码、LLM 畸形文档与综合实战
└── 05_stress_and_pathological/                # 【18~20】ReDoS 病态输入、极端 CSS 溢出与 200KB+ 大文档压测
```

---

## 95%+ 渲染场景覆盖矩阵与快速导航

### 一、CommonMark 核心语法雷区 (`02_core_commonmark_pitfalls/`)

| 编号 | 文件 | 覆盖核心场景与典型翻车点 |
| :---: | :--- | :--- |
| 01 | [01_headings_hr_setext_toc.md](./02_core_commonmark_pitfalls/01_headings_hr_setext_toc.md) | ATX 标题非法边界（7个`#`/无空格/4空格缩进）、Setext 标题与 `---` 分割线误判、空标题、重复/中文/Emoji/特殊符号 TOC 锚点（Slug）生成 |
| 02 | [02_emphasis_flanking_escapes.md](./02_core_commonmark_pitfalls/02_emphasis_flanking_escapes.md) | `*` 与 `_` 词内强调差异（`foo_bar_baz` 防变斜体）、3 的倍数规则、代码/链接高于强调优先级、32 个 ASCII 转义、反引号剥离空格、HTML 实体与 `&#0;` |
| 03 | [03_lists_nesting_indentation.md](./02_core_commonmark_pitfalls/03_lists_nesting_indentation.md) | 列表标记切换拆分、起始编号与 10 位数字边界、紧凑 vs 松散列表、**列表内嵌代码块/缩进代码/引用/表格不重置序号**、惰性续行、空列表项、Tab 缩进 |
| 04 | [04_blockquotes_lazy_continuation.md](./02_core_commonmark_pitfalls/04_blockquotes_lazy_continuation.md) | 无空格 `>text`、惰性续行边界、6 层嵌套引用、引用块内混合标题/列表/代码/表格/分割线、引用内缩进代码块 5 空格法则 |
| 05 | [05_code_blocks_fences_highlighting.md](./02_core_commonmark_pitfalls/05_code_blocks_fences_highlighting.md) | 4+ 反引号/波浪线嵌套围栏、info string 含反引号边界、前导缩进剥离、元数据 info string (`title="..." {2,4}`)、`c++`/`c#`/未知语言降级、`diff` 高亮、超长行横向滚动、Tab 对齐 |
| 06 | [06_links_images_references.md](./02_core_commonmark_pitfalls/06_links_images_references.md) | Wikipedia 括号平衡 URL、尖括号含空格 URL、引用链接（完整/折叠/简写/大小写无关/先定义优先）、禁止链接套链接、图片套链接、离线内联 SVG/PNG Data URI、断图降级、暗黑/亮色 `<picture>` 与 `#gh-dark-mode-only` |

### 二、GFM 与现代扩展生态 (`03_gfm_and_extensions/`)

| 编号 | 文件 | 覆盖核心场景与典型翻车点 |
| :---: | :--- | :--- |
| 07 | [07_gfm_tables_edge_cases.md](./03_gfm_and_extensions/07_gfm_tables_edge_cases.md) | 对齐方式、无外侧管道符、**转义 `\|` 与行内代码内 `` `a | b` `` 裂列雷区**、列数不匹配补全/截断、单列/仅表头表格、`<br>` 多行单元格、14 列超宽表格横向滚动 |
| 08 | [08_gfm_tasklists_autolinks_strikethrough.md](./03_gfm_and_extensions/08_gfm_tasklists_autolinks_strikethrough.md) | 嵌套任务列表与 Obsidian 扩展状态、单/双/三波浪线删除线、**扩展自动链接尾部标点/括号截断与中文紧邻 URL 防吞字**、GFM 9 种 TagFilter 禁用标签 |
| 09 | [09_math_latex_katex.md](./03_gfm_and_extensions/09_math_latex_katex.md) | `$...$`/`$$...$$` 与 `\(...\)`/`\[...\]`、` ```math ` 代码块、**货币 `$5` 和 `$10` 防误触发**、公式内 `_` `*` `<` 防 Markdown 劫持、**矩阵/对齐环境 `\\` 防被转义吃掉**、表格/引用/列表内嵌公式、化学公式、非法 LaTeX 局部错误隔离 |
| 10 | [10_diagrams_mermaid_viz.md](./03_gfm_and_extensions/10_diagrams_mermaid_viz.md) | Mermaid 10 种主流图表（流程图/时序/状态/类/ER/甘特/饼/思维导图/Git/XY图）、中文节点与 `&amp;` 转义、**故意语法错误隔离不崩全页**、PlantUML/DOT 优雅降级 |
| 11 | [11_callouts_alerts_admonitions.md](./03_gfm_and_extensions/11_callouts_alerts_admonitions.md) | GitHub 5 种官方 Alerts、嵌套 Alert、Alert 内含代码/表格、Obsidian 可折叠 `[!faq]-`/`+` 与自定义标题、VitePress `:::` 容器、MkDocs `!!!` 提示块 |
| 12 | [12_footnotes_frontmatter_extras.md](./03_gfm_and_extensions/12_footnotes_frontmatter_extras.md) | 顶部 YAML Frontmatter 防误渲染成 `<hr>`+H2、多段含代码/重复引用/未定义/内联脚注、定义列表、缩写、上下标 `~`/`^`、`==高亮==`、Emoji 短码防误伤时间 `10:30:00`、Wikilinks、`[TOC]`、SmartyPants、属性列表 |
| 13 | [13_raw_html_and_xss_security.md](./03_gfm_and_extensions/13_raw_html_and_xss_security.md) | 高频合法 HTML（`<details>` 混排 Markdown、`<kbd>`、`colspan`/`rowspan` 表格、`<figure>`、`<p align="center">`）+ **25 类 XSS / mXSS / URI 混淆 / CSS 覆盖 / DOM Clobbering / KaTeX `\href` / `<plaintext>` 安全消毒测试** |

### 三、国际化、编码与真实脏数据 (`04_i18n_layout_and_realworld/`)

| 编号 | 文件 | 覆盖核心场景与典型翻车点 |
| :---: | :--- | :--- |
| 14 | [14_cjk_punctuation_typography.md](./04_i18n_layout_and_realworld/14_cjk_punctuation_typography.md) | **CommonMark 中日韩强调大坑（`**中文（说明）**后续`、`**「重点」**`、`**テスト。**`）**、中文软换行多余空格、全角符号/全角空格 `U+3000` 误判代码块、中西混排、`<ruby>` 注音 |
| 15 | [15_unicode_bidi_rtl_whitespace.md](./04_i18n_layout_and_realworld/15_unicode_bidi_rtl_whitespace.md) | 阿拉伯语/希伯来语 RTL 与 BiDi 混排、RLO 双向欺骗隔离、ZWJ 复合 Emoji/肤色/国旗/变体选择符/四字节扩展区生僻字、NFC/NFD 变音符、泰语无空格断行、Zalgo、NBSP/ZWSP/软连字符 |
| 15b | [15b_encoding_bom_crlf_nul.md](./04_i18n_layout_and_realworld/15b_encoding_bom_crlf_nul.md) | **真实二进制边界文件**：文件头 UTF-8 BOM (`0xEF 0xBB 0xBF`)、混用 CRLF/裸 CR/LF 换行、原始 NUL 字节 (`\x00` 必须替换为 `U+FFFD` 且禁止截断文档) |
| 16 | [16_llm_streaming_malformed.md](./04_i18n_layout_and_realworld/16_llm_streaming_malformed.md) | **AI/LLM 流式输出与残缺脏文档**：无空行块切换、嵌套 3 反引号提前闭合、未闭合加粗/代码/链接/公式、半截表格、**未闭合 `<details>`/`<div>` 防 DOM 泄漏**、EOF 未闭合围栏与公式 |
| 17 | [17_kitchen_sink_realworld_mix.md](./04_i18n_layout_and_realworld/17_kitchen_sink_realworld_mix.md) | 真实技术 RFC 综合文档：集中检查亮/暗黑模式对比度、垂直间距韵律、样式层叠与 PDF/打印导出效果 |

### 四、性能、布局溢出与病态输入压测 (`05_stress_and_pathological/`)

| 编号 | 文件 | 覆盖核心场景与典型翻车点 |
| :---: | :--- | :--- |
| 18 | [18_pathological_parser_attacks.md](./05_stress_and_pathological/18_pathological_parser_attacks.md) | 改编自 GitHub `pathological_tests.py` 的 16 类 ReDoS / $O(n^2)$ 复杂度攻击（嵌套星号、数千未匹配边界、反引号阶梯、深层引用/列表、自动链接回溯、管道风暴） |
| 19 | [19_extreme_layout_overflow.md](./05_stress_and_pathological/19_extreme_layout_overflow.md) | 1500 字符无空格长词与 URL、40 列超宽表格、20 层嵌套列表与引用、60 个连续徽章、40 个连续公式、250 行×600 列超大代码块 |
| 20 | [20_large_document_200kb.md](./05_stress_and_pathological/20_large_document_200kb.md) | 105 章 ~205KB 混合工程手册，测试冷启动解析耗时、内存峰值、滚动帧率（60/120fps）、大纲树与页内搜索性能 |

---

## 权威公开标准测试数据集清单

除已直接下载至 `01_public_standards/` 的 **16 份数据集**外，若需要做更深度的引擎对比、跨方言测试或底层安全模糊测试，还可以配合以下行业权威公开库：

| 数据集 / 项目 | 仓库 / 地址 | 适用场景 | 状态 |
| :--- | :--- | :--- | :---: |
| **CommonMark Spec 0.31.2** | `commonmark/commonmark-spec` (`spec.json`) | 652 条官方核心规范自动化一致率测试 | ✅ 已收录 |
| **GitHub Flavored Markdown (`cmark-gfm`)** | `github/cmark-gfm` (`test/spec.txt`, `extensions.txt`, `regression.txt`, `pathological_tests.py`) | GFM 表格/任务/删除线/自动链接/TagFilter、历史回归 Bug 与 DoS 压测 | ✅ 已收录 |
| **markdown-it Test Fixtures** | `markdown-it/markdown-it` (`test/fixtures/markdown-it/`) | 182 条表格、删除线、智能引号、Linkify 与规范补充边界用例 | ✅ 已收录 |
| **markdown-cjk-friendly** | `tats-u/markdown-cjk-friendly` | 中日韩 CJK 强调标点边界扩展规范与字符矩阵 | ✅ 已收录 |
| **Markdown XSS Payloads** | `cujanovic/Markdown-XSS-Payloads` | Markdown 专属 XSS 渗透测试向量集 | ✅ 已收录 |
| **mxstbr / adamschwartz Kitchen Sinks** | `mxstbr/markdown-test-file`, `adamschwartz/github-markdown-kitchen-sink` | 社区长期验证的综合排版展示样板 | ✅ 已收录 |
| **Babelmark 3** | `babelmark/babelmark.github.io` | 在线横向对比 30+ 种 Markdown 解析器对同一输入的 HTML 输出差异 | 外部工具 |
| **MDTest (John Gruber 原版)** | `michelf/mdtest` | 经典 Markdown 1.0.3 与 PHP Markdown Extra 兼容性测试 | 按需拉取 |
| **Pandoc Test Suite** | `jgm/pandoc` (`test/`) | 学术写作扩展（Citation、Grid Tables、Footnotes、LaTeX 互转） | 按需拉取 |
| **DOMPurify Test Suite** | `cure53/DOMPurify` (`test/fixtures/expect.mjs`) | 浏览器 DOM 级 mXSS（突变 XSS）与 HTML 消毒极限测试 | 按需拉取 |
| **github-markdown-css Fixture** | `sindresorhus/github-markdown-css` | 像素级复刻 GitHub 官方 Markdown 视觉样式的 HTML 夹具 | 按需拉取 |

---

## 快速使用指南

### 1. 人工视觉与交互验收（推荐顺序）
1. **冒烟与整体美感**：先打开 `04_i18n_layout_and_realworld/17_kitchen_sink_realworld_mix.md`（分别切换亮色/暗黑模式）。
2. **核心语法与 GFM**：依次打开 `02_core_commonmark_pitfalls/01~06` 与 `03_gfm_and_extensions/07~12`。
3. **安全必过项**：打开 `03_gfm_and_extensions/13_raw_html_and_xss_security.md`，确认 **0 弹窗、页面样式未被篡改、点击 `javascript:` 链接无执行**。
4. **中文与脏数据**：打开 `14_cjk_punctuation_typography.md`、`15_unicode_bidi_rtl_whitespace.md`、`15b_encoding_bom_crlf_nul.md` 与 `16_llm_streaming_malformed.md`。
5. **极限性能压测**：最后打开 `05_stress_and_pathological/18~20`，计时并观察滚动帧率与 CPU/内存占用。
6. **规范逐条比对**：打开 `01_public_standards/rendered_docs/` 下的转换版文档，展开每条用例的 `<details>` 比对预期 HTML。

### 2. 自动化脚本命令

```bash
# 重新拉取/更新上游公开标准数据集
python3 scripts/fetch_public_datasets.py

# 重新将 spec.json / spec.txt / markdown-it fixtures 转换为可读 .md 文档
python3 scripts/convert_specs_to_md.py

# 重新生成编码/压测文档（可调大 --scale 与 --large-chapters 生成 MB 级超大文档）
python3 scripts/generate_stress_tests.py --scale 1 --large-chapters 105
# 例如生成 1MB+ 大文档与 5x 病态攻击压测：
# python3 scripts/generate_stress_tests.py --scale 5 --large-chapters 520
```
