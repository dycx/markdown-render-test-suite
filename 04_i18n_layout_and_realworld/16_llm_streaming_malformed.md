# 16 - LLM Output, Streaming Truncation & Malformed Markdown

> **测试重点**：模拟真实大语言模型（ChatGPT / Claude / Gemini）流式输出或网络中断产生的**残缺、畸形、非规范 Markdown**。验证阅读器不会白屏崩溃、不会出现“样式泄漏吞噬后续段落”，且能合理渲染或优雅降级。

---

## 1. 无空行紧凑块切换（LLM 与手写笔记极常见）

### 紧贴下方列表的标题
- 列表项 1
- 列表项 2
```python
print("紧贴列表下方无空行的代码块")
```
> 紧贴代码块下方无空行的引用块
| 紧贴引用下方的表头 A | 表头 B |
| --- | --- |
| 1 | 2 |
紧贴表格下方的普通段落。

---

## 2. LLM 常见的嵌套三反引号事故（未升级为四反引号）

> 当 LLM 尝试在 ```` ```markdown ```` 中再展示代码块时，经常忘记把外层改成四个反引号，导致中间提前闭合：

```markdown
下面是一个 Python 示例：

```python
def hello():
    return "world"
```

如果解析器提前关闭了代码块，本段文字会掉出代码块外。
```

---

## 3. 未闭合的行内语法（流式截断瞬间状态）

- 未闭合加粗：**流式输出到一半突然停在这里没有闭合星号
- 未闭合斜体：*斜体开头一直到段落结束都没有闭合
- 未闭合行内代码：`const partial = fetch("https://api.example.com/v1/
- 未闭合删除线：~~删除了一半还没写完
- 未闭合链接：[正在输出的文档标题](https://example.com/docs/markdown-spec-incomplete
- 未闭合图片：![正在生成的架构图](https://example.com/images/arch_
- 未闭合行内公式：当 $x \to \infty$ 时，我们推导出 $f(x) = \sum_{k=1}^{n

> 检查点：上面所有未闭合的行内标记都**只能在当前段落结束时终止**，绝不能把本引用块变成粗体、代码或删除线！

---

## 4. 残缺与畸形表格（流式逐行输出中常见）

### 4.1 正在输出分隔行（尚未写完）
| 模型 | 速度 | 质量 |
| --- | -

### 4.2 缺右侧竖线与空行中断
| 指标 | 当前值 | 目标值
| :--- | ---: | ---:
| 延迟 | 12ms
| 内存 | 45MB | <50MB | 多余列

### 4.3 单元格内直接换行（错误写法，验证不断崩）
| 列 1 | 列 2 |
| --- | --- |
| 第一行没写完就换行
第二行 | 单元格二 |

---

## 5. 未闭合的原始 HTML 标签（极易破坏整个页面 DOM！）

<details>
<summary>这是一个忘记写闭合 &lt;/details&gt; 标签的折叠块</summary>

如果阅读器没有把 Markdown 渲染结果隔离或未自动补全 HTML 标签，这个未闭合的 `<details>` 或下方的 `<div>` 可能会吞噬整个文档剩余内容！

<div class="unclosed-div">
<span style="font-weight:bold">未闭合的 span 与 div 标签测试。

（校验点：下方标题与段落依然必须可见且样式正常！）

---

## 6. 列表缩进错乱与混用（LLM 常见 3 空格 / 错层缩进）

1. 第一步
   - 子项（3 空格）
    - 错位子项（4 空格）
  - 回退缩进子项（2 空格）
2. 第二步
 * 仅缩进 1 空格的星号子项
3. 第三步

---

## 7. 文档末尾未闭合的块级公式与围栏代码块（EOF 截断压测）

> **说明**：按 CommonMark 规范，到达文件末尾（EOF）时，未闭合的围栏代码块必须自动闭合并渲染为代码块；同理未闭合的 `$$` 公式块应安全回退，绝不能导致死循环或异常！

未闭合的块级公式（下面再开启一个未闭合围栏到文件末尾）：

$$
\nabla f(x) = \left( \frac{\partial f}{\partial x_1}, \frac{\partial f}{\partial x_2}, \dots

下面是文件末尾未闭合的代码块（故意不写结束的三个反引号）：

```typescript
export async function streamMarkdown(chunks: AsyncIterable<string>) {
  let buffer = "";
  for await (const chunk of chunks) {
    buffer += chunk;
    // 流在此处被网络中断，EOF 前没有闭合的 ```
