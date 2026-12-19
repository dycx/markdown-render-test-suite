---
title: "RFC-2026: 高性能 Markdown 渲染引擎综合视觉与排版实战文档"
version: "2.4.0"
status: "Approved"
authors:
  - "Architecture Team"
updated: 2026-12-19
---

# 17 - 综合实战大杂烩（Real-World Technical RFC & Kitchen Sink）

<p align="center">
  <img alt="Build Passing" src="data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxMTAiIGhlaWdodD0iMjIiPjxyZWN0IHdpZHRoPSIxMTAiIGhlaWdodD0iMjIiIHJ4PSI0IiBmaWxsPSIjMTZhMzRhIi8+PHRleHQgeD0iNTUiIHk9IjE1IiBmaWxsPSIjZmZmIiBmb250LWZhbWlseT0ic2Fucy1zZXJpZiIgZm9udC1zaXplPSIxMSIgdGV4dC1hbmNob3I9Im1pZGRsZSI+YnVpbGQgfCBwYXNzaW5nPC90ZXh0Pjwvc3ZnPg==" />
  <img alt="Coverage 96%" src="data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxMTUiIGhlaWdodD0iMjIiPjxyZWN0IHdpZHRoPSIxMTUiIGhlaWdodD0iMjIiIHJ4PSI0IiBmaWxsPSIjMjU2M2ViIi8+PHRleHQgeD0iNTciIHk9IjE1IiBmaWxsPSIjZmZmIiBmb250LWZhbWlseT0ic2Fucy1zZXJpZiIgZm9udC1zaXplPSIxMSIgdGV4dC1hbmNob3I9Im1pZGRsZSI+Y292ZXJhZ2UgfCA5NiU8L3RleHQ+PC9zdmcPg==" />
  <img alt="CommonMark 0.31.2" src="data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNDAiIGhlaWdodD0iMjIiPjxyZWN0IHdpZHRoPSIxNDAiIGhlaWdodD0iMjIiIHJ4PSI0IiBmaWxsPSIjN2MzYWVkIi8+PHRleHQgeD0iNzAiIHk9IjE1IiBmaWxsPSIjZmZmIiBmb250LWZhbWlseT0ic2Fucy1zZXJpZiIgZm9udC1zaXplPSIxMSIgdGV4dC1hbmNob3I9Im1pZGRsZSI+Q29tbW9uTWFyayAwLjMxLjI8L3RleHQ+PC9zdmcPg==" />
</p>

> **文档用途**：将日常真实工程文档中同时出现的 **Frontmatter、居中徽章、Alerts、中英混排、Mermaid 架构图、公式、嵌套列表+代码+表格、脚注、折叠日志与快捷键** 融于一篇文档，集中检验**样式层叠、垂直间距韵律、暗黑/亮色主题对比度、打印/导出 PDF 效果**。

> [!IMPORTANT]
> 在同时开启亮色模式与暗黑模式（Dark Mode）下分别浏览本文档，检查**代码块背景、引用竖线、表格斑马纹、Mermaid 节点文字、公式颜色及选中高亮**是否均具备良好对比度。

---

## 1. 背景与核心指标

在构建面向开发者的 Markdown 阅读器时，单一语法正确并不代表整体阅读体验合格。我们希望解析器在满足 **CommonMark 0.31.2** 与 **GFM** 的同时，保证线性时间复杂度 $O(n)$，并在输入规模达到 $10^5$ 字符时仍维持首屏渲染延迟 $< 50\text{ms}$[^perf-goal]。

同时需要避免**“中文加粗加标点。”**失效、价格 $9.99 与 $19.99 被误识别为公式，以及在变量 `parser_state_machine` 中误触发斜体。

### 1.1 架构管线总览

```mermaid
flowchart LR
    MD["原始 .md 文档"] --> FM["Frontmatter 提取"]
    FM --> Lex["词法与块级解析 (CommonMark + GFM)"]
    Lex --> Ext["扩展转换 (Math / Alerts / Footnotes)"]
    Ext --> San["HTML 消毒 (DOMPurify)"]
    San --> UI["视图渲染 + Mermaid + 代码高亮"]
```

---

## 2. 详细验收清单与性能对照

| 测试维度 | 目标标准 | 实测基线 | 关键风险点 | 状态 |
| :--- | :--- | ---: | :--- | :---: |
| CommonMark 规范 | 652 / 652 通过 | 100.0% | 强调边界、列表缩进、HTML 块 | ✅ |
| GFM 表格与自动链接 | 完整支持 `\|` 与括号 URL | 99.4% | 行内代码内 `a \| b` 与中文紧邻 URL | ✅ |
| LaTeX 公式 | 行内/块级与矩阵 `\\` | 97.8% | 货币 `$5` 误触发与 `_` 冲突 | ⚠️ |
| 安全消毒 | 0 弹窗、0 CSS 注入 | 100.0% | `javascript:` 实体混淆与 SVG `onload` | ✅ |
| 大文档渲染 (150KB) | 首屏 `< 100ms` | 42ms | DOM 节点过多导致滚动掉帧 | ✅ |

---

## 3. 混合嵌套实战（列表 + 任务 + 代码 + 公式 + 引用）

1. **前置检查清单**
   - [x] 已验证快捷键 <kbd>Cmd</kbd> + <kbd>F</kbd> 页内搜索高亮不破坏 DOM 结构
   - [x] 已验证代码块一键复制按钮不把行号一起复制进去
   - [ ] 待验证移动端窄屏下超宽表格与超宽公式的局部横向滚动

2. **核心评分模型**

   文档渲染综合得分 $S$ 定义为各维度加权和：

   $$
   S = \sum_{i=1}^{m} w_i \cdot \frac{p_i}{t_i}, \quad \text{其中 } \sum_{i=1}^{m} w_i = 1
   $$

   > [!TIP]
   > 列表项内嵌套的 Alert 提示块与下方代码块都必须与列表正文左对齐，且不能把后续编号 `3.` 重置为 `1.`！

3. **参考实现片段（TypeScript + Diff）**

   ```typescript
   export interface RenderOptions {
     cjkFriendly: boolean;
     enableMath: boolean;
     sanitizeHtml: boolean;
   }

   export function renderMarkdown(source: string, opts: RenderOptions): string {
     const tokens = tokenize(source, { cjkFriendly: opts.cjkFriendly });
     const html = emitHtml(tokens, { enableMath: opts.enableMath });
     return opts.sanitizeHtml ? sanitizeHtml(html) : html;
   }
   ```

   ```diff
   - const html = rawParser.render(input);
   + const html = DOMPurify.sanitize(rawParser.render(input));
   ```

---

## 4. 变更记录（折叠交互测试）

<details>
<summary>查看完整版本历史（v2.0 ~ v2.4）</summary>

- **v2.4.0** (2026-12-19)：新增 `markdown-cjk-friendly` 规则与 GitHub Alerts 支持。
- **v2.3.0** (2026-10-12)：升级 KaTeX 与 Mermaid v11，修复表格内转义管道符问题。
- **v2.0.0** (2026-06-01)：引入严格 HTML Sanitizer，拦截全部已知 Markdown XSS 向量[^xss-ref]。

</details>

---

[^perf-goal]: 性能测试环境参考：现代桌面浏览器或原生 WebView，开启虚拟滚动或分块渲染时可支持 5MB+ 文档。
[^xss-ref]: 完整安全测试向量请见 [`13_raw_html_and_xss_security.md`](../03_gfm_and_extensions/13_raw_html_and_xss_security.md) 与 `01_public_standards/cujanovic-Markdown-XSS-Payloads.txt`。
