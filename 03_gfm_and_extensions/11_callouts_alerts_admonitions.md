# 11 - Callouts, GitHub Alerts & Admonitions

> **测试重点**：GitHub 官方 5 种 Alerts 语法、Obsidian 可折叠与自定义标题 Callouts、嵌套 Callout、Callout 内部混合列表/代码块/表格、Docusaurus/VitePress 容器块 `:::`、MkDocs `!!!` 提示块，以及易误判的反例。

---

## 1. GitHub Alerts（GFM 官方 5 种标准提示块）

> [!NOTE]
> Useful information that users should know, even when skimming content.
> 支持多行正文，以及 **加粗**、`行内代码` 和 [链接](https://github.com)。

> [!TIP]
> Helpful advice for doing things better or more easily.

> [!IMPORTANT]
> Key information users need to know to achieve their goal.

> [!WARNING]
> Urgent info that needs immediate user attention to avoid problems.

> [!CAUTION]
> Advises about risks or negative outcomes of certain actions.

---

## 2. 复杂内容与嵌套 Alert（极易破坏 AST 或 CSS 样式）

> [!NOTE]
> 第一段正文。
>
> 第二段正文，后接列表、代码块与表格：
>
> - Alert 内的列表项 1
> - Alert 内的列表项 2
>
> ```ts
> export const alertNested = true;
> ```
>
> | Key | Value |
> | :--- | :--- |
> | insideAlert | yes |
>
> > [!WARNING]
> > 嵌套在 NOTE 内部的 WARNING 提示块！
> > 验证外层与内层配色、图标、边框是否串色或错位。

---

## 3. GitHub Alerts 边界与反例

> [!note]
> 小写 `[!note]`：按 GitHub 规范大小写不敏感，也应识别为 NOTE。

> [!NOTE] 同一行紧跟正文文字
> 按 GitHub 规范，自定义标题不在官方标准内（Obsidian 支持，GitHub 则会退化为普通引用块或忽略标题）。

> [!UNKNOWN_TYPE]
> 未知类型提示块：应安全降级为普通引用块（或 Obsidian 通用 info 样式），绝不能丢弃正文！

> 前面先有一行普通文字
> [!NOTE]
> `[!NOTE]` 不在引用块首行，不应识别为 GitHub Alert。

---

## 4. Obsidian 风格 Callouts（自定义标题、默认展开 `+` 与默认折叠 `-`）

> [!info] 自定义标题：支持 **Markdown 格式** 与 `代码`
> Obsidian 允许在类型标识后同行写自定义标题。

> [!faq]- 默认折叠的 Callout（点击应可展开）
> 这是折叠在内部的正文内容。
>
> - 包含子项 1
> - 包含子项 2

> [!abstract]+ 默认展开但允许折叠的 Callout
> 默认可见，点击标题栏可收起。

> [!bug] 错误追踪 Callout
> 测试 Obsidian 扩展类型：`bug` / `example` / `quote` / `success` / `danger` / `todo`。

---

## 5. VitePress / Docusaurus / VuePress 容器语法（`:::`）

::: tip 提示标题
这是 VitePress / Docusaurus / `markdown-it-container` 常用的自定义容器块。
:::

::: warning 注意
未启用该插件的通用阅读器至少应保证正文完整可见，不应吞掉内容。
:::

::: details 点击展开源码
```bash
echo "inside ::: details container"
```
:::

---

## 6. MkDocs / Python-Markdown Admonitions（`!!!` / `???`）

!!! note "MkDocs 提示块"
    缩进 4 个空格的正文内容。
    在未支持 Admonition 的阅读器中，这段内容可能会被当作普通段落加缩进代码块。

??? info "默认折叠的 MkDocs 提示块"
    支持折叠交互的阅读器会将其渲染为 `<details>`。
