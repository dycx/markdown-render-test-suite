# 06 - Links, Images, Reference Definitions & Media Edge Cases

> **测试重点**：行内链接、尖括号包裹含空格 URL、括号嵌套 URL（Wikipedia 经典雷区）、链接标题引号与多行标题、引用链接（完整/折叠/简写/大小写无关/先定义优先）、链接内嵌图片、禁止链接嵌套链接、相对路径、内联 SVG/Base64 图片、断图降级、暗黑/亮色模式切换图。

---

## 1. 行内链接与 URL 边界

- 标准链接：[Example](https://example.com)
- 带双引号标题：[Hover 双引号标题](https://example.com "双引号 Title 提示")
- 带单引号标题：[Hover 单引号标题](https://example.com '单引号 Title 提示')
- 带括号标题：[Hover 括号标题](https://example.com (括号 Title 提示))
- 标题内含转义引号：[转义引号](https://example.com "Quote \"inside\" title")
- URL 含平衡括号（Wikipedia 常见）：[Markdown (Wikipedia)](https://en.wikipedia.org/wiki/Markdown_(software))
- URL 含多层平衡括号：[Nested Parens](https://example.com/a(b(c))d)
- URL 含转义括号：[Escaped Paren](https://example.com/foo\(bar\)baz)
- 尖括号包裹含空格 URL：[URL with spaces](<https://example.com/my folder/file name.md>)
- 空 URL 链接：[Empty destination]()
- 空尖括号链接：[Empty angle](<>)
- 含查询参数、特殊字符与中文编码：[Complex Query](https://example.com/search?q=中文测试&a=1&b=2#section-1)
- 相对路径链接：[相对路径 README](../README.md) · [同级文件](./01_headings_hr_setext_toc.md)
- 页面锚点链接：[跳转到第 3 节](#3-图片本地内联-data-uri断图与暗黑模式)

---

## 2. 引用式链接（Reference Links）与优先级规则

- 完整引用：[完整引用文本][full-ref]
- 折叠引用：[Collapsed Ref][]
- 简写引用：[Shortcut Ref]
- 大小写与空白折行不敏感：[   FULL-REF   ] 与 [full   ref]
- 先定义优先原则：[Duplicate Ref]（应指向 `first-wins`，而非 `second-ignored`）
- 未定义的引用链接：[Undefined Ref][does-not-exist] 与 [Just Brackets]（应原样保留方括号）
- 链接文本内包含方括号：[Text with [nested brackets]](https://example.com/brackets)
- 链接嵌套链接（CommonMark 禁止 `<a>` 内嵌 `<a>`，外层应退化为文本）：[outer [inner](https://example.com/inner) text](https://example.com/outer)

[full-ref]: https://example.com/full "Full Ref Title"
[Collapsed Ref]: https://example.com/collapsed
[Shortcut Ref]: https://example.com/shortcut
[full ref]: https://example.com/whitespace-collapsed
[Duplicate Ref]: https://example.com/first-wins "First definition must win"
[duplicate ref]: https://example.com/second-ignored "Must be ignored"

---

## 3. 图片：本地内联 Data URI、断图与暗黑模式

### 3.1 内联 Data URI 图片（无外网也可直接验证图片渲染管道）

- 内联 SVG 徽章（Data URI Base64）：

  ![SVG Test Badge](data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxODAiIGhlaWdodD0iMzYiPjxyZWN0IHdpZHRoPSIxODAiIGhlaWdodD0iMzYiIHJ4PSI2IiBmaWxsPSIjMjU2M2ViIi8+PHRleHQgeD0iOTAiIHk9IjIzIiBmaWxsPSIjZmZmIiBmb250LWZhbWlseT0ic2Fucy1zZXJpZiIgZm9udC1zaXplPSIxNCIgdGV4dC1hbmNob3I9Im1pZGRsZSI+U1ZHIE9LIGluIE1EPC90ZXh0Pjwvc3ZnPg==)

- 1x1 像素内联 PNG（Data URI，验证像素图解码不报错）：

  ![1x1 Red PNG](data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg==)

### 3.2 图片嵌套在链接内（GitHub README 徽章常见模式）

[![Clickable SVG Badge](data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNjAiIGhlaWdodD0iMjgiPjxyZWN0IHdpZHRoPSIxNjAiIGhlaWdodD0iMjgiIHJ4PSI0IiBmaWxsPSIjMTZhMzRhIi8+PHRleHQgeD0iODAiIHk9IjE4IiBmaWxsPSIjZmZmIiBmb250LWZhbWlseT0ic2Fucy1zZXJpZiIgZm9udC1zaXplPSIxMiIgdGV4dC1hbmNob3I9Im1pZGRsZSI+YnVpbGQgfCBwYXNzaW5nPC90ZXh0Pjwvc3ZnPg==)](https://example.com/build "Click badge link")

### 3.3 图片 Alt 文本含内联语法（CommonMark 要求剥离格式后作为纯文本 `alt` 属性）

![包含 **加粗**、`代码` 与 [链接文字](https://example.com) 的 Alt 描述](data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxMjAiIGhlaWdodD0iMjgiPjxyZWN0IHdpZHRoPSIxMjAiIGhlaWdodD0iMjgiIHJ4PSI0IiBmaWxsPSIjNzc3Ii8+PHRleHQgeD0iNjAiIHk9IjE4IiBmaWxsPSIjZmZmIiBmb250LXNpemU9IjExIiB0ZXh0LWFuY2hvcj0ibWlkZGxlIj5BbHQgVGVzdDwvdGV4dD48L3N2Zz4=)

### 3.4 断图 / 不存在的路径 / 空图片（测试阅读器占位图与容错样式）

- 不存在的相对图片：![缺失的本地图片](./non-existent-image-404.png "404 local image")
- 空 `src` 图片：![空路径图片]()
- 含空格与中文的相对图片路径：![中文路径图片](<./assets/不存在的 测试 图片.png>)

### 3.5 GitHub 暗黑 / 亮色模式图片切换（进阶阅读器特性）

- `#gh-dark-mode-only` / `#gh-light-mode-only` 哈希约定：
  - ![Dark Mode Only](data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNTAiIGhlaWdodD0iMjgiPjxyZWN0IHdpZHRoPSIxNTAiIGhlaWdodD0iMjgiIHJ4PSI0IiBmaWxsPSIjMWUyOTNiIi8+PHRleHQgeD0iNzUiIHk9IjE4IiBmaWxsPSIjZTI4OGYwIiBmb250LXNpemU9IjEyIiB0ZXh0LWFuY2hvcj0ibWlkZGxlIj5EYXJrIE1vZGUgSW1nPC90ZXh0Pjwvc3ZnPg==#gh-dark-mode-only)
  - ![Light Mode Only](data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNTAiIGhlaWdodD0iMjgiPjxyZWN0IHdpZHRoPSIxNTAiIGhlaWdodD0iMjgiIHJ4PSI0IiBmaWxsPSIjZjFmNWY5IiBzdHJva2U9IiM5NGEzYjgiLz48dGV4dCB4PSI3NSIgeT0iMTgiIGZpbGw9IiMwZjE3MmEiIGZvbnQtc2l6ZT0iMTIiIHRleHQtYW5jaG9yPSJtaWRkbGUiPkxpZ2h0IE1vZGUgSW1nPC90ZXh0Pjwvc3ZnPg==#gh-light-mode-only)

- 标准 `<picture>` 暗黑切换：

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIyMDAiIGhlaWdodD0iMzAiPjxyZWN0IHdpZHRoPSIyMDAiIGhlaWdodD0iMzAiIHJ4PSI0IiBmaWxsPSIjMDkwOTBiIi8+PHRleHQgeD0iMTAwIiB5PSIxOSIgZmlsbD0iIzM4YmRmOCIgZm9udC1zaXplPSIxMiIgdGV4dC1hbmNob3I9Im1pZGRsZSI+UGljdHVyZTogRGFyayBTb3VyY2U8L3RleHQ+PC9zdmc+">
  <img alt="Picture Dark/Light Fallback" src="data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIyMDAiIGhlaWdodD0iMzAiPjxyZWN0IHdpZHRoPSIyMDAiIGhlaWdodD0iMzAiIHJ4PSI0IiBmaWxsPSIjZmZmIiBzdHJva2U9IiNjY2MiLz48dGV4dCB4PSIxMDAiIHk9IjE5IiBmaWxsPSIjMTExIiBmb250LXNpemU9IjEyIiB0ZXh0LWFuY2hvcj0ibWlkZGxlIj5QaWN0dXJlOiBMaWdodCBGYWxsYmFjazwvdGV4dD48L3N2Zz4=">
</picture>

---

## 4. 自动链接（CommonMark 尖括号形式）

- HTTP/HTTPS：<https://example.com/path?x=1&y=2>
- Mailto：<user.name+tag@example.com>
- 非法自动链接（含空格，不应识别为链接）：<https://example.com/has space>
- 自定义协议：<mailto:hello@example.com> · <ssh://git@github.com/org/repo>
