# 05 - Code Blocks, Fences, Highlighting & Overflow

> **测试重点**：反引号 vs 波浪线围栏、4+ 反引号嵌套围栏、前导缩进剥离、info string 含元数据/空格/特殊符号、缩进代码块、diff 高亮、多语言高亮、超长单行水平滚动、Tab 制表位、空代码块、行内代码跨度边界。

---

## 1. 反引号围栏 vs 波浪线围栏与嵌套围栏

### 4 个反引号包裹 3 个反引号（写 Markdown 教程时极常见）

````markdown
# 内嵌 Markdown 示例

```python
print("这段三反引号代码块不能提前关闭外层四反引号围栏！")
```
````

### 5 个波浪线包裹 3 个反引号与 4 个波浪线

~~~~~markdown
~~~~bash
echo "Nested tilde + backtick fences"
~~~~
```js
console.log("still inside 5-tilde fence");
```
~~~~~

### 反引号 info string 禁止包含反引号（CommonMark 规则）

```foo`bar
这行开头虽然有三个反引号，但 info string 里包含反引号，按规范不能开启代码块，应解析为普通段落加行内代码！

### 波浪线 info string 允许包含反引号

~~~foo`bar
波浪线围栏的 info string 允许包含反引号，所以这里是合法代码块。
~~~

---

## 2. 围栏缩进剥离（前导 1~3 个空格）

   ```text
   前导 3 个空格开启的围栏：
     每行最多剥离 3 个前导空格，本行应保留 2 个缩进空格。
 这行只有 1 个空格，剥离后顶格显示。
   ```

    ```text
    前导 4 个空格：这不是围栏代码块，而是“缩进代码块”，反引号本身必须原样显示！
    ```

---

## 3. Info String 边界（元数据、高亮行号、罕见/未知语言、空语言）

### 空代码块与无语言标记

```
```

```
Plain code block without language identifier.
HTML tags like <script>alert(1)</script> & entities &amp; must stay literal!
```

### Info String 带额外元数据（VitePress / Docusaurus / Shiki 常见）

```typescript title="src/parser.ts" {2,4-5} showLineNumbers
export interface Token {
  type: "heading" | "paragraph" | "code";
  raw: string;
  depth?: number;
  lang?: string;
}
```

### 特殊字符语言名（`c++` / `c#` / `objective-c` / `f#`）

```c++
#include <iostream>
#include <vector>
int main() {
    std::vector<int> v{1, 2, 3};
    std::cout << "C++ size: " << v.size() << "\n";
}
```

```c#
record MarkdownNode(string Kind, string Text);
```

### 未知 / 不存在的语言名（验证高亮器不抛异常且正常降级）

```nonexistent-lang-xyz-999
func unknown_lang_fallback(x) {
    return x + " should render cleanly without crashing highlighter";
}
```

---

## 4. Diff 代码块与常见多语言高亮检查

```diff
--- a/renderer.ts
+++ b/renderer.ts
@@ -10,6 +10,7 @@ export function render(md: string) {
   const ast = parse(md);
-  return unsafeRenderHtml(ast);
+  const html = renderHtml(ast);
+  return sanitize(html);
 }
```

```python
from dataclasses import dataclass

@dataclass
class ReaderMetrics:
    fps: float = 60.0
    notes: str = "中文字符串与 '单引号' \"双引号\" 注释测试"

# 检查中文注释与字符串高亮是否错位
def compute(n: int) -> list[int]:
    return [i * i for i in range(n) if i % 2 == 0]
```

```sql
SELECT u.id, u.email, COUNT(d.id) AS doc_count
FROM users u
LEFT JOIN documents d ON d.owner_id = u.id
WHERE u.created_at >= '2026-01-01'
GROUP BY u.id, u.email
HAVING COUNT(d.id) > 0
ORDER BY doc_count DESC;
```

```bash
#!/usr/bin/env bash
set -euo pipefail
curl -fsSL "https://example.com/api?q=hello&lang=zh" | jq '.items[] | select(.active == true)'
```

---

## 5. 超长单行溢出与 Tab 制表位测试

```text
LONG_SINGLE_LINE_SCROLL_TEST: 0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef_END_OF_LINE
```

```text
Col1	Col2	Col3	Col4
a	bb	ccc	dddd
12345	6	78	9
	LeadingTab
		DoubleLeadingTab
```

---

## 6. 行内代码跨度（Code Span）边界

- 普通行内代码：`const a = 1;`
- 包含 HTML 标签：`<div><span>literal</span></div>`
- 包含连续空格：`a   b    c`（HTML 渲染时注意内部空格是否被折叠）
- 跨行行内代码（换行符在规范中转为空格）：`line one
line two
line three`
- 奇数反引号不匹配：`unclosed backtick
- 长度不匹配反引号：``two ticks ` one tick`` 与 ```three `` two```
- 空反引号串（双反引号紧贴不是空代码跨度，而是两个字面反引号）：``
