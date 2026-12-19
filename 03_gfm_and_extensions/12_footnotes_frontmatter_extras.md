---
title: "12 - Footnotes, Frontmatter & Popular Extensions"
author: "Markdown Test Suite"
date: 2026-12-19
tags:
  - markdown
  - footnotes
  - frontmatter
  - extensions
draft: false
meta:
  nested_key: "value with: colon & #hash"
---

# 12 - Footnotes, Frontmatter & Popular Extended Syntax

> **测试重点**：文档顶部的 YAML Frontmatter（验证是否被隐藏或渲染为属性卡片，**切忌**把 `---` 误渲染成水平线 + Setext H2 标题！）、GFM/Pandoc 脚注（多段/含代码块/重复引用/未定义/内联）、定义列表、缩写、上下标、高亮 `==`、Emoji 短码、Wikilinks、SmartyPants、目录占位符 `[TOC]`、属性列表。

---

## 1. 目录占位符（TOC Markers）

[TOC]

[[_TOC_]]

---

## 2. 脚注全场景边界（Footnotes）

这是一句包含普通数字脚注[^1]和具名脚注[^named-note]的正文。

这是一句**重复引用**同一个脚注[^1]的测试（底部脚注区应生成多个返回箭头 `↩` / `↩2`）。

这是一句指向包含多段落、列表与代码块的复杂脚注[^complex-footnote]的测试。

这是一句包含未定义脚注[^does-not-exist]的测试（应原样保留 `[^does-not-exist]` 而不报错）。

这是一句 Pandoc 风格内联脚注^[这是直接写在行内的 Pandoc 内联脚注内容]的测试。

脚注标号含特殊字符与中文测试[^中文-注_1]。

[^1]: 这是第一个基础脚注，被正文引用了两次。

[^named-note]: 这是具名脚注，支持 **加粗**、`代码` 和 [链接](https://example.com)。

[^complex-footnote]: 复杂脚注第一段。

    复杂脚注第二段（缩进 4 空格）：

    - 脚注内列表项 A
    - 脚注内列表项 B

    ```python
    def in_footnote():
        return "code block inside footnote"
    ```

[^中文-注_1]: 测试中文与下划线混合的脚注 ID 锚点跳转是否正常。

[^unused-footnote]: 这是一条未被正文引用的孤儿脚注（通常不应在底部展示，也不应泄漏到正文中）。

---

## 3. 文档正文中出现 `---` 不能误判为 Frontmatter

下面这段普通正文下方的 `---` 是分割线，绝不能被错误当成 YAML Frontmatter 解析掉：

---

（若你只支持 YAML Frontmatter，下面展示 TOML Frontmatter 的典型源码形式供对比：）

```toml
+++
title = "TOML Frontmatter Example"
date = 2026-12-19
tags = ["hugo", "toml"]
+++
```

---

## 4. 定义列表（Definition Lists — PHP Markdown Extra / Pandoc）

Markdown
: 一种轻量级标记语言，易读易写。
: 由 John Gruber 于 2004 年创建。

CommonMark
: Markdown 的强定义、无歧义现代规范。

---

## 5. 上标、下标、高亮、下划线/插入与按键

- 下标（Pandoc / `markdown-it-sub`）：水的化学式是 H~2~O，二氧化碳是 CO~2~。（注意与 GFM 单波浪线删除线 `~foo~` 存在语法冲突！）
- 上标（Pandoc / `markdown-it-sup`）：2^10^ = 1024，第 1^st^ 名。
- 高亮标记（Obsidian / Typora / `markdown-it-mark`）：这是 ==高亮重点文本==，以及 ==包含 **加粗** 的高亮==。
- 插入下划线（`markdown-it-ins`）：这是 ++新增下划线文本++。
- 键盘按键（原生 HTML）：按 <kbd>Cmd</kbd> + <kbd>Shift</kbd> + <kbd>P</kbd> 打开命令面板。

---

## 6. 缩写（Abbreviations — PHP Markdown Extra / `markdown-it-abbr`）

HTML 和 CSS 与 W3C 规范共同构成 Web 前端基础。

*[HTML]: Hyper Text Markup Language
*[CSS]: Cascading Style Sheets
*[W3C]: World Wide Web Consortium

---

## 7. Emoji 短码（Shortcodes）与原生 Unicode Emoji

- 常见 GitHub 短码：:rocket: :tada: :white_check_mark: :warning: :bug: :sparkles: :+1: :-1: :100: :heart: :octocat:
- 不存在的短码（应保留原样）：:not_a_real_emoji_code_123:
- 与时间/代码冒号防误冲突：会议时间 10:30:00 到 11:45:00，C++ 作用域 `std::vector::iterator`。
- 原生 Unicode Emoji：🚀 🎉 ✅ ⚠️ 🐛 ✨ 👍 ❤️

---

## 8. Wikilinks 与知识库双链（Obsidian / Foam / Logseq）

- 基础双链：[[Getting Started]]
- 带别名的双链：[[2026-Architecture-Design|架构设计文档]]
- 带标题锚点的双链：[[Spec#Section 1]]
- 嵌入语法：![[diagram-overview.png]] 与 ![[Shared Note#Summary]]
- 标签语法：#markdown #reading-test/nested-tag

---

## 9. SmartyPants 排版与属性列表（Attr Lists）

- 直引号转弯引号："Hello, 'world'!" — It's a test.
- 连字符与省略号：en-dash (--), em-dash (---), ellipsis (...), symbols (c) (r) (tm).
- Pandoc / Kramdown / markdown-it-attrs 属性语法：

### 带自定义 ID 与 Class 的标题 {#custom-heading-id .highlight-heading data-test="1"}

带属性的内联文字 *emphasized*{.text-red} 与 [新窗口链接](https://example.com){target="_blank" rel="noopener"}.
