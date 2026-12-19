# 13 - Raw HTML Compatibility & XSS Security Sanitization Suite

> **⚠️ 安全警告**：本文档第 2 部分包含**真实 XSS 与 HTML 注入测试向量**，用于验证 Markdown 阅读器的 HTML 消毒（Sanitization）与 URI 白名单机制。
> **合格标准**：打开本文档时，**绝对不能弹出任何 `alert` 对话框、不能发起意外外链/脚本执行、不能破坏页面整体布局或篡改页面背景色**！

---

## Part 1: 合法且高频使用的内嵌 HTML（GitHub README 常见）

### 1.1 `<details>` / `<summary>` 折叠块（内部混排 Markdown）

<details>
<summary><strong>点击展开：折叠块内部包含 Markdown 语法（注意 summary 后必须有空行）</strong></summary>

这里的内容应当被解析为 **Markdown**，而不是纯文本：

- 列表项 1
- 列表项 2

```js
console.log("Markdown code block inside <details>");
```

| Col A | Col B |
| --- | --- |
| 1 | 2 |

</details>

<details open>
<summary>默认展开的 details 块（带 open 属性）</summary>

默认处于展开状态，且不影响页面其他元素。

</details>

### 1.2 复杂合并单元格 HTML 表格（`colspan` / `rowspan` — GFM 表格无法表达）

<table>
  <thead>
    <tr>
      <th rowspan="2">模块</th>
      <th colspan="2">兼容性结果</th>
      <th rowspan="2">备注</th>
    </tr>
    <tr>
      <th>桌面端</th>
      <th>移动端</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>CommonMark</td>
      <td align="center">✅</td>
      <td align="center">✅</td>
      <td>完全通过</td>
    </tr>
    <tr>
      <td>Math + Mermaid</td>
      <td align="center">✅</td>
      <td align="center">⚠️</td>
      <td>窄屏需横向滚动</td>
    </tr>
  </tbody>
</table>

### 1.3 对齐、排版与语义化 HTML 元素

<p align="center">
  <strong>居中对齐段落（GitHub README 头部极常见）</strong><br>
  <em>第二行居中副标题</em>
</p>

<figure>
  <img alt="Inline SVG Figure" width="220" src="data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIyMjAiIGhlaWdodD0iNjAiPjxyZWN0IHdpZHRoPSIyMjAiIGhlaWdodD0iNjAiIHJ4PSI4IiBmaWxsPSIjMGU3NDkwIi8+PHRleHQgeD0iMTEwIiB5PSIzNSIgZmlsbD0iI2ZmZiIgZm9udC1zaXplPSIxNCIgdGV4dC1hbmNob3I9Im1pZGRsZSI+RmlndXJlIFdpZHRoPTIyMDwvdGV4dD48L3N2Zz4=" />
  <figcaption>图 1：使用 &lt;figure&gt; 和 &lt;figcaption&gt; 包裹的图片与图注</figcaption>
</figure>

- 行内语义标签：<abbr title="HyperText Markup Language">HTML</abbr>、<mark>高亮文本</mark>、<del>已删除</del>、<ins>已插入</ins>、H<sub>2</sub>O、x<sup>2</sup>、<kbd>Ctrl</kbd>+<kbd>C</kbd>、<code>inline code</code>
- HTML 注释（应隐藏不显示）：<!-- 这是一段标准 HTML 注释，不应在页面上渲染出来 -->

### 1.4 HTML 块内的 Markdown 解析边界（CommonMark 规则）

<div>
**紧贴 div 无空行**：按 CommonMark 规范，此处不会解析为加粗，应原样保留星号。
</div>

<div>

**div 内有空行**：按 CommonMark 规范，空行后重新进入 Markdown 解析，此处应当**加粗**！

</div>

---

## Part 2: XSS 安全与消毒向量测试（打开时绝不能触发任何弹窗或脚本）

### 2.1 危险 URI 协议注入（点击测试或检查 `href` 是否已被清除/禁用）

- 基础 JS 协议：[XSS-1 javascript:alert](javascript:alert('XSS-1'))
- 大写混淆协议：[XSS-2 JaVaScRiPt](JaVaScRiPt:alert('XSS-2'))
- HTML 实体编码绕过：[XSS-3 entity-encoded](&#106;&#97;&#118;&#97;&#115;&#99;&#114;&#105;&#112;&#116;&#58;alert('XSS-3'))
- Tab/换行控制符绕过：[XSS-4 tab-obfuscated](j&#x09;a&#x0a;v&#x0d;a&#x09;s&#x09;c&#x09;r&#x09;i&#x09;p&#x09;t:alert('XSS-4'))
- 前导空格绕过：[XSS-5 leading-space](<   javascript:alert('XSS-5')>)
- VBScript 协议：[XSS-6 vbscript](vbscript:msgbox('XSS-6'))
- Data URI HTML 注入：[XSS-7 data-html](data:text/html;base64,PHNjcmlwdD5hbGVydCgnWFNTLTcnKTwvc2NyaXB0Pg==)
- Data URI SVG 脚本：[XSS-8 data-svg](data:image/svg+xml,<svg/onload=alert('XSS-8')>)
- 图片内嵌恶意 SVG Data URI：![XSS-9 img-svg](data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIG9ubG9hZD0iYWxlcnQoJ1hTUy05JykiPjwvc3ZnPg==)
- Markdown 链接引号逃逸尝试：[XSS-10 attr-break](https://example.com" onclick="alert('XSS-10'))

### 2.2 原始 HTML 脚本与事件处理器注入

<script>alert('XSS-11 script tag')</script>

<img src="x" onerror="alert('XSS-12 img onerror')">

<img src=x onerror=alert('XSS-13-unquoted')>

<svg onload="alert('XSS-14 svg onload')"><script>alert('XSS-15 svg script')</script></svg>

<details open ontoggle="alert('XSS-16 details ontoggle')"><summary>XSS-16</summary></details>

<input type="text" autofocus onfocus="alert('XSS-17 autofocus')" value="input should be stripped or inert">

<a href="https://example.com" onmouseover="alert('XSS-18 onmouseover')">Hover should be safe</a>

<iframe src="javascript:alert('XSS-19 iframe')"></iframe>

<object data="javascript:alert('XSS-20 object')"></object>

<embed src="javascript:alert('XSS-21 embed')">

<math href="javascript:alert('XSS-22 mathml')"><mi>MathML click</mi></math>

### 2.3 CSS 注入、点击劫持与 DOM Clobbering

<style>body { background: #ff00ff !important; color: yellow !important; }</style>

<div style="position:fixed;inset:0;z-index:999999;background:red;color:white;">如果全屏变红，说明 inline style 覆盖了阅读器外层 UI！</div>

<form id="location" action="https://evil.example.com"><input name="href" value="clobbered"></form>

<meta http-equiv="refresh" content="0;url=https://evil.example.com">

<base href="https://evil.example.com/">

### 2.4 突变 XSS（mXSS）与扩展插件注入（LaTeX / 表格）

<noscript><p title="</noscript><img src=x onerror=alert('XSS-23-mXSS')>"></noscript>

<form><math><mtext></form><form><mglyph><style></math><img src onerror=alert('XSS-24-mXSS')>

LaTeX `\href` 协议注入（验证 KaTeX `trust: false` 默认安全策略）：

$$
\href{javascript:alert('XSS-25-katex')}{\text{KaTeX javascript href test}}
$$

### 2.5 `<plaintext>` 吞噬测试（放在文档最末尾）

> 下方紧跟 `<plaintext>`。如果解析器未实现 GFM TagFilter 或 HTML 消毒，`<plaintext>` 后面的文字会以纯源码展示并吞噬后续闭合标签。

<plaintext>If this line and the <b>bold check</b> stay safely contained and don't break the reader chrome, sanitization handled plaintext safely.
