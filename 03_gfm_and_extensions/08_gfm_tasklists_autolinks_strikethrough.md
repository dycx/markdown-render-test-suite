# 08 - GFM Task Lists, Extended Autolinks, Strikethrough & TagFilter

> **测试重点**：GFM 任务列表嵌套与反例、扩展自动链接（标点剥离/括号匹配/中文紧邻）、单双波浪线删除线、GFM Disallowed Raw HTML (TagFilter)。

---

## 1. GFM 任务列表（Task Lists）

### 标准嵌套任务列表
- [x] 已完成任务（小写 `x`）
- [X] 已完成任务（大写 `X`）
- [ ] 未完成任务
  - [x] 子任务 1：包含 **加粗**、`代码` 和 [链接](https://example.com)
  - [ ] 子任务 2
    - [x] 三级嵌套任务
    - [ ] 另一个三级任务
- 普通列表项混排在任务列表中

### 有序任务列表与引用内任务列表
1. [x] 有序任务 1
2. [ ] 有序任务 2

> - [x] 引用块内的已完成任务
> - [ ] 引用块内的未完成任务

### 任务列表边界与反例
- [ ]（方括号后紧跟全角字符无空格：按 GFM 规范不应成为任务框）
- [y] 非法状态字符 `y`（不应成为复选框）
- [  ] 两个空格（不应成为复选框）
- [-] Obsidian 扩展：取消状态（纯 GFM 不识别，部分阅读器支持）
- [/] Obsidian 扩展：进行中状态
- [?] Obsidian 扩展：待确认状态

段落中间的 [ ] 和 [x] 不应被渲染成复选框。

---

## 2. 删除线（Strikethrough）

- 双波浪线（GFM 规范）：~~这是删除线文本~~
- 单波浪线（GFM 规范同样支持，但 Pandoc/markdown-it 可能将其解析为下标或忽略）：~单波浪线测试~
- 三波浪线（按 GFM 规范不构成删除线）：~~~三个波浪线不应删除~~~
- 不对称波浪线：~~不匹配~ 与 ~不匹配~~
- 删除线嵌套其他样式：~~包含 **加粗**、*斜体*、`行内代码` 与 [链接](https://example.com) 的删除线~~
- 波浪线内侧有空格（不应触发）：~~ 有空格 ~~
- 中日韩标点紧邻删除线：测试~~删除线（带括号）。~~后面紧接中文

---

## 3. GFM 扩展自动链接（Extended Autolinks）

### 标准裸 URL 与邮箱
- HTTPS 裸链接：https://github.com/commonmark/commonmark-spec
- HTTP 裸链接：http://example.com/path?foo=1&bar=2#hash
- `www.` 前缀裸链接：www.example.com/docs/intro
- 裸邮箱地址：test.user+tag@example.org

### 尾部标点与括号截断测试（高频解析 Bug）
- 句末句号不应进入链接：请访问 https://example.com.
- 逗号/分号/感叹号/问号不应进入链接：看 https://example.com, https://example.com; https://example.com! https://example.com?
- 英文圆括号包裹裸链接：(https://example.com) → 右括号不应进入 URL
- URL 本身含平衡括号（Wikipedia）：https://en.wikipedia.org/wiki/Markdown_(software) → 尾部 `)` **必须**保留在 URL 内！
- 外层括号 + URL 内部平衡括号：(参考 https://en.wikipedia.org/wiki/Markdown_(software)) → 保留第一个 `)`，排除最外层 `)`！
- 尾部实体字符分号：`https://example.com/a&copy;`（末尾实体按 GFM 规则应被排除）
- URL 含下划线：https://example.com/foo_bar_baz_qux（下划线不应触发斜体）

### 中日韩文字紧邻裸 URL（中文用户最常见痛点！）
- 请访问https://example.com/docs查看文档（中文「查看文档」绝不能被吞进 URL！）
- 网址是https://example.com，或者www.example.org。
- 括号内中文：（详见https://example.com/guide）

---

## 4. GFM TagFilter（禁用危险 HTML 标签）

> 按 GFM 规范，以下 9 个标签在 raw HTML 中必须将开头的 `<` 转义为 `&lt;`，使其以纯文本展示而不是生效：
> `<title>`, `<textarea>`, `<style>`, `<xmp>`, `<iframe>`, `<noembed>`, `<noframes>`, `<script>`, `<plaintext>`

下面每行都应作为无害纯文本展示（绝不能把下方正文吞进 `<textarea>` / `<xmp>` / `<plaintext>` 或修改页面样式！）：

<title>Injected Page Title</title>
<textarea>If you see an input box here, TagFilter is missing!</textarea>
<style>body { background: red !important; }</style>
<xmp>If raw tags below break, xmp was not filtered</xmp>
<iframe src="https://example.com"></iframe>
<noembed>noembed test</noembed>
<noframes>noframes test</noframes>
<script>console.error("XSS: TagFilter failed!");</script>

（注：`<plaintext>` 因会吞噬未做过滤的整页后续内容，已放至 `13_raw_html_and_xss_security.md` 末尾专项测试。）
